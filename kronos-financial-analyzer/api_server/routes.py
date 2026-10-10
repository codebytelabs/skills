"""
API 路由定义
"""

import time
import logging
from typing import List
from fastapi import APIRouter, Depends, Request, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime

from api_server.auth import AuthManager, log_usage
from api_server.database import get_db, User, APIKey
from api_server.schemas import (
    PredictRequest,
    PredictResponse,
    UserResponse,
    APIKeyResponse,
    APIKeyCreate,
    UsageLogResponse,
    QuotaInfo,
    HealthResponse,
)
from api_server.engine import predict
from api_server.config import get_settings

logger = logging.getLogger(__name__)
router = APIRouter()
settings = get_settings()


# ── 健康检查 ─────────────────────────────────────────────

@router.get("/health", response_model=HealthResponse, tags=["monitor"])
async def health_check():
    """服务健康状态"""
    settings = get_settings()
    models_available = list(settings.available_models.keys())

    return HealthResponse(
        status="healthy",
        models_loaded=models_available,
        database="connected",  # TODO: 实际检查
        uptime_seconds=0,  # 可以用进程起始时间
    )


# ── 预测接口 ─────────────────────────────────────────────

@router.post("/predict", response_model=PredictResponse, tags=["prediction"])
async def predict_endpoint(
    request: PredictRequest,
    req: Request,
    user: User = Depends(AuthManager.verify_api_key),
    db: AsyncSession = Depends(get_db),
):
    """
    执行金融时序预测

    - **symbol**: 资产代码
    - **horizon**: 预测未来天数
    - **model**: 可指定模型（kronos-mini/small/base），未指定则按用户等级选择

    **注意**：
    - 需要提供 `X-API-Key` 请求头
    - 免费用户有每日调用次数限制
    """
    start_total = time.time()
    settings = get_settings()

    try:
        # 确定使用的模型
        model_to_use = request.model
        if model_to_use is None:
            # 根据用户计划自动选择
            plan_models = {
                "free": "kronos-mini",
                "personal": "kronos-small",
                "business": "kronos-base",
            }
            model_to_use = plan_models.get(user.plan, "kronos-mini")

        # 校验 horizon 是否超过模型能力
        max_horizon = settings.available_models.get(model_to_use, {}).get("max_horizon", 100)
        if request.horizon > max_horizon:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Model {model_to_use} only supports horizon up to {max_horizon}",
            )

        # 调用预测引擎
        result = await predict(
            symbol=request.symbol,
            horizon=request.horizon,
            model_name=model_to_use,
        )

        # 记录使用日志（在响应返回前记录，避免丢数据）
        latency_ms = int((time.time() - start_total) * 1000)
        await log_usage(
            user=user,
            symbol=request.symbol,
            horizon=request.horizon,
            model_used=result.get("model_used", model_to_use),
            latency_ms=latency_ms,
            request=req,
            db=db,
        )

        return PredictResponse(**result)

    except HTTPException:
        raise
    except Exception as e:
        logger.exception(f"Prediction failed for {user.email}: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Prediction failed. Please try again later.",
        )


# ── 用户信息 ─────────────────────────────────────────────

@router.get("/user/me", response_model=UserResponse, tags=["user"])
async def get_current_user(
    user: User = Depends(AuthManager.verify_api_key),
):
    """获取当前用户信息"""
    return user


@router.get("/user/quota", response_model=QuotaInfo, tags=["user"])
async def get_quota_info(
    user: User = Depends(AuthManager.verify_api_key),
    db: AsyncSession = Depends(get_db),
):
    """获取今日配额使用情况"""
    from sqlalchemy import select, func
    from datetime import datetime, timedelta

    today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    tomorrow_start = today_start + timedelta(days=1)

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
    used = result.scalar() or 0

    remaining = max(0, user.daily_quota - used)
    reset_time = tomorrow_start

    return QuotaInfo(
        user_id=user.id,
        plan=user.plan,
        daily_quota=user.daily_quota,
        used_today=used,
        remaining=remaining,
        reset_time=reset_time,
    )


@router.get("/user/usage", response_model=List[UsageLogResponse], tags=["user"])
async def get_usage_history(
    limit: int = 20,
    user: User = Depends(AuthManager.verify_api_key),
    db: AsyncSession = Depends(get_db),
):
    """查询最近使用记录"""
    from sqlalchemy import select, desc

    stmt = (
        select(UsageLog)
        .where(UsageLog.user_id == user.id)
        .order_by(desc(UsageLog.created_at))
        .limit(limit)
    )
    result = await db.execute(stmt)
    logs = result.scalars().all()
    return logs


@router.post("/user/api-keys", response_model=APIKeyResponse, tags=["user"])
async def create_api_key(
    payload: APIKeyCreate,
    user: User = Depends(AuthManager.verify_api_key),
    db: AsyncSession = Depends(get_db),
):
    """为当前用户新建一个 API Key"""
    from .auth import AuthManager
    import secrets

    key_value = secrets.token_urlsafe(32)
    api_key = APIKey(
        api_key=key_value,
        name=payload.name,
        owner_id=user.id,
        plan=user.plan,
    )
    db.add(api_key)
    await db.commit()
    await db.refresh(api_key)

    logger.info(f"API key created for user {user.email}")

    return api_key


@router.get("/user/api-keys", response_model=List[APIKeyResponse], tags=["user"])
async def list_api_keys(
    user: User = Depends(AuthManager.verify_api_key),
    db: AsyncSession = Depends(get_db),
):
    """列出当前用户的所有 API Key"""
    from sqlalchemy import select

    stmt = select(APIKey).where(APIKey.owner_id == user.id)
    result = await db.execute(stmt)
    keys = result.scalars().all()
    return keys


@router.delete("/user/api-keys/{key_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["user"])
async def revoke_api_key(
    key_id: int,
    user: User = Depends(AuthManager.verify_api_key),
    db: AsyncSession = Depends(get_db),
):
    """撤销（禁用）指定 API Key"""
    from sqlalchemy import select, update

    stmt = select(APIKey).where(APIKey.id == key_id, APIKey.owner_id == user.id)
    result = await db.execute(stmt)
    api_key = result.scalar_one_or_none()

    if not api_key:
        raise HTTPException(status_code=404, detail="API Key not found")

    api_key.is_active = False
    await db.commit()

    logger.info(f"API key {key_id} revoked for user {user.email}")
    return None


# ── 管理员（举例） ─────────────────────────────────────────────

# 这里只放思路，真正实现需要加上新的依赖：
# from ..auth import get_current_admin_user (需实现 admin 角色)

# @router.get("/admin/users", tags=["admin"])
# async def list_users(...):
#     """管理员列出用户"""
#     pass

# @router.patch("/admin/users/{user_id}/plan", tags=["admin"])
# async def change_user_plan(...):
#     """管理员更改用户计划"""
#     pass

# 由于是MVP，暂不实现完整RBAC，可以先直接在数据库中修改


