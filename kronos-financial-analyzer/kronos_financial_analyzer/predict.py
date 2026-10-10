"""
Kronos Financial Analyzer - Command Line Interface

支持自然语言指令和传统参数调用。
"""

import sys
import os
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).parent.parent.resolve()
sys.path.insert(0, str(PROJECT_ROOT))

from .nl_parse import parse_predict_command
from . import load_predictor
from .batch import batch_predict, notify_user


# Global predictor cache (avoid reloading)
_predictor = None

def _get_predictor():
    global _predictor
    if _predictor is None:
        _predictor = load_predictor('kronos-real')
    return _predictor

def _infer_source(symbol: str) -> str:
    """Infer data source from symbol."""
    if '/' in symbol:
        return 'ccxt'
    elif symbol.isdigit() and len(symbol) == 6:
        return 'akshare'
    else:
        return 'yfinance'

def predict_asset(symbol: str, days: int = 10, hours: int = None, source: str = None) -> Dict:
    """
    Predict single asset using direct CCXT/yfinance fetch (no cache).
    This is the fast path for skill usage.
    """
    from datetime import datetime, timedelta
    import ccxt
    import yfinance as yf
    import pandas as pd

    predictor = _get_predictor()
    source = source or _infer_source(symbol)

    try:
        if source == 'ccxt':
            # Direct CCXT fetch OKX (no caching)
            exchange = ccxt.okx({'enableRateLimit': True})
            if hours:
                limit = min(2000, hours * 24)
                ohlcv = exchange.fetch_ohlcv(symbol, '1h', limit=limit)
            else:
                limit = min(2000, days * 2)
                ohlcv = exchange.fetch_ohlcv(symbol, '1d', limit=limit)
            current_price = exchange.fetch_ticker(symbol)['last']

        elif source == 'yfinance':
            # YFinance fetch
            ticker = yf.Ticker(symbol)
            end = datetime.now()
            start = end - timedelta(days=days * 4)
            df = ticker.history(start=start, end=end, interval='1d')
            if df.empty:
                raise ValueError(f"No data for {symbol}")
            df = df.rename(columns={"Open":"open","High":"high","Low":"low","Close":"close","Volume":"volume"})
            df = df[['open','high','low','close','volume']].ffill()
            current_price = df['close'].iloc[-1]
            ohlcv = None  # We'll use df directly

        else:
            return {"error": f"Unsupported source: {source}"}

        # Build DataFrame from CCXT data if used
        if source == 'ccxt':
            df = pd.DataFrame(ohlcv, columns=['timestamp','open','high','low','close','volume'])
            df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
            df.set_index('timestamp', inplace=True)
            df = df[['open','high','low','close','volume']].ffill()

    except Exception as e:
        return {"error": f"Data fetch failed: {e}"}

    horizon = hours if hours else days

    try:
        result = predictor.predict_from_dataframe(df, horizon=horizon)
    except Exception as e:
        return {"error": f"Prediction failed: {e}"}

    if source == 'ccxt':
        current_price = current_price
    # current_price already set for yfinance

    forecast = []
    for p in (result.predictions or []):
        forecast.append({
            "day": p['step'],
            "price": float(p['price'])
        })

    return {
        "symbol": symbol,
        "current_price": float(current_price),
        "signal": result.signal,
        "confidence": float(result.confidence),
        "expected_return": float(result.expected_return),
        "forecast": forecast,
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "unit": "h" if hours else "d"  # 小时或天单位
    }


def format_summary(data: Dict, verbose: bool = True) -> str:
    """Human-friendly summary."""
    if 'error' in data:
        return f"ERROR: {data['error']}"

    lines = []
    lines.append(f"{data['symbol']} 预测")
    lines.append(f"当前价格: ${data['current_price']:.2f}")
    lines.append(f"信号: {data['signal']}")
    lines.append(f"置信度: {data['confidence']:.1%}")

    if data['forecast']:
        horizon = data['forecast'][-1]['day']
        final_price = data['forecast'][-1]['price']
        total_ret = (final_price / data['current_price']) - 1
        unit = data.get('unit', 'd')
        unit_label = "小时" if unit == 'h' else "天"
        lines.append(f"预期{horizon}{unit_label}收益: {total_ret:+.2%}")

        if verbose:
            lines.append("\n预测路径:")
            for f in data['forecast']:
                label = "h" if unit == 'h' else "d"
                lines.append(f"  {f['day']}{label}: ${f['price']:.2f}")

    lines.append(f"\n建议: {'买入' if data['signal']=='BUY' else '卖出' if data['signal']=='SELL' else '持有'}")
    return "\n".join(lines)


def _infer_source(symbol: str) -> str:
    if '/' in symbol:
        return 'ccxt'
    elif symbol.isdigit() and len(symbol) == 6:
        return 'akshare'
    else:
        return 'yfinance'


def main():
    """
    CLI entry point.

    Usage:
      python -m kronos_financial_analyzer.predict "预测 BTC 未来5天的走势"
      python -m kronos_financial_analyzer.predict --symbol BTC/USDT --days 10
    """
    # Parse arguments
    if len(sys.argv) < 2:
        print("用法: python -m kronos_financial_analyzer.predict <自然语言指令> 或 <参数>")
        print("示例:")
        print('  python -m kronos_financial_analyzer.predict "预测 BTC 未来5天的走势"')
        print('  python -m kronos_financial_analyzer.predict --symbol BTC/USDT --days 10')
        sys.exit(1)

    # Check if first arg is a flag
    if sys.argv[1].startswith('--'):
        # Traditional argparse style (simplified)
        import argparse
        parser = argparse.ArgumentParser()
        parser.add_argument('--symbol', required=True)
        parser.add_argument('--days', type=int, default=10)
        parser.add_argument('--hours', type=int, default=None)
        parser.add_argument('--source', default=None)
        parser.add_argument('--chart', action='store_true')
        parser.add_argument('--notify', action='store_true')
        args = parser.parse_args()

        cmd = {
            "action": "predict",
            "symbol": args.symbol,
            "days": args.days,
            "hours": args.hours,
            "source": args.source,
            "chart": args.chart,
            "notify": args.notify
        }
    else:
        # Natural language
        text = " ".join(sys.argv[1:])
        cmd = parse_predict_command(text)

    # Execute
    if cmd['action'] == 'predict':
        result = predict_asset(
            symbol=cmd['symbol'],
            days=cmd.get('days', 10),
            hours=cmd.get('hours'),
            source=cmd.get('source')
        )
        print(format_summary(result))
        if cmd.get('notify'):
            from .batch import notify_user
            notify_user(f"{cmd['symbol']} 预测已完成")
    elif cmd['action'] == 'batch':
        assets = cmd['assets']
        results = batch_predict(
            predict_fn=predict_asset,
            assets=assets,
            chart=cmd.get('chart', True),
            notify=cmd.get('notify', True)
        )
        print("\n批量预测结果:")
        for sym, res in results.items():
            if 'error' in res:
                print(f"  {sym}: ❌ {res['error']}")
            else:
                signal = res['signal']
                ret = res['expected_return']
                print(f"  {sym}: {signal} (10d: {ret:+.2%})")
    else:
        print(f"无法理解指令: {cmd.get('hint', '请重试')}")


if __name__ == "__main__":
    main()
