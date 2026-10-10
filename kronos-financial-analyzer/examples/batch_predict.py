#!/usr/bin/env python3
"""
批量预测脚本 - 提供更灵活的批量预测功能
"""

import argparse
from datetime import datetime, timedelta
from pathlib import Path
from typing import List

import pandas as pd

from kronos_financial_analyzer import (
    DataFetcher,
    FinancialPredictor,
    KronosPlotter,
    ReportGenerator,
    BatchAnalyzer,
)


def load_symbols_from_file(filepath: Path) -> List[str]:
    """从文件加载symbol列表（每行一个）"""
    with open(filepath, "r") as f:
        symbols = [line.strip() for line in f if line.strip() and not line.startswith("#")]
    return symbols


def main():
    parser = argparse.ArgumentParser(description="批量预测多个资产")
    parser.add_argument("--symbols", nargs="+", help="资产代码列表")
    parser.add_argument("--symbols-file", type=Path, help="包含symbol列表的文件")
    parser.add_argument("--days", type=int, default=10, help="预测未来天数")
    parser.add_argument("--start", type=str, default=None, help="历史数据开始日期")
    parser.add_argument("--end", type=str, default=None, help="历史数据结束日期")
    parser.add_argument("--output-dir", type=str, default="./reports/batch", help="输出目录")
    parser.add_argument("--individual-reports", action="store_true", help="为每个资产生成单独报告")
    parser.add_argument("--skip-errors", action="store_true", help="跳过失败的资产")

    args = parser.parse_args()

    # 获取symbol列表
    symbols = []
    if args.symbols:
        symbols.extend(args.symbols)
    if args.symbols_file:
        symbols.extend(load_symbols_from_file(args.symbols_file))

    if not symbols:
        parser.error("必须提供 --symbols 或 --symbols-file")

    # 时间范围
    if args.end is None:
        args.end = datetime.now().strftime("%Y-%m-%d")
    if args.start is None:
        start_dt = datetime.now() - timedelta(days=365)
        args.start = start_dt.strftime("%Y-%m-%d")

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"🔍 批量预测 {len(symbols)} 个资产")
    print(f"📅 时间范围: {args.start} ~ {args.end}")

    # 批量处理
    fetcher = DataFetcher()
    predictor = FinancialPredictor(model_name="kronos-small")
    report_gen = ReportGenerator(format="html", include_charts=True)

    results = []
    errors = []

    for i, symbol in enumerate(symbols, 1):
        print(f"\n[{i}/{len(symbols)}] 处理 {symbol}...")

        try:
            # 获取数据
            df = fetcher.fetch_ohlcv(symbol, args.start, args.end)

            # 预测
            pred_result = predictor.predict_from_dataframe(df, horizon=args.days)

            # 保存结果
            results.append({
                "symbol": symbol,
                "current_price": pred_result.metadata["current_price"],
                "expected_return": pred_result.expected_return,
                "signal": pred_result.signal,
                "confidence": pred_result.confidence,
            })

            # 生成单独报告
            if args.individual_reports:
                report_path = output_dir / f"{symbol}_analysis.html"
                report_gen.generate(
                    symbol=symbol,
                    prediction_result=pred_result.to_dict(),
                    historical_df=df,
                    output_path=report_path,
                )
                print(f"  ✅ 报告: {report_path}")

            print(f"  ✅ 完成: {pred_result.signal} ({pred_result.expected_return:.2%})")

        except Exception as e:
            if args.skip_errors:
                print(f"  ❌ 错误: {e}")
                errors.append({"symbol": symbol, "error": str(e)})
            else:
                raise

    # 汇总报告
    summary_df = pd.DataFrame(results)
    summary_csv = output_dir / "batch_summary.csv"
    summary_df.to_csv(summary_csv, index=False)

    print("\n" + "="*80)
    print("📊 批量预测汇总")
    print("="*80)
    print(summary_df.to_string(index=False))

    # 统计
    buy_signals = sum(summary_df["signal"] == "BUY")
    sell_signals = sum(summary_df["signal"] == "SELL")
    hold_signals = sum(summary_df["signal"] == "HOLD")
    avg_confidence = summary_df["confidence"].mean()

    print(f"\n📈 统计:")
    print(f"   买入信号: {buy_signals} ({buy_signals/len(symbols)*100:.1f}%)")
    print(f"   卖出信号: {sell_signals} ({sell_signals/len(symbols)*100:.1f}%)")
    print(f"   持有: {hold_signals} ({hold_signals/len(symbols)*100:.1f}%)")
    print(f"   平均置信度: {avg_confidence:.2%}")

    if errors:
        print(f"\n⚠️  失败资产: {len(errors)}")
        for e in errors[:5]:  # 只显示前5个
            print(f"   {e['symbol']}: {e['error']}")

    print(f"\n💾 汇总CSV: {summary_csv}")
    print("✨ 批量预测完成！")


if __name__ == "__main__":
    main()
