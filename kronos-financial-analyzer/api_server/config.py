"""
API 服务器配置
"""

from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import Optional


class Settings(BaseSettings):
    """应用配置"""

    # 应用
    app_name: str = "Kronos API Server"
    debug: bool = False
    secret_key: str = "change-me-in-production"  # 用于签名 API key 或 JWT

    # 数据库
    database_url: str = "sqlite+aiosqlite:///./kronos_api_v2.db"
    # 也可以用 PostgreSQL: postgresql+asyncpg://user:pass@host/db

    # Kronos 引擎
    kronos_cache_dir: str = "~/.cache/kronos_models"
    # 可以在此处配置Available models映射
    available_models: dict = {
        "kronos-mini": {"max_horizon": 20, "default_horizon": 5},
        "kronos-small": {"max_horizon": 50, "default_horizon": 10},
        "kronos-base": {"max_horizon": 100, "default_horizon": 20},
    }

    # 免费层默认模型
    free_tier_model: str = "kronos-mini"

    # 限流 / 配额（默认）
    default_daily_quota: int = 100  # 免费用户每天100次调用
    paid_quota_multiplier: int = 10000  # 付费用户配额倍率

    # 数据缓存（秒）
    prediction_cache_ttl: int = 300  # 5分钟，相同 symbol+horizon 可缓存

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    return Settings()