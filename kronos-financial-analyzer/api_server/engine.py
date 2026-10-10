"""
Kronos 预测引擎封装
"""

import asyncio
import time
from functools import lru_cache
from typing import Optional, Dict, Any

from kronos_financial_analyzer.prediction.engine import PredictionEngine
import logging

logger = logging.getLogger(__name__)


class KronosEngine:
    """单例模式的预测引擎，避免重复加载模型"""

    _instance: Optional["KronosEngine"] = None
    _engine: Optional[PredictionEngine] = None
    _model_cache: Dict[str, Any] = {}  # key: (symbol, horizon), value: result

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if self._engine is None:
            self._initialize()

    def _initialize(self):
        """初始化预测引擎（同步）"""
        logger.info("⏳ 初始化 Kronos PredictionEngine...")
        start = time.time()

        try:
            self._engine = PredictionEngine()
            logger.info(f"✅ PredictionEngine 初始化完成 ({time.time()-start:.2f}s)")
        except Exception as e:
            logger.error(f"❌ PredictionEngine 初始化失败: {e}")
            raise

    @property
    def engine(self) -> PredictionEngine:
        if self._engine is None:
            self._initialize()
        return self._engine

    async def predict(
        self,
        symbol: str,
        horizon: int = 10,
        model_name: Optional[str] = None,
        use_cache: bool = True,
    ) -> Dict[str, Any]:
        """
        异步预测（在线程池中运行同步代码）
        """
        loop = asyncio.get_event_loop()

        # 检查缓存
        cache_key = (symbol, horizon, model_name)
        if use_cache and cache_key in self._model_cache:
            cached = self._model_cache[cache_key]
            # 缓存 5 分钟
            if time.time() - cached["timestamp"] < 300:
                logger.info(f"⚡ 缓存命中: {symbol} h{horizon}")
                return cached["result"]

        # 在线程池中运行预测（避免阻塞事件循环）
        result = await loop.run_in_executor(
            None,
            lambda: self._predict_sync(symbol, horizon, model_name),
        )

        # 缓存结果
        if use_cache:
            self._model_cache[cache_key] = {
                "result": result,
                "timestamp": time.time(),
            }

        return result

    def _predict_sync(self, symbol: str, horizon: int, model_name: Optional[str]) -> Dict[str, Any]:
        """同步预测逻辑（在线程池中执行）"""
        start = time.time()

        # 如果指定了 model_name，临时修改配置（需要更深定制）
        # 现在我们使用 engine.predict，它使用默认配置中的模型
        # 未来可以在 PredictionEngine 接受 model_name 参数

        result = self.engine.predict(symbol=symbol, horizon=horizon)

        latency = int((time.time() - start) * 1000)
        logger.info(f"🔮 预测完成: {symbol} h{horizon} - {latency}ms")

        # 将内部返回的 'forecast' 转换为 API 响应的 'predictions' 列表
        # result["forecast"] 是 PredictionEngine 的标准格式，每个元素是：
        # {"step": int, "price": float, "lower_bound": float, "upper_bound": float}
        forecast_data = result.get("forecast", [])
        # 构建 predictions，保持 day 与 step 一致
        predictions = [
            {
                "day": f["step"],
                "price": f["price"],
                "lower_bound": f["lower_bound"],
                "upper_bound": f["upper_bound"],
            }
            for f in forecast_data
        ]
        # 为兼容性，同时提供纯价格序列 forecast
        forecast_prices = [f["price"] for f in forecast_data]

        # 返回标准化字典（Pydantic 将验证）
        response = {
            "symbol": result["symbol"],
            "current_price": result["current_price"],
            "signal": result["signal"],
            "confidence": result["confidence"],
            "expected_return": result["expected_return"],
            "predictions": predictions,
            "forecast": forecast_prices,
            "model_used": result.get("model_used", "unknown"),
            "generated_at": result["generated_at"],
            "metadata": result.get("metadata", {}),
            "_latency_ms": latency,
        }

        # 前端图表支持：提供历史数据点和未来日期
        try:
            # 历史数据（日期、价格）
            hist_prices = result.get("history_prices", [])
            if hist_prices:
                # 尝试获取历史DataFrame的尾部切片
                import pandas as pd
                from datetime import datetime, timedelta

                # 如果 result 包含 original df 的 tail，我们这里用最简单的方式：
                # 以当前日期向前推导历史日期，避免依赖 DataFrame
                today = datetime.now().date()
                # 历史日期向后排列：最旧 -> 最新
                hist_dates = [
                    (today - timedelta(days=len(hist_prices)-i-1)).strftime("%Y-%m-%d")
                    for i in range(len(hist_prices))
                ]
                historical = [
                    {"date": d, "price": float(p)}
                    for d, p in zip(hist_dates, hist_prices)
                ]
                response["historical"] = historical

                # 未来日期（预测序列对应的日期）
                last_date = datetime.strptime(hist_dates[-1], "%Y-%m-%d")
                unit = result.get("unit", "d")
                future_dates = []
                for i in range(1, len(forecast_prices)+1):
                    if unit == "h":
                        dt = last_date + timedelta(hours=i)
                        future_dates.append(dt.strftime("%Y-%m-%d %H:%M"))
                    else:
                        dt = last_date + timedelta(days=i)
                        future_dates.append(dt.strftime("%Y-%m-%d"))
                response["future_dates"] = future_dates
        except Exception as e:
            logger.warning(f"Failed to compute chart data: {e}")

        return response

    def clear_cache(self):
        """清空预测缓存"""
        self._model_cache.clear()
        logger.info("🗑️ 预测缓存已清空")


# 单例导出
kronos_engine = KronosEngine()

# 方便直接 import 用
async def predict(symbol: str, horizon: int = 10, model_name: Optional[str] = None) -> Dict[str, Any]:
    return await kronos_engine.predict(symbol, horizon, model_name)