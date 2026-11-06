#!/usr/bin/env python3
"""R18 verdict (PRE-FREEZE, NOT REGISTERED): ONE FG.gate call on the r18_report.py output. Modes: verify (scores nothing) | unseal (ONCE-only marker).
    python realdash14/r18_verdict.py --report DIR --mode verify|unseal --out DIR --natural-slow-share X
Bar: gate_holds (analysis14 19fbb188) AND every one of the 10 primary z >= 2.81. B=10000, seed 14050, frozen_n=4000, never allow_incomplete (failed sessions are imputed before analysis14, which stays unmodified).
Imputation per metric (direction = analysis14.LOWER_BETTER): ML ARM failure -> the window's WORST value over the 5 arms; comparator ARM failure -> BEST value over the 5 arms. HARNESS_PERSIST -> complete case
(window left out of that arm's rows, reported; > 2% = deviation). Sensitivities (R17 symmetric worst-arm imputation, complete case, ML&Thr complete) are TODO(R18) in this WIP."""
import argparse, json, gzip, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14")); sys.path.insert(0, str(ROOT / "pipeline" / "r14")); sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "fcabr")); sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "w4"))
ARMS = ["ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"]; GN = {"robustmpc": "released_robustmpc", "fugu": "released_fugu"}; ZBAR = 2.81; SEED = 14050; B = 10000; N = 4000


def impute(arms, ml_failed, lower_better, metrics):
    """arms: score dicts of the arms that played. Returns the imputed dict (worst for ML, best for a comparator) on every analysis14 metric; other keys from the worst/best-rebuffer arm."""
    base = (max if ml_failed else min)(arms.values(), key=lambda m: m["rebuffer_ratio"]); fake = dict(base)
    for k in metrics:
        v = [m[k] for m in arms.values() if k in m and m[k] is not None]
        if v: fake[k] = (max(v) if (k in lower_better) == ml_failed else min(v))
    return fake


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--report", required=True); ap.add_argument("--mode", choices=["verify", "unseal"], default="verify"); ap.add_argument("--out", required=True); ap.add_argument("--natural-slow-share", type=float, required=True)
    a = ap.parse_args(); rep = Path(a.report); prov = json.loads((rep / "provenance.json").read_text()); wins = json.loads((rep / "windows.json").read_text())
    if prov["verdict_input"] != "OK": print("REFUSED:", prov["refusal_reasons"]); sys.exit(2)
    if len(wins) != N: print(f"REFUSED: {len(wins)} windows != {N}"); sys.exit(2)
    persist = {w["i"]: [s for s, e in w["arms"].items() if e["status"] == "HARNESS_PERSIST"] for w in wins}; persist = {i: v for i, v in persist.items() if v}
    armfail = {w["i"]: [s for s, e in w["arms"].items() if e["status"] == "ARM_FAIL"] for w in wins}; armfail = {i: v for i, v in armfail.items() if v}
    bad = [(w["i"], s, e["status"]) for w in wins for s, e in w["arms"].items() if e["status"] not in ("ok", "HARNESS_PERSIST", "ARM_FAIL")]
    if bad: print("REFUSED: unresolved statuses", bad[:10]); sys.exit(2)
    print(f"{N} windows x 5 arms accounted; ARM failures: {sum(map(len, armfail.values()))}, HARNESS_PERSIST: {sum(map(len, persist.values()))} ({100.0 * len(persist) / N:.2f}% windows{' -> DEVIATION > 2%' if len(persist) > 0.02 * N else ''})")
    if a.mode == "verify": print("VERIFY PASS (nothing scored)"); return
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); om, hm = out / "UNSEAL_ONCE_MARKER.json", Path.home() / ".r18_unsealed"
    for m_ in (om, hm):
        if m_.exists(): print(f"UNSEAL REFUSED: {m_} exists (single look)"); sys.exit(3)
    mk = json.dumps({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "command": " ".join(sys.argv)}); om.write_text(mk); hm.write_text(mk)
    import fcabr.analysis as FA
    from fcabr.pipeline import gate as FG
    an = FA.scorer(); lower = set(getattr(an, "LOWER_BETTER", {"rebuffer_ratio"})); metrics = set(getattr(an, "SECONDARY", [])) | {"rebuffer_ratio", "yin_qoe_bitrate", "vmaf_mean"}
    sc = {r["i"]: r for r in map(json.loads, gzip.open(rep / "scores.jsonl.gz", "rt"))}; by_arm = {GN.get(s, s): [] for s in ARMS}
    for w in wins:
        i = w["i"]; played = sc[i]["arms"]
        for s in ARMS:
            st = w["arms"][s]["status"]
            if st == "HARNESS_PERSIST": continue
            m = played[s] if st == "ok" else impute(played, s == "ml", lower, metrics)
            by_arm[GN.get(s, s)].append({"i": i, "name": w["name"], "m": m, "stratum": None})
    class _A:
        def __init__(self, m): self._m = m
        def __getattr__(self, k): return getattr(self._m, k)
        def analyse(self, rws, *args, **kw):
            for r in rws:
                if r["i"] in persist: r["failed_sessions"] = persist[r["i"]]
            kw["natural_slow_share"] = a.natural_slow_share; kw["frozen_n"] = N; kw.pop("allow_incomplete", None); return self._m.analyse(rws, *args, **kw)
    res = FG.gate(_A(an), by_arm, seed=SEED, b=B); pz = dict(res["primary_z"]); bar = len(pz) == 10 and res["gate_holds"] and all(v is not None and v >= ZBAR for v in pz.values())
    v = {"R18_PASS": bool(bar), "gate_holds": res["gate_holds"], "min_z": min(pz.values()), "primary_z": pz, "arm_failures": {str(k): x for k, x in armfail.items()}, "harness_persist": {str(k): x for k, x in persist.items()},
         "verdict_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(), "command": " ".join(sys.argv)}
    (out / "r18_verdict.json").write_text(json.dumps(v, indent=1, default=float)); (out / "gate.json").write_text(json.dumps(res, indent=1, default=str))
    print("PRIMARY z:", {k: round(x, 2) for k, x in pz.items()}); print("R18 BAR:", "PASS" if bar else "FAIL"); sys.exit(0 if bar else 1)


if __name__ == "__main__":
    main()
