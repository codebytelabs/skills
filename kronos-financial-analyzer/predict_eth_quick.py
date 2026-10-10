#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ETH 快速预测（使用最近 100 根 K线，约 4 天）
"""

import ccxt
import pandas as pd

from kronos_financial_analyzer import load_predictor

def main():
    print("=== ETH/USDT 快速预测 ===\n")

    print("1. 加载模型...")
    predictor = load_predictor('kronos-real')
    print("   [OK]")

    print("\n2. 获取数据（最近 100 根 1h K线）...")
    exchange = ccxt.okx({'enableRateLimit': True})
    ohlcv = exchange.fetch_ohlcv('ETH/USDT', '1h', limit=100)
    current_price = exchange.fetch_ticker('ETH/USDT')['last']

    df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    df.set_index('timestamp', inplace=True)
    df = df[['open','high','low','close','volume']].ffill()

    print(f"   [OK] 数据范围: {df.index[0]} ~ {df.index[-1]}")
    print(f"   [OK] 当前价: ${current_price:,.2f}")
    print(f"   [OK] 最后一根收盘: ${df['close'].iloc[-1]:,.2f}")

    print("\n3. 预测...")
    result = predictor.predict_from_dataframe(df, horizon=1)
    print("   [OK]\n")

    print("=" * 50)
    print("预测结果")
    print("=" * 50)
    print(f"标的价格: ${current_price:,.2f}")
    print(f"信号: {result.signal}")
    print(f"预期收益: {result.expected_return:.2%}")
    print(f"置信度: {result.confidence:.2%}")
    if result.predictions:
        p = result.predictions[0]
        print(f"1天后: ${p['price']:,.2f} (区间: ${p['lower_bound']:,.2f} ~ ${p['upper_bound']:,.2f})")
    print("建议:", "买入" if result.signal=="BUY" else "卖出" if result.signal=="SELL" else "持有")
    print("=" * 50)

if __name__ == "__main__":
    main()
