# 🚀 OKX 实时预测 API - 快速开始

本指南帮助你在 5 分钟内启动 OKX 实时预测服务，接入欧意（OKX）交易所数据，使用 Kronos 模型生成实时交易信号。

---

## 📦 1. 安装依赖

```bash
# 进入项目目录
cd kronos-financial-analyzer

# 安装额外依赖（如果还没装）
pip install fastapi uvicorn websockets ccxt
```

---

## 🔧 2. 配置 API

复制示例配置文件并可选填入你的 OKX API Key（仅用于私有数据，公开K线不需要）：

```bash
# 复制配置模板
copy config\okx_api.example.yml config\okx_api.yml
```

编辑 `config/okx_api.yml`：

```yaml
api:
  # 可选：公开数据不需要
  key: ""           # 从 https://www.okx.com/account/user-api-key 获取
  secret: ""
  passphrase: ""

prediction:
  model: "kronos-real"    # 已训练的真实Kronos模型
  context_days: 90        # 需要多少天的历史数据
  prediction_horizon: 5   # 预测未来5天
  device: "cpu"           # 或 "cuda"（如果有GPU）

symbols:
  - "BTC/USDT"
  - "ETH/USDT"
  # 添加更多交易对，必须是 OKX 格式（BASE/QUOTE）

intervals:
  - "1h"   # 1小时K线作为预测基准

server:
  host: "0.0.0.0"
  port: 8000
```

---

## ▶️ 3. 启动服务

```bash
python -m kronos_financial_analyzer.prediction.okx_realtime --config config/okx_api.yml --port 8000
```

服务启动后会：
- 自动下载 Kronos 权重（首次约 4GB）
- 连接 OKX WebSocket 订阅 `BTC/USDT` 和 `ETH/USDT` 的 1 小时K线
- 收集约 90 天数据后开始实时预测

---

## 📡 4. 使用 API

### 健康检查
```bash
curl http://localhost:8000/health
```

### 获取最新预测（JSON）
```bash
curl http://localhost:8000/predictions
```
返回示例：
```json
{
  "BTC/USDT": {
    "symbol": "BTC/USDT",
    "timestamp": "2025-04-04T12:00:00Z",
    "current_price": 72000.0,
    "signal": "BUY",
    "confidence": 0.65,
    "expected_return": 0.032,
    "predictions": [
      {"step": 1, "price": 72480.0, "lower_bound": 71800.0, "upper_bound": 73160.0},
      ...
    ]
  }
}
```

### WebSocket 推送
连接 `ws://localhost:8000/ws`，每秒自动推送所有交易对的最新预测。

---

## 📊 5. 日志与持久化

- 实时日志输出到控制台 + `logs/okx_realtime.log`（如果配置）
- 每次预测自动保存为 `logs/predictions/{symbol}_{timestamp}.json`

---

## ⚙️ 配置说明

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `prediction.model` | 模型名称 | `kronos-real` |
| `prediction.device` | 运行设备 | `cpu` |
| `prediction.context_days` | 需累积的历史天数 | `90` |
| `prediction.prediction_horizon` | 预测未来天数 | `5` |
| `symbols[].interval` | K线周期 | `"1h"` |
| `server.port` | API/WS 端口 | `8000` |

**支持的 `interval`**: `1m`, `5m`, `15m`, `30m`, `1h`, `4h`, `1d`

**支持的交易对**: OKX 上任何有效的交易对，例如:
- `BTC/USDT`, `ETH/USDT`, `SOL/USDT`
- `BTC/USD`, `ETH/USD`（美元结算）
- `BTC/USDT:USDT`（保证金交易）

---

## 🐛 常见问题

### Q: 提示 `No module named 'fastapi'`
```bash
pip install fastapi uvicorn
```

### Q: 连接 OKX WebSocket 失败？
- 检查网络（可能需要代理访问 OKX 国际站）
- 确保 `websockets` 已安装

### Q: 预测一直不出现？
- 确保累积了足够的历史K线（`context_days` 对应的数量）
- 查看日志是否有错误

### Q: 如何让服务后台运行？

**Windows (PowerShell):**
```powershell
Start-Process python -ArgumentList "-m kronos_financial_analyzer.prediction.okx_realtime --config config/okx_api.yml --port 8000" -WindowStyle Hidden
```

**Linux/macOS:**
```bash
nohup python -m kronos_financial_analyzer.prediction.okx_realtime --config config/okx_api.yml --port 8000 > /tmp/okx_service.log 2>&1 &
```

---

## 🔧 高级自定义

### 修改模型
在 `config/okx_api.yml` 中:
```yaml
prediction:
  model: "kronos-real"  # 当前唯一支持的真实模型
  # 未来可升级到 "kronos-base" 等更大模型
```

### 调整数据密度
```yaml
symbols:
  - symbol: "BTC/USDT"
    interval: "15m"  # 使用 15 分钟K线（更频繁，但数据量翻4倍）
```

---

## 🛑 停止服务

按 `Ctrl+C` 停止。

---

## 📚 下一步

- 将预测结果集成到你的交易系统
- 添加 Telegram/Discord 告警
- 配置 HTTPS 和密钥认证（使用 Nginx 反向代理）
- 多节点部署实现高可用

**有任何问题？** 直接问我就行！🦾
