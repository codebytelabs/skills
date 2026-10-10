# 快速启动指南

## 🚀 5分钟快速开始

### 1. 安装依赖（2分钟）

```bash
# 克隆或进入项目目录（已经是Skill，无需安装）
cd C:\Users\lenovo\.openclaw\workspace\kronos-financial-analyzer

# 安装Python依赖
pip install -e .

# 或手动安装：
pip install torch pandas transformers einops yfinance plotly kaleido
```

### 2. 第一次运行（3分钟）

#### 方式A: 命令行直接运行

```bash
# 预测苹果股票
python examples/simple_predict.py --symbol AAPL --days 5 --report

# 批量分析多个资产
python examples/batch_analysis.py --symbols AAPL GOOGL MSFT --analysis performance

# 执行回测
python examples/backtest_demo.py --symbol BTC/USDT --strategy threshold
```

#### 方式B: Python代码直接使用

```python
from kronos_financial_analyzer import DataFetcher, FinancialPredictor

# 1. 获取数据
fetcher = DataFetcher()
df = fetcher.fetch_ohlcv("AAPL", start="2024-01-01")

# 2. 预测
predictor = FinancialPredictor()
result = predictor.predict_from_dataframe(df, horizon=5)

# 3. 查看结果
print(f"信号: {result.signal}")
print(f"预期收益: {result.expected_return:.2%}")
```

## 📁 项目结构

```
kronos-financial-analyzer/
├── SKILL.md                    # Skill定义（OpenClaw识别）
├── __init__.py                 # 包入口
├── README.md                   # 完整文档
├── QUICKSTART.md              # 本文件
├── config.example.yaml        # 配置示例
├── pyproject.toml             # 项目配置
├── LICENSE                    # MIT许可
│
├── models/                    # 模型层
│   ├── __init__.py
│   ├── wrapper.py            # Kronos模型包装器
│   ├── tokenizer.py          # Tokenizer封装
│   └── registry.py           # 模型注册表（支持集成）
│
├── data/                      # 数据层
│   ├── __init__.py
│   ├── fetcher.py            # 智能数据源（yfinance/ccxt/akshare）
│   ├── preprocessor.py       # 数据预处理（标准化、异常值）
│   └── indicators.py         # 技术指标计算（RSI, MACD...）
│
├── prediction/               # 预测层
│   ├── __init__.py
│   ├── predictor.py          # 核心预测引擎
│   ├── backtest.py           # 回测系统
│   └── ensemble.py           # 多模型集成
│
├── visualization/            # 展示层
│   ├── __init__.py
│   ├── plotter.py            # Plotly图表
│   └── dashboard.py          # HTML报告生成
│
├── utils/                    # 工具层
│   ├── __init__.py
│   ├── metrics.py            # 评估指标（Sharpe, MaxDD）
│   └── time.py               # 时间工具
│
└── examples/                 # 示例脚本
    ├── simple_predict.py
    ├── batch_analysis.py
    ├── backtest_demo.py
    └── batch_predict.py
```

## 🎯 常用任务

### 预测单个资产

```bash
python examples/simple_predict.py \
  --symbol BTC/USDT \
  --days 30 \
  --report
```

### 批量分析ETF组合

```bash
python examples/batch_analysis.py \
  --symbols SPY QQQ IVV \
  --analysis all \
  --output-dir ./reports/etf_analysis
```

### 策略回测

```bash
python examples/backtest_demo.py \
  --symbol ETH/USDT \
  --strategy threshold \
  --threshold 0.05 \
  --capital 50000 \
  --window \
  --report
```

## 🔧 配置自定义

复制配置示例：
```bash
mkdir -p ~/.config/kronos-analyzer
cp config.example.yaml ~/.config/kronos-analyzer/config.yaml
```

编辑 `~/.config/kronos-analyzer/config.yaml` 调整：
- `model.default`: 切换不同大小的Kronos模型
- `trading.default_commission`: 修改手续费率
- `data.cache_dir`: 修改缓存位置

## ⚠️ 常见问题

### 1. 模型下载失败

首次运行会自动下载Kronos模型。如果失败：
```bash
# 手动下载到缓存目录
mkdir -p ~/.cache/kronos_models
# 从HuggingFace下载：NeoQuasar/Kronos-small等
```

### 2. GPU内存不足

自动检测并使用CPU：
```bash
export CUDA_VISIBLE_DEVICES=""  # 禁用GPU
# 或修改配置：model.device: "cpu"
```

或使用更小的模型：
```python
predictor = FinancialPredictor(model_name="kronos-mini")
```

### 3. 数据源不可用

某些数据源可能需要代理或API密钥：
- A股数据需要akshare（中国网络环境）
- 加密货币数据使用ccxt（无需密钥，但可能被限制）

遇到问题可切换数据源：
```python
fetcher = DataFetcher()  # 自动选择
# 或指定仅使用yfinance
```

### 4. 预测结果不合理

检查输入数据质量：
- 确保OHLCV列完整
- 检查是否有缺失值
- 确认时间序列连续性

## 📊 输出示例

```
🔍 分析资产: AAPL
📅 时间范围: 2024-01-01 ~ 2025-04-04
🤖 模型: kronos-small

📥 正在获取历史数据...
✅ 获取到 458 条K线数据

🔮 执行预测 (未来10天)...
✅ 预测完成

============================================================
📊 预测结果
============================================================
当前价格: $178.52
预期收益: +2.47%
信号: BUY
置信度: 73.2%

预测价格:
  Day  1: $180.23  (CI: $179.12 ~ $181.34)
  Day  2: $181.56  (CI: $179.89 ~ $183.23)
  ...
```

## 🆘 下一步

- 阅读 [README.md](README.md) 了解完整功能
- 查看 `examples/` 目录学习更多用法
- 定制 `config.yaml` 优化Skill表现
- 如遇到问题，查看 `TOOLS.md` 或使用 `/feishu_doctor` 诊断

## 🎓 进阶

### 多模型集成

```python
from kronos_financial_analyzer import KronosEnsemble, ModelRegistry

registry = ModelRegistry()
registry.register("kronos-small", KronosModel("kronos-small"), weight=0.6)
registry.register("kronos-mini", KronosModel("kronos-mini"), weight=0.4)

ensemble = KronosEnsemble(registry)
result = ensemble.predict(input_sequence)
```

### 自定义回测策略

```python
from kronos_financial_analyzer import Backtester

backtester = Backtester(
    initial_capital=100000,
    commission=0.0005,
    slippage=0.0002,
)

# 实现自己的_decide_action方法
class MyStrategy(Backtester):
    def _decide_action(self, pred, strategy, threshold):
        # 自定义信号逻辑
        if pred["confidence"] > 0.8 and pred["expected_return"] > 0.05:
            return "BUY"
        return "HOLD"
```

## 📞 获取帮助

```bash
# 查看命令行帮助
python examples/simple_predict.py --help

# 技能上下文询问
# （在OpenClaw对话中询问该Skill的任何问题）
```

---

**祝交易顺利！🚀**
