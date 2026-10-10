#!/usr/bin/env python3
"""ETH price prediction using the actual Kronos model."""

import os
os.environ["TRANSFORMERS_CACHE"] = "./.cache/huggingface"

from kronos_financial_analyzer import DataFetcher, load_predictor, KronosPlotter
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

print("="*60)
print("ETH-USD 5-Day Forecast using Kronos Model")
print("="*60)

# 1. Fetch data
print("\n[+] Fetching ETH-USD data (last 90 days)...")
fetcher = DataFetcher()
end = datetime.now().strftime('%Y-%m-%d')
start = (datetime.now() - timedelta(days=90)).strftime('%Y-%m-%d')
df = fetcher.fetch_ohlcv('ETH-USD', start, end)
print(f"[OK] Data fetched: {len(df)} rows, Latest close: ${df['close'].iloc[-1]:.2f}")

# 2. Load predictor
print("\n[+] Loading Kronos predictor (kronos-real)...")
predictor = load_predictor('kronos-real')
print("[OK] Predictor loaded")

# 3. Predict
print("\n[+] Running prediction (horizon=5 days)...")
result = predictor.predict_from_dataframe(df, horizon=5)
print("[OK] Prediction complete")

# 4. Display results
print("\n" + "="*60)
print("PREDICTION RESULTS")
print("="*60)
print(f"Signal:        {result.signal}")
print(f"Confidence:    {result.confidence:.2%}")
print(f"Expected Return: {result.expected_return:.2%}")
print("\nForecasted Prices:")
print(f"{'Day':<6} {'Price':<12} {'Lower 95%':<12} {'Upper 95%':<12}")
print("-"*48)
for p in result.predictions:
    lb = p.get("lower_bound", p["price"]*0.95)
    ub = p.get("upper_bound", p["price"]*1.05)
    print(f"{p['step']:<6} ${p['price']:<11.2f} ${lb:<11.2f} ${ub:<11.2f}")

# 5. Generate chart
print("\n[+] Generating interactive chart...")
plotter = KronosPlotter()
fig = plotter.plot_forecast(df, result.predictions, title='ETH-USD 5-Day Forecast (Kronos)')
chart_path = 'eth_forecast_kronos.html'
fig.write_html(chart_path)
print(f"[OK] Chart saved: {chart_path}")

print("\n" + "="*60)
print("Analysis complete!")
print("="*60)
