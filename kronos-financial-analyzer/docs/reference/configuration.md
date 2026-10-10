# ⚙️ 配置参考

本页详细说明Kronos Financial Analyzer的所有配置选项。

---

## 📋 配置方式

支持3种配置方式，按优先级从高到低:

| 优先级 | 方式 | 说明 |
|--------|------|------|
| 1 | 配置文件 | `~/.config/kronos-analyzer/config.yaml` |
| 2 | 环境变量 | `KRONOS_*` 格式 |
| 3 | 默认值 | 内置 `DEFAULT_CONFIG` |

**示例**:

```yaml
# config.yaml
model:
  default: "kronos-base"
  cache_dir: "~/my_models"

# 优先级: config.yaml > KRONOS_MODEL > DEFAULT
```

```bash
# 环境变量覆盖 (优先级最高)
export KRONOS_MODEL="kronos-mini"
python predict.py  # 将使用kronos-mini
```

---

## 🏗️ 配置结构

完整配置结构:

```yaml
model:
  name: "kronos-small"           # 模型名称
  cache_dir: "~/.cache/kronos_models"
  device: "auto"                 # auto/cuda/cpu
  precision: "auto"              # auto/fp32/fp16
  context_length: 512

data:
  default_source: "yfinance"     # yfinance/ccxt/akshare
  cache_dir: "~/.cache/kronos_data"
  cache_expiry_days: 1
  default_indicators: ["SMA_20", "RSI_14", "MACD"]

prediction:
  default_horizon: 10
  confidence_samples: 100
  temperature: 1.0
  top_k: 50

trading:
  default_initial_capital: 10000.0
  default_commission: 0.001
  default_slippage: 0.0005
  default_threshold: 0.02
  max_position_size: 1.0

visualization:
  default_theme: "light"
  default_width: 1200
  default_height: 800
  default_format: "html"
```

---

## 🔧 详细选项

### `model.*` - 模型配置

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `model.name` | str | `"kronos-small"` | 使用的Kronos模型 |
| `model.cache_dir` | str | `"~/.cache/kronos_models"` | 模型缓存目录 |
| `model.device` | str | `"auto"` | 运行设备:<br>`auto`: 自动检测CUDA<br>`cuda`: 强制使用GPU<br>`cpu`: 强制使用CPU |
| `model.precision` | str | `"auto"` | 精度模式:<br>`auto`: 根据设备选择<br>`fp32`: 单精度<br>`fp16`: 半精度(需要GPU) |
| `model.context_length` | int | `512` | 上下文长度(历史K线数) |

**示例**:

```yaml
model:
  name: "kronos-mini"        # 更小更快，适合嵌入式
  device: "cpu"              # 强制使用CPU
  precision: "fp32"          # 确保数值稳定性
```

---

### `data.*` - 数据配置

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `data.default_source` | str | `"yfinance"` | 默认数据源:<br>`yfinance`: 美股/ETF<br>`ccxt`: 加密货币<br>`akshare`: A股 |
| `data.cache_dir` | str | `"~/.cache/kronos_data"` | 数据缓存目录 |
| `data.cache_expiry_days` | int | `1` | 缓存过期天数 |
| `data.default_indicators` | List[str] | 详见下方默认指标列表 | 默认计算的技术指标列表 |

**默认指标列表**:

```python
[
    "SMA_20", "SMA_50", "SMA_200",  # 简单移动平均
    "EMA_12", "EMA_26",             # 指数移动平均
    "RSI_14",                       # 相对强弱指数
    "MACD_line", "MACD_signal", "MACD_hist",  # MACD
    "BB_upper_20", "BB_middle_20", "BB_lower_20",  # 布林带
    "ATR_14",                       # 平均真实波幅
    "ADX_14",                       # 平均趋向指数
    "Volume_SMA_20",                # 成交量均线
]
```

**示例**:

```yaml
data:
  default_source: "ccxt"        # 只为加密货币
  cache_dir: "./local_cache"    # 使用相对路径
  default_indicators: ["SMA_20", "RSI_14"]  # 只计算这两个，加快速度
```

---

### `prediction.*` - 预测配置

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `prediction.default_horizon` | int | `10` | 默认预测天数 |
| `prediction.confidence_samples` | int | `100` | 置信区间Monte Carlo采样数<br>越大越准但越慢 |
| `prediction.temperature` | float | `1.0` | 采样温度 (0.1~2.0)<br>越低越确定 |
| `prediction.top_k` | int | `50` | top-k采样限制 |

**示例**:

```yaml
prediction:
  default_horizon: 5         # 短线预测
  confidence_samples: 200    # 更精确的置信区间
  temperature: 0.8           # 降低随机性
```

---

### `trading.*` - 交易配置

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `trading.default_initial_capital` | float | `10000.0` | 回测初始资金 |
| `trading.default_commission` | float | `0.001` | 手续费率 (0.1%) |
| `trading.default_slippage` | float | `0.0005` | 滑点 (0.05%) |
| `trading.default_threshold` | float | `0.02` | threshold策略的阈值 (2%) |
| `trading.max_position_size` | float | `1.0` | 最大仓位比例 (100%) |

**示例**:

```yaml
trading:
  default_initial_capital: 50000.0  # 5万美元账户
  default_commission: 0.0005        # 降低手续费 (0.05%)
  default_threshold: 0.03           # 3%的信号阈值
```

---

### `visualization.*` - 可视化配置

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `visualization.default_theme` | str | `"light"` | 默认主题: `light` / `dark` |
| `visualization.default_width` | int | `1200` | 图表默认宽度 (像素) |
| `visualization.default_height` | int | `800` | 图表默认高度 |
| `visualization.default_format` | str | `"html"` | 报告格式: `html` / `json` |

---

## 🌍 环境变量

配置可通过环境变量覆盖，命名规则: `KRONOS_<SECTION>_<KEY>`

**示例**:

```bash
# 对应 model.name
export KRONOS_MODEL="kronos-mini"

# 对应 data.default_source
export KRONOS_DATA_DEFAULT_SOURCE="ccxt"

# 对应 prediction.default_horizon
export KRONOS_PREDICTION_DEFAULT_HORIZON=5
```

**嵌套选项**: 使用双下划线 `__` 表示嵌套:

```bash
# 对应 data.cache_expiry_days
export KRONOS_DATA__CACHE_EXPIRY_DAYS=3

# 对应 trading.default_commission
export KRONOS_TRADING__DEFAULT_COMMISSION=0.002
```

---

## 🎯 使用示例

### 1. 使用配置文件

```python
from kronos_financial_analyzer.config import Config

# 自动从 ~/.config/kronos-analyzer/config.yaml 加载
config = Config.load()

# 或指定路径
config = Config.load(path="/path/to/my_config.yaml")
```

目录结构:

```bash
~/.config/kronos-analyzer/
└── config.yaml
```

---

### 2. 环境变量覆盖

```bash
# 在shell中设置
export KRONOS_MODEL=kronos-base
export KRONOS_DATA__DEFAULT_SOURCE=akshare

# 运行程序
python predict.py  # 将使用kronos-base和akshare
```

---

### 3. 代码中动态修改

```python
from kronos_financial_analyzer import Config

config = Config.load()

# 修改配置
config.model.name = "kronos-mini"
config.data.cache_dir = "./cache"
config.trading.default_commission = 0.002

# 应用到组件
predictor = FinancialPredictor(config=config)
```

---

### 4. 命令行参数优先

```bash
# 命令行参数 > 配置文件 > 环境变量 > 默认
python predict.py \
  --model kronos-base \
  --source ccxt \
  --horizon 20
```

---

## 🔍 默认值完整列表

```python
DEFAULT_CONFIG = {
    "model": {
        "name": "kronos-small",
        "cache_dir": "~/.cache/kronos_models",
        "device": "auto",
        "precision": "auto",
        "context_length": 512,
    },
    "data": {
        "default_source": "yfinance",
        "cache_dir": "~/.cache/kronos_data",
        "cache_expiry_days": 1,
        "default_indicators": [
            "SMA_20", "SMA_50", "SMA_200",
            "EMA_12", "EMA_26",
            "RSI_14",
            "MACD_line", "MACD_signal", "MACD_hist",
            "BB_upper_20", "BB_middle_20", "BB_lower_20",
            "ATR_14",
            "ADX_14",
            "Volume_SMA_20",
        ],
    },
    "prediction": {
        "default_horizon": 10,
        "confidence_samples": 100,
        "temperature": 1.0,
        "top_k": 50,
    },
    "trading": {
        "default_initial_capital": 10000.0,
        "default_commission": 0.001,
        "default_slippage": 0.0005,
        "default_threshold": 0.02,
        "max_position_size": 1.0,
    },
    "visualization": {
        "default_theme": "light",
        "default_width": 1200,
        "default_height": 800,
        "default_format": "html",
    },
}
```

---

## 🎨 配置场景示例

### 场景A: 短线交易 (日内)

```yaml
model:
  name: "kronos-mini"       # 更快的推理
  context_length: 96         # 更短上下文

prediction:
  default_horizon: 3         # 预测未来3天
  confidence_samples: 50     # 减少采样数量，加快速度

trading:
  default_commission: 0.0002 # 假设低手续费
  default_threshold: 0.01    # 1%阈值，更敏感
```

---

### 场景B: 长线投资 (周线)

```yaml
model:
  name: "kronos-base"        # 更精确但较慢
  precision: "fp32"          # 确保数值稳定性

prediction:
  default_horizon: 20        # 预测3-4周
  confidence_samples: 200    # 更多采样，更准的置信区间

data:
  default_indicators: ["SMA_50", "SMA_200", "MACD_line"]  # 长期指标即可
```

---

### 场景C: 加密货币高频

```yaml
data:
  default_source: "ccxt"
  cache_expiry_days: 0       # 不缓存，总是获取最新

prediction:
  default_horizon: 1         # 只预测下一个小时
  temperature: 0.7           # 降低随机性

trading:
  default_commission: 0.0005 # 交易所手续费
  default_slippage: 0.001    # 增加滑点考虑
```

---

## 🐛 调试配置

启用调试模式:

```yaml
# config.yaml
model:
  cache_dir: "./debug_cache"  # 使用相对路径便于查看
prediction:
  confidence_samples: 10      # 减少采样，加快调试速度
```

查看实际生效的配置:

```python
from kronos_financial_analyzer.config import Config

config = Config.load()
print(config.to_dict())
```

---

## 📂 配置文件位置

### 用户配置目录

| OS | 配置路径 |
|----|----------|
| Linux | `~/.config/kronos-analyzer/config.yaml` |
| macOS | `~/Library/Application Support/kronos-analyzer/config.yaml` |
| Windows | `%APPDATA%\kronos-analyzer\config.yaml` |

### 环境变量查找顺序

```python
import os

# 优先级: kr_前缀 > 标准前缀
os.getenv("KRONOS_MODEL")                   # 标准
os.getenv("kr_MODEL")                       # 也支持
os.getenv("KRONOS_MODEL__NAME")            # 支持嵌套
```

---

## 🔄 配置验证

Config类包含验证逻辑:

```python
from kronos_financial_analyzer.config import Config, ConfigValidationError

try:
    config = Config.load("invalid_config.yaml")
except ConfigValidationError as e:
    print(f"配置错误: {e}")
    # e.field -> 出错字段
    # e.value -> 错误值
    # e.expected_type -> 期望类型
```

---

## 📊 配置迁移

从旧版本迁移:

```yaml
# v0.0.x 配置
old_config = {
    "model_name": "kronos-small",
    "data_source": "yfinance",
}

# v0.1.x 等价配置
new_config = {
    "model": {"name": "kronos-small"},
    "data": {"default_source": "yfinance"},
}
```

---

## ❓ 常见问题

### Q: 配置不生效？

检查优先级，确保:
1. 没有环境变量覆盖
2. 配置文件放在正确位置
3. YAML语法正确（使用空格缩进，非TAB）

### Q: 如何查看当前使用的配置？

```python
from kronos_financial_analyzer.config import Config
print(Config.load().to_dict())
```

### Q: 可以热重载配置吗？

目前不支持热重载，修改配置后需要重启程序。

---

**下一站**: [API参考](api.md) | [返回首页](../index.md)
