#!/usr/bin/env python3
"""
回测演示示例

用法:
    python backtest_demo.py --symbol AAPL --strategy threshold --capital 10000
"""

import argparse
from datetime import datetime, timedelta
import numpy as np
import pandas as pd
from pathlib import Path

from kronos_financial_analyzer import (
    DataFetcher,
    FinancialPredictor,
    Backtester,
    KronosPlotter,
    ReportGenerator,
)


def rolling_window_backtest(
    symbol: str,
    start_date: str,
    end_date: str,
    predictor,
    backtester,
    window_days: int = 365,
    predict_days: int = 10,
):
    """
    滚动窗口回测（模拟在线预测）

    每隔window_days天，重新训练/预测，然后执行回测
    """
    fetcher = DataFetcher()
    full_df = fetcher.fetch_ohlcv(symbol, start_date, end_date)

    predictions_list = []
    results = []

    # 按时间滚动
    for i in range(window_days, len(full_df), predict_days * 5):  # 每5个预测周期重新训练
        train_df = full_df.iloc[i - window_days : i]
        test_df = full_df.iloc[i : i + predict_days * 3]

        if len(test_df) < predict_days:
            break

        print(f"🔄 回测窗口 {i-window_days}-{i}: {len(train_df)}训练, {len(test_df)}测试")

        # 预测
        pred = predictor.predict_from_dataframe(train_df, horizon=predict_days)

        # 使用测试期的前predict_days天回测
        test_subset = test_df.iloc[:predict_days]
        bt_result = backtester.run(
            symbol=symbol,
            predictions=[pred.to_dict()],
            historical_data=train_df,
            strategy="simple_follow",
        )
        results.append(bt_result)
        predictions_list.append([pred.to_dict()])

    # 汇总
    if results:
        avg_return = np.mean([r["total_return"] for r in results])
        avg_sharpe = np.mean([r["metrics"]["sharpe_ratio"] for r in results])
        positive_ratio = np.mean([r["total_return"] > 0 for r in results])

        print("\n" + "="*60)
        print("📊 滚动窗口回测汇总")
        print("="*60)
        print(f"平均收益: {avg_return:.2%}")
        print(f"平均夏普: {avg_sharpe:.2f}")
        print(f"正收益比例: {positive_ratio:.2%}")

        return {
            "average_return": avg_return,
            "average_sharpe": avg_sharpe,
            "positive_ratio": positive_ratio,
            "individual_results": results,
        }

    return None


def main():
    parser = argparse.ArgumentParser(description="回测演示")
    parser.add_argument("--symbol", type=str, required=True, help="资产代码")
    parser.add_argument("--strategy", type=str, default="simple_follow",
                        choices=["simple_follow", "threshold", "position_control"],
                        help="策略类型")
    parser.add_argument("--capital", type=float, default=10000.0, help="初始资金")
    parser.add_argument("--start", type=str, default=None, help="开始日期")
    parser.add_argument("--end", type=str, default=None, help="结束日期")
    parser.add_argument("--commission", type=float, default=0.001, help="手续费率")
    parser.add_argument("--threshold", type=float, default=0.02, help="threshold策略的阈值")
    parser.add_argument("--window", action="store_true", help="启用滚动窗口回测")

    args = parser.parse_args()

    # 时间范围
    if args.end is None:
        args.end = datetime.now().strftime("%Y-%m-%d")
    if args.start is None:
        start_dt = datetime.now() - timedelta(days=730)  # 2年
        args.start = start_dt.strftime("%Y-%m-%d")

    print(f"📊 回测配置")
    print(f"   标的: {args.symbol}")
    print(f"   策略: {args.strategy}")
    print(f"   资金: ${args.capital:,.0f}")
    print(f"   手续费: {args.commission*100:.2f}%")
    print(f"   时间: {args.start} ~ {args.end}")

    # 初始化
    fetcher = DataFetcher()
    predictor = FinancialPredictor(model_name="kronos-small")
    backtester = Backtester(
        initial_capital=args.capital,
        commission=args.commission,
    )

    # 获取数据
    print("\n📥 获取历史数据...")
    df = fetcher.fetch_ohlcv(args.symbol, args.start, args.end)
    print(f"✅ {len(df)} 个交易日")

    if args.window:
        # 滚动窗口回测
        result = rolling_window_backtest(
            symbol=args.symbol,
            start_date=args.start,
            end_date=args.end,
            predictor=predictor,
            backtester=backtester,
        )
        if result:
            print("\n📈 回测完成！")
    else:
        # 单次回测
        print("\n🔮 生成预测...")
        pred = predictor.predict_from_dataframe(df.iloc[:-10], horizon=10)

        print(f"\n⚙️  执行回测 (策略={args.strategy})...")
        result = backtester.run(
            symbol=args.symbol,
            predictions=[pred.to_dict()],
            historical_data=df,
            strategy=args.strategy,
            threshold=args.threshold,
        )

        # 输出结果
        print("\n" + "="*60)
        print("📊 回测结果")
        print("="*60)
        print(f"初始资金: ${result['initial_capital']:,.2f}")
        print(f"最终资产: ${result['final_equity']:,.2f}")
        print(f"总收益: {result['total_return']:.2%}")
        print(f"年化收益: {result['metrics']['annualized_return']:.2%}")
        print(f"夏普比率: {result['metrics']['sharpe_ratio']:.2f}")
        print(f"最大回撤: {result['metrics']['max_drawdown']:.2%}")
        print(f"胜率: {result['metrics']['win_rate']:.2%}")
        print(f"交易次数: {result['metrics']['total_trades']}")

        # 生成报告
        report_gen = ReportGenerator(format="html")
        report_path = report_gen.create(
            predictions=pred.to_dict(),
            backtest_results=result,
            historical_df=df,
        )
        print(f"\n📄 报告已生成: {report_path}")

    print("\n✨ 完成！")


if __name__ == "__main__":
    main()
