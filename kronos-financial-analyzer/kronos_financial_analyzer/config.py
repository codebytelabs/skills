"""
配置管理模块
"""

from dataclasses import dataclass, field
from pathlib import Path
import yaml
from typing import Optional, Dict, Any

@dataclass
class ModelConfig:
    """模型配置"""
    name: str = "kronos-small"
    cache_dir: Path = field(default_factory=lambda: Path.home() / ".cache" / "kronos_models")
    device: str = "auto"  # auto, cuda, cpu
    precision: str = "auto"  # auto, fp32, fp16
    context_length: int = 512


@dataclass
class DataConfig:
    """数据配置"""
    default_source: str = "yfinance"
    cache_dir: Path = field(default_factory=lambda: Path.home() / ".cache" / "kronos_data")
    cache_expiry_days: int = 1
    default_indicators: list = field(default_factory=lambda: [
        "SMA_20", "SMA_50", "RSI_14", "MACD", "BB_20_2"
    ])


@dataclass
class PredictionConfig:
    """预测配置"""
    default_horizon: int = 10
    confidence_samples: int = 100  # Monte Carlo采样次数
    temperature: float = 1.0  # 采样温度
    top_k: int = 50  # top-k采样


@dataclass
class TradingConfig:
    """交易回测配置"""
    default_commission: float = 0.001  # 0.1%
    default_slippage: float = 0.0005  # 0.05%
    default_initial_capital: float = 10000.0
    default_threshold: float = 0.02  # 2%阈值
    max_position_size: float = 1.0  # 100%仓位


@dataclass
class VisualizationConfig:
    """可视化配置"""
    default_theme: str = "light"  # light / dark
    default_width: int = 1200
    default_height: int = 800
    default_format: str = "html"  # html / png / pdf


@dataclass
class Config:
    """全局配置"""
    model: ModelConfig = field(default_factory=ModelConfig)
    data: DataConfig = field(default_factory=DataConfig)
    prediction: PredictionConfig = field(default_factory=PredictionConfig)
    trading: TradingConfig = field(default_factory=TradingConfig)
    visualization: VisualizationConfig = field(default_factory=VisualizationConfig)

    @classmethod
    def load(cls, config_path: Optional[Path] = None) -> "Config":
        """从YAML文件加载配置"""
        if config_path is None:
            config_path = Path.home() / ".config" / "kronos-analyzer" / "config.yaml"

        if config_path.exists():
            with open(config_path, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
            return cls.from_dict(data)

        return cls()

    def save(self, config_path: Optional[Path] = None):
        """保存配置到YAML文件"""
        if config_path is None:
            config_path = Path.home() / ".config" / "kronos-analyzer" / "config.yaml"

        config_path.parent.mkdir(parents=True, exist_ok=True)
        with open(config_path, "w", encoding="utf-8") as f:
            yaml.dump(self.to_dict(), f, default_flow_style=False, allow_unicode=True)

    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        result = {}
        for field_name, field_def in self.__dataclass_fields__.items():
            value = getattr(self, field_name)
            if hasattr(value, "to_dict"):
                result[field_name] = value.to_dict()
            elif isinstance(value, Path):
                result[field_name] = str(value)
            else:
                result[field_name] = value
        return result

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Config":
        """从字典创建配置"""
        config = cls()

        for section in ["model", "data", "prediction", "trading", "visualization"]:
            if section in data:
                section_data = data[section]
                section_obj = getattr(config, section)
                for key, value in section_data.items():
                    if hasattr(section_obj, key):
                        field_type = type(getattr(section_obj, key))
                        if field_type == Path:
                            setattr(section_obj, key, Path(value))
                        else:
                            setattr(section_obj, key, value)

        return config


# 默认配置字典（用于YAML生成）
DEFAULT_CONFIG = Config()

# 便捷函数：直接调用 Config.load()
def load_config(config_path: Optional[Path] = None) -> Config:
    """加载配置文件，返回 Config 实例"""
    return Config.load(config_path)