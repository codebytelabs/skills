"""
Kronos 预测引擎

将原始K线数据 → 模型推理 → 价格预测结果
"""

from __future__ import annotations

import torch
import numpy as np
import pandas as pd
from typing import Dict, Any, Optional, List, Tuple
import logging
from dataclasses import dataclass
from scipy import stats

# Optional: Kronos real model (if weights available)
try:
    from .kronos_real import KronosRealPredictor
    HAVE_KRONOS_REAL = True
except ImportError:
    HAVE_KRONOS_REAL = False

from ..data.preprocessor import DataPreprocessor

logger = logging.getLogger(__name__)


@dataclass
class PredictionResult:
    """预测结果容器"""
    predictions: List[Dict[str, float]]  # [{"step": 1, "price": ..., "lower_bound": ..., "upper_bound": ...}, ...]
    expected_return: float
    signal: str  # BUY / SELL / HOLD
    confidence: float
    token_sequence: Optional[List[Tuple[int, int]]] = None
    metadata: Dict[str, Any] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "predictions": self.predictions,
            "expected_return": self.expected_return,
            "signal": self.signal,
            "confidence": self.confidence,
            "token_sequence": self.token_sequence,
            "metadata": self.metadata or {},
        }


class KronosPredictor:
    """
    Kronos时序预测引擎

    核心流程：
    1. 输入原始OHLCV数据（DataFrame）
    2. 预处理（标准化、指标计算）
    3. Tokenization（转换为token序列）
    4. 模型推理（自回归生成未来token）
    5. 反量化 + 反标准化 → 价格预测
    6. 信号生成 + 置信度计算
    """

    def __init__(
        self,
        model: KronosModel,
        tokenizer: Optional[KronosTokenizerWrapper] = None,
        preprocessor: Optional[DataPreprocessor] = None,
        config: Optional[Any] = None,
    ):
        self.model = model
        self.tokenizer = tokenizer
        self.preprocessor = preprocessor or DataPreprocessor()
        self.config = config

        # 预测参数
        self.temperature = 1.0
        self.top_k = 50
        self.do_sample = True

    def predict(
        self,
        input_sequence: np.ndarray,
        horizon: int = 10,
        temperature: float = 1.0,
        top_k: int = 50,
        return_tokens: bool = False,
        current_price: Optional[float] = None,
    ) -> PredictionResult:
        """
        执行单次预测

        参数:
        - input_sequence: shape=(context_length, feature_dim) 输入序列（已标准化）
        - horizon: 预测步数
        - temperature: 采样温度
        - top_k: top-k采样
        - return_tokens: 是否返回token序列（调试用）
        - current_price: 当前价格（用于计算信号）

        返回:
        - PredictionResult
        """
        self.temperature = temperature
        self.top_k = top_k

        # 1. 准备输入（转换为token）
        token_sequence = self._sequence_to_tokens(input_sequence)

        # 2. 模型推理 - 生成未来token
        generated_tokens = self._generate_tokens(token_sequence, horizon)

        # 3. 反量化 + 反标准化
        predicted_prices = self._tokens_to_prices(generated_tokens, input_sequence)

        # 4. 计算预期收益和信号
        if current_price is None:
            current_price = input_sequence[-1, 3]  # 假设close在索引3

        expected_return = (predicted_prices[-1] - current_price) / current_price
        signal = self._generate_signal(expected_return)

        # 5. 置信度计算（通过多次采样）
        confidence = self._calculate_confidence(input_sequence, horizon)

        # 6. 构建结果
        result = PredictionResult(
            predictions=[
                {
                    "step": i + 1,
                    "price": float(predicted_prices[i]),
                    "lower_bound": float(predicted_prices[i] * (1 - 0.02 * np.sqrt(i + 1))),
                    "upper_bound": float(predicted_prices[i] * (1 + 0.02 * np.sqrt(i + 1))),
                }
                for i in range(horizon)
            ],
            expected_return=float(expected_return),
            signal=signal,
            confidence=float(confidence),
            token_sequence=generated_tokens if return_tokens else None,
            metadata={
                "model": self.model.model_name,
                "horizon": horizon,
                "temperature": temperature,
                "current_price": float(current_price),
            }
        )

        return result

    def _sequence_to_tokens(self, sequence: np.ndarray) -> List[Tuple[int, int]]:
        """将标准化后的序列转换为token序列"""
        # 这里需要根据实际的Kronos tokenizer实现
        # 暂时用简化的方法：基于close价格的二值化
        close_prices = sequence[:, 3]  # 假设close在第4列

        # 简单示例：将每个价格转换为0-1023的token
        # 实际Kronos使用了BinarySphericalQuantizer
        normalized = (close_prices - close_prices.min()) / (close_prices.max() - close_prices.min() + 1e-8)
        tokens_int = (normalized * 1023).astype(int).clip(0, 1023)

        # 拆分为s1 + s2
        s1_bits = 5
        s2_bits = 5
        tokens = [
            (t >> s2_bits, t & ((1 << s2_bits) - 1))
            for t in tokens_int
        ]
        return tokens

    def _generate_tokens(
        self,
        input_tokens: List[Tuple[int, int]],
        horizon: int,
    ) -> List[Tuple[int, int]]:
        """
        自回归生成未来token

        这是一个简化的实现，真实的Kronos使用Transformer解码器
        """
        # TODO: 实际应该调用self.model.predict()
        # 这里用随机游走模拟
        tokens = input_tokens.copy()
        s1_bits = 5
        s2_bits = 5

        for _ in range(horizon):
            # 简单模拟：基于最后几个token的统计
            last_token = tokens[-1]
            # 随机偏移
            s1 = (last_token[0] + np.random.randint(-3, 4)) % (2 ** s1_bits)
            s2 = (last_token[1] + np.random.randint(-3, 4)) % (2 ** s2_bits)
            tokens.append((s1, s2))

        return tokens[-horizon:]

    def _tokens_to_prices(self, tokens: List[Tuple[int, int]], reference_sequence: np.ndarray) -> np.ndarray:
        """
        将token序列反量化回价格

        参考最后的价格计算scaling
        """
        # 合并s1和s2
        s1_bits = 5
        tokens_int = [(s1 << s1_bits) | s2 for s1, s2 in tokens]

        # 基于参考序列的价格范围进行反归一化
        close_prices = reference_sequence[:, 3]
        price_min = close_prices.min()
        price_max = close_prices.max()

        normalized = np.array(tokens_int) / 1023.0
        prices = price_min + normalized * (price_max - price_min)

        return prices

    def _generate_signal(self, expected_return: float, threshold: float = 0.02) -> str:
        """生成交易信号"""
        if expected_return > threshold:
            return "BUY"
        elif expected_return < -threshold:
            return "SELL"
        else:
            return "HOLD"

    def _calculate_confidence(self, input_sequence: np.ndarray, horizon: int, n_samples: int = 100) -> float:
        """
        计算置信度（通过多次采样）

        方法：多次预测，看结果的离散程度
        """
        predictions = []

        for _ in range(n_samples):
            result = self.predict(
                input_sequence,
                horizon=horizon,
                temperature=1.2,  # 更高温度增加随机性
                return_tokens=False,
            )
            predictions.append(result.predictions[-1]["price"])  # 最后一天的价格

        # 置信度 = 1 / (1 + 标准差)
        std = np.std(predictions)
        current_price = input_sequence[-1, 3]
        relative_std = std / current_price
        confidence = 1.0 / (1.0 + relative_std * 10)

        return float(np.clip(confidence, 0.0, 1.0))

    def predict_from_dataframe(
        self,
        df: pd.DataFrame,
        horizon: int = 10,
        include_indicators: bool = True,
    ) -> PredictionResult:
        """
        从原始DataFrame直接预测

        内部自动执行：
        1. 预处理（标准化）
        2. 截取最近context_length个点
        3. 调用predict()
        """
        # 预处理
        if include_indicators:
            from .indicators import TechnicalIndicators
            df = TechnicalIndicators.calculate_all_common(df)

        processed_df = self.preprocessor.process(df, fit_scaler=False)

        # 获取最近context_length个点
        context_length = self.model.config["context_length"]
        if len(processed_df) < context_length:
            raise ValueError(f"数据不足，至少需要{context_length}个K线")

        input_sequence = processed_df[-context_length:].values
        current_price = df["close"].iloc[-1]

        return self.predict(
            input_sequence,
            horizon=horizon,
            current_price=current_price,
        )

    def batch_predict(
        self,
        dataframes: List[pd.DataFrame],
        horizon: int = 10,
        **kwargs,
    ) -> List[PredictionResult]:
        """批量预测"""
        results = []
        for df in dataframes:
            result = self.predict_from_dataframe(df, horizon=horizon, **kwargs)
            results.append(result)
        return results


# 别名：FinancialPredictor 指向 KronosPredictor
# 这样可以保持API统一，同时保留原始类名供内部使用
FinancialPredictor = KronosPredictor


class SimplePredictor:
    """
    简易模拟预测器（无需模型文件）

    当预训练模型不可用时，此模拟器基于历史统计进行随机游走预测。
    适合演示和快速测试。
    """

    def __init__(self):
        self.name = "simple-sim"

    def predict_from_dataframe(
        self,
        df: pd.DataFrame,
        horizon: int = 10,
        include_indicators: bool = True,
    ) -> PredictionResult:
        """从DataFrame预测"""
        # 取最近30天的收盘价
        close = df['close'].values[-30:]
        current_price = float(close[-1])

        # 计算历史波动率（用于置信区间）
        returns = np.diff(close) / close[:-1]
        vol = np.std(returns) if len(returns) > 1 else 0.01

        # 随机游走模拟：日收益 ~ N(mean_return, vol)
        mean_return = np.mean(returns) if len(returns) > 1 else 0.0
        sim_returns = np.random.normal(mean_return, vol, horizon)

        prices = [current_price]
        for r in sim_returns:
            prices.append(prices[-1] * (1 + r))
        predicted_prices = np.array(prices[1:])

        # 预期收益
        expected_return = float((predicted_prices[-1] - current_price) / current_price)

        # 信号：阈值2%
        if expected_return > 0.02:
            signal = "BUY"
        elif expected_return < -0.02:
            signal = "SELL"
        else:
            signal = "HOLD"

        # 置信度：基于波动率（波动越大置信越低）
        confidence = float(np.clip(1.0 / (1.0 + vol * 100), 0.5, 0.95))

        # 构建预测点列表
        predictions = []
        for i, price in enumerate(predicted_prices):
            # 置信区间：± 2% * sqrt(day)
            ci = 0.02 * np.sqrt(i + 1)
            lower = price * (1 - ci)
            upper = price * (1 + ci)
            predictions.append({
                "step": i + 1,
                "price": float(price),
                "lower_bound": float(lower),
                "upper_bound": float(upper),
            })

        return PredictionResult(
            predictions=predictions,
            expected_return=expected_return,
            signal=signal,
            confidence=confidence,
            token_sequence=None,
            metadata={"model": "simple-sim", "horizon": horizon, "current_price": current_price}
        )

    def batch_predict(
        self,
        dataframes: List[pd.DataFrame],
        horizon: int = 10,
        **kwargs,
    ) -> List[PredictionResult]:
        """批量预测"""
        return [self.predict_from_dataframe(df, horizon=horizon, **kwargs) for df in dataframes]