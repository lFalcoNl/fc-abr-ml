"""Round 12: AMENDED pooled rule (DECISIONS 04:50Z) on the pooled 300 dev-train windows; strata reported (not gating).
12 primaries vs Throughput, BOLA, RobustMPC, Fugu: Yin QoE and mean VMAF superiority (lower one-sided 95% bound of mean(ML-comp) > 0), rebuffer ratio superiority vs Fugu and
Throughput (upper one-sided 95% bound < 0), rebuffer NON-INFERIORITY vs BOLA and RobustMPC (upper one-sided 95% bound < 0.001).  Bounds: recording-clustered bootstrap
(common.recording_of), 4000 resamples, seed 14, percentile 5/95 (unadjusted; the Holm step is the gate's, not applied here).  Secondary: every non-startup secondary metric vs the 4
scored comparators: FAIL iff the comparator is significantly better (two-sided 95% clustered CI wholly on the comparator's side).  Selection: fewest failing cells (primary+secondary), ties by the round-8 score.
python3 -I analyze12.py <label> v1,v2,...   -> results/R13_<label>.json/.md"""
from __future__ import annotations
import gzip, json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path.insert(0, str(W3.parents[1])); sys.path.insert(0, str(W3 / "round8"))
from common import recording_of  # noqa: E402

COMP = ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu"]
SEC = {"stall_count": -1, "stall_s": -1, "bitrate_kbps": +1, "switches": -1, "p1203": +1, "yin_qoe_vmaf": +1, "worst_stall_s": -1,
       "worst_segment_bitrate_kbps": +1, "worst_switch_step_rungs": -1, "worst_segment_vmaf": +1, "stall_s_p90": -1, "stall_s_p99": -1}
B, NI = 4000, 0.001
DIRS = [W3 / "round13", W3 / "round12", W3 / "round11", W3 / "round10", W3 / "round9", W3 / "round8"]
ARM_DIR = {}


def load(arm):
    for d in DIRS:
        p = d / "runs" / f"{arm}.jsonl.gz"
        if p.exists():
            return {(r["split"], r["i"]): r for r in map(json.loads, gzip.open(p, "rt"))}
    raise FileNotFoundError(arm)


def val(r, k):
    return r["m"]["stall_s"] if k.startswith("stall_s_p") else r["m"].get(k)


def stat(k, x):
    return float(np.percentile(x, 90 if k == "stall_s_p90" else 99)) if k in ("stall_s_p90", "stall_s_p99") else float(np.mean(x))


def main(label, vids):
    smp = json.loads((W3 / "round1/devtrain_sample.json").read_text())
    strata = {"pooled": list(dict.fromkeys([tuple(c) for c in smp["all"] + smp["hard"]])), "all": [tuple(c) for c in smp["all"]], "hard": [tuple(c) for c in smp["hard"]]}
    comps = {c: load(c) for c in COMP}
    out = {"variants": {}}
    r8 = json.loads((W3 / "round11/results/round11b.json").read_text()) if False else None
    for vid in vids:
        ml = load(f"ml_{vid}")
        res = {"primary": {}, "secondary": {}, "strata": {}}
        for st, cs in strata.items():
            recs = np.array([recording_of(ml[c]["name"]) for c in cs]); ur, inv = np.unique(recs, return_inverse=True)
            draws = np.random.default_rng(14).integers(0, len(ur), (B, len(ur))); members = [np.where(inv == j)[0] for j in range(len(ur))]

            def boot(a, b, k):
                ok = ~(np.isnan(a) | np.isnan(b)); d = a - b
                if k in ("stall_s_p90", "stall_s_p99"):
                    est = stat(k, a[ok]) - stat(k, b[ok]); bs = np.empty(B)
                    for t in range(B):
                        idx = np.concatenate([members[j] for j in draws[t]]); idx = idx[ok[idx]]; bs[t] = stat(k, a[idx]) - stat(k, b[idx])
                else:
                    est = float(d[ok].mean()); s = np.array([d[m][ok[m]].sum() for m in members]); n = np.array([ok[m].sum() for m in members], float)
                    bs = s[draws].sum(1) / n[draws].sum(1)
                return est, np.percentile(bs, [2.5, 5, 95, 97.5])
            arr = lambda rows, k: np.array([val(rows[c], k) if val(rows[c], k) is not None else np.nan for c in cs], float)
            for comp in COMP:
                cm = comps[comp]
                specs = [("yin_qoe", "sup+"), ("vmaf_mean", "sup+")]
                specs += [("rebuffer_ratio", "sup-")] if comp in ("released_fugu", "dashjs_throughput") else [("rebuffer_ratio", "ni")]
                for k, kind in specs:
                    est, (lo2, lo1, hi1, hi2) = boot(arr(ml, k), arr(cm, k), k)
                    ok = lo1 > 0 if kind == "sup+" else hi1 < 0 if kind == "sup-" else hi1 < NI
                    bound = lo1 if kind == "sup+" else hi1
                    res["strata"].setdefault(st, {}) if False else None
                    if st == "pooled":
                        res["primary"][f"{comp}|{k}|{kind}"] = {"diff": est, "bound": float(bound), "pass": bool(ok)}
                    else:
                        res["strata"].setdefault(st, {})[f"{comp}|{k}|{kind}"] = {"diff": est, "bound": float(bound), "pass": bool(ok)}
                for k, sgn in SEC.items():
                    est, (lo2, lo1, hi1, hi2) = boot(arr(ml, k), arr(cm, k), k)
                    bad = (hi2 < 0) if sgn > 0 else (lo2 > 0)
                    if st == "pooled":
                        res["secondary"][f"{comp}|{k}"] = {"diff": est, "lo": float(lo2), "hi": float(hi2), "fail": bool(bad)}
        res["fail_primary"] = [k for k, v in res["primary"].items() if not v["pass"]]
        res["fail_secondary"] = [k for k, v in res["secondary"].items() if v["fail"]]
        res["n_fail"] = len(res["fail_primary"]) + len(res["fail_secondary"])
        out["variants"][vid] = res
        print(vid, res["n_fail"], res["fail_primary"], res["fail_secondary"], flush=True)
    (HERE / "results" / f"R13_{label}.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2].split(","))
