# Kronos Financial Analyzer

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub Stars](https://img.shields.io/github/stars/shiyu-coder/Kronos)](https://github.com/shiyu-coder/Kronos)
[![Documentation](https://img.shields.io/badge/Documentation-live-blue.svg)](https://junshunG.github.io/kronos-financial-analyzer/)

[**🇨🇳 中文**](README.md) • [**🇺🇸 English**](README_en.md)

基于 **Kronos 金融基础模型** 的OpenClaw Skill，提供专业的金融时序预测、回测和分析能力。支持美股、加密货币、A股等多类资产。

## ✨ 核心功能

- 🔮 **时序预测**: 使用Kronos模型预测股票、加密货币、ETF等资产未来价格
- 📊 **多资产分析**: 批量对比分析多个资产的波动率、相关性、预期收益
- 🔄 **策略回测**: 基于预测信号执行策略回测，评估夏普比率、最大回撤等指标
- 📈 **可视化报告**: 自动生成包含交互式图表的HTML分析报告
- 🤖 **多模型集成**: 支持多个Kronos模型（mini/small/base）的集成预测

## 🚀 快速开始

### 安装依赖

```bash
pip install torch>=2.0.0 pandas>=2.0.0 transformers>=4.35.0 einops>=0.7.0
pip install yfinance ccxt plotly kaleido  # 数据源和可视化
pip install akshare  # A股支持（可选）
```

### ⚠️ 重要说明

#### 模型接入
本仓库引用 `NeoQuasar/Kronos-*` 预训练模型以进行金融时序预测。由于这些模型尚未公开发布，默认情况下系统会自动回退到 `SimplePredictor`——一个基于历史统计的模拟预测器。

**这意味着：**
- **开箱即用**：无需额外下载模型文件，`pip install -e .` 后立刻可以使用
- **功能完整**：预测、回测、可视化全部可用
- **真实模型已发布**：官方 Kronos 模型已开源在 HuggingFace，可直接下载使用

#### 加载真实 Kronos 模型

官方 Kronos 模型已经发布在 HuggingFace Hub：

| 模型 | 参数量 | Tokenizer | 路径 (HuggingFace) |
|------|--------|-----------|-------------------|
| `kronos-mini` | 4.1M | `Kronos-Tokenizer-2k` | `NeoQuasar/Kronos-mini` |
| `kronos-small` | 24.7M | `Kronos-Tokenizer-base` | `NeoQuasar/Kronos-small` |
| `kronos-base` | 102.3M | `Kronos-Tokenizer-base` | `NeoQuasar/Kronos-base` |

**自动加载（推荐）**：
1. 确保 HF_HOME 环境变量指向有网络缓存的目录
2. 修改 `config.yaml`：
```yaml
model:
  name: "kronos-small"  # 或 kronos-mini/kronos-base
```
3. 无需修改代码，`PredictionEngine` 会自动从 HuggingFace 下载并加载模型权重

**手动指定路径**：
```python
from kronos_financial_analyzer.prediction.engine import PredictionEngine

engine = PredictionEngine(
    model_path="NeoQuasar/Kronos-small",
    tokenizer_path="NeoQuasar/Kronos-Tokenizer-base"
)
```
首次运行会自动下载模型（~100MB），后续会缓存到本地。

#### 数据实时性
默认数据源为 Yahoo Finance (`yfinance`)：
- **美股/ETF**：实时数据约 **15分钟延迟**（免费API标准）
- **加密货币**：通过 `-USD` 后缀（如 `ETH-USD`, `BTC-USD`），同样存在延时
- **A股**：可选安装 `akshare`，支持中国股市（部分日结）

**如需更高频率/实时数据：**
- 接入券商或交易所API（如 CCXT 支持的币安、OKX、Coinbase 等） → 修改 `fetcher.fetch_ohlcv` 并安装对应库
- 使用 WebSocket 订阅 → 需要自定义数据源类（继承 `BaseDataSource`）

### 基础用法

```python
from kronos_financial_analyzer import load_predictor, DataFetcher, KronosPlotter

# 1. 获取数据
fetcher = DataFetcher()
df = fetcher.fetch_ohlcv("AAPL", start="2024-01-01", end="2025-04-04")

# 2. 加载预测器（自动回退到 SimplePredictor）
predictor = load_predictor("kronos-small")

# 3. 预测
result = predictor.predict_from_dataframe(df, horizon=5)

print(f"信号: {result.signal}")
print(f"预期收益: {result.expected_return:.2%}")
print(f"置信度: {result.confidence:.2%}")

# 4. 可视化
plotter = KronosPlotter()
fig = plotter.plot_forecast(
    historical_df=df,
    predictions=result.predictions,
    title="5-Day Forecast",
    show_indicators=True
)
fig.write_html("AAPL_forecast.html")  # 交互式HTML报告
fig.show()
```

## 📦 组件说明

| 模块 | 功能 | 主要类 |
|------|------|--------|
| `models/` | 模型封装 | `KronosModel`, `KronosTokenizerWrapper` |
| `data/` | 数据获取与处理 | `DataFetcher`, `DataPreprocessor`, `TechnicalIndicators` |
| `prediction/` | 预测与回测 | `FinancialPredictor`, `Backtester`, `KronosEnsemble`, `PredictionEngine` |
| `visualization/` | 可视化 | `KronosPlotter`, `DashboardGenerator` |
| `utils/` | 工具函数 | `metrics`, `time` |

### 📡 数据源说明

`DataFetcher` 支持多种数据源，自动选择：

| 数据源 | 支持市场 | Symbol 示例 | 配置需求 |
|--------|----------|-------------|----------|
| `yfinance` | 美股/ETF/加密货币 | AAPL, BTC/USDT, TSLA | 无需配置（默认） |
| `ccxt` | 加密货币（交易所） | BTC/USDT, ETH/USDT | 暂默认使用 yfinance，可扩展 |
| `akshare` | A股/中国指数 | 000001, 600519, 贵州茅台 | 需 `pip install akshare` |

**DataFetcher 初始化简化**（v0.3.0+）：
```python
# 旧版（需要多个ccxt参数）
# DataFetcher(ccxt_exchange="binance", ccxt_api_key=..., ccxt_api_secret=...)

# 新版（自动从配置读取，无需参数）
fetcher = DataFetcher()  # 直接使用，默认 yfinance + 缓存
```

缓存位置：`~/.cache/kronos_data/`，默认1天过期。可通过配置调整：
```python
from kronos_financial_analyzer import load_config
cfg = load_config()
fetcher = DataFetcher(
    cache_dir=cfg.data.cache_dir,
    cache_expiry_days=cfg.data.cache_expiry_days,
)
```

### 🤖 Kronos 模型说明

#### ✅ 官方模型已集成（v0.3.0）

**本仓库默认使用官方 Kronos 模型**（`kronos-small`，24.7M 参数），无需人为干预。

- 首次运行会自动从 HuggingFace Hub 下载预训练权重（约 65MB）
- 缓存目录：`~/.cache/kronos_models/`
- 如果自动下载失败，会自动回退到 `SimplePredictor`（模拟器），保证功能可用

**当前默认行为**：
```python
from kronos_financial_analyzer import PredictionEngine

engine = PredictionEngine()  # 默认使用 kronos-small（真实模型）
result = engine.predict("AAPL", horizon=5)               # 美股
# result = engine.predict("BTC/USDT", horizon=5)        # 加密货币
# result = engine.predict("600519", horizon=5)         # A股（需 akshare）
print(result["signal"], result["expected_return"], result["confidence"])
```

**后备方案**（当真实模型无法加载时）：
```python
from kronos_financial_analyzer.predictor import SimplePredictor

predictor = SimplePredictor()  # 基于GBM的模拟器
result = predictor.predict_from_dataframe(df, horizon=5)
```

**SimplePredictor 工作原理**（备用）：
1. 计算历史价格序列的均值和波动率
2. 使用几何布朗运动（GBM）模拟未来价格路径
3. 置信区间基于波动率随时间扩散的计算
4. 交易信号基于预期收益阈值（默认2%）

**置信度计算**：
- 通过100次蒙特卡洛采样，计算终点价格的离散程度
- 置信度 = 1 / (1 + 相对标准差 × 10)
- 波动越大，置信度越低

#### 使用真实 Kronos 模型

官方 Kronos 模型已发布在 HuggingFace Hub。`PredictionEngine` 默认尝试加载 `kronos-small`（除非下载失败会回退到模拟器）。

**配置模型版本**（可选）：
修改 `config.yaml`：
```yaml
model:
  name: "kronos-mini"   # 或 kronos-small/kronos-base
  cache_dir: "~/.cache/kronos_models"
```

**手动指定模型路径**：
```python
from kronos_financial_analyzer.prediction.kronos_real import KronosRealPredictor

predictor = KronosRealPredictor(model_dir="/path/to/kronos-model")
result = predictor.predict_from_dataframe(df, horizon=5)
```

**模型文件结构**：
```
kronos-model/
├── config.json           # 模型配置（hidden_size, num_layers, vocab_size...）
├── model.safetensors     # 权重文件（~100-500MB）
└── tokenizer/            # 可选：自定义tokenizer
```

#### Kronos 架构简介（来自论文）

- **Binary Spherical Quantizer (BSQ)**：将连续价格映射到离散token空间
  - Coarse token (`s1`)：5 bits，表示价格范围
  - Fine token (`s2`)：5 bits，表示区间内位置
  - 合并：`token = (s1 << 5) | s2`，共1024个token

- **Transformer Decoder**：
  - RMSNorm + SwiGLU 激活
  - Rotary Position Embeddings (RoPE)
  - 自回归生成未来token序列

- **双阶段预测头**：
  - Stage 1：粗粒度预测（`s1`序列）
  - Stage 2：细粒度预测（`s2`序列，条件于`s1`）

详细论文：https://arxiv.org/abs/2508.02739

## 🎯 使用示例

### 示例1: 单资产预测

```python
from kronos_financial_analyzer import FinancialPredictor, ReportGenerator

predictor = FinancialPredictor()
result = predictor.predict_from_dataframe(df, horizon=5)

# 生成HTML报告
report = ReportGenerator()
report_path = report.generate(result, historical_df=df, output_path="./AAPL_report.html")
```

### 示例2: 批量分析

```python
from kronos_financial_analyzer import BatchAnalyzer

analyzer = BatchAnalyzer()
report = analyzer.analyze(
    symbols=["AAPL", "GOOGL", "MSFT", "TSLA"],
    analysis_type="volatility",
)

# 输出每个资产的年化波动率和风险等级
for r in report["results"]:
    print(f"{r['symbol']}: {r['annualized_volatility']:.2%} ({r['risk_level']})")
```

### 示例3: 策略回测

```python
from kronos_financial_analyzer import Backtester

backtester = Backtester(initial_capital=10000, commission=0.001)

result = backtester.run(
    symbol="MSFT",
    predictions=prediction_results,
    historical_data=historical_df,
    strategy="threshold",
    threshold=0.03,  # 3%阈值
)

print(f"总收益: {result['total_return']:.2%}")
print(f"夏普比率: {result['metrics']['sharpe_ratio']:.2f}")
print(f"最大回撤: {result['metrics']['max_drawdown']:.2%}")
```

## 🧩 命令行工具

项目提供了便捷的命令行脚本：

```bash
# 单资产预测
python examples/simple_predict.py --symbol AAPL --days 10 --report

# 批量分析（混合市场）
python examples/batch_analysis.py --symbols AAPL GOOGL BTC/USDT 600519 --analysis all

# 回测
python examples/backtest_demo.py --symbol MSFT --strategy threshold
```

## 📊 图表与报告

### 批量预测增强
`batch_predict` 生成两种图表输出：

1. **交互式HTML报告**（每个资产）
   - 使用 Plotly 生成
   - 包含：历史价格、预测曲线、置信区间、成交量、技术指标（RSI/MACD/SMA/布林带）
   - 文件路径：`charts/{symbol}_forecast.html`
   - 支持鼠标悬停查看详情

2. **批量对比概览图**（静态PNG）
   - 所有资产的预测线在同一图表中（多子图）
   - 包含置信区间填充
   - 文件路径：`charts/batch_YYYYMMDD_HHMMSS.png`

### Python API
```python
from kronos_financial_analyzer.prediction.engine import batch_predict

assets = [
    {"symbol": "AAPL", "days": 10},           # 美股
    {"symbol": "BTC/USDT", "days": 10},      # 加密货币
    {"symbol": "600519", "days": 10},        # A股（需 akshare）
]

results = batch_predict(None, assets, chart=True, chart_dir="charts")

# 查看单资产HTML报告
print(results["AAPL"]["html_report"])

# 批量对比PNG
print(results["batch_chart_path"])
```

## ⚙️ 配置

创建配置文件 `~/.config/kronos-analyzer/config.yaml`:

```yaml
model:
  default: "kronos-small"
  cache_dir: "~/.cache/kronos_models"

data:
  default_source: "yfinance"
  cache_dir: "~/.cache/kronos_data"
  cache_expiry_days: 1

prediction:
  default_horizon: 10
  confidence_samples: 100

trading:
  default_commission: 0.001
  default_slippage: 0.0005
  default_initial_capital: 10000
```

## 📊 支持的资产类型

| 市场 | Symbol示例 | 数据源 |
|------|------------|--------|
| 美股 | AAPL, GOOGL, MSFT | yfinance |
| ETF | SPY, QQQ, IVV | yfinance |
| 加密货币 | BTC/USDT, ETH/USDT | ccxt (Binance, OKX...) |
| A股 | 000001, 600519 | akshare |

## 🌐 模型选择

| 模型 | 参数量 | 上下文长度 | 适用场景 |
|------|--------|-----------|----------|
| `kronos-mini` | 4.1M | 2048 | 快速原型、移动端 |
| `kronos-small` | 24.7M | 512 | 通用（默认） |
| `kronos-base` | 102M | 512 | 高精度要求 |

## 📈 输出指标

预测结果包含：
- **价格预测**: 未来N天的点预测 + 95%置信区间
- **交易信号**: BUY / SELL / HOLD
- **预期收益**: 相对于当前价格的预期回报
- **置信度**: 模型的确定性评分（0-1）

回测指标包含：
- **总收益率** / **年化收益率**
- **夏普比率**
- **最大回撤**
- **胜率**
- **交易次数**

## 🎪 集成到OpenClaw

该Skill已设计为OpenClaw原生插件，可以直接在对话中使用：

```
User: 预测一下AAPL下周走势
Assistant: (自动调用FinancialPredictor)
User: 分析比特币、以太坊、Solana的波动率对比
Assistant: (自动调用BatchAnalyzer)
```

## ⚠️ 注意事项

1. **模型下载**: 首次使用会自动从HuggingFace下载Kronos模型（~100-500MB）
2. **GPU加速**: 推荐使用CUDA，否则推理可能较慢
3. **数据频率**: 支持1m, 5m, 15m, 1h, 1d等
4. **预测范围**: 建议horizon不超过context_length的10%
5. **风险提示**: 预测仅供参考，不构成投资建议

## 🔬 架构

本项目复用了Kronos的核心创新：

- **Binary Spherical Quantizer**: 连续K线 → 离散token
- **Hierarchical Embedding**: coarse + fine 分层表示
- **Transformer + RoPE**: 自回归时序建模
- **DualHead**: 两阶段预测头

详细论文: https://arxiv.org/abs/2508.02739

## 📜 License

MIT (与Kronos一致)

## 🙏 致谢

- [Kronos](https://github.com/shiyu-coder/Kronos) - 金融基础模型

---

**开发中**：本Skill目前为MVP版本，部分功能（如本地模型加载、微调）尚未完全实现。

## 🤖 作为 OpenClaw Skill 使用

本仓库可直接集成到 OpenClaw AI 助理平台，提供股票、加密货币的预测能力。

详细步骤请见 [docs/openclaw-integration.md](docs/openclaw-integration.md)。
