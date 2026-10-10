"""
数据库模型与连接
"""

from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    Date,
    ForeignKey,
    JSON,
    Text,
)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from datetime import datetime
import secrets
from typing import Optional

from .config import get_settings

Base = declarative_base()
settings = get_settings()


class User(Base):
    """用户表"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    full_name = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    plan = Column(String, default="free")  # free, personal, business
    daily_quota = Column(Integer, default=settings.default_daily_quota)
    used_today = Column(Integer, default=0)
    last_quota_reset = Column(Date, nullable=True)  # UTC date of last quota reset
    created_at = Column(DateTime, default=datetime.utcnow)

    # 关系
    api_keys = relationship("APIKey", back_populates="owner", cascade="all, delete-orphan")
    usage_logs = relationship("UsageLog", back_populates="user", cascade="all, delete-orphan")


class APIKey(Base):
    """API Key 表"""
    __tablename__ = "api_keys"

    id = Column(Integer, primary_key=True, index=True)
    api_key = Column(String, unique=True, index=True, nullable=False)  # 实际API key
    name = Column(String, nullable=True)  # 用户给这个key起的名字
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    is_active = Column(Boolean, default=True)
    plan = Column(String, nullable=False)  # 继承自用户的plan，也可单独覆盖
    created_at = Column(DateTime, default=datetime.utcnow)
    last_used_at = Column(DateTime, nullable=True)

    # 关系
    owner = relationship("User", back_populates="api_keys")


class UsageLog(Base):
    """使用记录表"""
    __tablename__ = "usage_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    symbol = Column(String, nullable=False)
    horizon = Column(Integer, nullable=False)
    model_used = Column(String, nullable=True)
    latency_ms = Column(Integer, nullable=True)
    ip_address = Column(String, nullable=True)
    user_agent = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # 关系
    user = relationship("User", back_populates="usage_logs")


# 异步引擎
engine = create_async_engine(settings.database_url, echo=settings.debug)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def init_db():
    """初始化数据库：创建表"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_db() -> AsyncSession:
    """依赖注入：获取数据库会话"""
    async with AsyncSessionLocal() as session:
        yield session


def generate_api_key() -> str:
    """生成安全的 API key (32字符)"""
    return secrets.token_urlsafe(32)


# 离线生成示例（如需预创建）
if __name__ == "__main__":
    import asyncio

    asyncio.run(init_db())
    print("✅ 数据库表已创建")