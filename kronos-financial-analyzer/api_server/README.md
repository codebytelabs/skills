# Kronos API Server

FastAPI-based REST API for Kronos Financial Analyzer predictions.

## 🚀 Quick Start

### 1. 环境准备 (Python 3.11+)

```bash
cd api_server
pip install -r requirements.txt
```

### 2. 初始化数据库

```bash
python -m database  # 创建 SQLite 数据库表
```

### 3. 启动服务

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

然后访问:

- API 文档: http://localhost:8000/docs (Swagger UI)
- 健康检查: http://localhost:8000/health
- 预测端点: POST /api/v1/predict

### 4. 使用示例

```bash
# 获取 API Key（先手动在数据库中创建一个，见下方）
export API_KEY="your-key-here"

# 预测
curl -X POST "http://localhost:8000/api/v1/predict" \
  -H "X-API-Key: $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"symbol":"AAPL","horizon":10}'
```

## 📦 项目结构

```
api_server/
├── main.py           # FastAPI 入口
├── config.py         # 配置管理
├── database.py       # 数据模型与连接
├── auth.py           # API key 认证与配额检查
├── routes.py         # API 路由
├── schemas.py        # Pydantic 模型
├── engine.py         # Kronos 预测引擎封装
├── requirements.txt  # 依赖
└── Dockerfile        # Docker 镜像
```

## 🔐 认证与配额

API 使用 **X-API-Key** 请求头。

免费用户:
- 每日配额：100 次调用
- 默认模型：`kronos-mini`

付费用户（需手动升级数据库中的 `users.plan` 字段）:

| 计划 | 每日配额 | 可用模型 |
|------|----------|----------|
| free | 100 | kronos-mini |
| personal | 10,000 | kronos-small |
| business | 100,000 | kronos-base |

## 🛠️ 管理用户与 API Key

目前需手动操作数据库（或通过 SQLite 客户端）。

```sql
-- 创建用户
INSERT INTO users (email, full_name, plan, daily_quota) VALUES (
    'user@example.com',
    'Test User',
    'personal',
    10000
);

-- 为该用户生成 API Key
INSERT INTO api_keys (key, name, owner_id, plan) VALUES (
    'sk_test_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
    'My API Key',
    1,
    'personal'
);
```

返回的 `key` 即用户需要保存的 API Key。

## 🐳 Docker 部署

```bash
docker-compose up -d
```

服务将在 http://localhost:8000 运行。

## 📚 API 参考

### POST /api/v1/predict

请求:
```json
{
  "symbol": "AAPL",
  "horizon": 10,
  "model": "kronos-small"  // 可选，不填则按用户等级自动选择
}
```

响应:
```json
{
  "symbol": "AAPL",
  "current_price": 175.43,
  "signal": "BUY",
  "confidence": 0.72,
  "expected_return": 0.0523,
  "predictions": [
    {"day": 1, "price": 176.1, "lower_bound": 175.5, "upper_bound": 176.8},
    ...
  ],
  "forecast": [176.1, 177.0, ...],
  "model_used": "kronos-small",
  "generated_at": "2025-04-07T04:30:00Z"
}
```

### GET /health

健康检查（公开）。

### GET /user/me & /user/quota & /user/usage

需要认证，返回当前用户信息、配额、历史使用记录。

### POST /user/api-keys

创建新的 API Key（需要认证）。

## ⚙️ 配置

通过环境变量:

| 变量 | 说明 | 默认 |
|------|------|------|
| DEBUG | 调试模式 | false |
| DATABASE_URL | 数据库连接字符串 | sqlite+aiosqlite:///./kronos_api.db |
| SECRET_KEY | 用于签名（暂未用） | change-me-in-production |
| KRONOS_CACHE_DIR | Kronos 模型缓存目录 | ~/.cache/kronos_models |

## 🧪 测试

```bash
pytest tests/
```

## 📄 许可证

MIT

## 🧠 依赖项目

- [Kronos](https://github.com/shiyu-coder/Kronos) - 金融基础模型
- [OpenClaw](https://github.com/openclaw/openclaw) - AI 助理平台

## 🙏 致谢

Kronos 模型作者以及开源社区。
