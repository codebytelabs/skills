"""
数据预处理模块

功能：
1. 缺失值处理
2. 异常值检测与处理
3. 标准化/归一化
4. 技术指标计算
5. 序列切片与窗口化
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Tuple, Optional, List
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings("ignore")


class DataPreprocessor:
    """
    金融数据预处理器

    核心流程：
    原始数据 → 清洗 → 标准化 → 特征工程 → 模型输入
    """

    def __init__(
        self,
        normalization_method: str = "z-score",  # "z-score" / "minmax" / "robust"
        handle_outliers: str = "clip",  # "clip" / "remove" / "none"
        outlier_threshold: float = 3.0,
        fill_missing: str = "forward",  # "forward" / "interpolate" / "mean"
    ):
        self.normalization_method = normalization_method
        self.handle_outliers = handle_outliers
        self.outlier_threshold = outlier_threshold
        self.fill_missing = fill_missing

        self.scaler = StandardScaler()
        self._is_fitted = False

    def process(
        self,
        df: pd.DataFrame,
        fit_scaler: bool = True,
        indicators: Optional[List[str]] = None,
    ) -> pd.DataFrame:
        """
        完整预处理流程

        参数:
        - df: 原始OHLCV数据
        - fit_scaler: 是否拟合标准化器（训练时True，推理时False）
        - indicators: 要计算的技术指标列表

        返回:
        - 处理后的DataFrame
        """
        # 1. 缺失值处理
        df = self._handle_missing(df)

        # 2. 异常值处理
        df = self._handle_outliers(df)

        # 3. 计算技术指标
        if indicators:
            df = self._add_indicators(df, indicators)

        # 4. 特征选择（只保留数值列）
        feature_cols = [c for c in df.columns if df[c].dtype in [np.float64, np.int64, float, int]]
        features = df[feature_cols].values

        # 5. 标准化
        if fit_scaler:
            features_scaled = self.scaler.fit_transform(features)
            self._is_fitted = True
        else:
            if not self._is_fitted:
                raise RuntimeError("Scaler未拟合，请先在训练数据上调用process(fit_scaler=True)")
            features_scaled = self.scaler.transform(features)

        # 6. 返回标准化后的DataFrame
        df_scaled = pd.DataFrame(
            features_scaled,
            columns=feature_cols,
            index=df.index,
        )

        return df_scaled

    def _handle_missing(self, df: pd.DataFrame) -> pd.DataFrame:
        """处理缺失值"""
        if self.fill_missing == "forward":
            df = df.ffill().bfill()
        elif self.fill_missing == "interpolate":
            df = df.interpolate(method="linear").ffill().bfill()
        elif self.fill_missing == "mean":
            df = df.fillna(df.mean())
        else:
            df = df.fillna(0)

        return df

    def _handle_outliers(self, df: pd.DataFrame) -> pd.DataFrame:
        """处理异常值"""
        if self.handle_outliers == "none":
            return df

        for col in ["open", "high", "low", "close", "volume"]:
            if col not in df.columns:
                continue

            mean = df[col].mean()
            std = df[col].std()
            lower = mean - self.outlier_threshold * std
            upper = mean + self.outlier_threshold * std

            if self.handle_outliers == "clip":
                df[col] = df[col].clip(lower, upper)
            elif self.handle_outliers == "remove":
                df.loc[df[col] < lower, col] = np.nan
                df.loc[df[col] > upper, col] = np.nan

        return df

    def _add_indicators(self, df: pd.DataFrame, indicators: List[str]) -> pd.DataFrame:
        """添加技术指标"""
        from .indicators import TechnicalIndicators

        ti = TechnicalIndicators(df)
        for indicator in indicators:
            if hasattr(ti, indicator.lower()):
                df = getattr(ti, indicator.lower())(df)
            else:
                logger.warning(f"未知指标: {indicator}")

        return df

    def create_sequences(
        self,
        df: pd.DataFrame,
        context_length: int = 512,
        horizon: int = 10,
        stride: int = 1,
    ) -> Tuple[np.ndarray, np.ndarray]:
        """
        创建滑动窗口序列

        参数:
        - df: 标准化后的数据
        - context_length: 上下文长度（历史K线数）
        - horizon: 预测未来多少步
        - stride: 滑动步长

        返回:
        - X: (n_samples, context_length, feature_dim)
        - y: (n_samples, horizon, feature_dim) 或 (n_samples, horizon) for single target
        """
        data = df.values
        n_samples = (len(data) - context_length - horizon) // stride + 1

        X = np.zeros((n_samples, context_length, data.shape[1]), dtype=np.float32)
        y = np.zeros((n_samples, horizon, data.shape[1]), dtype=np.float32)

        for i in range(n_samples):
            start = i * stride
            X[i] = data[start : start + context_length]
            y[i] = data[start + context_length : start + context_length + horizon]

        return X, y

    def inverse_transform(self, scaled_values: np.ndarray) -> np.ndarray:
        """反标准化"""
        if not self._is_fitted:
            raise RuntimeError("Scaler未拟合")

        # 假设我们只关心close价格的反标准化
        # 需要找到close列的索引
        if hasattr(self.scaler, "feature_names_in_"):
            close_idx = list(self.scaler.feature_names_in_).index("close")
        else:
            # 假设close是最后一列（常见情况）
            close_idx = -1

        # 创建dummy array with only close column scaled
        dummy = np.zeros((len(scaled_values), len(self.scaler.mean_)))
        dummy[:, close_idx] = scaled_values.flatten()

        inverted = self.scaler.inverse_transform(dummy)
        return inverted[:, close_idx]

    def save(self, path: Path):
        """保存预处理状态"""
        import joblib
        path.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump({
            "scaler": self.scaler,
            "is_fitted": self._is_fitted,
            "config": {
                "normalization_method": self.normalization_method,
                "handle_outliers": self.handle_outliers,
                "outlier_threshold": self.outlier_threshold,
                "fill_missing": self.fill_missing,
            }
        }, path)

    def load(self, path: Path):
        """加载预处理状态"""
        import joblib
        state = joblib.load(path)
        self.scaler = state["scaler"]
        self._is_fitted = state["is_fitted"]
        config = state["config"]
        for key, value in config.items():
            setattr(self, key, value)