"""
API 请求/响应模型 (Pydantic)
"""

from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional, Dict, Any
from datetime import datetime


# ── 预测相关 ─────────────────────────────────────────────

class PredictRequest(BaseModel):
    """预测请求"""
    symbol: str = Field(..., description="资产代码，如 AAPL, BTC/USDT, 600519")
    horizon: int = Field(10, ge=1, le=100, description="预测天数（1-100）")
    model: Optional[str] = Field(None, description="指定模型：kronos-mini/small/base，留空则根据用户等级自动选择")


class PredictionPoint(BaseModel):
    """单点预测值"""
    day: int = Field(..., description="第几天（从1开始）")
    price: float = Field(..., description="预测价格")
    lower_bound: float = Field(..., description="95%置信下限")
    upper_bound: float = Field(..., description="95%置信上限")


class PredictResponse(BaseModel):
    """预测响应"""
    symbol: str
    current_price: float
    signal: str = Field(..., description="交易信号: BUY / SELL / HOLD")
    confidence: float = Field(..., ge=0, le=1, description="置信度 0-1")
    expected_return: float = Field(..., description="预期收益率（小数）")
    predictions: List[PredictionPoint]
    forecast: List[float] = Field(..., description="预测价格序列（同 predictions 的 price）")
    model_used: str = Field(..., description="实际使用的模型名称")
    generated_at: datetime
    metadata: Optional[Dict[str, Any]] = None
    # 前端图表用：历史数据 + 未来日期
    historical: Optional[List[Dict[str, Any]]] = None
    future_dates: Optional[List[str]] = None


# ── 用户认证与管理 ─────────────────────────────────────────────

class UserRegister(BaseModel):
    """用户注册请求"""
    email: EmailStr
    name: Optional[str] = Field(None, description="显示名称")
    plan: Optional[str] = Field(None, description="订阅计划: free/basic/pro")


class UserProfile(BaseModel):
    """用户概览（脱敏）"""
    id: int
    email: EmailStr
    name: Optional[str]
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True


class UserResponse(BaseModel):
    """用户完整信息（用于内部接口）"""
    id: int
    email: EmailStr
    full_name: Optional[str] = None
    is_active: bool
    plan: str
    daily_quota: int
    used_today: int
    created_at: datetime

    class Config:
        orm_mode = True


class APIKeyCreate(BaseModel):
    """创建 API Key 请求"""
    plan: Optional[str] = Field(None, description="为该 Key 指定的计划 (free/basic/pro)")


class APIKeyInfo(BaseModel):
    """API Key 信息（不包含密钥明文）"""
    id: int
    api_key: str  # 只显示前缀/后缀，但我们先返回完整（实际生产应脱敏）
    plan: str
    daily_quota: int
    used_today: int
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True


class APIKeyWithSecret(APIKeyInfo):
    """API Key 创建响应，包含明文密钥（仅创建时返回一次）"""
    user_id: int
    email: EmailStr
    name: Optional[str]

    class Config:
        orm_mode = True


class APIKeyResponse(BaseModel):
    """API Key 信息（用于列表展示，不包含密钥）"""
    id: int
    api_key: str  # 返回完整密钥；实际生产可脱敏
    name: Optional[str] = None
    plan: str
    created_at: datetime
    last_used_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class UsageLogResponse(BaseModel):
    """使用记录"""
    id: int
    symbol: str
    horizon: int
    model_used: Optional[str]
    latency_ms: Optional[int]
    created_at: datetime

    class Config:
        orm_mode = True


class QuotaInfo(BaseModel):
    """配额信息"""
    user_id: int
    plan: str
    daily_quota: int
    used_today: int
    remaining: int
    reset_time: datetime  # 下一个 UTC 日重置时间


# ── 监控与管理 (可选保留) ─────────────────────────────────────────────

class UsageLogResponse(BaseModel):
    """使用记录"""
    id: int
    symbol: str
    horizon: int
    model_used: Optional[str]
    latency_ms: Optional[int]
    created_at: datetime


class QuotaInfo(BaseModel):
    """配额信息"""
    user_id: int
    plan: str
    daily_quota: int
    used_today: int
    remaining: int
    reset_time: datetime  # 下一个 UTC 日重置时间


# ── 健康检查 ─────────────────────────────────────────────

class HealthResponse(BaseModel):
    status: str
    models_loaded: List[str]
    database: str
    uptime_seconds: float