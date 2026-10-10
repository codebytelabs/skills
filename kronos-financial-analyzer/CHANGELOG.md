# 📋 变更日志

本项目遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

所有值得注意的更改都将记录在此文件中。

---

## [Unreleased]

### ✨ 新增

- 项目初始化，基于Kronos金融基础模型
- 完整封装为OpenClaw Skill
- 实现5大核心模块（models, data, prediction, visualization, utils）
- 提供4个示例脚本
- 包含完整的测试框架
- 详细的文档和API参考

### 🐛 修复

- N/A (初始版本)

### 🔧 改进

- N/A (初始版本)

### 🚨 破坏性变更

- N/A (初始版本)

---

## [0.1.0] - 2025-04-04

### ✨ 新增

- **核心预测引擎**: FinancialPredictor类，支持单资产预测
- **批量分析**: BatchAnalyzer支持多资产并行分析
- **策略回测**: Backtester，支持3种策略 + 成本考虑
- **可视化报告**: DashboardGenerator，HTML + 图表
- **数据层**:
  - DataFetcher（自动选择数据源：yfinance/ccxt/akshare）
  - DataPreprocessor（标准化、异常值处理）
  - TechnicalIndicators（30+技术指标）
- **模型管理**:
  - KronosModel包装器（HuggingFace集成）
  - KronosTokenizerWrapper（二进制球形量化器接口）
  - ModelRegistry（多模型注册与集成）
- **配置系统**: 支持YAML + 环境变量
- **命令行工具**: 3个可直接运行的示例脚本
- **文档**: 完整MkDocs文档站点

### 📦 依赖

- torch >= 2.0.0
- transformers >= 4.35.0
- einops == 0.8.1
- pandas >= 2.0.0
- yfinance >= 0.2.28
- plotly >= 5.18.0
- kaleido >= 0.2.1
- 其他...

### 🎯 支持的资产

- 美股（AAPL, GOOGL, MSFT等）
- ETF（SPY, QQQ, IVV等）
- 加密货币（BTC/USDT, ETH/USDT等）
- A股（000001, 600519等，需akshare）

### 📊 输出指标

预测:
- 价格点预测 + 95%置信区间
- 交易信号（BUY/SELL/HOLD）
- 预期收益率
- 置信度评分

回测:
- 总收益率 / 年化收益率
- 夏普比率
- 最大回撤
- 胜率
- 交易次数

---

## 版本约定

- `0.1.x`: MVP版本，核心功能完整
- `0.2.x`: 增加更多数据源和指标
- `1.0.0`: 稳定版本，支持生产部署

---

**注意**: 此项目为实验性质，金融预测仅供参考，不构成投资建议。
