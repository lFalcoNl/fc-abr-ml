"""R19e threshold tuning on half A (window i even) only; half B (i odd) is computed but not looked at until the threshold is chosen.

  python3 -I r19_tune.py run VARIANT...      run each variant on the firing windows only (the windows where dash.js's segment-0 rule fires = r19a's changed windows)
  python3 -I r19_tune.py halfA VARIANT...    half-A startup gap of each (composed rows), the selection statistic
  python3 -I r19_tune.py compose VARIANT     write the 4000-window row file conf_r19_<VARIANT>/<VARIANT>.s0of1.jsonl (R15 rows where the segment-0 rule does not fire, computed rows on the firing windows)

Composition is exact because a window whose segment 0 is not abandoned is identical to R15 in every row field (r19a: 3889 of 3889 windows equal; asserted here again on the r19a rows).
Pre-stated selection principle (DECISIONS 2026-11-08 03:25): among the (at most 4) candidate thresholds, the half-A pooled startup gap vs Thr/BOLA must be non-significant
(one-sided Holm-adjusted p > 0.05 over the 2 cells that the comparator is faster); of those the LARGEST threshold is taken (fewest locked windows).
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1] / "pipeline" / "r14" / "w3" / "gate14")]
import r19_sim as S  # noqa: E402
import score_gate14 as SG  # noqa: E402

TUNE = S.C / "runs" / "m" / "conf_r19_tune"


def firing():
    a = S.load_rows(S.C / "runs" / "m" / "conf_r19_r19a", "r19a")
    base = S.load_rows(S.R18ROWS, S.R15)
    f = sorted(i for i in a if a[i]["st"]["first_rung"] != base[i]["st"]["first_rung"])
    assert all(a[i]["m"] == base[i]["m"] and a[i]["st"] == base[i]["st"] for i in a if i not in set(f)), "composition premise violated"
    return f


def run(variants):
    f = firing()
    S.write_list("firingF", f)
    TUNE.mkdir(parents=True, exist_ok=True)
    ps = [subprocess.Popen(["nice", "bash", "-c", f"cd {S.W3} && " + " ".join(map(str, S.ml_cmd(v, "firingF", 0, 1, TUNE)))], env=S.env(), stdout=open(f"/tmp/r19_tune_{v}.log", "w"),
                           stderr=subprocess.STDOUT) for v in variants]
    assert all(p.wait() == 0 for p in ps), "a tuning run failed"


def composed(v):
    base = S.load_rows(S.R18ROWS, S.R15)
    new = S.load_rows(TUNE, v)
    f = firing()
    assert set(new) == set(f), (len(new), len(f))
    rows = {i: {**base[i], "key": v} for i in base}
    rows.update(new)
    return rows


def halfA(variants, b=10000):
    comps = {a: S.load_rows(S.R18ROWS, a) for a in ("dashjs_throughput", "dashjs_bola")}
    base = S.load_rows(S.R18ROWS, S.R15)
    A, _ = SG.load_analysis("origin/main", Path(tempfile.mkdtemp()))
    ids = [i for i in sorted(base) if i % 2 == 0]
    boot = A.Boot([A.recording_of(base[i]) for i in ids], b, 14050)
    out = {}
    for v in ["R15"] + list(variants):
        rows = base if v == "R15" else composed(v)
        diffs = [A.advantage(np.array([rows[i]["m"]["startup_time_s"] for i in ids]), np.array([comps[c][i]["m"]["startup_time_s"] for i in ids]), "startup_time_s") for c in comps]
        bms = boot.means_many(diffs)
        ps = [(1 + int(np.sum(bm >= 0.0))) / (len(bm) + 1) for bm in bms]  # one-sided: comparator better (ML advantage < 0)
        adj, rej = A.holm(ps, 0.05)
        n_ab = sum(rows[i]["st"]["first_rung"] == 0 for i in ids)
        out[v] = {"half": "A (i even)", "n": len(ids), "segment0_abandoned": n_ab, "ml_advantage_s": {c: float(d.mean()) for c, d in zip(comps, diffs)},
                  "ci95": {c: A._ci(bm) for c, bm in zip(comps, bms)}, "p_comparator_better": dict(zip(comps, ps)), "holm_p": dict(zip(comps, adj)), "nonsignificant": not any(rej)}
        print(v, json.dumps(out[v]))
    (HERE / "TUNE_R19e_halfA.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


def compose(v):
    rows = composed(v)
    d = S.C / "runs" / "m" / f"conf_r19_{v}"
    d.mkdir(parents=True, exist_ok=True)
    with open(d / f"{v}.s0of1.jsonl", "w") as fh:
        for i in sorted(rows):
            fh.write(json.dumps(rows[i]) + "\n")
    (d / f"{v}.s0of1.jsonl.composed.json").write_text(json.dumps({"composed": True, "computed_windows": len(S.load_rows(TUNE, v)), "other_windows": "R15 rows (identical by construction)"}) + "\n")
    print("composed", v, len(rows))


if __name__ == "__main__":
    {"run": run, "halfA": halfA, "compose": lambda v: compose(v[0])}[sys.argv[1]](sys.argv[2:])
