"""
Kronos Financial Analyzer Skill
基于Kronos基础模型的金融时序预测与分析工具包
"""

# 核心轻量级导出（避免导入 heavy 模块导致编码或依赖问题）
from .config import Config, load_config, DEFAULT_CONFIG
from .models.wrapper import KronosModel, list_available_models
from .prediction.predictor import KronosPredictor, FinancialPredictor

def load_predictor(model_name: str = "kronos-small", device: str = "auto"):
    """
    加载预训练预测器

    支持的模型:
    - "simple": 简易模拟预测器（随机游走）
    - "kronos", "kronos-small", "kronos-base": 尝试加载Kronos官方权重
    - "kronos-real": 强制使用真实Kronos-small权重（如果可用）

    返回:
    - FinancialPredictor 实例
    """
    from .data.preprocessor import DataPreprocessor

    model_name = model_name.lower().strip()

    # Real Kronos weights (new implementation)
    if model_name in ("kronos-real", "kronos-small", "kronos-base"):
        try:
            from .prediction.kronos_real import KronosRealPredictor
            predictor = KronosRealPredictor()
            return predictor
        except Exception as e:
            print(f"[!] 加载 KronosRealPredictor 失败: {e}")
            print("[!] 降级到 SimplePredictor")
            return load_predictor("simple")

    # Simulator
    elif model_name == "simple":
        from .prediction.predictor import SimplePredictor
        return SimplePredictor()

    else:
        raise ValueError(f"Unknown model_name: {model_name}. Choose from: simple, kronos, kronos-real")

__version__ = "0.3.0"
__all__ = [
    "Config",
    "load_config",
    "DEFAULT_CONFIG",
    "KronosModel",
    "list_available_models",
    "KronosPredictor",
    "FinancialPredictor",
    "load_predictor",
    "DataFetcher",
    "predict_asset",
    "batch_predict",
    "run_backtest",
    "format_summary",
]

# 延迟导入 heavy 模块（避免在测试时触发）
def __getattr__(name):
    if name == "DataFetcher":
        from .data.fetcher import DataFetcher
        return DataFetcher
    if name == "KronosPlotter":
        from .visualization.plotter import KronosPlotter
        return KronosPlotter
    if name == "Backtester":
        from .prediction.backtest import Backtester
        return Backtester
    if name == "KronosEnsemble":
        from .prediction.ensemble import KronosEnsemble
        return KronosEnsemble
    if name == "predict_asset":
        from .predict import predict_asset
        return predict_asset
    if name == "batch_predict":
        from .batch import batch_predict
        return batch_predict
    if name == "run_backtest":
        from .backtest_wrapper import run_backtest
        return run_backtest
    if name == "format_summary":
        from .predict import format_summary
        return format_summary
    raise AttributeError(f"module {__name__} has no attribute {name}")