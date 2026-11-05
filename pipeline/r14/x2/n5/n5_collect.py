"""N5 (LEDGER_X2.md section N5): play the current ML (env R15_FC_DIR / R15_RQ_MAP = its forecaster + rq map, R15_PLAN_K=76) on a round's windows and
record, at every new-segment decision, the forecaster bank row (x = the forecaster input features6 with context, fut = 64-s future capacity / lvl from
the decision time: forecast8._bank_part's convention; group = window position) and the one-step clairvoyant values Jt of the ML's own search on the
true future (X2 harness).  Windows come from the extended train6 file (train6 + train15x, pipeline/r15/load15x.py extend; env N5_TRAIN6X).
  python3 -I n5_collect.py LIST.json K/N OUT_DIR        LIST: {"windows": [{"pos", "name", "rec", "stratum"}...]}"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
X2 = HERE.parent
sys.path.insert(0, str(X2))
import harness as H  # noqa: E402

FUTURE_S = 64
NPZ = Path(os.environ.get("N5_TRAIN6X", "/home/user/r15data/windows6_train6x.npz"))


def loader():
    from abr.data.traces import Trace, TraceSample
    z = np.load(NPZ)
    names, cap, rtt = z["names"], z["cap"], z["rtt"]

    def mk(p):
        return Trace(name=str(names[p]), seed=0, samples=tuple(
            TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0)
            for b, r in zip(cap[p], rtt[p])))
    return mk


def main():
    lst, sh, out = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    k, n = map(int, sh.split("/"))
    assert os.environ.get("R15_PLAN_K") == "76" and os.environ.get("R15_FC_DIR") and os.environ.get("R15_RQ_MAP")
    out.mkdir(parents=True, exist_ok=True)
    f = out / f"s{k}of{n}.npz"
    if f.exists():
        print("DONE (exists)", k, n); return
    H.init()
    mk = loader()
    wins = json.loads(Path(lst).read_text())["windows"]
    cols = {c: [] for c in ("x", "fut", "group", "Jt", "r", "buf", "last", "k", "slow", "rec", "win")}
    t0 = time.perf_counter()
    for j, w in enumerate(wins):
        if j % n != k:
            continue
        tr = mk(w["pos"])
        assert tr.name == w["name"], (tr.name, w["name"])
        bw = np.array([s.bandwidth_kbps for s in tr.samples], np.float32)
        recs, _ = H.run(tr, w["pos"] % 5, "pick", label=True)
        rh = int(hashlib.sha256(w["rec"].encode()).hexdigest()[:12], 16)
        for r in recs:
            if "f6" not in r or "t" not in r or r.get("lvl") is None:
                continue
            idx = np.arange(int(r["t"]), int(r["t"]) + FUTURE_S) % len(bw)            # REAL_TIME_PLAYBACK wrap, as forecast8._bank_part
            cols["x"].append(np.asarray(r["f6"], np.float32)); cols["fut"].append(bw[idx] / r["lvl"]); cols["group"].append(w["pos"])
            cols["Jt"].append(np.asarray(r["Jt"], np.float32)); cols["r"].append(r["r"]); cols["buf"].append(r["buf"]); cols["last"].append(r["last"])
            cols["k"].append(r["k"]); cols["slow"].append(w["stratum"] == "slow"); cols["rec"].append(rh); cols["win"].append(w["pos"])
    tmp = out / f"s{k}of{n}.tmp.npz"
    np.savez_compressed(tmp, **{c: np.asarray(v) for c, v in cols.items()})
    os.replace(tmp, f)
    print("DONE", k, n, len(cols["k"]), f"{time.perf_counter() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
