#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速预测以太坊未来走势

使用 Kronos 真实模型 + OKX/CCXT 实时数据
"""

import ccxt
import pandas as pd

def main():
    print("=== ETH/USDT 实时预测 ===\n")

    # 1. 加载模型
    print("1. 加载 Kronos 模型...")
    from kronos_financial_analyzer import load_predictor
    predictor = load_predictor('kronos-real')
    print("   [OK] 模型就绪")

    # 2. 获取数据
    print("\n2. 从 OKX 获取 ETH/USDT 数据...")
    exchange = ccxt.okx({'enableRateLimit': True})
    # 获取最近 500 根 1小时K线
    ohlcv = exchange.fetch_ohlcv('ETH/USDT', '1h', limit=500)
    df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    df.set_index('timestamp', inplace=True)
    df = df[['open', 'high', 'low', 'close', 'volume']].ffill()

    # 实时价格
    ticker = exchange.fetch_ticker('ETH/USDT')
    current = ticker['last']

    print(f"   [OK] 获取 {len(df)} 根 K线")
    print(f"   时间: {df.index[0]} ~ {df.index[-1]}")
    print(f"   当前价: ${current:,.2f}")

    # 3. 预测（1天）
    print("\n3. 运行预测...")
    result = predictor.predict_from_dataframe(df, horizon=1)
    print("   [OK] 完成\n")

    # 4. 输出
    print("=" * 50)
    print("ETH/USDT 预测结果")
    print("=" * 50)
    print(f"标的: ETH/USDT")
    print(f"当前价格: ${current:,.2f}")
    print(f"信号: {result.signal}")
    print(f"预期收益: {result.expected_return:.2%}")
    print(f"置信度: {result.confidence:.2%}")

    if result.predictions:
        p = result.predictions[0]
        print(f"\n1天预测: ${p['price']:,.2f}")
        print(f"95%区间: ${p['lower_bound']:,.2f} ~ ${p['upper_bound']:,.2f}")

    print("\n建议: " + ("买入" if result.signal=="BUY" else "卖出" if result.signal=="SELL" else "持有"))
    print("=" * 50)

if __name__ == "__main__":
    main()
