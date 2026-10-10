"""
认证与用户管理相关路由
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import secrets
from datetime import date

from .database import get_db, User, APIKey
from .auth import get_current_user
from .schemas import (
    UserRegister, UserProfile, APIKeyCreate, APIKeyInfo, APIKeyWithSecret
)
from .config import get_settings

router = APIRouter(prefix="/auth", tags=["authentication"])


@router.post("/register", response_model=APIKeyWithSecret, status_code=status.HTTP_201_CREATED)
async def register(user_in: UserRegister, db: AsyncSession = Depends(get_db)):
    """
    注册新用户并自动创建首枚 API Key。

    - email: 唯一邮箱
    - name: 显示名（可选）
    - plan: 可选，默认为 free
    """
    settings = get_settings()

    # 检查邮箱是否已存在
    result = await db.execute(select(User).where(User.email == user_in.email))
    existing = result.scalar_one_or_none()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    # 创建用户：默认 plan、配额
    plan = user_in.plan or "free"
    if plan not in settings.available_models:
        raise HTTPException(status_code=400, detail=f"Unsupported plan: {plan}")

    default_quota = settings.user_defaults.get("daily_quota", 100)
    new_user = User(
        email=user_in.email,
        full_name=user_in.name,
        plan=plan,
        daily_quota=default_quota,
        used_today=0,
        is_active=True,
    )
    db.add(new_user)
    await db.flush()  # 获取 new_user.id

    # 生成 API key: 格式 sk_live_<随机32字符>
    raw = secrets.token_hex(16)  # 32 hex chars
    api_key_str = f"sk_live_{raw}"

    new_key = APIKey(
        api_key=api_key_str,
        owner_id=new_user.id,
        plan=plan,
        is_active=True,
    )
    db.add(new_key)
    await db.commit()
    await db.refresh(new_key)
    await db.refresh(new_user)

    # 构造响应
    return APIKeyWithSecret(
        id=new_key.id,
        api_key=api_key_str,
        plan=plan,
        daily_quota=new_user.daily_quota,
        used_today=new_user.used_today,
        is_active=new_key.is_active,
        created_at=new_key.created_at,
        user_id=new_user.id,
        email=new_user.email,
        name=new_user.full_name,
    )


@router.get("/user/me", response_model=UserProfile)
async def get_me(current_user: User = Depends(get_current_user)):
    """获取当前用户信息（从 API key 解析）"""
    return UserProfile(
        id=current_user.id,
        email=current_user.email,
        name=current_user.full_name,
        is_active=current_user.is_active,
        created_at=current_user.created_at,
    )


@router.get("/apikeys", response_model=list[APIKeyInfo])
async def list_apikeys(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """列出当前用户的所有 API Keys（包含使用状态，但禁用配额，来自用户）"""
    result = await db.execute(
        select(APIKey).where(APIKey.owner_id == current_user.id).order_by(APIKey.created_at.desc())
    )
    keys = result.scalars().all()
    # 手动构建响应，包含用户的每日配额信息
    resp = []
    for k in keys:
        resp.append(APIKeyInfo(
            id=k.id,
            api_key=k.api_key,
            plan=k.plan,
            daily_quota=current_user.daily_quota,
            used_today=current_user.used_today,
            is_active=k.is_active,
            created_at=k.created_at,
        ))
    return resp


@router.post("/apikeys", response_model=APIKeyWithSecret, status_code=status.HTTP_201_CREATED)
async def create_apikey(
    key_in: APIKeyCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    为当前用户创建一枚新的 API Key。
    - plan: 可选，不指定则使用用户当前计划或 free
    """
    # 决定计划
    plan = key_in.plan or current_user.plan or "free"
    if plan not in settings.available_models:
        raise HTTPException(status_code=400, detail=f"Unsupported plan: {plan}")

    raw = secrets.token_hex(16)
    api_key_str = f"sk_live_{raw}"

    new_key = APIKey(
        api_key=api_key_str,
        owner_id=current_user.id,
        plan=plan,
        is_active=True,
    )
    db.add(new_key)
    await db.commit()
    await db.refresh(new_key)
    await db.refresh(current_user)

    return APIKeyWithSecret(
        id=new_key.id,
        api_key=api_key_str,
        plan=plan,
        daily_quota=current_user.daily_quota,
        used_today=current_user.used_today,
        is_active=new_key.is_active,
        created_at=new_key.created_at,
        user_id=current_user.id,
        email=current_user.email,
        name=current_user.full_name,
    )


@router.delete("/apikeys/{key}")
async def revoke_apikey(
    key: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """撤销（软删除）一枚 API Key。密钥将无法再使用。"""
    result = await db.execute(
        select(APIKey).where(
            APIKey.api_key == key,
            APIKey.owner_id == current_user.id
        )
    )
    target = result.scalar_one_or_none()
    if not target:
        raise HTTPException(status_code=404, detail="API Key not found")
    target.is_active = False
    await db.commit()
    return {"detail": "API Key revoked"}
