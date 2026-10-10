"""
认证与授权模块
"""

from fastapi import Depends, HTTPException, Request, status
from fastapi.security import APIKeyHeader
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from datetime import datetime, timedelta
from typing import Optional

from api_server.database import (
    get_db,
    APIKey,
    User,
    UsageLog,
)
from api_server.config import get_settings

settings = get_settings()

# 从请求头获取 API Key
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


class AuthManager:
    """认证管理器"""

    @staticmethod
    async def verify_api_key(
        api_key: Optional[str] = Depends(api_key_header),
        db: AsyncSession = Depends(get_db),
        request: Request = None,
    ) -> Optional[User]:
        """验证 API key 并返回关联的用户"""
        if not api_key:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="X-API-Key header missing",
                headers={"WWW-Authenticate": "ApiKey"},
            )

        # 查询 API key
        stmt = (
            select(APIKey)
            .where(APIKey.api_key == api_key, APIKey.is_active == True)
            .options(
                # 可以选择joinedload加载owner
            )
        )
        result = await db.execute(stmt)
        api_key_obj = result.scalar_one_or_none()

        if not api_key_obj:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid API Key",
            )

        # 获取用户
        stmt = select(User).where(User.id == api_key_obj.owner_id, User.is_active == True)
        result = await db.execute(stmt)
        user = result.scalar_one_or_none()

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found or inactive",
            )

        # 检查每日配额
        if not await AuthManager.check_daily_quota(user, db):
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Daily quota exceeded. Upgrade your plan for more calls.",
            )

        # 记录使用（在响应结束后，我们用中间件更好，这里简化）
        # 将在 endpoint 内手动记录

        return user

    @staticmethod
    async def check_daily_quota(user: User, db: AsyncSession) -> bool:
        """检查用户今日是否超出配额"""
        # 计算今天 UTC 的起始
        today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
        tomorrow_start = today_start + timedelta(days=1)

        # 查询今日已使用次数
        stmt = (
            select(func.count())
            .select_from(UsageLog)
            .where(
                UsageLog.user_id == user.id,
                UsageLog.created_at >= today_start,
                UsageLog.created_at < tomorrow_start,
            )
        )
        result = await db.execute(stmt)
        used_today = result.scalar() or 0

        return used_today < user.daily_quota

    @staticmethod
    def create_api_key_for_user(user: User, name: Optional[str] = None) -> str:
        """为新用户生成 API Key（需要插入数据库）"""
        from .database import generate_api_key, APIKey
        import secrets

        key = generate_api_key()
        # 通常在创建用户后调用，将 api_key 对象 add + commit
        return key


async def log_usage(
    user: User,
    symbol: str,
    horizon: int,
    model_used: str,
    latency_ms: Optional[int],
    request: Request,
    db: AsyncSession,
):
    """记录使用日志"""
    ip = request.client.host if request and request.client else None
    ua = request.headers.get("user-agent") if request else None

    log = UsageLog(
        user_id=user.id,
        symbol=symbol,
        horizon=horizon,
        model_used=model_used,
        latency_ms=latency_ms,
        ip_address=ip,
        user_agent=ua,
    )
    db.add(log)
    await db.commit()


async def get_current_user(
    api_key: str = Depends(api_key_header),
    db: AsyncSession = Depends(get_db),
) -> User:
    """依赖：直接返回当前认证用户。"""
    return await AuthManager.verify_api_key(api_key, db)