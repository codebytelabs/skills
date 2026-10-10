# ⚙️ Configuration

Complete configuration reference for Kronos Financial Analyzer.

---

## 📁 Config File

Location: `~/.config/kronos-analyzer/config.yaml` (or `./config.yaml`)

If not found, defaults are used.

### Structure

```yaml
data:
  default_source: "yfinance"    # or "ccxt", "akshare"
  cache_dir: "./data_cache"     # cache location
  cache_ttl: 86400              # seconds (1 day)
  retry_attempts: 3
  timeout: 30

model:
  name: "kronos-small"          # kronos-mini/small/base
  model_dir: "./kronos-model"   # where weights are stored
  device: "auto"                # auto/cuda/cpu/mps
  context_length: 90            # max sequence length
  batch_size: 1
  use_fp16: false               # half-precision (GPU only)

prediction:
  horizon: 5                    # default prediction days
  temperature: 1.0              # sampling temperature (>0)
  top_k: 50                     # top-k sampling (0=disabled)
  top_p: 0.9                    # nucleus sampling (1=disabled)
  use_indicators: true          # compute TA indicators
  indicator_list: []            # empty = all indicators

backtest:
  commission: 0.001             # 0.1%
  slippage: 0.0005              # 0.05%
  initial_capital: 10000.0
  allow_short: false
  position_size: 1.0            # 100% of capital

logging:
  level: "INFO"                 # DEBUG/INFO/WARNING/ERROR
  format: "%(asctime)s - %(name)s - %(level)s - %(message)s"
  file: null                    # path to log file
```

---

## 🔧 Environment Variables

Prefix: `KRONOS_`

| Variable | Description | Example |
|----------|-------------|---------|
| `KRONOS_MODEL` | Override model name | `KRONOS_MODEL=kronos-base` |
| `KRONOS_DEVICE` | Default device | `KRONOS_DEVICE=cuda` |
| `KRONOS_CACHE_DIR` | Cache location | `KRONOS_CACHE_DIR=./.cache` |
| `KRONOS_DATA_SOURCE` | Data source | `KRONOS_DATA_SOURCE=ccxt` |
| `KRONOS_LOG_LEVEL` | Logging level | `KRONOS_LOG_LEVEL=DEBUG` |

Environment variables take precedence over config file.

---

## 🎛️ Component Settings

### DataFetcher

Fields in `data` section:

```yaml
data:
  default_source: "yfinance"  # Data source backend
  cache_dir: "./data_cache"   # Where to cache downloaded data
  cache_ttl: 86400            # Cache TTL in seconds (default 1 day)
  retry_attempts: 3           # Number of retries on failure
  timeout: 30                 # HTTP request timeout seconds
  user_agent: null            # Custom User-Agent header (optional)
  proxies: null               # Dict of proxies for requests
```

**Supported sources**:

| Source | Install | Description |
|--------|---------|-------------|
| `yfinance` | built-in | Yahoo Finance (stocks, ETFs, crypto, ~15min delay) |
| `ccxt` | `pip install ccxt` | Crypto exchanges (Binance, OKX, Coinbase, etc.) |
| `akshare` | `pip install akshare` | Chinese A-shares, futures, forex |
| `alpha_vantage` | `pip install alpha_vantage` | (WIP) |

---

### PredictionConfig

Fields in `prediction`:

| Option | Default | Description |
|--------|---------|-------------|
| `horizon` | `5` | Default prediction horizon in days |
| `temperature` | `1.0` | Sampling temperature: higher → more random, lower → more deterministic |
| `top_k` | `50` | Keep top K tokens (0=disabled) |
| `top_p` | `0.9` | Cumulative probability cutoff for nucleus sampling (1=disabled) |
| `use_indicators` | `true` | Whether to compute technical indicators before prediction |
| `indicator_list` | `[]` | List of indicators to compute, empty = all supported |
| `require_volume` | `true` | Require volume column; fallback to synthetic if missing |

**Note**: The Kronos model expects tokenized price sequences. The feature encoder converts OHLCV → integer tokens via Binary Spherical Quantizer (BSQ). Current implementation uses simple normalization placeholder.

---

### BacktestingConfig

Fields in `backtest`:

```yaml
backtest:
  commission: 0.001          # Transaction fee (e.g., 0.001 = 0.1%)
  slippage: 0.0005           # Slippage per trade (0.05%)
  initial_capital: 10000.0  # Starting capital
  allow_short: false        # Allow short selling
  position_size: 1.0        # Position size fraction (1.0 = 100%)
```

**Commission model**: Fixed percentage of trade value (both entry and exit).

**Slippage**: Added to entering price; e.g., if signal says buy at $100, actual entry = $100 * (1 + slippage). Exit reduced similarly.

---

### ModelConfig

Fields in `model`:

```yaml
model:
  name: "kronos-small"       # Model variant
  model_dir: "./kronos-model" # Local weights dir (if exists)
  device: "auto"             # Device to run inference on
  context_length: 90         # Max input tokens
  batch_size: 1              # Inference batch size
  use_fp16: false            # Use float16 (GPU only, faster, slightly less precise)
  load_8bit: false           # Quantize to 8-bit (experimental, requires bitsandbytes)
  load_4bit: false           # Quantize to 4-bit (experimental)
```

**Device selection**:

- `auto`: Auto-detect, prefer GPU if available
- `cuda`: Force GPU
- `cpu`: Force CPU (slow but reliable)
- `mps`: Apple Silicon GPU

---

## 📂 Directory Structure

Expected paths (relative to project root unless absolute):

```
kronos-financial-analyzer/
├── config.yaml                # optional local config
├── kronos-model/              # model weights (~4GB)
│   ├── model.safetensors
│   └── config.json
├── data_cache/                # cached yfinance/ccxt data
│   ├── AAPL_20240101_20250401.pkl
│   └── ...
├── reports/                   # generated HTML/PDF reports
├── logs/                      # log files (if logging.file set)
└── temp/                      # temporary files
```

---

## 🧪 Example: Minimal Config

`config.yaml`:

```yaml
model:
  name: "kronos-real"
  device: "cpu"

data:
  default_source: "yfinance"
  cache_dir: "./data_cache"

prediction:
  horizon: 7
```

Minimal and effective.

---

## 🔄 Config Loading Priority

1. Local file: `config.yaml` in CWD or `~/.config/kronos-analyzer/config.yaml`
2. Environment variables `KRONOS_*`
3. Defaults in `kronos_financial_analyzer/config.py` (`DEFAULT_CONFIG`)

The `Config.load()` function merges these layers automatically.

---

## 💡 Tips

- **Reduce initial download**: Set `model.model_dir` to a shared location if you have multiple projects
- **Speed up inference**: Use GPU (`device: cuda`) and `use_fp16: true`
- **Avoid network calls**: Enable data caching `cache_ttl` large enough (e.g., 604800 for 1 week)
- **Conservative signals**: Increase `temperature`, lower `top_k` → more deterministic
- **Avoid overfitting**: Use smaller `horizon` (1-3 days) and disable technical indicators

---

## 🐛 Debugging

Enable verbose logging:

```yaml
logging:
  level: "DEBUG"
  file: "./logs/kronos.log"
```

Then reproduce issue and inspect `logs/kronos.log`.

Common errors:

| Error | Likely cause | Fix |
|-------|--------------|-----|
| `ModelNotFoundError` | Model weights missing | Ensure `kronos-model/model.safetensors` exists or set `KRONOS_MODEL_DIR` |
| `DataFetchError: 429` | Rate limit | Increase `cache_ttl`, reduce calls |
| `CUDA out of memory` | GPU memory full | Reduce `batch_size`, or set `device: cpu` |
| `InvalidDataError` | Missing OHLC columns | Check DataFrame column names exactly: `open`, `high`, `low`, `close`, `volume` |

---

## 📖 API Reference

For programmatic access:

```python
from kronos_financial_analyzer.config import Config, DEFAULT_CONFIG

# Load merged config
cfg = Config.load()

# Access
print(cfg.data.cache_dir)
print(cfg.model.name)

# Override at runtime
cfg.model.device = "cuda"
cfg.prediction.horizon = 10
```

All config dataclasses are defined in `kronos_financial_analyzer/config.py`.

---

**Questions?** Open an issue on GitHub.
