---
name: kronos-financial-analyzer
description: >-
  Kronos foundation-model financial time series prediction, backtesting, and
  multi-asset analysis for stocks, crypto, and ETFs. Forecasts OHLCV paths,
  BUY/SELL/HOLD signals, batch comparisons, and simple strategy backtests.
  Use when the user mentions Kronos, K-line prediction, crypto/stock price
  forecast, or quantitative backtest with the Kronos model.
triggers: "kronos", "kronos predict", "k-line forecast", "financial time series", "backtest kronos"
od.mode: utility
od.category: trading-quant
upstream: "https://github.com/junshunG/kronos-financial-analyzer"
---

# Kronos Financial Analyzer Skill

深度学习驱动的资产价格短期走势预测工具，基于 Kronos 模型。

> **Cursor note:** Use the bundled venv after setup:
> ```bash
> cd kronos-financial-analyzer
> python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
> .venv/bin/python -m kronos_financial_analyzer.predict "predict BTC next 5 days"
> ```
> Requires ~2GB disk for PyTorch + model cache (`NeoQuasar/Kronos-small` on first run).

## 功能

- 支持**多种资产**：加密货币、股票、ETF、A股
- 自动选择最佳数据源（OKX/CCXT、yfinance、akshare）
- 预测未来 1-30 天（或小时）价格走势
- 输出交易信号（BUY/SELL/HOLD）、置信度、预期收益
- 批量预测并生成对比图表（可选）
- 策略回测（简化版）

## 技能用法

### OpenClaw 聊天命令

预测单资产：

```
/predict 预测 BTC 未来5天的走势
/predict 预测 ETH 未来6小时走势
/predict 帮我分析 AAPL 下周
/predict 600519 茅台未来3天股价
```

批量分析（支持图表和提醒）：

```
/predict 批量分析 BTC、ETH、SOL，生成图表并提醒我
/predict 分析一下比特币、以太坊和 Solana 的走势
```

回测（可选命令）：

```
/backtest BTC start_date=2025-01-01 end_date=2025-04-01 days=10 strategy=threshold threshold=0.02
```

或自然语言：

> “回测 BTC 从 2025-01-01 到 2025-04-01，使用 threshold 策略”

---

### 代码调用

#### 单资产预测

```python
from kronos_financial_analyzer.predict import predict_asset

result = predict_asset(symbol="BTC/USDT", days=10)
print(result)

# 输出示例:
# {
#   "symbol": "BTC/USDT",
#   "current_price": 69500.0,
#   "signal": "HOLD",
#   "confidence": 0.5,
#   "expected_return": 0.0098,
#   "forecast": [{"day":1, "price":70001.12}, ...],
#   "generated_at": "2026-04-06T12:00:00Z",
#   "unit": "d"
# }
```

#### 批量预测

```python
from kronos_financial_analyzer.batch import batch_predict
from kronos_financial_analyzer.predict import predict_asset

assets = [
    {"symbol": "BTC/USDT", "days": 10},
    {"symbol": "ETH/USDT", "days": 10},
    {"symbol": "SOL/USDT", "days": 10},
]

results = batch_predict(predict_fn=predict_asset, assets=assets, chart=True, notify=True)

# results 包含每个资产的预测结果，如果生成图表，会额外有 'chart_path' 字段
```

#### 策略回测

```python
from kronos_financial_analyzer.backtest_wrapper import run_backtest

result = run_backtest(
    symbol="BTC/USDT",
    start_date="2025-01-01",
    end_date="2025-04-01",
    days=10,
    strategy="simple_follow",
    initial_capital=10000.0,
    commission=0.001,
    slippage=0.0005,
)

print(f"Total return: {result['total_return']:.2%}")
print(f"Sharpe ratio: {result['metrics']['sharpe_ratio']:.2f}")
print(f"Max drawdown: {result['metrics']['max_drawdown']:.2%}")
```

---

## 参数说明

### predict_asset

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `symbol` | str | 必填 | 资产符号（`BTC/USDT`, `AAPL`, `600519`） |
| `days` | int | 10 | 预测天数（与 hours 互斥） |
| `hours` | int | None | 预测小时数（使用1小时K线） |
| `source` | str | auto | 数据源：`ccxt`, `yfinance`, `akshare` |

自动源选择：
- 符号含 `/` → `ccxt`（OKX）
- 6位数字 → `akshare`（A股）
- 其他 → `yfinance`（股票/ETF）

### batch_predict

```python
batch_predict(predict_fn, assets, chart=True, chart_dir="charts", notify=False, notifier=None)
```

- `predict_fn`: 预测函数（如 `predict_asset`）
- `assets`: 资产列表，每个元素为 `{"symbol": "...", "days": 10, "source": "..."}` 可省略 source
- `chart`: 是否生成对比图表（需安装 matplotlib）
- `notify`: 完成后是否调用 notifier
- `notifier`: 自定义通知函数（默认打印）

### run_backtest

```python
run_backtest(symbol, start_date, end_date, days=10, source=None,
             initial_capital=10000, commission=0.001, slippage=0.0005,
             strategy="simple_follow", threshold=0.02)
```

- `symbol`, `start_date`, `end_date` 必填
- `days` 每次预测的未来天数，也作为回测持有期
- `strategy`: `simple_follow`（全仓跟随信号）、`threshold`（需达到阈值才交易）、`position_control`（根据置信度调整仓位）

---

## 输出结构

### predict_asset 返回 JSON 示例

```json
{
  "symbol": "ETH/USDT",
  "current_price": 2154.24,
  "signal": "HOLD",
  "confidence": 0.5,
  "expected_return": 0.0001,
  "forecast": [
    {"day": 1, "price": 2155.15},
    {"day": 2, "price": 2154.09},
    ...
  ],
  "generated_at": "2026-04-06T12:00:00Z",
  "unit": "h"
}
```

### batch_predict 返回

```json
{
  "BTC/USDT": { ... },
  "ETH/USDT": { ... },
  "chart_path": "charts/batch_20260406_123456.png"  // 如果 chart=True
}
```

### run_backtest 返回

```json
{
  "initial_capital": 10000.0,
  "final_equity": 10523.4,
  "total_return": 0.05234,
  "metrics": {
    "sharpe_ratio": 1.23,
    "max_drawdown": 0.0312,
    "win_rate": 0.55,
    "total_trades": 12
  },
  "equity_curve": [ ... ],
  "trades": [ ... ]
}
```

---

## 安装

```bash
# 1. 克隆仓库
git clone https://github.com/junshunG/kronos-financial-analyzer.git
cd kronos-financial-analyzer

# 2. 安装依赖
pip install -e .

# 3. 可选：图表支持
pip install matplotlib

# 4. 模型权重
# 确保 kronos-model/model.safetensors 存在于仓库根目录
# 首次运行会自动加载（~4GB 内存）
```

### 环境变量

如需加密数据（私有频道或实时高频），设置：

```bash
export OKX_API_KEY="your_key"
export OKX_API_SECRET="your_secret"
export OKX_PASSPHRASE="your_passphrase"
```

公开数据（yfinance, CCXT public）不需要密钥。

---

## 注意事项

- 模型首次运行会下载权重（约4GB），请确保机器有足够内存。
- `units`: 小时预测使用1小时K线，模型 context 可能不足，建议 horizon 不超过 24。
- 模型在 ETH 上训练最佳，其他资产置信度可能较低（<50%）。
- Windows 下避免在输出中使用 emoji（GBK 编码问题）。
- 回测为简化版本，实际交易需考虑更多市场微观结构因素。

---

## 示例调用

### 命令行 / 自然语言

```bash
# 单资产预测
python -m kronos_financial_analyzer.predict "预测 BTC 未来5天的走势"
python -m kronos_financial_analyzer.predict --symbol BTC/USDT --days 10

# 小时预测
python -m kronos_financial_analyzer.predict "预测 ETH 未来6小时走势"

# 批量分析
python -m kronos_financial_analyzer.predict "批量分析 BTC、ETH、SOL，生成图表并提醒我"

# 回测（传统参数形式）
python -m kronos_financial_analyzer.backtest_wrapper --symbol BTC/USDT --start 2025-01-01 --end 2025-04-01 --days 10
```

### OpenClaw 对话示例

```
User: 预测 BTC 未来5天的走势
Assistant: (输出格式化预测文本)

User: 批量分析 BTC ETH SOL，生成图表并提醒我
Assistant: (输出汇总，图表保存至 charts/)

User: 回测 BTC 从 2025-01-01 到 2025-04-01
Assistant: (返回回测指标，如 total return, sharpe, max drawdown)
```

---

## 版本

v0.3.0 - Added batch_predict, backtest, natural language parsing, chart, notify
*Based on Kronos model (23.6M parameters)*
