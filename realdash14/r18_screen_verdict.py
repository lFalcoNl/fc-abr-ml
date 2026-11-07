#!/usr/bin/env python3
"""R18 do-no-harm BROWSER SCREEN: data assembly + the registered gate statistics (DECISIONS 2026-11-06 21:52Z, 21:48Z correction, 22:03Z) in one file.
    python realdash14/r18_screen_verdict.py --mode verify|unseal --out DIR [--nslices N] [--arms ml,ml_brcal,ml_f1,dashjs_throughput]
verify: fetches claude/r18s-r{0,1}-<k> (each branch on its own, tips recorded), checks row_sha256, identity of every ML slot, completeness of every (window, arm, rep), failure classes; prints NO outcome value.
unseal: the same checks, then the statistics (ONCE only: marker in OUT and ~/.r18s_unsealed). Refuses on any missing (window, arm, rep), UNCLASSIFIED failure, row_sha256 mismatch, identity failure,
HARNESS failure with < 3 attempts (re-play pending) or > 2% ML first-rung mismatch (window-replays with a mismatch are left out of the analysis).
Rules. Failure classes: screen_report.classify (R16 A2 / 18:06Z). HARNESS with attempts >= 3 = HARNESS_PERSIST: complete case (that window-replay is dropped for that arm only). ARM failure of a candidate: that window-replay
gets the WORST value over the arms that played OK in it, per metric (max rebuffer, min VMAF, min Yin); ARM failure of R15 or Thr: the BEST value (min rebuffer, max VMAF, max Yin). Per window: mean over the available replays per arm.
Differences candidate - R15 per window; recording-clustered bootstrap B=4000 seed 18 (one draw matrix shared by all metrics/candidates). Per candidate PASS = rebuffer diff point < 0 AND its 80th bootstrap percentile < 0 AND dVMAF point >= -0.05
AND dVMAF 2.5th pct >= -0.10 AND dYin 2.5th pct >= -0.005 * |mean Yin of R15| (|.| so that a negative mean keeps the margin a tolerance; see README). Choice: largest rebuffer gain among passers, ties B (f1) then A (brcal).
Metrics (score_rows.score_window): rebuffer_ratio (lower better), vmaf_mean, yin_qoe_bitrate (higher better)."""
import argparse, collections, hashlib, json, subprocess, sys, time
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14"))
BASE = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
IDENT = {"r15": {"config": BASE, "tree_sha256": "b92fedbae67c7104e1af5d9d061db5de11461ef9659fff5360b2a16de9b2adb1"},
         "brcal": {"config": BASE + "_brcal", "tree_sha256": "f57854845bff8ca46b4a071bd0a06a4e26fa7f318847a2f7a6620d49cd327678"},
         "f1": {"config": BASE + "_bf0.15_g1.5", "tree_sha256": "423c7f6315ac77e396ed1fc51c0d3bc164a5781b0389141cb34a53f99edf5e2e"}}
SLOT = {"r15": "ml", "brcal": "ml_brcal", "f1": "ml_f1", "thr": "dashjs_throughput"}
CANDS = ["f1", "brcal"]                       # tie order: B (f1) first, then A (brcal)
METRICS = ("rebuffer_ratio", "vmaf_mean", "yin_qoe_bitrate"); LOWER = {"rebuffer_ratio"}
B_BOOT, SEED, REPS = 4000, 18, (0, 1)
WEEKS = ["rp13", "dev4"]; OFF = {"rp13": 0, "dev4": 200000}


# ---------------------------------------------------------------- loading (git + logs); the pure functions below take its output
def load_sessions(nslices, labels, tmp):
    """-> (sessions {(week, i, rep): {slot: entry}}, rows_seen {(week,i,rep): set(slots in the row)}, prov pieces). entry: status ok|FAIL + values / error info."""
    import score_rows as SR
    from screen_report import git, show
    vmaf = json.loads((ROOT / "pipeline/r14/media/vmaf_table.json").read_text()); ssim = json.loads((ROOT / "pipeline/r14/media/ssim_table.json").read_text())
    sess, seen, tips, missing, envs, chk, bad = {}, {}, {}, [], set(), 0, 0
    h_reset = set()          # keys whose primary-branch data was replaced by a re-play branch (r18sH, registered 2026-11-07: whole-key replacement, only where the primary key is not complete)
    for pfx in ("r18s", "r18sH"):
      for rep in REPS:
        for k in range(nslices):
            b = f"claude/{pfx}-r{rep}-{k}"; r = git("fetch", "-q", "origin", f"+refs/heads/{b}:refs/remotes/origin/{b}")
            tip = git("rev-parse", "-q", "--verify", f"refs/remotes/origin/{b}").stdout.decode().strip() if r.returncode == 0 else None
            if not tip:
                if pfx == "r18s": missing.append(b)
                continue
            tips[b] = tip
            for w in WEEKS:
                rel = f"realdash14/runs/r18screen/{pfx}_{w}_r{rep}_{k}.jsonl"; rb, lb = show(f"origin/{b}", rel), show(f"origin/{b}", rel + ".logs.jsonl.gz")
                if rb is None: continue
                rows = {json.loads(l)["i"]: json.loads(l) for l in rb.decode().splitlines() if l.strip()}; cpu = {}
                for i, row in rows.items():
                    if pfx == "r18sH" and (w, i, rep) not in h_reset:
                        h_reset.add((w, i, rep)); sess.pop((w, i, rep), None); seen.pop((w, i, rep), None)
                    envs.add(json.dumps(row.get("env"), sort_keys=True)); seen[(w, i, rep)] = set(row["arms"])
                    for slot, arm in row["arms"].items():
                        if "error" in arm: sess.setdefault((w, i, rep), {})[slot] = {"status": "FAIL", "error": arm["error"], "started": False, "attempts": arm.get("attempts")}
                if lb is None: continue
                lp = tmp / f"{b.replace('/', '_')}_{w}.gz"; lp.write_bytes(lb)
                for win in SR.iter_windows(lp):
                    row = rows.get(win["i"])
                    if row is not None and "row_sha256" in row:
                        chk += 1; bad += row["row_sha256"] != hashlib.sha256(json.dumps(win).encode()).hexdigest()
                    for slot, Lg in win["logs"].items():
                        started = any(e["type"] == "segment_loaded" for e in Lg["events"]); reqs = ((Lg.get("extra") or {}).get("requests")) or []
                        arms, nbad = SR.score_window({"i": win["i"], "logs": {slot: Lg}}, vmaf, ssim); cand = ((((Lg.get("extra") or {}).get("meta")) or {}).get("candidate")) or {}
                        if slot in arms and not nbad and all(arms[slot].get(m) is not None for m in METRICS):
                            sc = arms[slot]; sess.setdefault((w, win["i"], rep), {})[slot] = {"status": "ok", **{m: sc[m] for m in METRICS}, "first_rung": sc.get("first_rung"),
                                "identity": (cand.get("config"), cand.get("tree_sha256"), cand.get("frozen_verified")) if slot.startswith("ml") else None}
                        else: sess.setdefault((w, win["i"], rep), {})[slot] = {"status": "FAIL", "error": "unscorable log", "started": started, "zero_media": (not started and not reqs), "attempts": None}
    return sess, seen, {"tips": tips, "branches_missing": missing, "row_sha256": {"checked": chk, "mismatch": int(bad)}, "env_values": sorted(envs)}


# ---------------------------------------------------------------- pure assembly
def assemble(sessions, seen, windows, nslices, labels):
    """windows: list of {week, i, name, recording} in per-week list order. Returns (recs, prov): recs[(week,i,rep)] = {label: {"status": ok|ARM_FAIL|HARNESS_PERSIST, metrics...}}."""
    from screen_report import classify
    pos = {}
    for w in WEEKS:
        for j, x in enumerate([x for x in windows if x["week"] == w]): pos[(w, x["i"])] = j
    recs, classes, unclass, ident_bad, replay, nores = {}, collections.Counter(), [], [], [], []
    for x in windows:
        for rep in REPS:
            key = (x["week"], x["i"], rep); d = sessions.get(key, {}); out = {}
            for L in labels:
                slot = SLOT[L]; e = d.get(slot)
                if e is None:
                    out[L] = {"status": "UNCLASSIFIED"}; unclass.append((x["week"], x["i"], rep, L)); classes["UNCLASSIFIED"] += 1; continue
                if e["status"] == "ok":
                    if L != "thr":
                        idt = e["identity"]; I = IDENT[L]
                        if not (idt and idt[0] == I["config"] and idt[1] == I["tree_sha256"] and idt[2] is True): out[L] = {"status": "IDENTITY_FAIL"}; ident_bad.append((x["week"], x["i"], rep, L)); classes["IDENTITY_FAIL"] += 1; continue
                    out[L] = {"status": "ok", **{m: e[m] for m in METRICS}, "first_rung": e.get("first_rung")}
                else:
                    cl = classify(e.get("error"), e.get("started"), e.get("zero_media", False)); final = cl == "HARNESS" and (e.get("attempts") or 0) >= 3
                    st = "UNCLASSIFIED" if cl == "UNCLASSIFIED" else ("HARNESS_PERSIST" if final else ("HARNESS_REPLAY" if cl == "HARNESS" else "ARM_FAIL"))
                    out[L] = {"status": st}; classes[st] += 1
                    if st == "UNCLASSIFIED": unclass.append((x["week"], x["i"], rep, L))
                    if st == "HARNESS_REPLAY": replay.append((x["week"], x["i"], rep, L))
            fr = {v.get("first_rung") for L, v in out.items() if L != "thr" and v["status"] == "ok" and v.get("first_rung") is not None}
            out["_first_rung_mismatch"] = len(fr) > 1; recs[key] = out
    # imputation (per window-replay, per metric)
    imputed = collections.Counter(); noimp = []
    for key, out in recs.items():
        okv = [v for L, v in out.items() if L in SLOT and v["status"] == "ok"]
        for L, v in list(out.items()):
            if L not in SLOT or v["status"] != "ARM_FAIL": continue
            if not okv: out[L] = {"status": "DROP_NO_OK_ARM"}; noimp.append((*key, L)); continue
            worst = L in CANDS                                   # candidate: worst over the arms played; R15 / Thr: best
            imp = {m: ((max if (m in LOWER) == worst else min)(o[m] for o in okv)) for m in METRICS}
            out[L] = {"status": "ARM_FAIL", **imp}; imputed[L] += 1
    nmm = sum(1 for o in recs.values() if o["_first_rung_mismatch"])
    reasons = [r for r, c in (("unclassified or missing (window, arm, rep)", unclass), ("identity failures", ident_bad), ("HARNESS failures with < 3 attempts await a re-play", replay),
                              (">2% ML first-rung mismatch", nmm > 0.02 * len(recs))) if c]
    prov = {"n_windows": len(windows), "n_window_replays": len(recs), "failure_classes": dict(classes), "arm_failures_imputed_per_label": dict(imputed), "no_ok_arm_dropped": len(noimp),
            "first_rung_mismatch_window_replays": nmm, "unclassified": [list(u) for u in unclass], "identity_failures": [list(u) for u in ident_bad], "replay_pending": [list(u) for u in replay]}
    return recs, prov, reasons


def window_means(recs, windows, labels):
    """per window and label: mean over the available replays (HARNESS_PERSIST / dropped / first-rung-mismatch window-replays left out). -> {(week,i): {label: {metric: mean}}}"""
    res = {}
    for x in windows:
        acc = {L: {m: [] for m in METRICS} for L in labels}
        for rep in REPS:
            o = recs[(x["week"], x["i"], rep)]
            if o["_first_rung_mismatch"]: continue
            for L in labels:
                if o[L]["status"] in ("ok", "ARM_FAIL"):
                    for m in METRICS: acc[L][m].append(o[L][m])
        res[(x["week"], x["i"])] = {L: {m: float(np.mean(v)) for m, v in a.items()} for L, a in acc.items() if a["rebuffer_ratio"]}
    return res


# ---------------------------------------------------------------- statistics
def cluster_boot(cnt, rec_ix, nrec, vals):
    """recording-clustered bootstrap mean of vals: cnt (B, nrec) = how often each recording is drawn; rec_ix per-window recording index. Returns array (B,)."""
    S = np.bincount(rec_ix, weights=vals, minlength=nrec); n = np.bincount(rec_ix, minlength=nrec).astype(float)
    return (cnt @ S) / np.maximum(cnt @ n, 1e-300)


def statistics(wm, windows, labels, B=B_BOOT, seed=SEED):
    recs_ = sorted({x["recording"] for x in windows}); ri = {r: k for k, r in enumerate(recs_)}; rec_of = {(x["week"], x["i"]): ri[x["recording"]] for x in windows}
    draws = np.random.default_rng(seed).integers(0, len(recs_), (B, len(recs_))); draws = np.stack([np.bincount(r, minlength=len(recs_)) for r in draws]).astype(float)
    out = {}

    def diff(a, b, m):
        ids = [k for k in wm if a in wm[k] and b in wm[k]]
        v = np.array([wm[k][a][m] - wm[k][b][m] for k in ids]); rx = np.array([rec_of[k] for k in ids]); bs = cluster_boot(draws, rx, len(recs_), v)
        return {"n": len(ids), "point": float(v.mean()), "p2.5": float(np.percentile(bs, 2.5)), "p80": float(np.percentile(bs, 80)), "p97.5": float(np.percentile(bs, 97.5))}, ids
    for c in [c for c in CANDS if c in labels]:
        reb, ids = diff(c, "r15", "rebuffer_ratio"); vm, _ = diff(c, "r15", "vmaf_mean"); yq, _ = diff(c, "r15", "yin_qoe_bitrate")
        my = float(np.mean([wm[k]["r15"]["yin_qoe_bitrate"] for k in ids])); margin = 0.005 * abs(my)
        ok = {"reb_point_lt0": reb["point"] < 0, "reb_p80_lt0": reb["p80"] < 0, "dvmaf_point_ge_-0.05": vm["point"] >= -0.05, "dvmaf_p2.5_ge_-0.10": vm["p2.5"] >= -0.10, "dyin_p2.5_ge_-0.5pct_mean_r15": yq["p2.5"] >= -margin}
        mt, _ = diff(c, "thr", "rebuffer_ratio") if "thr" in labels else (None, None)
        out[c] = {"rebuffer_cand_minus_r15": reb, "vmaf_cand_minus_r15": vm, "yin_cand_minus_r15": yq, "mean_yin_r15": my, "yin_margin_used": margin, "yin_margin_literal_signed": -0.005 * my,
                  "rules": ok, "pass": all(ok.values()), "descriptive_ml_minus_thr_rebuffer": (diff(c, "thr", "rebuffer_ratio")[0] if "thr" in labels else None)}
    if "thr" in labels: out["r15_descriptive_ml_minus_thr_rebuffer"] = diff("r15", "thr", "rebuffer_ratio")[0]
    passers = [c for c in CANDS if c in out and out[c]["pass"]]
    best = min((round(out[c]["rebuffer_cand_minus_r15"]["point"], 12) for c in passers), default=None)
    choice = next((c for c in CANDS if c in passers and round(out[c]["rebuffer_cand_minus_r15"]["point"], 12) == best), None)
    return {"candidates": out, "passers": passers, "choice": choice or "R15 (frozen, unchanged)"}


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--mode", choices=["verify", "unseal"], required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--nslices", type=int, required=True, help="number of slices every worker run used (SLICE/NSLICES)"); ap.add_argument("--arms", default="ml,ml_brcal,ml_f1,dashjs_throughput", help="the arm list the runs used (R18S_ARMS)")
    a = ap.parse_args(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True); tmp = out / "tmp"; tmp.mkdir(exist_ok=True)
    slots = a.arms.split(","); labels = [L for L in ("r15", "brcal", "f1", "thr") if SLOT[L] in slots]
    windows = json.loads((ROOT / "realdash14/lists/r18_screen200.json").read_text()); assert len(windows) == 200
    sessions, seen, lp = load_sessions(a.nslices, labels, tmp)
    recs, prov, reasons = assemble(sessions, seen, windows, a.nslices, labels)
    if lp["row_sha256"]["mismatch"]: reasons.append("row_sha256 mismatch")
    if len(lp["env_values"]) != 1 or "null" in lp["env_values"]: reasons.append("Chrome/torch environment identity not a single value (G12)")
    prov.update(lp); prov["report_commit"] = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(); prov["command"] = " ".join(sys.argv); prov["refusal_reasons"] = reasons
    prov["list_sha256"] = hashlib.sha256((ROOT / "realdash14/lists/r18_screen200.json").read_bytes()).hexdigest()
    (out / "provenance.json").write_text(json.dumps(prov, indent=1, default=list))
    print("branches found", len(lp["tips"]), "missing", len(lp["branches_missing"]), "| failure classes", prov["failure_classes"], "| first-rung mismatch window-replays", prov["first_rung_mismatch_window_replays"], "| row_sha256", lp["row_sha256"], "| env values", len(lp["env_values"]))
    print("tips:", {k.split("claude/")[1]: v[:8] for k, v in lp["tips"].items()})
    if reasons: print("REFUSED:", reasons); sys.exit(2)
    if a.mode == "verify": print(f"VERIFY PASS: {len(windows)} windows x {len(labels)} arms x 2 reps accounted (nothing scored)"); return
    om, hm = out / "UNSEAL_ONCE_MARKER.json", Path.home() / ".r18s_unsealed"
    for m_ in (om, hm):
        if m_.exists(): print(f"UNSEAL REFUSED: {m_} exists (single look)"); sys.exit(3)
    mk = json.dumps({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "command": " ".join(sys.argv)}); om.write_text(mk); hm.write_text(mk)
    res = statistics(window_means(recs, windows, labels), windows, labels); res["provenance"] = {k: prov[k] for k in ("report_commit", "list_sha256", "tips", "failure_classes", "arm_failures_imputed_per_label", "first_rung_mismatch_window_replays")}
    (out / "r18_screen_verdict.json").write_text(json.dumps(res, indent=1, default=float))
    for c, r in res["candidates"].items():
        if "rules" not in r: continue
        print(c, "PASS" if r["pass"] else "FAIL", "| reb", {k: round(v, 6) for k, v in r["rebuffer_cand_minus_r15"].items()}, "| dVMAF", {k: round(v, 4) for k, v in r["vmaf_cand_minus_r15"].items()}, "| dYin p2.5", round(r["yin_cand_minus_r15"]["p2.5"], 4), "margin", round(r["yin_margin_used"], 4), r["rules"],
              "| descriptive ML-Thr reb", {k: round(v, 6) for k, v in r["descriptive_ml_minus_thr_rebuffer"].items()} if r["descriptive_ml_minus_thr_rebuffer"] else None)
    print("CHOICE:", res["choice"])


if __name__ == "__main__":
    main()
