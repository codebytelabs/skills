#!/usr/bin/env python3
"""
快速预测以太坊未来 10 天走势

使用 Kronos 真实模型
"""

from kronos_financial_analyzer import DataFetcher, load_predictor
from datetime import datetime, timedelta
import pandas as pd
import warnings
warnings.filterwarnings('ignore')

print("="*60)
print("ETH/USDT 10-Day Forecast (Real Kronos Model)")
print("="*60)

# 1. 获取数据（最近 90 天）
print("\n[1] 获取 ETH/USDT 最近 90 天数据...")
fetcher = DataFetcher()
end = datetime.now().strftime('%Y-%m-%d')
start = (datetime.now() - timedelta(days=90)).strftime('%Y-%m-%d')
df = fetcher.fetch_ohlcv('ETH/USDT', start, end)
print(f"   数据行数: {len(df)}")
print(f"   最新收盘: ${df['close'].iloc[-1]:.2f}  ({df.index[-1]})")

# 2. 加载 Kronos 模型
print("\n[2] 加载 Kronos 模型...")
predictor = load_predictor('kronos-real')
print(f"   模型类型: {type(predictor).__name__}")
if hasattr(predictor, 'model') and predictor.model is not None:
    print(f"   后端: {type(predictor.model).__name__}")

# 3. 预测 10 天
print("\n[3] 预测未来 10 天走势...")
result = predictor.predict_from_dataframe(df, horizon=10)

# 4. 输出
print("\n" + "="*60)
print("RESULTS")
print("="*60)
print(f"标的:         ETH/USDT")
print(f"当前价格:     ${df['close'].iloc[-1]:.2f}")
print(f"信号:         {result.signal}")
print(f"预期收益(10天): {result.expected_return:.2%}")
print(f"置信度:       {result.confidence:.2%}")

if result.predictions:
    print("\n预测价格路径:")
    print(f"{'Day':<4} {'Price':<12} {'Lower 95%':<12} {'Upper 95%':<12}")
    print("-"*50)
    for p in result.predictions:
        lb = p.get("lower_bound", p["price"]*0.9)
        ub = p.get("upper_bound", p["price"]*1.1)
        day = p['step']
        price = p['price']
        print(f"{day:<4} ${price:<11.2f} ${lb:<11.2f} ${ub:<11.2f}")

    # 简要建议
    final_price = result.predictions[-1]['price']
    total_return = (final_price / df['close'].iloc[-1]) - 1
    print(f"\n10天后预测价格: ${final_price:.2f}")
    print(f"预期总收益: {total_return:.2%}")

print("\n建议:", "买入" if result.signal=="BUY" else "卖出" if result.signal=="SELL" else "持有")
print("="*60)
