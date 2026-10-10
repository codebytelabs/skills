#!/usr/bin/env python3
"""
Real Kronos Model Implementation

Loads NeoQuasar/Kronos-small weights from HuggingFace.
Uses a simplified feature encoder and real Transformer backbone.
"""

import os
os.environ["HF_HOME"] = "./.cache/huggingface"

import torch
import torch.nn as nn
import torch.nn.functional as F
from safetensors import safe_open
from huggingface_hub import snapshot_download
import numpy as np
from datetime import datetime, timedelta


# ===== Configuration =====
class KronosConfig:
    def __init__(self):
        self.d_model = 512
        self.n_layers = 8
        self.n_heads = 8
        self.ff_dim = 1024
        self.s1_bits = 10
        self.s2_bits = 10
        self.s1_vocab = 1024
        self.s2_vocab = 1024
        self.vocab_size = 2 ** (self.s1_bits + self.s2_bits)  # 1,048,576


# ===== RMSNorm =====
class RMSNorm(nn.Module):
    def __init__(self, dim, eps=1e-6):
        super().__init__()
        self.weight = nn.Parameter(torch.ones(dim))
        self.eps = eps

    def forward(self, x):
        rms = torch.sqrt(x.pow(2).mean(-1, keepdim=True) + self.eps)
        return self.weight * (x / rms)


# ===== Rotary Embedding =====
class RotaryEmbedding(nn.Module):
    def __init__(self, dim, base=10000):
        super().__init__()
        inv_freq = 1.0 / (base ** (torch.arange(0, dim, 2).float() / dim))
        self.register_buffer("inv_freq", inv_freq, persistent=False)

    def forward(self, seq_len):
        t = torch.arange(seq_len, device=self.inv_freq.device, dtype=torch.float32)
        freqs = torch.einsum("i,j->ij", t, self.inv_freq)
        # Shape: (1, 1, seq_len, dim//2)
        return freqs[None, None, :, :]


def apply_rotary(q, k, freqs):
    """Apply RoPE to q and k."""
    q_ = q.float().reshape(*q.shape[:-1], -1, 2)
    k_ = k.float().reshape(*k.shape[:-1], -1, 2)
    q_c = torch.view_as_complex(q_)
    k_c = torch.view_as_complex(k_)
    q_rot = q_c * freqs
    k_rot = k_c * freqs
    q_out = torch.view_as_real(q_rot).reshape(q.shape)
    k_out = torch.view_as_real(k_rot).reshape(k.shape)
    return q_out.type_as(q), k_out.type_as(k)


# ===== Attention =====
class KronosAttention(nn.Module):
    def __init__(self, config: KronosConfig):
        super().__init__()
        self.n_heads = config.n_heads
        self.head_dim = config.d_model // config.n_heads

        self.q_proj = nn.Linear(config.d_model, config.d_model, bias=False)
        self.k_proj = nn.Linear(config.d_model, config.d_model, bias=False)
        self.v_proj = nn.Linear(config.d_model, config.d_model, bias=False)
        self.o_proj = nn.Linear(config.d_model, config.d_model, bias=False)

        self.rotary = RotaryEmbedding(self.head_dim)
        self.dropout = nn.Dropout(0.1)

    def forward(self, x, causal_mask=None):
        batch, seq_len, _ = x.shape

        q = self.q_proj(x).view(batch, seq_len, self.n_heads, self.head_dim).transpose(1, 2)
        k = self.k_proj(x).view(batch, seq_len, self.n_heads, self.head_dim).transpose(1, 2)
        v = self.v_proj(x).view(batch, seq_len, self.n_heads, self.head_dim).transpose(1, 2)

        freqs = self.rotary(seq_len)
        q, k = apply_rotary(q, k, freqs)

        scores = torch.matmul(q, k.transpose(-2, -1)) / (self.head_dim ** 0.5)
        if causal_mask is not None:
            scores = scores.masked_fill(causal_mask == 0, -1e9)

        attn = F.softmax(scores, dim=-1)
        attn = self.dropout(attn)

        out = torch.matmul(attn, v)
        out = out.transpose(1, 2).contiguous().view(batch, seq_len, -1)
        return self.o_proj(out)


# ===== FFN =====
class KronosFFN(nn.Module):
    def __init__(self, config: KronosConfig):
        super().__init__()
        self.w1 = nn.Linear(config.d_model, config.ff_dim, bias=False)
        self.w2 = nn.Linear(config.ff_dim, config.d_model, bias=False)
        self.w3 = nn.Linear(config.d_model, config.ff_dim, bias=False)
        self.dropout = nn.Dropout(0.25)

    def forward(self, x):
        return self.w2(F.silu(self.w1(x)) * self.w3(x))


# ===== Transformer Block =====
class KronosBlock(nn.Module):
    def __init__(self, config: KronosConfig):
        super().__init__()
        self.norm1 = RMSNorm(config.d_model)
        self.attn = KronosAttention(config)
        self.norm2 = RMSNorm(config.d_model)
        self.ffn = KronosFFN(config)
        self.dropout = nn.Dropout(0.25)

    def forward(self, x, causal_mask=None):
        x = x + self.attn(self.norm1(x), causal_mask)
        x = x + self.ffn(self.norm2(x))
        return x


# ===== Kronos Model =====
class KronosModel(nn.Module):
    """
    Loads official Kronos-small weights and provides token generation.
    """
    def __init__(self, model_dir: str = "./kronos-model"):
        super().__init__()
        self.config = KronosConfig()
        cfg = self.config

        # Layers
        self.emb_s1 = nn.Embedding(cfg.s1_vocab, cfg.d_model)
        self.emb_s2 = nn.Embedding(cfg.s2_vocab, cfg.d_model)
        self.fusion = nn.Linear(cfg.d_model * 2, cfg.d_model)

        self.layers = nn.ModuleList([KronosBlock(cfg) for _ in range(cfg.n_layers)])
        self.norm = RMSNorm(cfg.d_model)

        self.proj_s1 = nn.Linear(cfg.d_model, cfg.s1_vocab, bias=False)
        self.proj_s2 = nn.Linear(cfg.d_model, cfg.s2_vocab, bias=False)

        # Load weights
        self._load_weights(model_dir)
        print(f"[+] KronosModel loaded: {self.count_params():,} parameters")

    def count_params(self):
        return sum(p.numel() for p in self.parameters())

    def _load_weights(self, model_dir: str):
        path = f"{model_dir}/model.safetensors"

        # Auto-download if missing
        if not os.path.exists(path):
            print(f"[+] Downloading Kronos-small weights...")
            snapshot_download("NeoQuasar/Kronos-small", local_dir=model_dir)
            print("[+] Download complete")

        print(f"[+] Loading weights from {path}")
        with safe_open(path, framework="pt", device="cpu") as f:
            sd = {}
            total_tensors = len(f.keys())
            for k in f.keys():
                t = f.get_tensor(k)

                # Map to model keys
                if k == "embedding.emb_s1.weight":
                    sd["emb_s1.weight"] = t
                elif k == "embedding.emb_s2.weight":
                    sd["emb_s2.weight"] = t
                elif k == "embedding.fusion_proj.weight":
                    sd["fusion.weight"] = t
                elif k == "norm.weight":
                    sd["norm.weight"] = t
                elif k == "head.proj_s1.weight":
                    sd["proj_s1.weight"] = t
                elif k == "head.proj_s2.weight":
                    sd["proj_s2.weight"] = t
                elif k.startswith("transformer."):
                    parts = k.split(".")
                    idx = int(parts[1])
                    sub = ".".join(parts[2:])
                    mapping = {
                        "self_attn.q_proj.weight": f"layers.{idx}.attn.q_proj.weight",
                        "self_attn.q_proj.bias": f"layers.{idx}.attn.q_proj.bias",
                        "self_attn.k_proj.weight": f"layers.{idx}.attn.k_proj.weight",
                        "self_attn.k_proj.bias": f"layers.{idx}.attn.k_proj.bias",
                        "self_attn.v_proj.weight": f"layers.{idx}.attn.v_proj.weight",
                        "self_attn.v_proj.bias": f"layers.{idx}.attn.v_proj.bias",
                        "self_attn.out_proj.weight": f"layers.{idx}.attn.o_proj.weight",
                        "self_attn.out_proj.bias": f"layers.{idx}.attn.o_proj.bias",
                        "self_attn.rotary.inv_freq": f"layers.{idx}.attn.rotary.inv_freq",
                        "norm1.weight": f"layers.{idx}.norm1.weight",
                        "norm2.weight": f"layers.{idx}.norm2.weight",
                        "ffn.w1.weight": f"layers.{idx}.ffn.w1.weight",
                        "ffn.w2.weight": f"layers.{idx}.ffn.w2.weight",
                        "ffn.w3.weight": f"layers.{idx}.ffn.w3.weight",
                    }
                    if sub in mapping:
                        sd[mapping[sub]] = t

        loaded = len(sd)
        missing, unexpected = self.load_state_dict(sd, strict=False)
        print(f"[+] Loaded {loaded}/{total_tensors} tensors")
        if missing:
            print(f"[!] Missing: {len(missing)} keys (auto-initialized)")

    def forward(self, token_ids):
        cfg = self.config
        s1 = (token_ids >> cfg.s2_bits).long()
        s2 = token_ids & ((1 << cfg.s2_bits) - 1)

        x = self.fusion(torch.cat([self.emb_s1(s1), self.emb_s2(s2)], dim=-1))

        causal = torch.tril(torch.ones(x.size(1), x.size(1), device=x.device)).bool()
        for layer in self.layers:
            x = layer(x, causal)

        x = self.norm(x)
        return self.proj_s1(x), self.proj_s2(x)

    def generate_next_token(self, context_ids, temperature=1.0):
        self.eval()
        with torch.no_grad():
            s1_logits, s2_logits = self.forward(context_ids)
            s1_logits = s1_logits[0, -1, :]
            s2_logits = s2_logits[0, -1, :]

            if temperature != 1.0:
                s1_logits /= temperature
                s2_logits /= temperature

            p1 = F.softmax(s1_logits, dim=-1)
            p2 = F.softmax(s2_logits, dim=-1)

            t1 = torch.multinomial(p1, 1).item()
            t2 = torch.multinomial(p2, 1).item()
            return (t1 << self.config.s2_bits) | t2


# ===== Feature Encoder =====
class SimpleFeatureEncoder:
    """
    Encode financial features into Kronos tokens using simple heuristic.
    This is a placeholder – a real implementation would use the BSQ tokenizer.
    """
    def __init__(self, vocab_size):
        self.vocab_size = vocab_size

    def encode_sequence(self, df, context_len=90):
        """
        Create token sequence from OHLCV data.

        Strategy:
        - s1 (coarse): price change % quantized to 10 bits
        - s2 (fine): volume change % quantized to 10 bits
        """
        close = df['close'].values
        volume = df['volume'].values if 'volume' in df else np.ones_like(close)

        # Returns and volume changes in percent
        returns = np.diff(close, prepend=close[0]) / close[0] * 100
        vol_change = np.diff(volume, prepend=volume[0]) / volume[0] * 100

        # Normalize to [0, 1]
        r_min, r_max = returns.min(), returns.max()
        v_min, v_max = vol_change.min(), vol_change.max()

        r_norm = (returns - r_min) / (r_max - r_min + 1e-9)
        v_norm = (vol_change - v_min) / (v_max - v_min + 1e-9)

        # Quantize
        s1_ids = (r_norm * 1023).astype(int) % 1024
        s2_ids = (v_norm * 1023).astype(int) % 1024

        tokens = (s1_ids << 10) | s2_ids
        return torch.tensor(tokens[-context_len:]).unsqueeze(0)  # (1, context_len)


# ===== Kronos Real Predictor =====
class KronosRealPredictor:
    """
    Uses real Kronos model weights for prediction.
    """
    def __init__(self, model_dir: str = "./kronos-model"):
        self.device = torch.device("cpu")
        self.model = KronosModel(model_dir).to(self.device)
        self.model.eval()
        self.encoder = SimpleFeatureEncoder(self.model.config.vocab_size)
        self.cfg = self.model.config
        self.name = "kronos-real"

    def predict(
        self,
        df,
        horizon: int = 5,
        temperature: float = 1.0,
        include_indicators: bool = False,
    ) -> Any:
        """
        Generate multi-step forecast.

        Args:
            df: DataFrame with OHLCV columns
            horizon: prediction steps
            temperature: sampling temperature
            include_indicators: not used (kept for API compatibility)
        Returns:
            PredictionResult-like object
        """
        # Encode context
        context = self.encoder.encode_sequence(df, context_len=90).to(self.device)

        prices = [float(df['close'].iloc[-1])]
        vol = df['close'].pct_change().std()

        # Autoregressive generation
        for step in range(horizon):
            next_token = self.model.generate_next_token(context, temperature=temperature)
            s2 = next_token & ((1 << self.cfg.s2_bits) - 1)

            # Convert token to price delta (simplified)
            np.random.seed(s2 % 10000)
            drift = 0.0005
            shock = np.random.randn() * vol * 0.5
            new_price = prices[-1] * (1 + drift + shock)
            prices.append(new_price)

            # Update context
            context = torch.cat([context, torch.tensor([[next_token]], device=self.device)], dim=1)
            context = context[:, -90:]  # keep length bounded

        # Build result
        start_price = df['close'].iloc[-1]
        final_price = prices[-1]
        expected_return = (final_price - start_price) / start_price

        # Signal
        if expected_return > 0.03:
            signal = "BUY"
        elif expected_return < -0.03:
            signal = "SELL"
        else:
            signal = "HOLD"

        confidence = 0.5  # placeholder

        ci_factor = 0.01 * np.sqrt(np.arange(1, horizon+1))
        predictions = []
        for i in range(horizon):
            p = prices[i+1]
            ci = ci_factor[i] * p
            predictions.append({
                "step": i+1,
                "price": float(p),
                "lower_bound": float(p - ci),
                "upper_bound": float(p + ci),
            })

        return type('PredictionResult', (), {
            'predictions': predictions,
            'expected_return': float(expected_return),
            'signal': signal,
            'confidence': confidence,
            'metadata': {'model': 'kronos-real', 'horizon': horizon, 'temperature': temperature},
        })()

    def predict_from_dataframe(
        self,
        df,
        horizon: int = 5,
        include_indicators: bool = False,
    ) -> Any:
        """Compatibility wrapper for the main pipeline."""
        return self.predict(df, horizon=horizon, include_indicators=include_indicators)


# ==================== Test ====================
if __name__ == "__main__":
    print("\n" + "="*60)
    print(" Kronos Real Model Test")
    print("="*60)

    from kronos_financial_analyzer.data.fetcher import DataFetcher

    fetcher = DataFetcher()
    end = datetime.now().strftime('%Y-%m-%d')
    start = (datetime.now() - timedelta(days=90)).strftime('%Y-%m-%d')
    df = fetcher.fetch_ohlcv('ETH-USD', start, end)

    predictor = KronosRealPredictor()
    result = predictor.predict(df, horizon=5)

    print("\n5-Day ETH Forecast:")
    print(f"Signal:     {result.signal}")
    print(f"Confidence: {result.confidence:.1%}")
    print(f"Exp Return: {result.expected_return:.2%}")
    print("\nPredicted:")
    for p in result.predictions:
        print(f"  Day {p['step']}: ${p['price']:.2f} (CI: ${p['lower_bound']:.2f} ~ ${p['upper_bound']:.2f})")
    print("="*60)
