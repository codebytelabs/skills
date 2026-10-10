"""
Kronos Tokenizer 封装
"""

import torch
import numpy as np
from typing import Tuple, List, Optional
from pathlib import Path

try:
    from transformers import AutoTokenizer
    HAS_TRANSFORMERS = True
except ImportError:
    HAS_TRANSFORMERS = False


class KronosTokenizerWrapper:
    """
    Kronos Tokenizer 封装类

    提供将金融K线数据转换为token序列的接口
    """

    def __init__(self, tokenizer_path: str = "NeoQuasar/Kronos-Tokenizer-base"):
        """
        初始化tokenizer

        参数:
        - tokenizer_path: HuggingFace模型路径或本地路径
        """
        if not HAS_TRANSFORMERS:
            raise ImportError(
                "transformers 库未安装。请运行: pip install transformers"
            )

        self.tokenizer = AutoTokenizer.from_pretrained(
            tokenizer_path,
            trust_remote_code=True
        )
        self.vocab_size = self.tokenizer.vocab_size
        self.s1_bits = getattr(self.tokenizer, "s1_bits", 5)
        self.s2_bits = getattr(self.tokenizer, "s2_bits", 5)

    def encode_ohlcv(self, df_values: np.ndarray) -> List[Tuple[int, int]]:
        """
        将OHLCV数据编码为token序列

        参数:
        - df_values: shape=(seq_len, 5) 的数组，列为 [open, high, low, close, volume]

        返回:
        - List of (s1_token, s2_token) tuples
        """
        # 使用tokenizer的encode方法（需要适配Kronos的特定格式）
        # 这里简化处理：假设tokenizer已经适配金融数据
        tokens = self.tokenizer.encode(df_values.tolist())
        return [(t // (2**self.s2_bits), t % (2**self.s2_bits)) for t in tokens]

    def decode_tokens(self, token_pairs: List[Tuple[int, int]]) -> np.ndarray:
        """
        将token序列解码回OHLCV特征

        参数:
        - token_pairs: List of (s1_token, s2_token)

        返回:
        - shape=(len(token_pairs), embed_dim) 的数组
        """
        combined_tokens = [
            (s1 << self.s2_bits) | s2 for s1, s2 in token_pairs
        ]
        # 调用tokenizer的decode方法（需要根据实际Kronos实现调整）
        decoded = self.tokenizer.decode(combined_tokens)
        return np.array(decoded)

    def save_pretrained(self, save_dir: Path):
        """保存tokenizer到本地"""
        self.tokenizer.save_pretrained(save_dir)

    @classmethod
    def from_pretrained(cls, path: str) -> "KronosTokenizerWrapper":
        """从本地或HuggingFace加载"""
        return cls(tokenizer_path=path)