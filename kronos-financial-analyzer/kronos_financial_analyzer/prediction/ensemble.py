"""
模型集成模块

多模型预测结果集成
"""

import numpy as np
from typing import List, Dict, Any, Optional
from .predictor import PredictionResult
from ..models.registry import ModelRegistry


class KronosEnsemble:
    """
    Kronos集成预测器

    支持：
    1. 多模型集成（加权平均）
    2. 时间序列集成（不同时间尺度）
    3. 动态权重调整（基于近期表现）
    """

    def __init__(
        self,
        registry: ModelRegistry,
        weights: Optional[Dict[str, float]] = None,
    ):
        """
        初始化集成器

        参数:
        - registry: 模型注册表
        - weights: 各模型权重 {"kronos-small": 0.6, "kronos-mini": 0.4}
        """
        self.registry = registry
        self.weights = weights or {
            name: 1.0 / len(registry.list_models())
            for name in registry.list_models()
        }

    def predict(
        self,
        input_sequence: np.ndarray,
        horizon: int = 10,
        **kwargs,
    ) -> PredictionResult:
        """集成预测"""
        # 获取所有模型的预测
        all_predictions = []
        for name, model in self.registry._models.items():
            weight = self.weights.get(name, 1.0)
            pred = model.predict(input_sequence, horizon=horizon, **kwargs)
            pred["_weight"] = weight
            pred["_model_name"] = name
            all_predictions.append(pred)

        # 加权平均
        return self._weighted_average(all_predictions)

    def _weighted_average(self, predictions: List[PredictionResult]) -> PredictionResult:
        """加权平均集成"""
        total_weight = sum(p["_weight"] for p in predictions)

        # 加权平均价格
        horizon = len(predictions[0]["predictions"])
        weighted_prices = np.zeros(horizon)

        for pred in predictions:
            w = pred["_weight"]
            prices = np.array([p["price"] for p in pred["predictions"]])
            weighted_prices += prices * w

        weighted_prices /= total_weight

        # 计算置信区间（基于模型分歧）
        price_matrix = np.array([
            [p["price"] for p in pred["predictions"]]
            for pred in predictions
        ])
        std_dev = price_matrix.std(axis=0)

        # 预期收益（从当前价格开始）
        current_price = predictions[0]["metadata"]["current_price"]
        expected_return = (weighted_prices[-1] - current_price) / current_price

        # 综合信号（投票或加权）
        signals = [pred["signal"] for pred in predictions]
        signal = self._vote_signals(signals, self.weights)

        # 综合置信度
        confidences = [pred["confidence"] for pred in predictions]
        weighted_confidence = sum(
            conf * self.weights.get(pred["_model_name"], 1.0)
            for conf, pred in zip(confidences, predictions)
        ) / total_weight

        return PredictionResult(
            predictions=[
                {
                    "step": i + 1,
                    "price": float(weighted_prices[i]),
                    "lower_bound": float(weighted_prices[i] - 1.96 * std_dev[i]),
                    "upper_bound": float(weighted_prices[i] + 1.96 * std_dev[i]),
                }
                for i in range(horizon)
            ],
            expected_return=float(expected_return),
            signal=signal,
            confidence=float(weighted_confidence),
            metadata={
                "ensemble_models": list(self.weights.keys()),
                "model_weights": self.weights,
                "individual_results": [p.to_dict() for p in predictions],
            }
        )

    def _vote_signals(self, signals: List[str], weights: Dict[str, float]) -> str:
        """投票决定最终信号"""
        vote_count = {"BUY": 0.0, "SELL": 0.0, "HOLD": 0.0}

        for signal in signals:
            vote_count[signal] += 1.0  # 可以改为加权投票

        max_signal = max(vote_count, key=vote_count.get)
        return max_signal if vote_count[max_signal] > len(signals) / 2 else "HOLD"

    def update_weights(
        self,
        recent_performance: Dict[str, float],
        decay_factor: float = 0.9,
    ):
        """
        基于近期表现动态调整权重

        参数:
        - recent_performance: {model_name: sharpe_ratio} 近期表现
        - decay_factor: 权重更新衰减因子（0-1）
        """
        for name, perf in recent_performance.items():
            if name in self.weights:
                # 简单的性能调整
                self.weights[name] = self.weights[name] * decay_factor + perf * (1 - decay_factor)

        # 归一化
        total = sum(self.weights.values())
        if total > 0:
            for name in self.weights:
                self.weights[name] /= total