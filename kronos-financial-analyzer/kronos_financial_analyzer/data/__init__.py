"""
数据模块 - 金融数据获取与预处理
"""

from .preprocessor import DataPreprocessor
from .indicators import TechnicalIndicators

__all__ = [
    "DataFetcher",
    "DataPreprocessor",
    "TechnicalIndicators",
]

def __getattr__(name):
    if name == "DataFetcher":
        from .fetcher import DataFetcher
        return DataFetcher
    raise AttributeError(f"module {__name__} has no attribute {name}")