# 🎯 Kronos Financial Analyzer

> 基于Kronos金融基础模型的OpenClaw Skill - 专业金融时序预测与分析工具

[![PyPI version](https://img.shields.io/pypi/v/kronos-financial-analyzer.svg)](https://pypi.org/project/kronos-financial-analyzer/)
[![Python versions](https://img.shields.io/pypi/pyversions/kronos-financial-analyzer.svg)](https://pypi.org/project/kronos-financial-analyzer/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Build Status](https://github.com/yourusername/kronos-financial-analyzer/actions/workflows/test.yml/badge.svg)](https://github.com/yourusername/kronos-financial-analyzer/actions)
[![codecov](https://codecov.io/gh/yourusername/kronos-financial-analyzer/branch/main/graph/badge.svg)](https://codecov.io/gh/yourusername/kronos-financial-analyzer)

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🔮 **智能预测** | 基于Kronos模型，支持股票、加密货币、A股等多市场资产 |
| 📊 **批量分析** | 同时分析多个资产，生成波动率、相关性、表现对比 |
| 🔄 **策略回测** | 内置3种策略，考虑交易成本，评估投资表现 |
| 📈 **可视化报告** | 自动生成交互式HTML报告，支持导出PDF |
| 🤖 **多模型集成** | 支持mini/small/base模型，动态权重集成 |
| ⚡ **高性能** | GPU加速，数据缓存，异步支持 |
| 📦 **开箱即用** | 5分钟快速开始，完整文档和示例 |

---

## 🚀 快速开始

### 安装

```bash
# 使用pip安装（最简单）
pip install kronos-financial-analyzer

# 或从源码安装（开发）
git clone https://github.com/yourusername/kronos-financial-analyzer.git
cd kronos-financial-analyzer
pip install -e ".[dev]"
```

### 第一个预测

```python
from kronos_financial_analyzer import FinancialPredictor, DataFetcher

# 1. 获取数据
fetcher = DataFetcher()
df = fetcher.fetch_ohlcv("AAPL", start="2024-01-01")

# 2. 预测未来10天
predictor = FinancialPredictor()
result = predictor.predict_from_dataframe(df, horizon=10)

# 3. 查看结果
print(f"信号: {result.signal}")
print(f"预期收益: {result.expected_return:.2%}")
print(f"置信度: {result.confidence:.2%}")
```

输出示例：
```
📊 预测结果
============================================================
当前价格: $178.52
预期收益: +2.47%
信号: BUY
置信度: 73.2%
```

---

## 📖 文档导航

- **[快速开始](quickstart.md)** - 5分钟上手，环境准备，第一个预测
- **[API参考](reference/api.md)** - 所有类和函数的详细文档
- **[配置说明](reference/configuration.md)** - 配置文件、环境变量详解
- **[贡献指南](https://github.com/junshunG/kronos-financial-analyzer/blob/main/CONTRIBUTING.md)** - 如何参与开发、提交PR

---

## 💻 使用示例

### 批量资产分析

```python
from kronos_financial_analyzer import BatchAnalyzer

analyzer = BatchAnalyzer()
report = analyzer.analyze(
    symbols=["AAPL", "GOOGL", "MSFT", "TSLA"],
    analysis_type="volatility",
)

# 查看波动率排名
for r in report["results"]:
    print(f"{r['symbol']}: {r['annualized_volatility']:.2%} ({r['risk_level']})")
```

### 策略回测

```bash
python examples/backtest_demo.py \
  --symbol BTC/USDT \
  --strategy threshold \
  --threshold 0.05 \
  --capital 50000
```

### 生成HTML报告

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

## 🏛️ 项目结构

```
kronos-financial-analyzer/
├── 📘 docs/              # 文档 (MkDocs)
├── 📦 kronos_financial_analyzer/  # 核心包
│   ├── models/        # 模型封装
│   ├── data/          # 数据层
│   ├── prediction/    # 预测引擎
│   ├── visualization/ # 可视化
│   └── utils/         # 工具
├── 📝 examples/       # 示例脚本
├── 🧪 tests/          # 单元测试
└── ⚙️ 配置文件
```

---

## 🔗 相关资源

- **Kronos原版**: https://github.com/shiyu-coder/Kronos
- **学术论文**: https://arxiv.org/abs/2508.02739
- **HuggingFace**: https://huggingface.co/NeoQuasar
- **OpenClaw**: https://github.com/openclaw/openclaw

---

## 📄 许可证

本项目基于 **MIT License** - 详见根目录 [LICENSE](https://github.com/junshunG/kronos-financial-analyzer/blob/main/LICENSE) 文件。

---

## 🙏 致谢

- **Kronos团队**: 提供强大的金融基础模型
- **OpenClaw团队**: 优秀的AI助手框架
- **社区贡献者**: 测试、文档、bug报告

---

**开始你的金融预测之旅！** 🚀📈

有问题？查看 [提问](https://github.com/junshunG/kronos-financial-analyzer/issues/new/choose).
