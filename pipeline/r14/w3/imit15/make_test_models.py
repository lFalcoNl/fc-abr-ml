"""Test nets for test_equiv15 / test_imit (zero logits; seeded random).  python3 -I make_test_models.py"""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import feat as FT
for name, scale in (("test_zero", 0.0), ("test_rand", 1.0)):
    rng = np.random.default_rng(15)
    ws = {"mean": np.zeros(FT.D, np.float32), "std": np.ones(FT.D, np.float32), "D": np.asarray(FT.D)}
    for j, (a, b) in enumerate(((FT.D, 128), (128, 128), (128, 8))):
        ws[f"W{j}"] = (rng.normal(0, 0.3 / np.sqrt(a) * 3, (a, b)) * scale).astype(np.float32)
        ws[f"b{j}"] = (rng.normal(0, 0.1, b) * scale).astype(np.float32)
    np.savez(HERE / "models" / f"{name}.npz", **ws)
print("ok", FT.D)
