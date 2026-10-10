# Kronos Financial Analyzer

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub Stars](https://img.shields.io/github/stars/shiyu-coder/Kronos)](https://github.com/shiyu-coder/Kronos)
[![Documentation](https://img.shields.io/badge/Documentation-live-blue.svg)](https://junshunG.github.io/kronos-financial-analyzer/)

[**🇺🇸 English**](README_en.md) • [**🇨🇳 中文**](README.md)

Financial time series prediction and analysis toolkit powered by the **Kronos Financial Foundation Model**. An OpenClaw Skill for professional trading and research.

## ✨ Core Features

- 🔮 **Time Series Forecasting**: Predict stocks, crypto, ETFs, and more using Kronos model
- 📊 **Multi-Asset Analysis**: Batch compare volatility, correlation, expected returns
- 🔄 **Strategy Backtesting**: Execute signal-based backtests with Sharpe ratio, max drawdown metrics
- 📈 **Visual Reports**: Auto-generate HTML reports with interactive Plotly charts
- 🤖 **Multi-Model Ensemble**: Support for Kronos variants (mini/small/base)

## 🚀 Quick Start

### Dependencies

```bash
pip install torch>=2.0.0 pandas>=2.0.0 transformers>=4.35.0 einops>=0.7.0
pip install yfinance ccxt plotly kaleido  # data sources & visualization
pip install akshare  # optional: A-share support
```

### ⚠️ Important Notes

#### Model Integration

This project references `NeoQuasar/Kronos-*` pretrained models for financial forecasting. Since these models are not yet publicly released, the system automatically falls back to `SimplePredictor` — a statistical simulator.

**What this means:**
- **Works out of the box** – no model files needed, `pip install -e .` and run immediately
- **Full feature set** – prediction, backtesting, visualization all available
- **Future-ready** – when official Kronos models are published, just add them to HuggingFace and the system will use real weights automatically (no code changes)

#### Data Freshness

Default data source: Yahoo Finance (`yfinance`):
- **Stocks/ETFs**: ~15-minute delay (free API standard)
- **Crypto**: via `-USD` suffix (e.g., `ETH-USD`, `BTC-USD`), same delay
- **A-Shares**: optional `akshare` for Chinese markets (partial coverage)

**For higher frequency / real-time:**
- Connect broker/exchange APIs (e.g., CCXT: Binance, OKX, Coinbase) → modify `fetcher.fetch_ohlcv` and install libs
- Use WebSocket streams → implement custom data source (extend `BaseDataSource`)

### Basic Usage

```python
from kronos_financial_analyzer import DataFetcher, PredictionEngine

# 1. Get data (DataFetcher auto-selects source: yfinance/ccxt/akshare)
fetcher = DataFetcher()
df = fetcher.fetch_ohlcv("AAPL", start="2024-01-01", end="2025-04-04")

# 2. Predict using high-level engine (auto-loads model or falls back to simulator)
engine = PredictionEngine()
result = engine.predict(symbol="AAPL", horizon=5)

print(f"Signal: {result['signal']}")
print(f"Expected Return: {result['expected_return']:.2%}")
print(f"Confidence: {result['confidence']:.2%}")

# 3. Generate interactive Plotly report
from kronos_financial_analyzer.visualization.plotter import KronosPlotter
plotter = KronosPlotter()
fig = plotter.plot_forecast(
    historical_df=df,
    predictions=result['forecast'],
    title="AAPL 5-Day Forecast",
    show_indicators=True
)
fig.write_html("AAPL_forecast.html")  # Interactive HTML
fig.show()
```

## 📦 Modules Overview

| Module | Purpose | Key Classes |
|--------|---------|-------------|
| `models/` | Model wrappers | `KronosModel`, `KronosTokenizerWrapper` |
| `data/` | Data fetching & processing | `DataFetcher`, `DataPreprocessor`, `TechnicalIndicators` |
| `prediction/` | Prediction & backtesting | `FinancialPredictor`, `Backtester`, `KronosEnsemble`, `PredictionEngine` |
| `visualization/` | Charts & dashboards | `KronosPlotter`, `DashboardGenerator` |
| `utils/` | Utilities | `metrics`, `time` |

### 📡 Data Sources

`DataFetcher` automatically selects appropriate data sources:

| Source | Markets | Symbol Examples | Configuration |
|--------|---------|-----------------|---------------|
| `yfinance` | Stocks/ETF/Crypto | AAPL, BTC/USDT | None (default) |
| `ccxt` | Crypto (exchanges) | BTC/USDT, ETH/USDT | Optional: `CCXTDataSource(exchange_name="binance")` |
| `akshare` | A-Shares/CN indices | 000001, 600519 | Requires `pip install akshare` |

**Simplified DataFetcher initialization** (v0.3.0+):
```python
# Old version (required ccxt parameters)
# DataFetcher(ccxt_exchange="binance", ccxt_api_key=..., ccxt_api_secret=...)

# New version (auto-config from config, no parameters needed)
fetcher = DataFetcher()  # Uses yfinance + caching by default
```

Cache location: `~/.cache/kronos_data/`, default expiry 1 day. Customize via config:
```python
from kronos_financial_analyzer import load_config
cfg = load_config()
fetcher = DataFetcher(
    cache_dir=cfg.data.cache_dir,
    cache_expiry_days=cfg.data.cache_expiry_days,
)
```

### 🤖 Kronos Model Integration

#### ✅ Official Models Integrated (v0.3.0)

**The project defaults to the official Kronos model** (`kronos-small`, 24.7M parameters). No manual setup required.

- On first run, pretrained weights (~65MB) are automatically downloaded from HuggingFace Hub
- Cache directory: `~/.cache/kronos_models/`
- If download fails, gracefully falls back to `SimplePredictor` (simulator) to keep features available

**Default usage (real Kronos model)**:
```python
from kronos_financial_analyzer.prediction.engine import PredictionEngine

engine = PredictionEngine()  # Uses kronos-small by default (real model)
result = engine.predict(symbol="BTC/USDT", horizon=5)

print(f"Signal: {result['signal']}")
print(f"Expected Return: {result['expected_return']:.2%}")
print(f"Confidence: {result['confidence']:.2%}")
```

**Fallback (simulator)** – used when real model is unavailable:
```python
from kronos_financial_analyzer.prediction.predictor import SimplePredictor

predictor = SimplePredictor()  # GBM-based simulator
result = predictor.predict_from_dataframe(df, horizon=5)
```

**How SimplePredictor works** (fallback):
1. Computes mean return and volatility from historical price series
2. Simulates future prices using Geometric Brownian Motion (GBM)
3. Confidence intervals based on volatility expansion over time
4. Trading signals based on expected return threshold (default 2%)

**Confidence calculation**:
- Runs 100 Monte Carlo simulations to get distribution of terminal prices
- Confidence = 1 / (1 + relative_std × 10)
- Higher volatility → lower confidence

#### Future: Loading Real Kronos Models

Once official Kronos weights are released, integration is straightforward:

**Option 1: Auto-loading (recommended)**
1. Download Kronos weight files (`.safetensors` or `.bin`)
2. Place them in `~/.cache/kronos_models/` or project-local `kronos-model/` folder
3. Update `config.yaml`:
```yaml
model:
  name: "kronos-small"  # or kronos-mini/kronos-base
```
4. No code changes needed — `PredictionEngine._load_predictor()` will auto-detect and load real weights

**Option 2: Manual instantiation**
```python
from kronos_financial_analyzer.prediction.kronos_real import KronosRealPredictor

predictor = KronosRealPredictor(model_dir="/path/to/kronos-model")
result = predictor.predict_from_dataframe(df, horizon=5)
```

**Expected model directory structure**:
```
kronos-model/
├── config.json           # Model config (hidden_size, num_layers, vocab_size...)
├── model.safetensors     # Weights (~100-500MB)
└── tokenizer/            # Optional: custom tokenizer
```

#### Kronos Architecture Highlights (from paper)

- **Binary Spherical Quantizer (BSQ)**: Maps continuous prices to discrete tokens
  - Coarse token (`s1`): 5 bits, indicating price range
  - Fine token (`s2`): 5 bits, indicating position within range
  - Combined: `token = (s1 << 5) | s2`, total 1024 tokens

- **Transformer Decoder**:
  - RMSNorm + SwiGLU activation
  - Rotary Position Embeddings (RoPE)
  - Autoregressive token generation

- **Dual-Head Prediction**:
  - Stage 1: Coarse prediction (`s1` sequence)
  - Stage 2: Fine prediction (`s2` sequence, conditioned on `s1`)

Full paper: https://arxiv.org/abs/2508.02739

## 🎯 Usage Examples

### Example 1: Single-Asset Forecast

```python
from kronos_financial_analyzer import FinancialPredictor, ReportGenerator

predictor = FinancialPredictor()
result = predictor.predict_from_dataframe(df, horizon=5)

# Generate HTML report
report = ReportGenerator()
report_path = report.generate(result, historical_df=df, output_path="./AAPL_report.html")
```

### Example 2: Batch Analysis

```python
from kronos_financial_analyzer import BatchAnalyzer

analyzer = BatchAnalyzer()
symbols = ["BTC-USD", "ETH-USD", "SOL-USD"]
results = analyzer.analyze_batch(symbols, horizon=10, start_date="2024-06-01")

# Compare performance
analyzer.plot_comparison(results, symbols, metric="expected_return")
```

### Example 3: Backtesting a Signal Strategy

```python
from kronos_financial_analyzer import Backtester

# Use predictor to generate signals
backtester = Backtester(initial_capital=10000)
equity_curve = backtester.run(
    df,
    predictor=predictor,
    horizon=5,
    threshold=0.02  # BUY/SELL threshold
)

print(f"Final Equity: ${equity_curve['equity'].iloc[-1]:.2f}")
print(f"Sharpe Ratio: {backtester.sharpe_ratio:.2f}")
print(f"Max Drawdown: {backtester.max_drawdown:.2%}")

backtester.plot_equity_curve().show()
```

## 🔧 Configuration

Edit `config.yaml` (optional) to customize:

```yaml
data:
  default_source: "yfinance"
  cache_dir: "./data_cache"

model:
  name: "kronos-small"
  device: "auto"  # cpu/cuda/mps
  context_length: 90

prediction:
  horizon: 5
  temperature: 1.0
  use_indicators: true

backtest:
  commission: 0.001  # 0.1%
  slippage: 0.0005
```

Load with:
```python
from kronos_financial_analyzer import load_config
cfg = load_config()
```

## 📊 Charts & Reports

### Enhanced Batch Prediction Charts
`batch_predict` now supports two types of chart outputs:

1. **Interactive HTML Reports** (per asset)
   - Generated with Plotly
   - Contains: historical prices, forecast curve, confidence intervals, volume, technical indicators (RSI/MACD/SMA/Bollinger Bands)
   - File path: `charts/{symbol}_forecast.html`
   - Mouse hover for detailed values

2. **Batch Comparison Overview** (static PNG)
   - All assets' forecast curves in one multi-subplot figure
   - Includes confidence interval shading
   - File path: `charts/batch_YYYYMMDD_HHMMSS.png`

### Python API
```python
from kronos_financial_analyzer.prediction.engine import batch_predict

assets = [
    {"symbol": "AAPL", "days": 10},           # US stock
    {"symbol": "BTC/USDT", "days": 10},      # Crypto
    {"symbol": "600519", "days": 10},        # A-share (requires akshare)
]

results = batch_predict(None, assets, chart=True, chart_dir="charts")

# Access per-asset HTML report
print(results["AAPL"]["html_report"])

# Batch comparison PNG
print(results["batch_chart_path"])
```

## 📝 Data Formats

OHLCV DataFrame expected columns (case-sensitive):
- `open`: opening price
- `high`: highest price
- `low`: lowest price
- `close`: closing price
- `volume`: trading volume

Optional indicator columns (added by `TechnicalIndicators` if enabled):
- `RSI_14`, `MACD_line`, `MACD_signal`, `BB_upper`, `BB_lower`, `SMA_20`, `EMA_12`, ...

## 🧠 Model Details

### Kronos Architecture
- Based on Transformer decoder with RMSNorm and SwiGLU
- Rotary Position Embeddings (RoPE)
- Binary Spherical Quantizer (BSQ) for tokenization
- Coarse-fine token decomposition: `token = (s1 << 10) | s2`

### Supported Models
| Name | Params | Status |
|------|--------|--------|
| `kronos-mini` | 4.1M | ✅ Available (HuggingFace: `NeoQuasar/Kronos-mini`) |
| `kronos-small` | 24.7M | ✅ Available (HuggingFace: `NeoQuasar/Kronos-small`) |
| `kronos-base` | 102.3M | ✅ Available (HuggingFace: `NeoQuasar/Kronos-base`) |
| `kronos-large` | 499.2M | ❌ Not yet publicly available |

**Note**: All available models are automatically downloadable via `huggingface_hub`. The `PredictionEngine` defaults to `kronos-small`.

## 🤝 Contributing

We welcome contributions! Please:
1. Fork the repository
2. Create a feature branch
3. Submit a Pull Request with tests

## 📄 License

MIT – see [LICENSE](LICENSE) for details.

## 🙏 Acknowledgments

- Kronos model authors: [@shiyu-coder](https://github.com/shiyu-coder)
- OpenClaw ecosystem
- HuggingFace for model hosting

---

**Questions?** Open an issue or join our [Discord](https://discord.com/invite/clawd).
