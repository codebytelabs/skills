"""
模型注册表 - 管理多模型集成
"""

from typing import Dict, List, Any, Optional
from .wrapper import KronosModel
import numpy as np


class ModelRegistry:
    """
    模型注册表，用于管理多个Kronos模型实例

    应用场景：
    1. 多模型集成预测
    2. 动态模型选择（根据资产类型）
    3. A/B测试不同模型
    """

    def __init__(self):
        self._models: Dict[str, KronosModel] = {}
        self._weights: Dict[str, float] = {}

    def register(
        self,
        name: str,
        model: KronosModel,
        weight: float = 1.0,
    ):
        """注册模型"""
        self._models[name] = model
        self._weights[name] = weight
        return self

    def get(self, name: str) -> KronosModel:
        """获取模型实例"""
        if name not in self._models:
            raise KeyError(f"模型 '{name}' 未注册。可用: {list(self._models.keys())}")
        return self._models[name]

    def list_models(self) -> List[str]:
        """列出所有注册的模型"""
        return list(self._models.keys())

    def predict_ensemble(
        self,
        input_sequence: Any,
        horizon: int = 10,
        weights: Optional[Dict[str, float]] = None,
    ) -> Dict[str, Any]:
        """
        集成预测（加权平均）

        参数:
        - weights: 覆盖注册时的权重，用于动态调整

        返回:
        加权平均的预测结果
        """
        if not self._models:
            raise RuntimeError("没有注册的模型")

        weights = weights or self._weights
        total_weight = sum(weights.get(name, 1.0) for name in self._models)

        all_predictions = []
        for name, model in self._models.items():
            w = weights.get(name, 1.0)
            pred = model.predict(input_sequence, horizon=horizon)
            pred["_model_weight"] = w
            pred["_model_name"] = name
            all_predictions.append(pred)

        # 加权平均价格预测
        weighted_prices = np.zeros(horizon)
        for pred in all_predictions:
            prices = np.array([p["price"] for p in pred["predictions"]])
            weighted_prices += prices * pred["_model_weight"]

        weighted_prices /= total_weight

        # 计算方差作为置信度指标
        price_matrix = np.array([
            [p["price"] for p in pred["predictions"]]
            for pred in all_predictions
        ])
        std_dev = price_matrix.std(axis=0)

        return {
            "predictions": [
                {
                    "step": i + 1,
                    "price": float(weighted_prices[i]),
                    "lower_bound": float(weighted_prices[i] - std_dev[i]),
                    "upper_bound": float(weighted_prices[i] + std_dev[i]),
                }
                for i in range(horizon)
            ],
            "ensemble_models": [p["_model_name"] for p in all_predictions],
            "confidence_score": float(1.0 / (1.0 + std_dev.mean())),
        }

    def remove(self, name: str):
        """注销模型"""
        if name in self._models:
            del self._models[name]
            del self._weights[name]

    def clear(self):
        """清空所有模型"""
        self._models.clear()
        self._weights.clear()