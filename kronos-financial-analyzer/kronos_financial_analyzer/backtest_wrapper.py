"""
回测能力封装

提供 run_backtest 函数，供 Skill 调用。
"""

from datetime import datetime, timedelta
from typing import Dict, Any, List

import pandas as pd

from .prediction.backtest import Backtester
from .predict import predict_asset  # 单资产预测，用于生成预测序列


def run_backtest(
    symbol: str,
    start_date: str,
    end_date: str,
    days: int = 10,
    source: str = None,
    initial_capital: float = 10000.0,
    commission: float = 0.001,
    slippage: float = 0.0005,
    strategy: str = "simple_follow",
    threshold: float = 0.02,
) -> Dict[str, Any]:
    """
    执行策略回测。

    参数:
    - symbol: 资产符号
    - start_date: 回测起始日期 (YYYY-MM-DD)
    - end_date: 回测结束日期 (YYYY-MM-DD)
    - days: 每次预测未来天数（也作为回测持有期）
    - source: 数据源（auto if None）
    - initial_capital: 初始资金
    - commission: 手续费率
    - slippage: 滑点
    - strategy: 策略类型 ("simple_follow", "threshold", "position_control")
    - threshold: 阈值策略的触发阈值（默认 2%）

    工作流程:
    1. 获取历史数据（从 start_date 到 end_date）
    2. 滚动预测：在历史每个时点，用过去数据预测未来 `days` 天
    3. 基于预测信号和置信度，模拟交易
    4. 返回回测结果和指标

    注意：这是一个简化回测，实际应用中可能需要更精细的事件驱动回测引擎。
    """
    from . import DataFetcher

    fetcher = DataFetcher()
    # 获取足够长的历史数据：从 start_date 到 end_date
    try:
        df = fetcher.fetch_ohlcv(symbol, start_date, end_date, interval='1d')
    except Exception as e:
        return {"error": f"Failed to fetch data: {e}"}

    # 初始化回测器
    backtester = Backtester(
        initial_capital=initial_capital,
        commission=commission,
        slippage=slippage,
    )

    # 准备逐日预测列表
    # 简单起见，我们使用滚动窗口：在每个可预测日期（至少过去4*days数据），生成预测
    # 预测结果存为列表，每个元素包含 date, signal, confidence, expected_return
    predictions: List[Dict[str, Any]] = []
    lookback_days = days * 4  # 模型需要的历史长度

    # 遍历每个可能的预测点（从第 lookback_days 天开始，到 len(df)-days 天）
    total_days = len(df)
    for i in range(lookback_days, total_days - days + 1):
        # 取到当前日期的历史数据
        train_df = df.iloc[:i].copy()
        pred_date = df.index[i]  # 预测基准日期（当天收盘后）
        try:
            # 注意：predict_asset 内部会调用 predictor.predict_from_dataframe
            # 但我们需要预测结果中的信号和置信度，不需要再次获取数据
            from .prediction.predictor import load_predictor
            predictor = load_predictor('kronos-real')
            result = predictor.predict_from_dataframe(train_df, horizon=days)
            predictions.append({
                "date": pred_date,
                "signal": result.signal,
                "confidence": float(result.confidence),
                "expected_return": float(result.expected_return),
                # 也可以加上预测价格序列，但 Backtester 只需要每日信号
            })
        except Exception as e:
            # 跳过失败的点
            continue

    # 执行回测
    try:
        bt_result = backtester.run(
            symbol=symbol,
            predictions=predictions,
            historical_data=df,
            strategy=strategy,
            threshold=threshold,
        )
        return bt_result
    except Exception as e:
        return {"error": f"Backtest failed: {e}"}
