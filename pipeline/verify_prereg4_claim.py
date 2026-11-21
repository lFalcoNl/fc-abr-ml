#!/usr/bin/env python3
"""Independent re-derivation of the PREREG4 sealed-test claim from the committed per-window rows.

    cd abr_v2 && python ../pipeline/verify_prereg4_claim.py [--dir pipeline/p4_runs/test_c2] [--seed 4000]

Written separately from the PREREG4 gate code (pipeline/p4.py, gate4.py): it reads only the committed rows
(`ml.jsonl.gz`: ML seeds ml_s0..ml_s4 per window; `baselines.jsonl.gz`: every baseline per window) and
common.clustered_bootstrap (the PREREG-locked recording-clustered paired bootstrap). For each comparator it
recomputes the ML's 5-seed mean per window, the differences in the claim's components and their one-sided p, and
prints them next to the means. It re-simulates nothing and reads no test data other than the committed rows.

Components of the claim (from FINAL_RESULT.md): QoE linear non-inferior (margin 0.25 or the PREREG4 rule) and higher; the five stall
metrics (rebuffer time, ratio, stall count, longest stall, stalled share) lower; startup non-inferior (margin 0.25).
"""
from __future__ import annotations

import argparse
import gzip
import json
from pathlib import Path

import numpy as np

from common import REPO, clustered_bootstrap, recording_of

STALL = ["rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled"]
COMPARATORS = ["ttp_mpc", "pensieve_puffer", "mpc"]


def load(path: Path) -> dict[str, dict]:
    out: dict[str, dict] = {}
    with gzip.open(path, "rt") as fh:
        for line in fh:
            e = json.loads(line)
            out[e["row"]["name"]] = e["row"]["m"]
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", default="pipeline/p4_runs/test_c2")
    ap.add_argument("--seed", type=int, default=4000)
    a = ap.parse_args()
    d = REPO / a.dir
    ml, base = load(d / "ml.jsonl.gz"), load(d / "baselines.jsonl.gz")
    names = sorted(set(ml) & set(base))
    seeds = sorted({k for r in ml.values() for k in r if k.startswith("ml_s")})
    cl = [recording_of(n) for n in names]
    print(f"{len(names)} windows, {len(set(cl))} recordings, ML seeds {seeds}, bootstrap seed {a.seed}")
    mlm = {m: np.array([np.mean([ml[n][s][m] for s in seeds]) for n in names]) for m in ["qoe_lin", "startup_s"] + STALL}
    print(f"{'':16s}" + " ".join(f"{m[:10]:>10s}" for m in ["qoe_lin"] + STALL + ["startup_s"]))
    print(f"{'ML':16s}" + " ".join(f"{mlm[m].mean():10.4f}" for m in ["qoe_lin"] + STALL + ["startup_s"]))
    k = 0
    ok_all = True
    for c in COMPARATORS:
        cm = {m: np.array([base[n][c][m] for n in names]) for m in ["qoe_lin", "startup_s"] + STALL}
        print(f"{c:16s}" + " ".join(f"{cm[m].mean():10.4f}" for m in ["qoe_lin"] + STALL + ["startup_s"]))
    print("\nML better than the comparator (positive = ML better), 90% interval (5th to 95th percentile), one-sided p; p floor is 1/10001")
    for c in COMPARATORS:
        cm = {m: np.array([base[n][c][m] for n in names]) for m in ["qoe_lin", "startup_s"] + STALL}
        for m in ["qoe_lin"] + STALL + ["startup_s"]:
            diff = (mlm[m] - cm[m]) if m == "qoe_lin" else (cm[m] - mlm[m])
            k += 1
            t = clustered_bootstrap(diff, cl, 0.0, 0.1, a.seed + k)
            ok = diff.mean() > 0 and t.p_sup < 0.05
            ok_all &= ok
            print(f"  {c:16s} {m:16s} {diff.mean():+9.4f}  [{t.ci_low:+.4f}, {t.ci_high:+.4f}]  p {t.p_sup:.4f}  {'ok' if ok else 'NOT SIGNIFICANT'}")
    print("\nall components significantly better than every comparator:", ok_all)


if __name__ == "__main__":
    main()
