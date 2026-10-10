#!/usr/bin/env python3
"""
ETH/USDT 短期走势预测 - 技能输出版

简洁输出，适合集成到 OpenClaw Skill 或其他自动化系统。
"""

import ccxt
import pandas as pd
from kronos_financial_analyzer import load_predictor

def predict(days: int = 10, hours: int = None):
    """
    Predict ETH/USDT price movement.

    Args:
        days: number of days to forecast (default 10)
        hours: if set, switch to hourly mode (uses 1h K-lines)

    Returns: dict with structured results
    """
    # Load model once
    predictor = load_predictor('kronos-real')

    # Get data: if hours mode, use 1h candles for last N days
    exchange = ccxt.okx({'enableRateLimit': True})

    if hours:
        # Hourly mode: get enough 1h candles
        limit_hours = min(2000, hours * 24)  # cap at 2000
        ohlcv = exchange.fetch_ohlcv('ETH/USDT', '1h', limit=limit_hours)
    else:
        # Daily mode: fetch 1d candles
        limit_days = min(2000, days * 2)
        ohlcv = exchange.fetch_ohlcv('ETH/USDT', '1d', limit=limit_days)

    df = pd.DataFrame(ohlcv, columns=['timestamp','open','high','low','close','volume'])
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    df.set_index('timestamp', inplace=True)
    df = df[['open','high','low','close','volume']].ffill()

    current_price = exchange.fetch_ticker('ETH/USDT')['last']
    horizon_days = hours/24 if hours else days
    result = predictor.predict_from_dataframe(df, horizon=horizon_days)

    # Build structured output
    output = {
        "symbol": "ETH/USDT",
        "current_price": float(current_price),
        "signal": result.signal,
        "confidence": float(result.confidence),
        "expected_return": float(result.expected_return),
        "forecast": [
            {
                "day": p['step'],
                "price": float(p['price']),
                "lower_bound": float(p.get('lower_bound', p['price']*0.9)),
                "upper_bound": float(p.get('upper_bound', p['price']*1.1))
            }
            for p in (result.predictions or [])
        ]
    }

    return output


def print_summary(data: dict):
    """Print human-friendly summary."""
    print(f"{data['symbol']} 预测")
    print(f"当前价格: ${data['current_price']:.2f}")
    print(f"信号: {data['signal']}")
    print(f"置信度: {data['confidence']:.1%}")
    if len(data['forecast']) > 0:
        total_days = data['forecast'][-1]['day']
        final_price = data['forecast'][-1]['price']
        total_ret = (final_price / data['current_price']) - 1
        print(f"预期{total_days}天收益: {total_ret:+.2%}")
        print("\n预测路径:")
        for f in data['forecast']:
            print(f"  Day {f['day']}: ${f['price']:.2f}")
    print(f"\n建议: {'买入' if data['signal']=='BUY' else '卖出' if data['signal']=='SELL' else '持有'}")


def main():
    import sys
    # Simple CLI: default 10 days
    days = 10
    if len(sys.argv) > 1:
        try:
            days = int(sys.argv[1])
        except:
            pass

    data = predict(days=days)
    print_summary(data)

if __name__ == "__main__":
    main()
