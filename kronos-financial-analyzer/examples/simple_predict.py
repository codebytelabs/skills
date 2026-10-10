#!/usr/bin/env python3
"""
简单预测示例

用法:
    python simple_predict.py --symbol AAPL --days 10
"""

import argparse
from datetime import datetime, timedelta
import pandas as pd
from pathlib import Path

from kronos_financial_analyzer import (
    DataFetcher,
    FinancialPredictor,
    KronosPlotter,
)


def main():
    parser = argparse.ArgumentParser(description="Kronos金融预测示例")
    parser.add_argument("--symbol", type=str, required=True, help="资产代码，如 AAPL / BTC/USDT")
    parser.add_argument("--days", type=int, default=10, help="预测未来天数")
    parser.add_argument("--start", type=str, default=None, help="历史数据开始日期 YYYY-MM-DD")
    parser.add_argument("--end", type=str, default=None, help="历史数据结束日期 YYYY-MM-DD")
    parser.add_argument("--model", type=str, default="kronos-small", help="模型名称")
    parser.add_argument("--report", action="store_true", help="生成HTML报告")
    parser.add_argument("--output", type=str, default="./reports", help="报告输出目录")

    args = parser.parse_args()

    # 默认时间范围：过去1年
    if args.end is None:
        args.end = datetime.now().strftime("%Y-%m-%d")
    if args.start is None:
        start_dt = datetime.now() - timedelta(days=365)
        args.start = start_dt.strftime("%Y-%m-%d")

    print(f"🔍 分析资产: {args.symbol}")
    print(f"📅 时间范围: {args.start} ~ {args.end}")
    print(f"🤖 模型: {args.model}")

    # 1. 获取数据
    print("\n📥 正在获取历史数据...")
    fetcher = DataFetcher()
    df = fetcher.fetch_ohlcv(args.symbol, args.start, args.end)
    print(f"✅ 获取到 {len(df)} 条K线数据")

    # 2. 预测
    print(f"\n🔮 执行预测 (未来{args.days}天)...")
    predictor = FinancialPredictor(model_name=args.model)
    result = predictor.predict_from_dataframe(df, horizon=args.days)

    # 3. 输出结果
    print("\n" + "="*60)
    print("📊 预测结果")
    print("="*60)
    print(f"当前价格: ${result.metadata['current_price']:.2f}")
    print(f"预期收益: {result.expected_return:.2%}")
    print(f"信号: {result.signal}")
    print(f"置信度: {result.confidence:.2%}")
    print("\n预测价格:")
    for p in result.predictions:
        print(f"  Day {p['step']:2d}: ${p['price']:8.2f}  (CI: ${p['lower_bound']:.2f} ~ ${p['upper_bound']:.2f})")

    # 4. 生成报告（可选）- 功能待实现，暂时跳过
    # if args.report:
    #     print(f"\n📄 生成HTML报告...")
    #     report_gen = ReportGenerator(format="html", include_charts=True)
    #     report_path = report_gen.create(
    #         predictions=result.to_dict(),
    #         backtest_results=None,
    #     )
    #     print(f"✅ 报告已保存: {report_path}")

    print("\n✨ 完成！")


if __name__ == "__main__":
    main()
