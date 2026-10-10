# ⚡ 快速开始

本指南帮助你在5分钟内开始使用Kronos Financial Analyzer。

---

## 📦 步骤1: 安装 (1分钟)

```bash
# 1. 克隆或下载本项目
git clone https://github.com/yourusername/kronos-financial-analyzer.git
cd kronos-financial-analyzer

# 2. 安装依赖
pip install -e ".[dev]"

# 或仅安装核心依赖
pip install torch pandas transformers einops yfinance plotly
```

**验证安装**:
```bash
python -c "from kronos_financial_analyzer import FinancialPredictor; print('✅ 安装成功')"
```

---

## 🔥 步骤2: 第一次预测 (2分钟)

### 方法A: 使用命令行脚本（最简单）

```bash
# 预测苹果股票未来10天
python examples/simple_predict.py --symbol AAPL --days 10 --report

# 查看生成的报告
open reports/AAPL_*.html
```

### 方法B: 使用Python代码

创建一个 `test.py`:

```python
from kronos_financial_analyzer import DataFetcher, FinancialPredictor

# 1. 获取数据
print("📥 下载数据...")
fetcher = DataFetcher()
df = fetcher.fetch_ohlcv("BTC/USDT", start="2024-01-01", end="2025-04-04")
print(f"✅ 数据获取完成: {len(df)} 天")

# 2. 预测
print("🔮 运行预测...")
predictor = FinancialPredictor(model_name="kronos-small")
result = predictor.predict_from_dataframe(df, horizon=7)

# 3. 输出结果
print("\n" + "="*50)
print("📊 预测结果")
print("="*50)
print(f"标的: BTC/USDT")
print(f"当前价格: ${df['close'].iloc[-1]:,.2f}")
print(f"信号: {result.signal}")
print(f"预期收益: {result.expected_return:.2%}")
print(f"置信度: {result.confidence:.2%}")
print(f"\n预测详情:")
for i, p in enumerate(result.predictions, 1):
    print(f"  第{i}天: ${p['price']:,.2f} (区间: ${p['lower_bound']:,.2f} ~ ${p['upper_bound']:,.2f})")
```

运行:
```bash
python test.py
```

---

## 🎯 步骤3: 高级功能 (2分钟)

### 批量分析多个资产（多市场支持）

本 Skill 支持跨市场批量预测：**美股、加密货币、A股** 可以一次性分析。

```bash
# 示例：同时分析美股、加密货币、A股
python examples/batch_multi_market.py \
  --symbols AAPL GOOGL TSLA BTC/USDT ETH/USDT 600519 \
  --days 10 \
  --output-dir ./multi_market_reports
```

这会为每个资产生成交互式 HTML 报告，并汇总 CSV。

**效果**:
- 📈 自动下载 Kronos 模型（首次）
- 📥 批量获取多市场数据（yfinance + akshare）
- 🔮 对每个资产生成预测
- 🎨 生成 Plotly 交互式图表（历史价格+预测+置信区间）
- 📊 输出多市场汇总：信号分布、平均置信度、预期收益

### 经典批量分析（同市场）
```bash
python examples/batch_analysis.py \
  --symbols AAPL GOOGL MSFT TSLA \
  --analysis all \
  --output-dir ./my_reports
```

这会在 `./my_reports/batch_summary.csv` 生成CSV汇总报告。

### 策略回测

```bash
python examples/backtest_demo.py \
  --symbol SPY \
  --strategy threshold \
  --threshold 0.02 \
  --capital 100000 \
  --window
```

`--window` 启用滚动窗口回测（模拟在线学习）。

---

## 📊 生成可视化报告

```python
from kronos_financial_analyzer import ReportGenerator

gen = ReportGenerator(format="html", include_charts=True, theme="light")

report_path = gen.create(
    symbol="AAPL",
    prediction_result=result.to_dict(),
    historical_df=df.iloc[:-10],
    output_path="./my_report.html"
)

print(f"报告已生成: {report_path}")
```

打开HTML文件，你将看到：
- 📈 价格预测趋势图（历史+未来）
- 📊 技术指标面板（RSI/MACD等）
- 💰 回测资金曲线（如果有回测数据）
- 📋 详细指标表格

---

## ⚙️ 配置自定义

复制配置示例:

```bash
mkdir -p ~/.config/kronos-analyzer
cp config.example.yaml ~/.config/kronos-analyzer/config.yaml
```

编辑 `~/.config/kronos-analyzer/config.yaml`:

```yaml
model:
  default: "kronos-small"  # 或 "kronos-mini", "kronos-base"
  cache_dir: "~/.cache/kronos_models"

data:
  default_source: "yfinance"
  cache_dir: "~/.cache/kronos_data"
  default_indicators:
    - "SMA_20"
    - "RSI_14"
    - "MACD"

prediction:
  default_horizon: 10
  confidence_samples: 100  # 更大的值更准但更慢

trading:
  default_commission: 0.001  # 0.1% 手续费
```

---

## 🆘 常见问题

### Q: 首次运行很慢？
A: 这是正常的，需要下载Kronos模型（~100-500MB）。后续会缓存，速度会快很多。

### Q: 内存不足？
A: 使用较小的模型:
```python
predictor = FinancialPredictor(model_name="kronos-mini")
```

或在配置中设置 `device: "cpu"`。

### Q: 数据下载失败？
A: 某些数据源可能需要网络环境，尝试切换到其他源:

```python
fetcher = DataFetcher()  # 自动选择，或指定:
fetcher.set_preferred_source("yfinance")  # 仅使用yfinance
```

### Q: 预测结果不准确？
A: 检查:
1. 输入数据长度 ≥ context_length (默认512根K线)
2. 没有大量缺失值
3. 时间序列是连续的（没有停牌）

---

## 📚 下一步

- 阅读 [完整文档](index.md) 了解所有功能
- 查看 [API参考](reference/api.md) 深入理解接口
- 查看 `examples/` 目录下的示例脚本学习高级用法
- 查看根目录的 CONTRIBUTING.md 了解如何贡献代码

---

## 💬 获取帮助

```bash
# 查看命令行帮助
python examples/simple_predict.py --help

# 或在GitHub上提问
https://github.com/yourusername/kronos-financial-analyzer/issues/new/choose
```

---

**祝你使用愉快！** 🎉
