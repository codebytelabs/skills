#!/usr/bin/env python3
"""
更快地获取 ETH/USDT 90 天数据（直接使用 limit 分页）

避免 since 循环问题。
"""

import ccxt
import pandas as pd

from kronos_financial_analyzer import load_predictor

def main():
    print("=== ETH/USDT 10-Day Forecast ===\n")

    print("1. 加载模型...")
    predictor = load_predictor('kronos-real')
    print("   [OK]")

    print("\n2. 获取数据（最近 90 天 = ~2160 根 1h K线）...")
    exchange = ccxt.okx({'enableRateLimit': True})

    # 分块获取：每次 100 根（OKX 单次最大）
    total_needed = 2160
    batch_size = 100
    all_ohlcv = []
    fetched = 0

    # OKX 返回的是按时间升序排列
    while fetched < total_needed:
        try:
            ohlcv = exchange.fetch_ohlcv('ETH/USDT', '1h', limit=batch_size)
            if not ohlcv:
                break
            all_ohlcv.extend(ohlcv)
            fetched = len(all_ohlcv)
            print(f"   Fetched {fetched} / {total_needed} rows...", end='\r')
            # If we got less than batch_size, likely end of data
            if len(ohlcv) < batch_size:
                break
        except Exception as e:
            print(f"\n   [ERROR] {e}")
            break

    print(f"\n   [OK] Total fetched: {len(all_ohlcv)} rows")

    if len(all_ohlcv) < 1000:
        print(f"   [WARN] Only {len(all_ohlcv)} rows available - prediction may be less accurate")

    df = pd.DataFrame(all_ohlcv, columns=['timestamp','open','high','low','close','volume'])
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    df.set_index('timestamp', inplace=True)
    df = df[['open','high','low','close','volume']].ffill().drop_duplicates()

    # 取最近 2160 行（如果够的话）
    if len(df) > 2160:
        df = df.iloc[-2160:]
    print(f"   Using {len(df)} rows from {df.index[0]} to {df.index[-1]}")

    current_price = exchange.fetch_ticker('ETH/USDT')['last']
    print(f"   Current price: ${current_price:.2f}")

    print("\n3. 预测 10 天...")
    result = predictor.predict_from_dataframe(df, horizon=10)
    print("   [OK]\n")

    print("="*60)
    print("ETH/USDT 10-Day Forecast")
    print("="*60)
    print(f"Current Price: ${current_price:.2f}")
    print(f"Signal: {result.signal}")
    print(f"Confidence: {result.confidence:.2%}")
    print(f"Expected Return (10d): {result.expected_return:.2%}")

    if result.predictions:
        print("\nDay-by-Day Forecast:")
        print(f"{'Day':<4} {'Price':<12} {'Lower':<12} {'Upper':<12}")
        print("-"*50)
        for p in result.predictions:
            lb = p.get("lower_bound", p["price"] * 0.9)
            ub = p.get("upper_bound", p["price"] * 1.1)
            print(f"{p['step']:<4} ${p['price']:<11.2f} ${lb:<11.2f} ${ub:<11.2f}")

        final = result.predictions[-1]['price']
        total_ret = (final / current_price) - 1
        print(f"\nPredicted price after 10 days: ${final:.2f}")
        print(f"Total expected change: {total_ret:.2%}")

    print("\nRecommendation:", "BUY" if result.signal=="BUY" else "SELL" if result.signal=="SELL" else "HOLD")
    print("="*60)

if __name__ == "__main__":
    main()
