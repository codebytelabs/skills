#!/usr/bin/env python3
"""
多市场批量预测示例 - 演示如何使用 Kronos Skill 同时分析
美股、加密货币、A股等多个市场的资产，并生成交互式HTML报告。

用法：
  python examples/batch_multi_market.py --symbols AAPL TSLA BTC/USDT ETH/USDT 600519 --days 10
"""

import argparse
from datetime import datetime, timedelta
from pathlib import Path

from kronos_financial_analyzer import PredictionEngine, KronosPlotter
import pandas as pd


def main():
    parser = argparse.ArgumentParser(description="多市场批量预测示例")
    parser.add_argument(
        "--symbols",
        nargs="+",
        required=True,
        help="资产代码列表，支持：美股(AAPL)、加密货币(BTC/USDT)、A股(600519)",
    )
    parser.add_argument("--days", type=int, default=10, help="预测天数")
    parser.add_argument(
        "--output-dir",
        type=str,
        default="charts/multi_market",
        help="图表输出目录",
    )
    parser.add_argument(
        "--start-days-ago",
        type=int,
        default=365,
        help="历史数据回溯天数（默认365天）",
    )

    args = parser.parse_args()

    # 创建输出目录
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 80)
    print(" Kronos 多市场批量预测")
    print("=" * 80)
    print(f"📊 资产数量: {len(args.symbols)}")
    print(f"📈 预测天数: {args.days}")
    print(f"🗓️  历史回溯: {args.start_days_ago} 天")
    print(f"📁 输出目录: {output_dir}")
    print()

    # 初始化预测引擎（自动加载 Kronos 模型）
    print("🔄 初始化预测引擎...")
    engine = PredictionEngine()
    plotter = KronosPlotter()

    # 执行批量预测
    assets = [{"symbol": sym, "days": args.days} for sym in args.symbols]
    results = engine.batch_predict(assets, chart=True, chart_dir=str(output_dir))

    # 打印汇总
    summary_data = []
    print("\n" + "=" * 80)
    print("📋 预测结果汇总")
    print("=" * 80)
    print(f"{'Symbol':<12} {'Signal':<6} {'Exp Return':<12} {'Confidence':<10} {'Chart'}")
    print("-" * 80)

    for symbol in args.symbols:
        res = results.get(symbol, {})
        if "error" in res:
            print(f"{symbol:<12} ERROR: {res['error']}")
            continue

        signal = res["signal"]
        exp_ret = res.get("expected_return", 0)
        conf = res.get("confidence", 0)
        html_report = res.get("html_report", "N/A")

        summary_data.append(
            {
                "symbol": symbol,
                "signal": signal,
                "expected_return": exp_ret,
                "confidence": conf,
                "html_report": html_report,
            }
        )

        print(
            f"{symbol:<12} {signal:<6} {exp_ret:>+10.2%} {conf:>10.2%} {html_report}"
        )

    # 保存汇总 CSV（方便后续分析或导入 Excel）
    summary_df = pd.DataFrame(summary_data)
    summary_csv = output_dir / "summary.csv"
    summary_df.to_csv(summary_csv, index=False)
    print(f"\n💾 汇总已保存: {summary_csv}")

    # 统计信号分布
    print("\n" + "=" * 80)
    print("📊 信号分布统计")
    print("=" * 80)
    signals = summary_df["signal"].value_counts()
    total = len(summary_df)

    for sig, count in signals.items():
        pct = count / total * 100
        print(f"  {sig}: {count:>3} ({pct:>5.1f}%)")

    avg_conf = summary_df["confidence"].mean()
    avg_exp_ret = summary_df["expected_return"].mean()

    print(f"\n📈 总体指标:")
    print(f"  平均置信度: {avg_conf:.2%}")
    print(f"  平均预期收益: {avg_exp_ret:+.2%}")

    print("\n" + "=" * 80)
    print("✨ 完成！HTML 交互式报告可在输出目录中查看")
    print("   用浏览器打开 *.html 文件即可查看详细图表")
    print("=" * 80)


if __name__ == "__main__":
    main()
