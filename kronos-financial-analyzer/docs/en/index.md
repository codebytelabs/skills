# 🎯 Kronos Financial Analyzer

> Financial time series prediction and analysis toolkit powered by Kronos Foundation Model

[![PyPI version](https://img.shields.io/pypi/v/kronos-financial-analyzer.svg)](https://pypi.org/project/kronos-financial-analyzer/)
[![Python versions](https://img.shields.io/pypi/pyversions/kronos-financial-analyzer.svg)](https://pypi.org/project/kronos-financial-analyzer/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Build Status](https://github.com/junshunG/kronos-financial-analyzer/actions/workflows/test.yml/badge.svg)](https://github.com/junshunG/kronos-financial-analyzer/actions)
[![codecov](https://codecov.io/gh/junshunG/kronos-financial-analyzer/branch/main/graph/badge.svg)](https://codecov.io/gh/junshunG/kronos-financial-analyzer)

---

## ✨ Core Features

| Feature | Description |
|---------|-------------|
| 🔮 **Intelligent Forecasts** | Powered by Kronos model; supports stocks, crypto, A-shares |
| 📊 **Batch Analysis** | Analyze multiple assets, compare volatility and performance |
| 🔄 **Strategy Backtesting** | Built-in strategies with transaction costs, evaluate performance |
| 📈 **Visual Reports** | Auto-generate interactive HTML reports, export to PDF |
| 🤖 **Multi-Model Ensemble** | Support for mini/small/base variants, dynamic weighting |
| ⚡ **High Performance** | GPU accelerated, data caching, async support |
| 📦 **Ready-to-Use** | 5-minute quickstart with full docs and examples |

---

## 🚀 Quick Start

### Installation

```bash
# Easiest: pip install
pip install kronos-financial-analyzer

# Or from source (development)
git clone https://github.com/junshunG/kronos-financial-analyzer.git
cd kronos-financial-analyzer
pip install -e ".[dev]"
```

### First Prediction

```python
from kronos_financial_analyzer import FinancialPredictor, DataFetcher

# 1. Fetch data
fetcher = DataFetcher()
df = fetcher.fetch_ohlcv("AAPL", start="2024-01-01")

# 2. Predict next 10 days
predictor = FinancialPredictor()
result = predictor.predict_from_dataframe(df, horizon=10)

# 3. View results
print(f"Signal: {result.signal}")
print(f"Expected Return: {result.expected_return:.2%}")
print(f"Confidence: {result.confidence:.2%}")
```

Sample output:
```
📊 Prediction Result
============================================================
Current Price: $178.52
Expected Return: +2.47%
Signal: BUY
Confidence: 73.2%
```

---

## 📖 Documentation

- **[Quick Start](quickstart.md)** – Get started in 5 minutes
- **[API Reference](reference/api.md)** – Detailed reference for all classes and functions
- **[Configuration](reference/configuration.md)** – Config files, environment variables
- **[Contributing](https://github.com/junshunG/kronos-financial-analyzer/blob/main/CONTRIBUTING.md)** – How to develop and submit PRs

---

## 💻 Examples

### Batch Analysis

```python
from kronos_financial_analyzer import BatchAnalyzer

analyzer = BatchAnalyzer()
report = analyzer.analyze(
    symbols=["AAPL", "GOOGL", "MSFT", "TSLA"],
    analysis_type="volatility",
)

for r in report["results"]:
    print(f"{r['symbol']}: {r['annualized_volatility']:.2%} ({r['risk_level']})")
```

### Backtesting

```bash
python examples/backtest_demo.py \
  --symbol BTC/USDT \
  --strategy threshold \
  --threshold 0.05 \
  --capital 50000
```

### Generate HTML Report

```python
from kronos_financial_analyzer import ReportGenerator

gen = ReportGenerator()
report_path = gen.create(
    symbol="AAPL",
    prediction_result=result,
    historical_df=df,
    output_path="./reports/AAPL_analysis.html"
)
```

---

## 🏛️ Project Structure

```
kronos-financial-analyzer/
├── 📘 docs/              # Documentation (MkDocs)
├── 📦 kronos_financial_analyzer/  # Core package
│   ├── models/        # Model wrappers
│   ├── data/          # Data layer
│   ├── prediction/    # Prediction engine
│   ├── visualization/ # Visualization
│   └── utils/         # Utilities
├── 📝 examples/       # Example scripts
├── 🧪 tests/          # Unit tests
└── ⚙️ Configuration files
```

---

## 🔗 Related Resources

- **Original Kronos**: https://github.com/shiyu-coder/Kronos
- **Paper**: https://arxiv.org/abs/2508.02739
- **HuggingFace**: https://huggingface.co/NeoQuasar
- **OpenClaw**: https://github.com/openclaw/openclaw

---

## 📄 License

MIT License – see [LICENSE](https://github.com/junshunG/kronos-financial-analyzer/blob/main/LICENSE) file.

---

## 🙏 Acknowledgments

- **Kronos Team**: for the powerful financial foundation model
- **OpenClaw Team**: for the excellent AI assistant framework
- **Contributors**: testing, documentation, bug reports

---

**Start your financial prediction journey!** 🚀📈

Questions? [Open an issue](https://github.com/junshunG/kronos-financial-analyzer/issues/new/choose).
