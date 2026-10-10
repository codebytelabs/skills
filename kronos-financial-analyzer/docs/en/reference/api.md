# 📚 API Reference

Complete API documentation for Kronos Financial Analyzer.

---

## 🏗️ Core Classes

### `FinancialPredictor`

Main prediction engine for single-asset time series forecasting.

#### Constructor

```python
from kronos_financial_analyzer.prediction.predictor import FinancialPredictor

predictor = FinancialPredictor(
    model_name: str = "kronos-small",
    device: str = "auto",
    cache_dir: Optional[str] = None,
    config: Optional[Config] = None,
)
```

**Parameters**:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `model_name` | str | `"kronos-small"` | Model variant: `kronos-mini`, `kronos-small`, `kronos-base` |
| `device` | str | `"auto"` | Device: `auto`, `cuda`, `cpu`, `mps` |
| `cache_dir` | str \| None | None | Model cache directory (default `~/.cache/kronos_models`) |
| `config` | Config \| None | None | Config object (loads default if None) |

**Example**:

```python
predictor = FinancialPredictor(model_name="kronos-small")
```

---

#### Methods

##### `predict_from_dataframe(df: pd.DataFrame, horizon: int = 10) -> PredictionResult`

Predict future prices from an OHLCV DataFrame.

**Parameters**:

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `df` | pd.DataFrame | ✓ | Historical data with columns: `open`, `high`, `low`, `close`, `volume` |
| `horizon` | int | ✗ | Number of days to predict ahead (default: 10) |

**Returns**:

- `PredictionResult`: Result object with attributes:

| Attribute | Type | Description |
|-----------|------|-------------|
| `.signal` | str | Trading signal: `"BUY"`, `"SELL"`, `"HOLD"` |
| `.confidence` | float | Confidence score (0~1) |
| `.expected_return` | float | Expected return (e.g., 0.05 means 5%) |
| `.predictions` | List[dict] | Daily predictions;<br>`step`: day number (1,2,...);<br>`price`: predicted price;<br>`lower_bound`, `upper_bound`: 95% confidence interval |
| `.metadata` | dict | Metadata including:<br>`current_price`, `model_name`, `input_length`, `timestamp` |

**Example**:

```python
result = predictor.predict_from_dataframe(df, horizon=5)
print(f"Signal: {result.signal}")
print(f"Expected Return: {result.expected_return:.2%}")

for p in result.predictions:
    print(f"Day {p['step']}: ${p['price']:.2f}")
```

---

##### `predict_from_file(filepath: str, horizon: int = 10) -> PredictionResult`

Load data from CSV and predict.

```python
result = predictor.predict_from_file("data/AAPL.csv", horizon=10)
```

---

### `BatchAnalyzer`

Batch multi-asset analyzer.

#### Constructor

```python
from kronos_financial_analyzer.prediction.predictor import BatchAnalyzer

analyzer = BatchAnalyzer(
    model_name: str = "kronos-small"
)
```

---

#### Methods

##### `analyze(symbols, analysis_type, start_date, end_date) -> dict`

Analyze multiple assets in batch.

**Parameters**:

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `symbols` | List[str] | ✓ | Asset symbols, e.g. `["AAPL", "GOOGL"]` |
| `analysis_type` | str | ✗ | Type: `"volatility"`, `"performance"`, `"correlation"`, `"all"` |
| `start_date` | str | ✗ | Start date (YYYY-MM-DD), default 1 year ago |
| `end_date` | str | ✗ | End date, default today |
| `model_name` | str | ✗ | Override model variant |

**Returns**:

dict structure:

```python
{
    "results": [
        {
            "symbol": "AAPL",
            "current_price": 178.52,
            "expected_return": 0.0247,
            "signal": "BUY",
            "confidence": 0.732,
            "annualized_volatility": 0.28,
            "risk_level": "MEDIUM",
            "backtest_sharpe": 1.45,
        },
        ...
    ],
    "correlation_matrix": {  # if analysis_type includes correlation and more than 1 asset
        "AAPL": {"AAPL": 1.0, "GOOGL": 0.72},
        "GOOGL": {"AAPL": 0.72, "GOOGL": 1.0},
    }
}
```

**Example**:

```python
analyzer = BatchAnalyzer()

# volatility analysis
result = analyzer.analyze(
    symbols=["AAPL", "GOOGL", "MSFT", "TSLA"],
    analysis_type="volatility",
)

# print sorted results
for r in result["results"]:
    print(f"{r['symbol']}: {r['annualized_volatility']:.2%}")

# view correlation
if "correlation_matrix" in result:
    print(result["correlation_matrix"])
```

---

### `Backtester`

Strategy backtesting engine.

#### Constructor

```python
from kronos_financial_analyzer.prediction.backtest import Backtester

backtester = Backtester(
    initial_capital: float = 10000.0,
    commission: float = 0.001,      # 0.1% fee
    slippage: float = 0.0005,       # 0.05% slippage
    allow_short: bool = False,
)
```

---

#### Methods

##### `run(...) -> dict`

Execute backtest.

**Parameters**:

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `symbol` | str | ✓ | Asset symbol |
| `predictions` | List[dict] \| dict | ✓ | Prediction result (from predictor) |
| `historical_data` | pd.DataFrame | ✓ | Historical data with `close` column |
| `strategy` | str | ✗ | Strategy: `"simple_follow"`, `"threshold"`, `"position_control"` |
| `threshold` | float | ✗ | Threshold for `threshold` strategy (default 0.02) |
| `position_size` | float | ✗ | Position size factor for `position_control` |

**Returns**:

dict structure:

```python
{
    "symbol": "AAPL",
    "strategy": "simple_follow",
    "initial_capital": 10000.0,
    "final_equity": 12450.32,
    "total_return": 0.245,
    "annualized_return": 0.18,
    "metrics": {
        "sharpe_ratio": 1.85,
        "max_drawdown": 0.12,
        "win_rate": 0.65,
        "total_trades": 24,
        "avg_holding_days": 3.2,
        "profit_factor": 1.92,
    },
    "equity_curve": [
        {"timestamp": "2024-01-01", "equity": 10000.0, "position": 0},
        {"timestamp": "2024-01-02", "equity": 10120.0, "position": 1},
        ...
    ],
    "trades": [
        {
            "entry_date": "2024-01-02",
            "exit_date": "2024-01-05",
            "type": "LONG",
            "entry_price": 178.5,
            "exit_price": 184.2,
            "pnl": 572.0,
            "pnl_pct": 0.032,
        },
        ...
    ]
}
```

**Example**:

```python
backtester = Backtester(initial_capital=10000, commission=0.001)

result = backtester.run(
    symbol="AAPL",
    predictions=prediction_result.to_dict(),
    historical_data=historical_df,
    strategy="threshold",
    threshold=0.03,
)

print(f"Total Return: {result['total_return']:.2%}")
print(f"Sharpe: {result['metrics']['sharpe_ratio']:.2f}")
print(f"Trades: {result['metrics']['total_trades']}")
```

---

### `ReportGenerator`

HTML report generator.

#### Constructor

```python
from kronos_financial_analyzer.visualization.dashboard import DashboardGenerator

gen = ReportGenerator(
    format: str = "html",
    include_charts: bool = True,
    include_metrics: bool = True,
    theme: str = "light",
)
```

---

#### Methods

##### `create(symbol, prediction_result, historical_df, output_path=None) -> Path`

Generate full report.

**Parameters**:

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `symbol` | str | ✗ | Asset symbol |
| `prediction_result` | PredictionResult \| dict | ✓ | Prediction output |
| `backtest_results` | dict \| None | ✗ | Backtest result (optional) |
| `historical_df` | pd.DataFrame | ✓ | Historical OHLCV data |
| `output_path` | str \| Path \| None | ✗ | Output file path (auto-generated if None) |

**Returns**:

- `Path`: Generated report file path

**Example**:

```python
gen = ReportGenerator()

report_path = gen.create(
    symbol="BTC/USDT",
    prediction_result=result.to_dict(),
    historical_df=df,
    backtest_result=backtest_result,
)

print(f"Report saved: {report_path}")
# Open in browser
```

---

## 📦 Utility Classes

### `TechnicalIndicators`

Technical indicator calculations.

```python
from kronos_financial_analyzer.data.indicators import TechnicalIndicators

df_with_indicators = TechnicalIndicators.calculate_all_common(df)

# Or individual
df["SMA_20"] = TechnicalIndicators.sma(df["close"], period=20)
df["RSI_14"] = TechnicalIndicators.rsi(df["close"], period=14)
```

**Supported indicators**:

- **Trend**: SMA, EMA, WMA, TEMA, DEMA
- **Oscillators**: RSI, CCI, Williams %R, Stochastic
- **Momentum**: MACD, ROC, ADX, Aroon
- **Volatility**: ATR, Bollinger Bands, Keltner Channel
- **Volume**: OBV, Volume Profile, VWAP
- **Others**: Support/Resistance, Fibonacci (30+ total)

---

### `ModelRegistry`

Multi-model registration and ensemble.

```python
from kronos_financial_analyzer.models.registry import ModelRegistry
from kronos_financial_analyzer.prediction.ensemble import KronosEnsemble

registry = ModelRegistry()
registry.register("kronos-small", KronosModel("kronos-small"), weight=0.6)
registry.register("kronos-mini", KronosModel("kronos-mini"), weight=0.4)

ensemble = KronosEnsemble(registry)
result = ensemble.predict(df, horizon=10)
```

---

## 🔧 Configuration

### `Config` class

Central configuration manager.

```python
from kronos_financial_analyzer.config import Config, DEFAULT_CONFIG

# Load merged config (file > env > defaults)
config = Config.load()

# Access
print(config.model.name)        # "kronos-small"
print(config.data.default_source)  # "yfinance"

# Modify at runtime
config.model.name = "kronos-mini"
config.data.cache_dir = "./my_cache"

# Export
config_dict = config.to_dict()
```

**Priority order**:

1. `~/.config/kronos-analyzer/config.yaml`
2. Environment variables `KRONOS_*`
3. `DEFAULT_CONFIG`

---

## 🚨 Exceptions

| Exception | Meaning | Trigger |
|-----------|---------|---------|
| `DataFetchError` | Data retrieval failed | Network error, API limit, symbol invalid |
| `ModelNotFoundError` | Model not available | Wrong name, HF not reachable |
| `InvalidDataError` | Invalid DataFrame | Missing OHLCV columns, empty |
| `ConfigurationError` | Config error | Type mismatch, parse failure |
| `PredictionError` | Prediction failed | Model inference error, OOM |

**Example**:

```python
try:
    result = predictor.predict_from_dataframe(df)
except DataFetchError as e:
    print(f"Data error: {e}")
except ModelNotFoundError:
    print("Check model_name parameter")
except PredictionError as e:
    print(f"Prediction failed: {e}")
```

---

## 🎯 Type Aliases

```python
# prediction/predictor.py
PredictionDict = Dict[str, Any]
DataFrame = pd.DataFrame
Signal = Literal["BUY", "SELL", "HOLD"]
```

---

## 📊 Result Structures

### `PredictionResult`

```python
{
    "signal": "BUY",
    "confidence": 0.732,
    "expected_return": 0.0247,
    "predictions": [
        {"step": 1, "price": 180.23, "lower_bound": 179.12, "upper_bound": 181.34},
        {"step": 2, "price": 181.56, ...},
    ],
    "metadata": {
        "current_price": 178.52,
        "model_name": "kronos-small",
        "input_length": 512,
        "timestamp": "2025-04-04T14:30:00",
    }
}
```

### `BacktestResult`

```python
{
    "symbol": "AAPL",
    "strategy": "simple_follow",
    "initial_capital": 10000.0,
    "final_equity": 12450.32,
    "total_return": 0.245,
    "annualized_return": 0.18,
    "metrics": {
        "sharpe_ratio": 1.85,
        "max_drawdown": 0.12,
        "win_rate": 0.65,
        "total_trades": 24,
        "avg_holding_days": 3.2,
        "profit_factor": 1.92,
    },
    "equity_curve": [...],
    "trades": [...]
}
```

---

## 🔗 End-to-End Example

```python
from kronos_financial_analyzer import (
    DataFetcher, FinancialPredictor,
    Backtester, ReportGenerator,
    Config
)

# 1. Config
config = Config.load()
print(f"Model: {config.model.name}")

# 2. Fetch data
fetcher = DataFetcher(cache_dir=config.data.cache_dir)
df = fetcher.fetch_ohlcv("AAPL", start="2024-01-01")

# 3. Predict
predictor = FinancialPredictor(model_name=config.model.name)
result = predictor.predict_from_dataframe(df, horizon=10)

# 4. Backtest
backtester = Backtester(initial_capital=10000)
bt_result = backtester.run(
    symbol="AAPL",
    predictions=result.to_dict(),
    historical_data=df.iloc[:-10],
    strategy="threshold",
    threshold=0.02,
)

# 5. Report
gen = ReportGenerator(theme="light")
report_path = gen.create(
    symbol="AAPL",
    prediction_result=result.to_dict(),
    historical_df=df,
    backtest_result=bt_result,
    output_path="./reports/AAPL_final.html"
)

print(f"✅ Report: {report_path}")
```

---

## 📖 Further Reading

- [Configuration](configuration.md) – All configuration options
- Back to [Home](../index.md)

---

**Back**: [Home](../index.md)
