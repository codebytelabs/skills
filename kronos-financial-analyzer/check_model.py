#!/usr/bin/env python3
"""Check which predictor is actually being used."""

from kronos_financial_analyzer import load_predictor
import os

# Set cache env
os.environ["HF_HOME"] = "./.cache/huggingface"

print("[*] Loading predictor 'kronos-small'...")
predictor = load_predictor('kronos-small')

print(f"[+] Predictor type: {type(predictor)}")
print(f"[+] Predictor class name: {predictor.__class__.__name__}")

if hasattr(predictor, 'model'):
    print(f"[+] Model attribute exists: {predictor.model}")
    if predictor.model is not None:
        print(f"[+] Model type: {type(predictor.model)}")
    else:
        print("[!] Model is None - using SimplePredictor fallback")
else:
    print("[!] No model attribute - definitely SimplePredictor")

print("\n[*] Listing predictor methods/attributes:")
attrs = [a for a in dir(predictor) if not a.startswith('_')]
print(", ".join(attrs[:10]))
