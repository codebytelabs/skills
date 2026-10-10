# 📚 API 参考

本页提供Kronos Financial Analyzer的完整API文档。

---

## 🏗️ 核心类

### `FinancialPredictor`

主预测引擎类，用于单资产时序预测。

#### 初始化

```python
from kronos_financial_analyzer.prediction.predictor import FinancialPredictor

predictor = FinancialPredictor(
    model_name: str = "kronos-small",  # 模型选择
    device: str = "auto",               # 运行设备
    cache_dir: Optional[str] = None,   # 缓存目录
    config: Optional[Config] = None,   # 配置对象
)
```

**参数**:

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `model_name` | str | `"kronos-small"` | 模型名称: `kronos-mini` \| `kronos-small` \| `kronos-base` |
| `device` | str | `"auto"` | 运行设备: `auto` \| `cuda` \| `cpu` |
| `cache_dir` | str \| None | None | 模型缓存目录 (默认 `~/.cache/kronos_models`) |
| `config` | Config \| None | None | 配置对象 (会自动加载默认配置) |

**示例**:

```python
predictor = FinancialPredictor(model_name="kronos-small")
```

---

#### 方法

##### `predict_from_dataframe(df: pd.DataFrame, horizon: int = 10) -> PredictionResult`

从OHLCV DataFrame预测未来价格。

**参数**:

| 参数 | 类型 | 必需 | 说明 |
|------|------|------|------|
| `df` | pd.DataFrame | ✓ | 历史数据，必须包含 `open`, `high`, `low`, `close`, `volume` 列 |
| `horizon` | int | ✗ | 预测未来天数 (默认: 10) |

**返回**:

- `PredictionResult`: 预测结果对象

**`PredictionResult` 属性**:

| 属性 | 类型 | 说明 |
|------|------|------|
| `.signal` | str | 交易信号: `"BUY"`, `"SELL"`, `"HOLD"` |
| `.confidence` | float | 置信度 (0~1) |
| `.expected_return` | float | 预期收益率 (例如 0.05 表示 5%) |
| `.predictions` | List[dict] | 每日预测序列，每项包含:<br>`step`: 天数 (1,2,...)<br>`price`: 预测价格<br>`lower_bound`, `upper_bound`: 95%置信区间 |
| `.metadata` | dict | 元数据，包含:<br>`current_price`: 当前价格<br>`model_name`: 使用的模型<br>`input_length`: 输入序列长度<br>`timestamp`: 预测时间 |

**示例**:

```python
result = predictor.predict_from_dataframe(df, horizon=5)
print(f"信号: {result.signal}")
print(f"预期收益: {result.expected_return:.2%}")

for p in result.predictions:
    print(f"Day {p['step']}: ${p['price']:.2f}")
```

---

##### `predict_from_file(filepath: str, horizon: int = 10) -> PredictionResult`

从CSV文件加载数据并预测。

```python
result = predictor.predict_from_file("data/AAPL.csv", horizon=10)
```

---

### `BatchAnalyzer`

批量资产分析器，支持多资产同时分析。

#### 初始化

```python
from kronos_financial_analyzer.prediction.predictor import BatchAnalyzer

analyzer = BatchAnalyzer(
    model_name: str = "kronos-small"
)
```

---

#### 方法

##### `analyze(symbols, analysis_type, start_date, end_date) -> dict`

批量分析多个资产。

**参数**:

| 参数 | 类型 | 必需 | 说明 |
|------|------|------|------|
| `symbols` | List[str] | ✓ | 资产代码列表，如 `["AAPL", "GOOGL"]` |
| `analysis_type` | str | ✗ | 分析类型: `"volatility"`, `"performance"`, `"correlation"`, `"all"` |
| `start_date` | str | ✗ | 开始日期 (YYYY-MM-DD)，默认1年前 |
| `end_date` | str | ✗ | 结束日期，默认今天 |
| `model_name` | str | ✗ | 模型名称（覆盖初始化时的设置） |

**返回**:

dict，结构:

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
    "correlation_matrix": {  # 仅当analysis_type包含"correlation"且assets>1时
        "AAPL": {"AAPL": 1.0, "GOOGL": 0.72},
        "GOOGL": {"AAPL": 0.72, "GOOGL": 1.0},
    }
}
```

**示例**:

```python
analyzer = BatchAnalyzer()

# 分析波动率
result = analyzer.analyze(
    symbols=["AAPL", "GOOGL", "MSFT", "TSLA"],
    analysis_type="volatility",
)

# 打印排序结果
for r in result["results"]:
    print(f"{r['symbol']}: {r['annualized_volatility']:.2%}")

# 查看相关性
if "correlation_matrix" in result:
    print(result["correlation_matrix"])
```

---

### `Backtester`

策略回测引擎。

#### 初始化

```python
from kronos_financial_analyzer.prediction.backtest import Backtester

backtester = Backtester(
    initial_capital: float = 10000.0,    # 初始资金
    commission: float = 0.001,          # 手续费率 (0.1%)
    slippage: float = 0.0005,           # 滑点 (0.05%)
    allow_short: bool = False,          # 是否允许做空
)
```

---

#### 方法

##### `run(...) -> dict`

执行回测。

**参数**:

| 参数 | 类型 | 必需 | 说明 |
|------|------|------|------|
| `symbol` | str | ✓ | 标的代码 |
| `predictions` | List[dict] \| dict | ✓ | 预测结果 (来自 `predictor`) |
| `historical_data` | pd.DataFrame | ✓ | 历史数据，包含 `close` 列 |
| `strategy` | str | ✗ | 策略名称: `"simple_follow"`, `"threshold"`, `"position_control"` |
| `threshold` | float | ✗ | threshold策略的阈值 (默认 0.02) |
| `position_size` | float | ✗ | position_control策略的仓位系数 |

**返回**:

dict，结构:

```python
{
    "symbol": "AAPL",
    "strategy": "simple_follow",
    "initial_capital": 10000.0,
    "final_equity": 12450.32,
    "total_return": 0.245,               # 总收益
    "annualized_return": 0.18,          # 年化收益
    "metrics": {
        "sharpe_ratio": 1.85,
        "max_drawdown": 0.12,
        "win_rate": 0.65,
        "total_trades": 24,
        "avg_holding_days": 3.2,
        "profit_factor": 1.92,
    },
    "equity_curve": [   # 权益曲线
        {"timestamp": "2024-01-01", "equity": 10000.0, "position": 0},
        {"timestamp": "2024-01-02", "equity": 10120.0, "position": 1},
        ...
    ],
    "trades": [  # 交易记录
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

**示例**:

```python
backtester = Backtester(initial_capital=10000, commission=0.001)

result = backtester.run(
    symbol="AAPL",
    predictions=prediction_result.to_dict(),
    historical_data=historical_df,
    strategy="threshold",
    threshold=0.03,
)

print(f"总收益: {result['total_return']:.2%}")
print(f"夏普比率: {result['metrics']['sharpe_ratio']:.2f}")
print(f"交易次数: {result['metrics']['total_trades']}")
```

---

### `ReportGenerator`

HTML报告生成器。

#### 初始化

```python
from kronos_financial_analyzer.visualization.dashboard import DashboardGenerator

gen = ReportGenerator(
    format: str = "html",           # 输出格式
    include_charts: bool = True,    # 是否包含图表
    include_metrics: bool = True,   # 是否包含指标表
    theme: str = "light",           # 主题: light/dark
)
```

---

#### 方法

##### `create(symbol, prediction_result, historical_df, output_path=None) -> Path`

生成完整报告。

**参数**:

| 参数 | 类型 | 必需 | 说明 |
|------|------|------|------|
| `symbol` | str | ✗ | 标的代码 |
| `prediction_result` | PredictionResult \| dict | ✓ | 预测结果 |
| `backtest_results` | dict \| None | ✗ | 回测结果 (可选) |
| `historical_df` | pd.DataFrame | ✓ | 历史数据 |
| `output_path` | str \| Path \| None | ✗ | 输出路径 (自动生成如 `reports/AAPL_20250404.html`) |

**返回**:

- `Path`: 生成的报告文件路径

**示例**:

```python
gen = ReportGenerator()

report_path = gen.create(
    symbol="BTC/USDT",
    prediction_result=result.to_dict(),
    historical_df=df,
    backtest_result=backtest_result,
)

print(f"报告已保存: {report_path}")
# 可用浏览器打开查看
```

---

## 📦 辅助类

### `TechnicalIndicators`

技术指标计算工具类。

```python
from kronos_financial_analyzer.data.indicators import TechnicalIndicators

df_with_indicators = TechnicalIndicators.calculate_all_common(df)

# 或单独使用某个指标
df["SMA_20"] = TechnicalIndicators.sma(df["close"], period=20)
df["RSI_14"] = TechnicalIndicators.rsi(df["close"], period=14)
```

**支持指标列表**:

- **趋势**: SMA, EMA, WMA, TEMA, DEMA
- **震荡**: RSI, CCI, Williams %R, Stochastic
- **动量**: MACD, ROC, ADX, Aroon
- **波动**: ATR, Bollinger Bands, Keltner Channel
- **成交量**: OBV, Volume Profile, VWAP
- **其他**: 支撑阻力、斐波那契等 (共30+)

---

### `ModelRegistry`

多模型注册与集成。

```python
from kronos_financial_analyzer.models.registry import ModelRegistry
from kronos_financial_analyzer.prediction.ensemble import KronosEnsemble

# 注册多个模型
registry = ModelRegistry()
registry.register("kronos-small", KronosModel("kronos-small"), weight=0.6)
registry.register("kronos-mini", KronosModel("kronos-mini"), weight=0.4)

# 创建集成器
ensemble = KronosEnsemble(registry)

# 预测
result = ensemble.predict(df, horizon=10)
```

---

## 🔧 配置相关

### `Config` 类

配置管理。

```python
from kronos_financial_analyzer.config import Config, DEFAULT_CONFIG

# 加载配置 (优先级: 文件 > 环境变量 > DEFAULT_CONFIG)
config = Config.load()

# 访问配置项
model_name = config.model.name               # "kronos-small"
data_source = config.data.default_source    # "yfinance"
cache_dir = Path(config.model.cache_dir)    # Path对象

# 转为字典
config_dict = config.to_dict()

# 覆盖特定值
config.model.name = "kronos-mini"
config.data.cache_dir = "./my_cache"
```

**配置优先级**:
1. `~/.config/kronos-analyzer/config.yaml` (如果存在)
2. 环境变量 `KRONOS_*` (如 `KRONOS_MODEL=kronos-base`)
3. 默认配置 `DEFAULT_CONFIG`

---

## 🚨 异常类

| 异常类 | 说明 | 触发条件 |
|--------|------|----------|
| `DataFetchError` | 数据获取失败 | 网络错误、API限制、symbol不存在 |
| `ModelNotFoundError` | 模型未找到 | 模型名称错误或HuggingFace不可用 |
| `InvalidDataError` | 数据格式无效 | OHLCV缺失、空数据 |
| `ConfigurationError` | 配置错误 | 配置项类型错误、无法解析 |
| `PredictionError` | 预测过程出错 | 模型推理失败、内存不足 |

**捕获示例**:

```python
try:
    result = predictor.predict_from_dataframe(df)
except DataFetchError as e:
    print(f"获取数据失败: {e}")
except ModelNotFoundError:
    print("模型未找到，请检查model_name参数")
except PredictionError as e:
    print(f"预测失败: {e}")
```

---

## 🎯 类型别名

为方便阅读，定义了以下类型别名:

```python
# prediction/predictor.py
PredictionDict = Dict[str, Any]
DataFrame = pd.DataFrame
Signal = Literal["BUY", "SELL", "HOLD"]
```

---

## 📊 返回结构汇总

### `PredictionResult`

```python
{
    "signal": "BUY",
    "confidence": 0.732,
    "expected_return": 0.0247,
    "predictions": [
        {"step": 1, "price": 180.23, "lower_bound": 179.12, "upper_bound": 181.34},
        {"step": 2, "price": 181.56, ...},
        ...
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

## 🔗 联调示例

### 完整的工作流

```python
from kronos_financial_analyzer import (
    DataFetcher, FinancialPredictor,
    Backtester, ReportGenerator,
    Config
)

# 1. 加载配置
config = Config.load()
print(f"使用模型: {config.model.name}")

# 2. 获取数据
fetcher = DataFetcher(cache_dir=config.data.cache_dir)
df = fetcher.fetch_ohlcv("AAPL", start="2024-01-01")

# 3. 预测
predictor = FinancialPredictor(model_name=config.model.name)
result = predictor.predict_from_dataframe(df, horizon=10)

# 4. 回测 (使用历史数据的前N天)
backtester = Backtester(initial_capital=10000)
bt_result = backtester.run(
    symbol="AAPL",
    predictions=result.to_dict(),
    historical_data=df.iloc[:-10],
    strategy="threshold",
    threshold=0.02,
)

# 5. 生成报告
gen = ReportGenerator(theme="light")
report_path = gen.create(
    symbol="AAPL",
    prediction_result=result.to_dict(),
    historical_df=df,
    backtest_result=bt_result,
    output_path="./reports/AAPL_final.html"
)

print(f"✅ 报告已生成: {report_path}")
```

---

## 📖 更多阅读

- [配置参考](configuration.md) - 所有配置选项详解
- 返回 [首页](../index.md)

---

**返回**: [首页](../index.md)
