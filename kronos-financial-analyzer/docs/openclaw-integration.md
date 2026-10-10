# OpenClaw Skill 集成指南

本仓库 `kronos-financial-analyzer` 可直接作为 OpenClaw Skill 使用。

## 安装步骤

1. **克隆仓库到 OpenClaw 工作区**

   将仓库放入 OpenClaw 工作区的 `skills/` 目录，或直接作为子模块：

   ```bash
   cd ~/.openclaw/workspace
   git clone https://github.com/junshunG/kronos-financial-analyzer.git skills/kronos_predictor
   ```

   或者将仓库复制到任意子目录，只要在 OpenClaw 能访问到。

2. **安装依赖**

   ```bash
   cd skills/kronos_predictor
   pip install -e .
   ```

   基础依赖会自动安装。如需图表功能，额外安装：

   ```bash
   pip install matplotlib
   ```

3. **配置环境变量（可选）**

   如需要使用 CCXT 私有/高频数据，请设置：

   ```bash
   export OKX_API_KEY="your_key"
   export OKX_API_SECRET="your_secret"
   export OKX_PASSPHRASE="your_passphrase"
   ```

   纯公开数据（`yfinance`、`ccxt` 公开行情）不需要 API 密钥。

4. **重启 OpenClaw 网关**

   ```bash
   openclaw gateway restart
   ```

   OpenClaw 会自动发现 `manifest.json` 和 `SKILL.md` 并注册技能。

## 使用方式

### 自然语言调用（OpenClaw 聊天）

用户可以在与 OpenClaw 的对话中直接说：

> “预测 BTC 未来5天的走势”

> “批量分析 BTC、ETH 和 SOL，生成图表并提醒我”

> “预测 ETH 未来 6 小时走势”

> “600519 茅台股价接下来 3 天怎么样”

> “回测 BTC 从 2025-01-01 到 2025-04-01”

系统会自动调用 `predict_asset`、`batch_predict` 或 `run_backtest` 并返回结果。

### 代码调用

```python
from kronos_financial_analyzer.predict import predict_asset
from kronos_financial_analyzer.batch import batch_predict

# 单资产
result = predict_asset(symbol="BTC/USDT", days=10)
print(result)

# 批量
assets = [
    {"symbol": "BTC/USDT", "days": 10},
    {"symbol": "ETH/USDT", "days": 10},
]
results = batch_predict(predict_fn=predict_asset, assets=assets, chart=True)
```

---

## 技能清单 (manifest.json)

OpenClaw 读取 `manifest.json` 获得技能元数据、依赖和命令映射。

关键字段：

| 字段 | 说明 |
|------|------|
| `name` | 技能标识，必须唯一 |
| `entry` | 入口模块和函数，这里指向 `kronos_financial_analyzer.predict.predict_asset` |
| `capabilities` | 技能能力列表（可扩展） |
| `environment_variables` | 所需环境变量（供网关检查） |
| `commands.trigger` | Telegram/Discord 命令触发词（如 `/predict`） |
| `commands.nl_examples` | 自然语言样例，用于网关意图识别 |

---

## 命令路由

OpenClaw 网关根据消息内容区分命令：

- 匹配 `/predict` 命令 → 路由到此技能 `predict_asset`
- 消息含“批量分析”、“BTC ETH SOL”等自然语言 → 触发 `batch_predict`（通过 `nl_parse` 内部路由）

你也可以在 OpenClaw 网关配置中显式设置意图映射。

---

## 调试

查看日志：

```bash
openclaw gateway logs -f
```

测试自然语言解析：

```bash
python -m tests.test_nl_parse
```

测试回测包装器（极简，用于验证导入）：

```bash
python -m tests.test_backtest
```

单测通过说明功能正常。

---

## 常见问题

### Q: “找不到模块 kronos_financial_analyzer”
A: 确保你已经 `pip install -e .` 且在正确的 Python 环境。

### Q: “No module named 'yfinance'”
A: 依赖未完全安装。运行 `pip install yfinance ccxt torch safetensors`。

### Q: 图表不生成
A: 安装 `pip install matplotlib`。如果不需要图表，可忽略警告。

### Q: BTC/USDT 数据fetch失败
A: 检查网络是否正常；OKX 有时需要 API key 获取历史 K 线超过 100 条。可尝试用 `--source ccxt` 指定其他交易所。

### Q: 小时预测显示“10天”？
A: 小时模式下模型仍以 step 为单位，当前显示“预期{horizon}天”。这是待优化项。如需精确小时预测，模型需要重新训练 1h 粒度数据。

---

## 更新与升级

本技能为独立仓库，更新时 pull 最新代码即可：

```bash
git pull origin main
pip install -e . --upgrade
```

---

## 许可证

MIT (与 Kronos 一致)
