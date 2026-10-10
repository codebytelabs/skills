"""
技术指标计算模块

提供常用技术指标的快速计算
"""

import pandas as pd
import numpy as np
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)


class TechnicalIndicators:
    """
    技术指标计算工具类

    所有方法都是静态的，可以直接调用：
    df = TechnicalIndicators.sma(df, period=20)
    """

    @staticmethod
    def sma(df: pd.DataFrame, period: int = 20, column: str = "close") -> pd.DataFrame:
        """简单移动平均"""
        df[f"SMA_{period}"] = df[column].rolling(window=period).mean()
        return df

    @staticmethod
    def ema(df: pd.DataFrame, period: int = 20, column: str = "close") -> pd.DataFrame:
        """指数移动平均"""
        df[f"EMA_{period}"] = df[column].ewm(span=period, adjust=False).mean()
        return df

    @staticmethod
    def rsi(df: pd.DataFrame, period: int = 14, column: str = "close") -> pd.DataFrame:
        """相对强弱指数 (RSI)"""
        delta = df[column].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        df[f"RSI_{period}"] = 100 - (100 / (1 + rs))
        return df

    @staticmethod
    def macd(
        df: pd.DataFrame,
        fast: int = 12,
        slow: int = 26,
        signal: int = 9,
        column: str = "close",
    ) -> pd.DataFrame:
        """MACD 指标"""
        ema_fast = df[column].ewm(span=fast, adjust=False).mean()
        ema_slow = df[column].ewm(span=slow, adjust=False).mean()
        df["MACD_line"] = ema_fast - ema_slow
        df["MACD_signal"] = df["MACD_line"].ewm(span=signal, adjust=False).mean()
        df["MACD_hist"] = df["MACD_line"] - df["MACD_signal"]
        return df

    @staticmethod
    def bollinger_bands(
        df: pd.DataFrame,
        period: int = 20,
        std_dev: float = 2,
        column: str = "close",
    ) -> pd.DataFrame:
        """布林带"""
        sma = df[column].rolling(window=period).mean()
        std = df[column].rolling(window=period).std()
        df[f"BB_upper_{period}"] = sma + (std * std_dev)
        df[f"BB_middle_{period}"] = sma
        df[f"BB_lower_{period}"] = sma - (std * std_dev)
        return df

    @staticmethod
    def atr(
        df: pd.DataFrame,
        period: int = 14,
        high_col: str = "high",
        low_col: str = "low",
        close_col: str = "close",
    ) -> pd.DataFrame:
        """平均真实波幅 (ATR)"""
        high_low = df[high_col] - df[low_col]
        high_close = np.abs(df[high_col] - df[close_col].shift())
        low_close = np.abs(df[low_col] - df[close_col].shift())

        ranges = pd.concat([high_low, high_close, low_close], axis=1)
        true_range = np.max(ranges, axis=1)
        df[f"ATR_{period}"] = true_range.rolling(window=period).mean()
        return df

    @staticmethod
    def volume_profile(df: pd.DataFrame, volume_col: str = "volume") -> Dict[str, Any]:
        """成交量概况"""
        return {
            "avg_volume": df[volume_col].mean(),
            "max_volume": df[volume_col].max(),
            "min_volume": df[volume_col].min(),
            "volume_std": df[volume_col].std(),
        }

    @staticmethod
    def support_resistance(
        df: pd.DataFrame,
        price_col: str = "close",
        window: int = 20,
    ) -> Dict[str, pd.Series]:
        """简化的支撑阻力计算"""
        rolling_max = df[price_col].rolling(window=window, center=True).max()
        rolling_min = df[price_col].rolling(window=window, center=True).min()

        # 识别局部极值
        is_support = (df[price_col] == rolling_min)
        is_resistance = (df[price_col] == rolling_max)

        return {
            "support": df[is_support][price_col],
            "resistance": df[is_resistance][price_col],
        }

    @staticmethod
    def volatility(df: pd.DataFrame, period: int = 20, column: str = "close") -> pd.DataFrame:
        """滚动波动率（年化）"""
        returns = df[column].pct_change()
        df[f"Volatility_{period}"] = returns.rolling(window=period).std() * np.sqrt(252)
        return df

    @staticmethod
    def calculate_all_common(df: pd.DataFrame) -> pd.DataFrame:
        """计算所有常用指标"""
        indicators = TechnicalIndicators()

        df = indicators.sma(df, 20)
        df = indicators.sma(df, 50)
        df = indicators.sma(df, 200)
        df = indicators.ema(df, 20)
        df = indicators.rsi(df, 14)
        df = indicators.macd(df)
        df = indicators.bollinger_bands(df, 20)
        df = indicators.atr(df, 14)
        df = indicators.volatility(df, 20)

        return df