#!/usr/bin/env python3
"""Test loading real Kronos model and making predictions."""

import os
os.environ["HF_HOME"] = "./.cache/huggingface"

from kronos_financial_analyzer import DataFetcher, load_predictor
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

print("="*60)
print("Testing REAL Kronos Model Prediction")
print("="*60)

# 1. Fetch data
print("\n[+] Fetching ETH-USD data...")
fetcher = DataFetcher()
end = datetime.now().strftime('%Y-%m-%d')
start = (datetime.now() - timedelta(days=90)).strftime('%Y-%m-%d')
df = fetcher.fetch_ohlcv('ETH-USD', start, end)
print(f"[OK] Data: {len(df)} rows, Latest close: ${df['close'].iloc[-1]:.2f}")

# 2. Load predictor (should now load real model)
print("\n[+] Loading Kronos predictor...")
predictor = load_predictor('kronos-small')
print(f"[OK] Predictor type: {type(predictor).__name__}")

# Check if real model loaded
if hasattr(predictor, 'model') and predictor.model is not None:
    print(f"[+] Model: {type(predictor.model).__name__}")
    print(f"[+] Device: {predictor.model.device}")
else:
    print("[!] SimplePredictor fallback detected")

# 3. Predict
print("\n[+] Predicting 5-day horizon...")
result = predictor.predict_from_dataframe(df, horizon=5)

# 4. Display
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

print("\n" + "="*60)
print("Done!")
print("="*60)
