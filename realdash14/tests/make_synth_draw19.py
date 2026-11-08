#!/usr/bin/env python3
"""Synthetic 2-window draw19-format files for the browser e2e of the R19 kit (NOT a draw: two constant traces, names marked synthetic, nothing from any real data).
    python3 -I realdash14/tests/make_synth_draw19.py OUTDIR      -> draw19.json draw19_windows.npz draw19_windows.sha256 DRAW19.json"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "w4"))
import draw14  # noqa: E402


def main(out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    cap = np.array([[6000.0] * 240, [700.0] * 240]); rtt = np.array([[40.0] * 240, [60.0] * 240])
    names = np.array(["synthetic/rec0#0", "synthetic/rec1#0"]); sets = np.array(["r19_synthetic"] * 2); pos = np.array([0, 1], dtype=np.int64)
    np.savez_compressed(out / "draw19_windows.npz", set=sets, pos=pos, names=names, cap=cap, rtt=rtt)
    sha = hashlib.sha256((out / "draw19_windows.npz").read_bytes()).hexdigest(); (out / "draw19_windows.sha256").write_text(f"{sha}  draw19_windows.npz\n")
    wins = [{"i": i, "set": str(sets[i]), "pos": int(pos[i]), "name": str(names[i]), "seed": i % 5, "month": "synthetic", "stratum": "slow" if draw14.is_slow(cap[i]) else "normal"} for i in range(2)]
    (out / "draw19.json").write_text(json.dumps({"source": "synthetic e2e fixture", "n": 2, "npz_sha256": sha, "windows": wins}))
    (out / "DRAW19.json").write_text(json.dumps({"draw19": {"n": 2, "slow": sum(w["stratum"] == "slow" for w in wins), "npz_sha256": sha}, "months": {"synthetic": {"eligible_slow_all": 1, "eligible_normal_all": 1}}}))
    print([w["stratum"] for w in wins])


if __name__ == "__main__":
    main(sys.argv[1])
