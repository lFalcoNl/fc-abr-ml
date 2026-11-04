"""Score the screen: every ML variant against the 4 comparators with analysis14's default_tests (12 primaries, Holm), pooled 50/50 slow/normal
(equal counts), cluster bootstrap by recording, B=2000.  analysis14 is taken from git (origin/main) and its sha256 must equal HASHES14.json
(gate14/score_gate14.load_analysis).  Secondary rule (as score_gate14, extended to regimes and tails, startup excluded): a comparator is
significantly better iff the 95% cluster-bootstrap CI of the ML advantage lies entirely below 0, in a pooled secondary metric, in a regime
(slow / normal) x metric cell (primary + secondary metrics), or in the stall-duration p90/p99/max tails.  analysis14.gate() (Holm over the whole
family, one-sided) is reported next to it as the informational cross-check.
  python3 -I score_screen.py [--b 2000] [--only KEY,...]  -> results/SCREEN.json (+ rows gzipped: results/rows_screen.jsonl.gz), SCREEN.md
"""
from __future__ import annotations

import argparse
import gzip
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(W3 / "gate14"), str(HERE)]
import score_gate14 as SG  # noqa: E402

ARM_MAP = {"dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "released_robustmpc": "robustmpc", "released_fugu": "fugu"}
COMPS = list(ARM_MAP)
SEC_EXCLUDED = ("startup_time_s",)
OUT = HERE / "results"


def load_rows():
    by = defaultdict(dict)
    for f in sorted((OUT / "rows").glob("shard*.jsonl")) + sorted((HERE / "runs").glob("*.jsonl")):
        for l in f.read_text().splitlines():
            if l.strip():
                r = json.loads(l)
                by[r["i"]][r["key"]] = r
    return by


def mean_of(rows, f):
    v = [f(r) for r in rows]
    return float(np.mean(v)) if v else None


def summarize(rows_by_key):
    out = {}
    for key, rs in rows_by_key.items():
        d = {}
        for strat in ("slow", "normal", "all"):
            sub = [r for r in rs if strat == "all" or r["stratum"] == strat]
            d[strat] = {"n": len(sub), "rebuffer_ratio": mean_of(sub, lambda r: r["m"]["rebuffer_ratio"]),
                        "stall_duration_s": mean_of(sub, lambda r: r["m"]["stall_duration_s"]),
                        "vmaf_mean": mean_of(sub, lambda r: r["m"]["vmaf_mean"]), "yin_qoe_bitrate": mean_of(sub, lambda r: r["m"]["yin_qoe_bitrate"]),
                        "bitrate_kbps": mean_of(sub, lambda r: r["m"]["delivered_bitrate_kbps"]),
                        "redownloads_per_session": mean_of(sub, lambda r: r["st"]["redo_requests"]),
                        "redo_mb_per_session": mean_of(sub, lambda r: r["st"]["redo_bytes"] / 1e6),
                        "upswitches_per_session": mean_of(sub, lambda r: r["st"]["upswitches"]),
                        "switch_count": mean_of(sub, lambda r: r["m"]["switch_count"]),
                        "abandons_per_session": mean_of(sub, lambda r: r["st"]["abandons"])}
        out[key] = d
    return out


def losses_of(A, res):
    """Cells where a comparator is significantly better (95% CI of the ML advantage entirely < 0), startup excluded."""
    sec = res["secondary"]
    pooled, regime, tail = [], [], []
    for m in A.SECONDARY:
        if m in SEC_EXCLUDED or sec["metrics"][m].get("missing"):
            continue
        for c, adv in sec["metrics"][m]["ml_advantage"].items():
            if adv is not None and adv["ci95"][1] < 0:
                pooled.append({"metric": m, "comparator": c, "adv": adv["mean"], "ci95": adv["ci95"]})
    for g, e in sec["regimes"].items():
        for m in (*A.PRIMARY, *A.SECONDARY):
            if m in SEC_EXCLUDED or e["metrics"][m].get("missing"):
                continue
            for c, adv in e["metrics"][m]["ml_advantage"].items():
                if adv is not None and adv["ci95"][1] < 0:
                    regime.append({"regime": g, "metric": m, "comparator": c, "adv": adv["mean"], "ci95": adv["ci95"]})
    for m, q in A.TAILS:
        if m in SEC_EXCLUDED:
            continue
        k = A._tail_key(m, q)
        for c, adv in sec["tails"][k]["ml_advantage"].items():
            if adv is not None and adv["ci95"][1] < 0:
                tail.append({"tail": k, "comparator": c, "adv": adv["value"], "ci95": adv["ci95"]})
    return pooled, regime, tail


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--b", type=int, default=2000)
    ap.add_argument("--only", default=None)
    ap.add_argument("--seed", type=int, default=14050)
    a = ap.parse_args()
    import screen as S
    A, a_sha = SG.load_analysis("origin/main", OUT)
    by = load_rows()
    S.VARIANTS.update({v["name"]: v["levers"] for v in json.loads((HERE / "variants15.json").read_text())["variants"]})
    present = defaultdict(int)
    for d_ in by.values():
        for k_ in d_:
            present[k_] += 1
    nwin = max(present[c] for c in S.COMPARATORS)
    S.VARIANTS = {k: v for k, v in S.VARIANTS.items() if present[k] == nwin}          # only variants finished on every window
    keys = list(S.VARIANTS) + S.COMPARATORS
    full = {i: d for i, d in by.items() if all(k in d for k in keys)}
    print(f"{len(full)} complete windows of {len(by)} seen", flush=True)
    wins = {w["i"]: w for w in json.loads(S.LIST.read_text())["windows"]}
    rows_by_key = {k: [full[i][k] for i in sorted(full)] for k in keys}
    summ = summarize(rows_by_key)
    comp_rows = []
    for i in sorted(full):
        for c in COMPS:
            r = full[i][c]
            comp_rows.append({"i": i, "name": r["name"], "arm": ARM_MAP[c], "score": r["m"], "stratum": r["stratum"], "regime": r["stratum"]})
    nslow = sum(1 for i in full if wins[i]["stratum"] == "slow")
    res_all, t0 = {}, time.time()
    for key in (a.only.split(",") if a.only else list(S.VARIANTS)):
        ml_rows = [{"i": i, "name": full[i][key]["name"], "arm": "ml", "score": full[i][key]["m"], "stratum": full[i][key]["stratum"],
                    "regime": full[i][key]["stratum"]} for i in sorted(full)]
        res = A.analyse(ml_rows + comp_rows, seed=a.seed, b=a.b, tests=A.default_tests())
        pooled, regime, tail = losses_of(A, res)
        prim = [{"comparator": t["comparator"], "metric": t["metric"], "type": t["type"], "reject": bool(t["reject"]),
                 **{k: t[k] for k in ("p_holm", "estimate", "ci95", "mean", "advantage") if k in t}} for t in res["primary"]]
        res_all[key] = {"levers": S.VARIANTS[key], "primary_passed": res["passed"], "primary_of": res["of"], "primary": prim,
                        "secondary_pooled_losses": pooled, "secondary_regime_losses": regime, "secondary_tail_losses": tail,
                        "n_secondary_violations": len(pooled) + len(regime) + len(tail),
                        "holm_gate_crosscheck": {"pass": res["gate"]["pass"], "n_violations": res["gate"]["n_violations"],
                                                 "family_size": res["gate"]["family_size"], "violations": res["gate"]["violations"]},
                        "n_windows": res["n_windows"], "n_recordings": res["n_recordings"], "means": summ[key]}
        print(f"{key}: {res['passed']}/{res['of']} primaries, secondary violations {res_all[key]['n_secondary_violations']} "
              f"({len(pooled)}p/{len(regime)}r/{len(tail)}t)  [{time.time() - t0:.0f}s]", flush=True)
    doc = {"analysis14_sha256": a_sha, "analysis14_ref": "origin/main", "B": a.b, "seed": a.seed, "n_windows": len(full), "n_slow": nslow,
           "n_normal": len(full) - nslow, "sim": "sim15 replacement ON, abandon block ON, dash.js 4.7.4 port, qc_delay_s 0.36 for all arms",
           "variants": res_all, "comparators": {c: summ[c] for c in COMPS}}
    (OUT / "SCREEN.json").write_text(json.dumps(doc, indent=1))
    with gzip.open(OUT / "rows_screen.jsonl.gz", "wt") as g:
        for k in keys:
            for r in rows_by_key[k]:
                g.write(json.dumps(r) + "\n")
    print("wrote", OUT / "SCREEN.json")


if __name__ == "__main__":
    main()
