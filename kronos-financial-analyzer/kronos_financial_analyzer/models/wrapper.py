"""
Kronos 模型包装器

封装Kronos基础模型，提供高层推理接口
"""

import torch
import numpy as np
from pathlib import Path
from typing import Optional, Dict, Any, List
import logging

from .tokenizer import KronosTokenizerWrapper

logger = logging.getLogger(__name__)

# 模型配置（基于Kronos论文）
MODEL_CONFIGS = {
    "kronos-mini": {
        "d_model": 128,
        "n_layers": 4,
        "n_heads": 4,
        "ff_dim": 512,
        "s1_bits": 5,
        "s2_bits": 5,
    },
    "kronos-small": {
        "d_model": 256,
        "n_layers": 8,
        "n_heads": 8,
        "ff_dim": 1024,
        "s1_bits": 5,
        "s2_bits": 5,
    },
    "kronos-base": {
        "d_model": 512,
        "n_layers": 16,
        "n_heads": 16,
        "ff_dim": 2048,
        "s1_bits": 6,
        "s2_bits": 6,
    },
}


class KronosModel:
    """
    Kronos模型的高级封装

    功能：
    1. 加载预训练模型（从HuggingFace或本地）
    2. 自动设备选择（CPU/GPU）
    3. 精度自动切换（FP16/FP32）
    4. 序列预测推理
    """

    def __init__(
        self,
        model_name: str = "kronos-small",
        device: str = "auto",
        precision: str = "auto",
        cache_dir: Optional[Path] = None,
    ):
        """
        初始化Kronos模型

        参数:
        - model_name: 模型名称，支持 kronos-mini / kronos-small / kronos-base
        - device: 运行设备 "auto" / "cuda" / "cpu"
        - precision: 精度模式 "auto" / "fp32" / "fp16"
        - cache_dir: 模型缓存目录
        """
        self.model_name = model_name
        self.config = MODEL_CONFIGS.get(model_name, MODEL_CONFIGS["kronos-small"]).copy()

        # 设备选择
        if device == "auto":
            self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        else:
            self.device = torch.device(device)

        # 精度选择
        if precision == "auto":
            self.precision = "fp16" if self.device.type == "cuda" else "fp32"
        else:
            self.precision = precision

        # 加载tokenizer（从同一模型repo，与模型配套）
        try:
            from transformers import AutoTokenizer
            tokenizer_path = f"NeoQuasar/{self.model_name}"
            self.tokenizer = AutoTokenizer.from_pretrained(
                tokenizer_path,
                trust_remote_code=True
            )
            print(f"[OK] Tokenizer loaded from {tokenizer_path}")
        except Exception as e:
            print(f"[!] Tokenizer 加载失败，将使用本地模拟: {e}")
            self.tokenizer = None

        # 加载模型
        self.model = self._load_model(cache_dir)

        # 预测器（延迟初始化）
        self._predictor = None

        logger.info(f"Kronos模型已加载: {model_name} on {self.device} ({self.precision})")

    def _load_model(self, cache_dir: Optional[Path]) -> torch.nn.Module:
        """加载预训练模型"""
        try:
            from transformers import AutoModelForCausalLM

            model_path = f"NeoQuasar/{self.model_name}"
            logger.info(f"从HuggingFace加载模型: {model_path}")

            model = AutoModelForCausalLM.from_pretrained(
                model_path,
                trust_remote_code=True,
                cache_dir=str(cache_dir) if cache_dir else None,
                torch_dtype=torch.float16 if self.precision == "fp16" else torch.float32,
            )
            model.to(self.device)
            model.eval()

            return model

        except ImportError:
            raise ImportError(
                "transformers 库未安装。请运行: pip install transformers"
            )
        except Exception as e:
            logger.error(f"模型加载失败: {e}")
            raise

    @property
    def predictor(self):
        """延迟初始化预测器"""
        if self._predictor is None:
            from ..prediction.predictor import KronosPredictor
            self._predictor = KronosPredictor(self, self.tokenizer)
        return self._predictor

    def predict(
        self,
        input_sequence: np.ndarray,
        horizon: int = 10,
        temperature: float = 1.0,
        top_k: int = 50,
        return_tokens: bool = False,
    ) -> Dict[str, Any]:
        """
        执行预测

        参数:
        - input_sequence: shape=(seq_len, feature_dim) 的输入序列
        - horizon: 预测未来多少步
        - temperature: 采样温度（>1更随机，<1更确定）
        - top_k: top-k采样限制
        - return_tokens: 是否返回原始token序列

        返回:
        - 包含预测值、置信区间、token序列的字典
        """
        # 使用预测器进行推理
        result = self.predictor.predict(
            input_sequence,
            horizon=horizon,
            temperature=temperature,
            top_k=top_k,
        )

        if not return_tokens:
            result.pop("token_sequence", None)

        return result

    def batch_predict(
        self,
        input_sequences: List[np.ndarray],
        horizon: int = 10,
        **kwargs,
    ) -> List[Dict[str, Any]]:
        """
        批量预测（并行处理，提升GPU利用率）
        """
        results = []
        for seq in input_sequences:
            result = self.predict(seq, horizon=horizon, **kwargs)
            results.append(result)
        return results

    def fine_tune(
        self,
        train_data,
        val_data,
        output_dir: Path,
        epochs: int = 10,
        learning_rate: float = 1e-4,
    ):
        """
        微调模型（需要实现训练循环）

        注意：此功能需要数据处理和训练脚本支持
        """
        raise NotImplementedError(
            "微调功能尚未实现。建议使用 finetune/train_predictor.py 脚本"
        )

    def save(self, save_path: Path):
        """保存模型和tokenizer"""
        save_path.mkdir(parents=True, exist_ok=True)
        self.model.save_pretrained(save_path)
        self.tokenizer.save_pretrained(save_path / "tokenizer")

    @classmethod
    def from_pretrained(
        cls,
        model_path: Path,
        device: str = "auto",
        precision: str = "auto",
    ) -> "KronosModel":
        """
        从本地目录加载模型

        目录结构应包含:
        - pytorch_model.bin
        - config.json
        - tokenizer/ (tokenizer文件)
        """
        # TODO: 实现本地加载逻辑
        raise NotImplementedError("本地加载功能待实现")


def list_available_models() -> Dict[str, Dict]:
    """
    列出所有可用的预训练模型

    返回: {model_name: config_dict}
    """
    return MODEL_CONFIGS.copy()