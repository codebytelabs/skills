# ⚡ Quick Start

Get started with Kronos Financial Analyzer in 5 minutes.

---

## 📦 Step 1: Install (1 min)

```bash
# 1. Clone the repo
git clone https://github.com/junshunG/kronos-financial-analyzer.git
cd kronos-financial-analyzer

# 2. Install dependencies
pip install -e ".[dev]"

# Or install core only
pip install torch pandas transformers einops yfinance plotly
```

**Verify**:
```bash
python -c "from kronos_financial_analyzer import FinancialPredictor; print('✅ Installed')"
```

---

## 🔥 Step 2: First Prediction (2 min)

### Option A: CLI Script (easiest)

```bash
# Predict Apple stock next 10 days
python examples/simple_predict.py --symbol AAPL --days 10 --report

# Open report
open reports/AAPL_*.html
```

### Option B: Python Code

Create `test.py`:

```python
from kronos_financial_analyzer import DataFetcher, FinancialPredictor

print("📥 Downloading data...")
fetcher = DataFetcher()
df = fetcher.fetch_ohlcv("BTC/USDT", start="2024-01-01", end="2025-04-04")
print(f"✅ Fetched: {len(df)} days")

print("🔮 Predicting...")
predictor = FinancialPredictor(model_name="kronos-small")
result = predictor.predict_from_dataframe(df, horizon=7)

print("\n" + "="*50)
print("📊 Result")
print("="*50)
print(f"Asset: BTC/USDT")
print(f"Current: ${df['close'].iloc[-1]:,.2f}")
print(f"Signal: {result.signal}")
print(f"Expected Return: {result.expected_return:.2%}")
print(f"Confidence: {result.confidence:.2%}")
print("\nPredictions:")
for i, p in enumerate(result.predictions, 1):
    print(f"  Day {i}: ${p['price']:,.2f} (range: ${p['lower_bound']:,.2f} ~ ${p['upper_bound']:,.2f})")
```

Run:
```bash
python test.py
```

---

## 🎯 Step 3: Advanced Features (2 min)

### Multi‑Market Batch Prediction

This Skill supports batch predictions across multiple markets: **US stocks, crypto, and A‑shares** in a single run.

```bash
# Example: analyze US stocks, crypto, and A‑shares together
python examples/batch_multi_market.py \
  --symbols AAPL GOOGL TSLA BTC/USDT ETH/USDT 600519 \
  --days 10 \
  --output-dir ./multi_market_reports
```

This generates an interactive HTML report per asset and a CSV summary. Features:
- 📈 Auto-download Kronos model (first run only)
- 📥 Batch fetch data from yfinance and akshare
- 🔮 Per‑asset forecast with interactive Plotly charts
- 📊 Aggregated stats: signal distribution, average confidence, expected returns

### Classic Batch Analysis (single market)

```bash
python examples/batch_analysis.py \
  --symbols AAPL GOOGL MSFT TSLA \
  --analysis all \
  --output-dir ./my_reports
```

Generates CSV summary at `./my_reports/batch_summary.csv`.

### Backtesting

```bash
python examples/backtest_demo.py \
  --symbol SPY \
  --strategy threshold \
  --threshold 0.02 \
  --capital 100000 \
  --window
```

`--window` enables rolling-window backtest (simulates online learning).

---

## 📊 Generate Reports

```python
from kronos_financial_analyzer import ReportGenerator

gen = ReportGenerator(format="html", include_charts=True, theme="light")
report_path = gen.create(
    symbol="AAPL",
    prediction_result=result.to_dict(),
    historical_df=df.iloc[:-10],
    output_path="./my_report.html"
)
```

---

## 🛠️ Configuration

Optional `config.yaml`:

```yaml
data:
  default_source: "yfinance"
  cache_dir: "./data_cache"

model:
  name: "kronos-small"
  device: "auto"
  context_length: 90

prediction:
  horizon: 5
  temperature: 1.0
  use_indicators: true
```

Load with:
```python
from kronos_financial_analyzer import load_config
cfg = load_config()
```

---

## 📚 Next Steps

- Read the [API Reference](reference/api.md) for detailed class docs
- See [Configuration](reference/configuration.md) for all options
- Check [examples/](https://github.com/junshunG/kronos-financial-analyzer/tree/main/examples) folder for more scripts

---

**Ready to go!** 🚀
