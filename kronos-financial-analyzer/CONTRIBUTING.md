# 🤝 贡献指南

我们非常欢迎社区贡献！无论是新功能、bug修复、文档改进还是示例代码，每一点帮助都非常宝贵。

---

## 🔄 如何贡献

### 1. Fork 本仓库

点击右上角 "Fork" 按钮，将仓库 Fork 到你的 GitHub 账号。

### 2. 克隆到本地

```bash
git clone https://github.com/YOUR_USERNAME/kronos-financial-analyzer.git
cd kronos-financial-analyzer
```

### 3. 创建开发环境

```bash
# 创建虚拟环境
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

# 安装依赖（开发模式）
pip install -e ".[dev]"
```

### 4. 创建功能分支

```bash
git checkout -b feature/AmazingFeature
# 或
git checkout -b fix/BugFix
```

### 5. 进行修改并测试

- 遵循现有代码风格（PEP 8 + black + ruff）
- 添加必要的测试
- 更新相关文档（包括 docstrings）

### 6. 运行测试

```bash
# 基础测试（无需网络）
python tests/test_imports.py

# 完整测试（需要安装pytest）
pytest tests/ -v
```

### 7. 提交代码

```bash
git add .
git commit -m "Add AmazingFeature"
```

**重要**: 使用清晰、描述性的提交信息。

推荐格式：
```
feat: add batch prediction CLI
fix: handle missing data in fetcher
docs: update README with backtest example
test: add unit tests for indicators
```

### 8. Push 到你的 Fork

```bash
git push origin feature/AmazingFeature
```

### 9. 创建 Pull Request

1. 访问原仓库（shiyu-coder/Kronos 或你的fork）
2. 点击 "Compare & pull request"
3. 填写 PR 模板：
   - **描述**: 清晰说明改动内容和原因
   - **相关Issue**: 关联的Issue编号（如有）
   - **测试**: 如何测试你的改动
   - **截图**: 可选，但强烈推荐（特别是UI/报告改动）
4. 提交 PR

---

## 📋 贡献类型

### 🐛 Bug 报告

如果发现bug：

1. 搜索现有Issues，确认是否已报告
2. 创建新Issue，使用模板：
   - **标题**: 清晰描述问题
   - **环境**: Python版本、OS、依赖版本
   - **重现步骤**: 最小可重现代码
   - **预期 vs 实际**
   - **日志/错误信息**

### 💡 功能请求

提出新功能建议：

1. 搜索现有Requests，确认是否已有类似
2. 创建新Issue，包含：
   - **问题背景**: 为什么需要这个功能
   - **解决方案**: 具体实现思路
   - **替代方案**: 其他可能的实现方式

### 📚 文档改进

- 修正拼写/语法错误
- 补充缺失的说明
- 改进示例代码
- 添加更多Use Case

### 🏗️ 代码贡献

- 修复bug（参考上述Bug报告流程）
- 添加新功能（参考上述功能请求流程）
- 性能优化
- 重构代码

---

## 🎨 代码规范

### Python 风格

- 遵循 [PEP 8](https://pep8.org/)
- 使用 **black** 自动格式化（line-length=88）
- 使用 **ruff** 进行代码检查
- 类型注解（尽量覆盖）

```bash
# 格式化
black kronos_financial_analyzer tests

# 检查
ruff check .

# 类型检查（可选）
mypy kronos_financial_analyzer
```

### 文档字符串

使用 Google 风格：

```python
def predict_from_dataframe(
    df: pd.DataFrame,
    horizon: int = 10,
    include_confidence: bool = True,
) -> PredictionResult:
    """
    从DataFrame预测未来价格。

    Args:
        df: 包含OHLCV的历史数据
        horizon: 预测未来多少天
        include_confidence: 是否计算置信区间

    Returns:
        PredictionResult包含预测值和元数据

    Raises:
        ValueError: 如果数据长度不足
        DataFetchError: 如果数据源不可用
    """
```

### 测试覆盖率

新功能必须包含测试：

```python
def test_predict_from_dataframe():
    """测试预测功能"""
    # Arrange
    df = create_test_data()
    predictor = FinancialPredictor()

    # Act
    result = predictor.predict_from_dataframe(df, horizon=5)

    # Assert
    assert result.signal in ["BUY", "SELL", "HOLD"]
    assert 0 <= result.confidence <= 1
    assert result.expected_return is not None
```

---

## 🔍 PR 审查流程

所有PR需经过以下审查：

1. ✅ **自动化检查**（CI/CD）:
   - 代码风格检查
   - 测试通过
   - 覆盖率不下降

2. ✅ **代码审查**:
   - 至少1名维护者批准
   - 解决所有评论
   - 保持清晰的讨论

3. ✅ **合并条件**:
   - 所有CI检查通过
   - 至少2个批准（如果是重大改动）
   - 无遗留的阻塞性评论

---

## 📊 提交指南

### 提交类型前缀

| 前缀 | 说明 |
|------|------|
| `feat:` | 新功能 |
| `fix:` | bug修复 |
| `docs:` | 文档修改 |
| `style:` | 代码格式（不影响功能） |
| `refactor:` | 重构 |
| `perf:` | 性能优化 |
| `test:` | 测试相关 |
| `chore:` | 构建/工具更改 |
| `ci:` | CI/CD配置 |

### 不要提交

- 编译文件（`.pyc`, `__pycache__/`）
- IDE配置文件（`.idea/`, `.vscode/`）
- 大文件（模型文件、数据集）
- 敏感信息（API keys, passwords）
- 个人配置（`config.yaml`）

---

## 🏆 贡献者认可

所有贡献者将被列入 [CONTRIBUTORS.md](CONTRIBUTORS.md)（待创建）。

**感谢你的贡献！**

---

## ❓ 有问题？

- 查阅 [README.md](README.md)
- 查看 [QUICKSTART.md](QUICKSTART.md)
- 搜索 [Issues](https://github.com/shiyu-coder/Kronos/issues)
- 创建新Issue

---

**让金融AI更智能，一起努力！** 🚀📈

最后更新: 2025-04-04
