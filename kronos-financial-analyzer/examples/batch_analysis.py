#!/usr/bin/env python3
"""
批量分析示例

用法:
    python batch_analysis.py --symbols AAPL GOOGL MSFT TSLA --days 5 --analysis volatility
"""

import argparse
from datetime import datetime, timedelta
import pandas as pd
from pathlib import Path

from kronos_financial_analyzer import (
    DataFetcher,
    FinancialPredictor,
    BatchAnalyzer,
    KronosPlotter,
)


def main():
    parser = argparse.ArgumentParser(description="批量资产分析")
    parser.add_argument("--symbols", nargs="+", required=True, help="资产代码列表")
    parser.add_argument("--days", type=int, default=10, help="预测天数")
    parser.add_argument("--analysis", type=str, default="all",
                        choices=["volatility", "correlation", "performance", "all"],
                        help="分析类型")
    parser.add_argument("--start", type=str, default=None, help="开始日期")
    parser.add_argument("--end", type=str, default=None, help="结束日期")
    parser.add_argument("--output", type=str, default="./reports/batch", help="输出目录")

    args = parser.parse_args()

    # 时间范围
    if args.end is None:
        args.end = datetime.now().strftime("%Y-%m-%d")
    if args.start is None:
        start_dt = datetime.now() - timedelta(days=365)
        args.start = start_dt.strftime("%Y-%m-%d")

    print(f"🔍 批量分析: {len(args.symbols)} 个资产")
    print(f"📊 分析类型: {args.analysis}")

    # 1. 批量预测
    print("\n🔮 开始批量预测...")
    predictor = FinancialPredictor(model_name="kronos-small")
    analyzer = BatchAnalyzer()

    results = analyzer.analyze(
        symbols=args.symbols,
        analysis_type=args.analysis,
        start_date=args.start,
        end_date=args.end,
        model_name="kronos-small",
    )

    # 2. 输出汇总
    print("\n" + "="*80)
    print("📈 分析结果摘要")
    print("="*80)

    if args.analysis in ["volatility", "all"]:
        print("\n📉 波动率分析:")
        for r in results["results"]:
            print(f"  {r['symbol']:15s} 年化波动率: {r['annualized_volatility']:.2%} "
                  f"预测波动率: {r['predicted_volatility']:.2%} 风险等级: {r['risk_level']}")

    if args.analysis in ["performance", "all"]:
        print("\n📊 表现预测:")
        for r in results["results"]:
            print(f"  {r['symbol']:15s} 预期收益: {r['expected_return']:.2%} "
                  f"信号: {r['signal']} 置信度: {r['confidence']:.2%}")

    if args.analysis in ["correlation", "all"] and "correlation_matrix" in results:
        print("\n🔗 相关性矩阵:")
        corr_df = pd.DataFrame(results["correlation_matrix"])
        print(corr_df.round(3))

    # 3. 保存结果
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    # CSV
    summary_df = pd.DataFrame(results["results"])
    summary_csv = output_dir / "analysis_summary.csv"
    summary_df.to_csv(summary_csv, index=False)
    print(f"\n💾 结果已保存: {summary_csv}")

    # 4. 生成图表
    plotter = KronosPlotter()
    fig = plotter.plot_comparison(
        results["results"],
        symbols=args.symbols,
        metric="expected_return",
        title="Expected Returns Comparison",
    )
    chart_path = output_dir / "comparison.html"
    fig.write_html(str(chart_path))
    print(f"📈 对比图表已保存: {chart_path}")

    print("\n✨ 批量分析完成！")


if __name__ == "__main__":
    main()
