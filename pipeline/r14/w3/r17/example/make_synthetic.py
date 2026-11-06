"""Synthetic draw17 output pair (format only; random traces, fake recording names) for W1's selwin converter test (R17 C2).
Arrays and json exactly as draw17.py main().save(): npz set (<U str), pos (int64), names (<U str), cap / rtt float64 [N, 240];
json {"source", "windows": [{i, set, pos, name, seed, stratum}]}, windows[k] <-> npz row k; sha256 file '<sha>  <name>_windows.npz'.
  python3 -I r17/example/make_synthetic.py   -> r17/example/{tierS,tierG}{.json,_windows.npz,_windows.sha256}"""
import hashlib
import json
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent
rng = np.random.default_rng(17)


def save(name, ws):
    np.savez(OUT / f"{name}_windows.npz", set=np.array([w["set"] for w in ws]), pos=np.array([w["pos"] for w in ws]),
             names=np.array([w["name"] for w in ws]), cap=np.array([w["_cap"] for w in ws], dtype=np.float64),
             rtt=np.array([w["_rtt"] for w in ws], dtype=np.float64))
    sha = hashlib.sha256((OUT / f"{name}_windows.npz").read_bytes()).hexdigest()
    meta = [{k: v for k, v in w.items() if not k.startswith("_")} for w in ws]
    (OUT / f"{name}.json").write_text(json.dumps({"source": "SYNTHETIC format example (not a draw)", "windows": meta}, indent=0) + "\n")
    (OUT / f"{name}_windows.sha256").write_text(f"{sha}  {name}_windows.npz\n")


def win(mi, month, ext, pos, stratum):
    hi = 900.0 if stratum == "slow" else 9000.0
    return {"i": 300000 + mi * 100000 + ext * 10000 + pos, "set": f"r17_{month}" + ("x" if ext else ""), "pos": pos,
            "name": f"puffer/SYNTH{mi}{ext}{pos:05d}=#{pos % 7}.{pos % 3}", "seed": pos % 5, "stratum": stratum,
            "_cap": rng.uniform(0.3, 1.5, 240) * hi, "_rtt": rng.uniform(30, 200, 240)}


save("tierS", [win(0, "2023-04", 0, p, "slow") for p in (3, 8, 11)] + [win(4, "2024-11", 1, 2, "slow")])
save("tierG", [win(2, "2022-08", 0, p, "slow") for p in (1, 5)] + [win(7, "2024-02", 0, p, "normal") for p in (0, 9)])
