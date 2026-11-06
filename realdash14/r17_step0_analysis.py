#!/usr/bin/env python3
"""R17 Step 0 analysis (R17_PREREG G4; committed BEFORE Step 0 runs). Sanity replay of R15 and ThroughputRule on the 10 burned windows, 5 replays (REP 0..4) per window per arm, interleaved, blind.
    python realdash14/r17_step0_analysis.py --out DIR [--reps 5] [--identity-table T.json]
Statistic: per window, mean over replays of R15 rebuffer minus mean over replays of Thr rebuffer; pooled (mean) over windows. REPRODUCES iff the 20th percentile of the window-clustered bootstrap
(B = 4000, seed 17) of that pooled mean is > 0 (one-sided 80% bound); otherwise R17 STOPS (target is noise). HARNESS failures (exact pre-playback messages / a log with zero media requests, attempts < 3) are re-run, up to 3 attempts
(the script lists them); an ARM failure (playback started but not finished, torn logs) is imputed as the worst of the two arms on that window and replay. Rows are blind: central scoring from the hashed logs,
row_sha256 verified; R15 identity (config, tree_sha256, frozen_verified) must equal the table (default: the frozen base b92fedba). Refuses on UNCLASSIFIED failures, missing replays or identity problems."""
import argparse, hashlib, json, subprocess, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14"))
import score_rows as SR  # noqa: E402
from screen_report import classify, git, show  # noqa: E402
BASE = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
BASE_TREE = "b92fedbae67c7104e1af5d9d061db5de11461ef9659fff5360b2a16de9b2adb1"


def boot_means(d, recs, B=4000, seed=17):
    """Window-clustered bootstrap distribution of the pooled mean of the per-window differences d (clusters = recordings), seed 17."""
    x = np.array(d, float); rs = sorted(set(recs)); ix = {r_: [k for k, y in enumerate(recs) if y == r_] for r_ in rs}
    rng = np.random.default_rng(seed); bs = np.empty(B)
    for b in range(B):
        sel = [k for p in rng.integers(0, len(rs), len(rs)) for k in ix[rs[p]]]; bs[b] = x[sel].mean()
    return bs


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--reps", type=int, default=5); ap.add_argument("--identity-table", default=""); ap.add_argument("--B", type=int, default=4000)
    a = ap.parse_args(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True); tmp = out / "tmp"; tmp.mkdir(exist_ok=True)
    ids = json.loads((ROOT / "realdash14/lists/r17_step0_rp13.json").read_text()); meta = json.loads((ROOT / "realdash14/lists/r17_step0.json").read_text())["windows"]; rec = {w["id"]: str(w["name"]).split("#")[0] for w in meta}
    ident = (json.loads(Path(a.identity_table).read_text()).get("labels", {}).get("r15") if a.identity_table else {"config": BASE, "tree_sha256": BASE_TREE})
    vmaf = json.loads((ROOT / "pipeline/r14/media/vmaf_table.json").read_text()); ssim = json.loads((ROOT / "pipeline/r14/media/ssim_table.json").read_text())
    val = {}; status = {}; replay = []; unclass = []; ident_bad = []; prov = {"report_commit": git("rev-parse", "HEAD").stdout.decode().strip(), "command": " ".join(sys.argv), "tips": {}, "branches_missing": [], "row_sha256_mismatch": 0}
    for rep in range(a.reps):
        b = f"claude/r17-step0-{rep}"; r = git("fetch", "-q", "origin", f"+refs/heads/{b}:refs/remotes/origin/{b}")
        if r.returncode != 0: prov["branches_missing"].append(b); continue
        ref = f"origin/{b}"; prov["tips"][b] = git("rev-parse", ref).stdout.decode().strip()
        rel = f"realdash14/runs/r17step0/r17step0_rep{rep}.jsonl"; rb, lb = show(ref, rel), show(ref, rel + ".logs.jsonl.gz")
        rows = {json.loads(l)["i"]: json.loads(l) for l in (rb or b"").decode().splitlines() if l.strip()}
        for i, rr in rows.items():
            for slot, arm in rr["arms"].items():
                if "error" in arm: status[(rep, i, slot)] = ("FAIL", arm["error"], arm.get("attempts"), False, False)
        if lb is not None:
            lp = tmp / f"rep{rep}.gz"; lp.write_bytes(lb)
            for win in SR.iter_windows(lp):
                rr = rows.get(win["i"])
                if rr is not None and "row_sha256" in rr and rr["row_sha256"] != hashlib.sha256(json.dumps(win).encode()).hexdigest(): prov["row_sha256_mismatch"] += 1
                for slot, Lg in win["logs"].items():
                    started = any(e["type"] == "segment_loaded" for e in Lg["events"]); reqs = ((Lg.get("extra") or {}).get("requests")) or []
                    arms, bad = SR.score_window({"i": win["i"], "logs": {slot: Lg}}, vmaf, ssim)
                    if slot in arms and not bad:
                        val[(rep, win["i"], slot)] = arms[slot]["rebuffer_ratio"]; status[(rep, win["i"], slot)] = ("ok", None, None, started, not reqs)
                        if slot == "ml":
                            c = (((Lg.get("extra") or {}).get("meta") or {}).get("candidate")) or {}
                            if not (c.get("config") == ident["config"] and c.get("tree_sha256") == ident["tree_sha256"] and c.get("frozen_verified") is True): ident_bad.append((rep, win["i"], c.get("config")))
                    else: status[(rep, win["i"], slot)] = ("FAIL", "unscorable log", None, started, not started and not reqs)
    # classification
    cls = {}
    for key, (st, err, att, started, zero) in status.items():
        if st == "ok": cls[key] = "ok"; continue
        c = classify(err, started, zero); c = "HARNESS_PERSIST" if (c == "HARNESS" and (att or 0) >= 3) else c; cls[key] = c
        if c == "HARNESS": replay.append({"rep": key[0], "window": key[1], "arm": key[2]})
        if c == "UNCLASSIFIED": unclass.append(list(key))
    missing = [(rep, i, s) for rep in range(a.reps) for i in ids for s in ("ml", "dashjs_throughput") if (rep, i, s) not in status]
    prov.update({"failure_classes": {k: sum(1 for v in cls.values() if v == k) for k in set(cls.values())}, "replay_list_harness": replay, "unclassified": unclass, "missing_sessions": len(missing), "identity_failures": len(ident_bad), "expected_sessions": a.reps * len(ids) * 2})
    reasons = [n for n, c in (("branches missing", prov["branches_missing"]), ("missing sessions", missing), ("unclassified failures", unclass), ("identity failures", ident_bad), ("row_sha256 mismatch", prov["row_sha256_mismatch"]), ("HARNESS failures await re-run (<= 3 attempts)", replay)) if c]
    prov["input"] = "REFUSED" if reasons else "OK"; prov["refusal_reasons"] = reasons
    (out / "step0_provenance.json").write_text(json.dumps(prov, indent=1, default=str)); print(json.dumps({k: prov[k] for k in ("input", "refusal_reasons", "failure_classes", "expected_sessions", "missing_sessions")}, indent=1))
    if reasons: print("STEP 0 INPUT REFUSED:", reasons); sys.exit(2)
    # per (replay, window): value with ARM-failure imputation (worst of the 2 arms on that window and replay); HARNESS_PERSIST pairs are left out (complete case)
    d = []; w_used = []
    for i in ids:
        r15, thr = [], []
        for rep in range(a.reps):
            v = {s: val.get((rep, i, s)) for s in ("ml", "dashjs_throughput")}; c = {s: cls[(rep, i, s)] for s in v}
            if "HARNESS_PERSIST" in c.values(): continue
            for s in v:
                if v[s] is None and c[s] == "ARM":
                    others = [x for x in (val.get((rep, i, "ml")), val.get((rep, i, "dashjs_throughput"))) if x is not None]
                    v[s] = max(others) if others else None
            if v["ml"] is None or v["dashjs_throughput"] is None: continue
            r15.append(v["ml"]); thr.append(v["dashjs_throughput"])
        if r15: d.append(float(np.mean(r15) - np.mean(thr))); w_used.append(i)
    x = np.array(d); recs = [rec[i] for i in w_used]; bs = boot_means(d, recs, a.B)
    p20 = float(np.percentile(bs, 20)); res = {"windows": w_used, "per_window_R15_minus_Thr_replay_mean": d, "pooled_mean": float(x.mean()), "bootstrap_p20": p20, "B": a.B, "seed": 17, "REPRODUCES": bool(p20 > 0), "input_hash_step0_list": hashlib.sha256((ROOT / "realdash14/lists/r17_step0_rp13.json").read_bytes()).hexdigest()}
    (out / "step0_result.json").write_text(json.dumps(res, indent=1)); print("per-window R15-Thr replay means:", dict(zip(w_used, [round(v, 5) for v in d])))
    print(f"pooled mean {x.mean():.5f} | 20th percentile of the window-clustered bootstrap {p20:.5f} | REPRODUCES: {res['REPRODUCES']}" + ("" if res["REPRODUCES"] else " -> R17 STOPS (target is noise)"))


if __name__ == "__main__":
    main()
