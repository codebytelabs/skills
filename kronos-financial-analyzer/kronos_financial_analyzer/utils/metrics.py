"""
评估指标计算
"""

import numpy as np
import pandas as pd
from typing import Dict, Any, Optional


def calculate_metrics(
    predictions: np.ndarray,
    actuals: np.ndarray,
    prices: Optional[np.ndarray] = None,
) -> Dict[str, float]:
    """
    计算预测性能指标

    参数:
    - predictions: 预测值数组
    - actuals: 实际值数组
    - prices: 价格序列（可选，用于计算方向准确率）

    返回:
    - 指标字典
    """
    # 均方误差
    mse = np.mean((predictions - actuals) ** 2)

    # 均方根误差
    rmse = np.sqrt(mse)

    # 平均绝对误差
    mae = np.mean(np.abs(predictions - actuals))

    # 平均绝对百分比误差
    mape = np.mean(np.abs((actuals - predictions) / actuals)) * 100

    # R²
    ss_res = np.sum((actuals - predictions) ** 2)
    ss_tot = np.sum((actuals - np.mean(actuals)) ** 2)
    r2 = 1 - (ss_res / (ss_tot + 1e-8))

    # 方向准确率（如果提供了价格）
    if prices is not None:
        pred_direction = np.diff(predictions) > 0
        actual_direction = np.diff(actuals) > 0
        direction_accuracy = np.mean(pred_direction == actual_direction) * 100
    else:
        direction_accuracy = np.nan

    return {
        "mse": float(mse),
        "rmse": float(rmse),
        "mae": float(mae),
        "mape": float(mape),
        "r2": float(r2),
        "direction_accuracy": float(direction_accuracy) if not np.isnan(direction_accuracy) else None,
    }


def calculate_sharpe_ratio(returns: np.ndarray, risk_free_rate: float = 0.0) -> float:
    """夏普比率"""
    excess_returns = returns - risk_free_rate / 252  # 日频
    if excess_returns.std() > 0:
        return excess_returns.mean() / excess_returns.std() * np.sqrt(252)
    return 0.0


def calculate_max_drawdown(equity_curve: np.ndarray) -> float:
    """最大回撤"""
    running_max = np.maximum.accumulate(equity_curve)
    drawdown = (equity_curve - running_max) / running_max
    return drawdown.min()


def calculate_win_rate(trades: pd.DataFrame) -> float:
    """胜率"""
    if "pnl" not in trades.columns:
        return 0.0
    winning_trades = (trades["pnl"] > 0).sum()
    total_trades = len(trades[trades["action"].isin(["BUY", "SELL"])])
    return winning_trades / total_trades if total_trades > 0 else 0.0