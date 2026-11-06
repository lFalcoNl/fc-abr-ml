#!/usr/bin/env python3
"""R18 data assembly (PRE-FREEZE, NOT REGISTERED; handoff B1/identity/never-played rules): windows.json + scores.jsonl.gz + provenance.json from the blind five-arm run.
    python realdash14/r18_report.py --out DIR --n 45 [--expect 4000] [--tier-names tier_names.json]
Branches claude/r18-K (original), claude/r18R-K (reassigned), claude/r18H-K (re-play); each fetched on its own with its return code; ONE source branch per window: original if complete, else r18H (K1).
Per (window, arm): ok | HARNESS (exact pre-playback messages / a log with zero media requests, attempts < 3: re-play) | HARNESS_PERSIST (attempts >= 3: final, complete case) | ARM (never re-played; "player error",
"produced no result", Fugu 1100 s timeout, torn logs of a started session) | UNCLASSIFIED (refuse) | IDENTITY_FAIL (ML (config, tree_sha256, frozen_verified) != the frozen R15: voids the slice, refuse) | MISSING (never played:
listed for re-play). verdict_input is OK only if every one of the expect x 5 (window, arm) pairs is a row or a classified failure, exactly one Chrome/torch identity value exists, row_sha256 matches and the ML first-rung
deviates from the modal rung on <= 2% of windows. Writes replay_sessions.json ({window: [arms]}) for r18_run.sh R18_REPLAY_LIST (HARNESS + MISSING only)."""
import argparse, collections, gzip, hashlib, json, subprocess, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14"))
import score_rows as SR  # noqa: E402
from screen_report import classify, choose_source, git, show, sha  # noqa: E402
ARMS = ["ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"]
BASE = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"; BASE_TREE = "b92fedbae67c7104e1af5d9d061db5de11461ef9659fff5360b2a16de9b2adb1"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--n", type=int, default=45); ap.add_argument("--expect", type=int, default=4000); ap.add_argument("--prefix", default="r18")
    a = ap.parse_args(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True); tmp = out / "tmp"; tmp.mkdir(exist_ok=True)
    vmaf = json.loads((ROOT / "pipeline/r14/media/vmaf_table.json").read_text()); ssim = json.loads((ROOT / "pipeline/r14/media/ssim_table.json").read_text())
    prov = {"report_commit": git("rev-parse", "HEAD").stdout.decode().strip(), "command": " ".join(sys.argv), "n_expected_windows": a.expect, "expected_ml_identity": {"config": BASE, "tree_sha256": BASE_TREE, "frozen_verified": True},
            "input_hashes": {p: sha(ROOT / p) for p in ["realdash14/r18_report.py", "realdash14/r18_verdict.py", "realdash14/score_rows.py", "pipeline/r14/metrics/score_session.py", "realdash14/onscreen.py", "pipeline/r14/media/vmaf_table.json", "pipeline/r14/media/ssim_table.json"]}}
    prefixes = [a.prefix, a.prefix + "R", a.prefix + "H"]; branches = {}
    for pf in prefixes:
        for k in range(a.n):
            b = f"claude/{pf}-{k}"; r = git("fetch", "-q", "origin", f"+refs/heads/{b}:refs/remotes/origin/{b}")
            tip = git("rev-parse", "-q", "--verify", f"refs/remotes/origin/{b}").stdout.decode().strip() if r.returncode == 0 else None
            branches[(pf, k)] = {"branch": b, "tip": tip}
    prov["tips"] = {v["branch"]: v["tip"] for v in branches.values() if v["tip"]}; prov["branches_missing_count"] = sum(1 for v in branches.values() if not v["tip"])
    sess = {}; names = {}; envs = set(); rowsha_bad = rowsha_checked = 0; scores = {}
    for (pf, k), bi in branches.items():
        if not bi["tip"]: continue
        ref = f"origin/{bi['branch']}"; rel = f"realdash14/runs/r18/r18_{k}.jsonl"; rb, lb = show(ref, rel), show(ref, rel + ".logs.jsonl.gz")
        if rb is None: continue
        d = {}; rows = {json.loads(l)["i"]: json.loads(l) for l in rb.decode().splitlines() if l.strip()}
        for i, r in rows.items():
            names[i] = r.get("name"); envs.add(json.dumps(r.get("env"), sort_keys=True))
            for slot, arm in r["arms"].items():
                if "error" in arm: d[(i, slot)] = {"status": "FAIL", "error": arm["error"], "started": False, "attempts": arm.get("attempts")}
        if lb is not None:
            lp = tmp / f"{pf}_{k}.gz"; lp.write_bytes(lb)
            for win in SR.iter_windows(lp):
                r = rows.get(win["i"])
                if r is not None and "row_sha256" in r: rowsha_checked += 1; rowsha_bad += r["row_sha256"] != hashlib.sha256(json.dumps(win).encode()).hexdigest()
                for slot, Lg in win["logs"].items():
                    started = any(e["type"] == "segment_loaded" for e in Lg["events"]); reqs = ((Lg.get("extra") or {}).get("requests")) or []
                    arms, bad = SR.score_window({"i": win["i"], "logs": {slot: Lg}}, vmaf, ssim); cand = ((((Lg.get("extra") or {}).get("meta")) or {}).get("candidate")) or {}
                    if slot in arms and not bad:
                        d[(win["i"], slot)] = {"status": "ok", "first_rung": arms[slot].get("first_rung"), "identity": (cand.get("config"), cand.get("tree_sha256"), cand.get("frozen_verified")) if slot == "ml" else None}
                        scores[(pf, k, win["i"], slot)] = arms[slot]
                    else: d[(win["i"], slot)] = {"status": "FAIL", "error": "unscorable log", "started": started, "zero_media": (not started and not reqs)}
        sess[(pf, k)] = d
    prov["row_sha256"] = {"checked": rowsha_checked, "mismatch": int(rowsha_bad)}; prov["env_values"] = sorted(envs); env_bad = len(envs) != 1 or "null" in envs
    ident_ok = lambda e: bool(e.get("identity") and e["identity"] == (BASE, BASE_TREE, True))  # noqa: E731
    windows = []; classes = collections.Counter(); per_arm = collections.defaultdict(collections.Counter); replay = collections.defaultdict(list); unclass = []; ident_bad = []; ml_fr = []
    scores_out = gzip.open(out / "scores.jsonl.gz", "wt")
    for i in range(a.expect):
        k = i % a.n                                                               # strided slices: list id % N == K
        cands = [(pf, k) for pf in prefixes if sess.get((pf, k))]
        complete = lambda src: all((sess[src].get((i, s)) or {}).get("status") == "ok" and (s != "ml" or ident_ok(sess[src][(i, s)])) for s in ARMS)  # noqa: E731
        src = choose_source([c for c in cands if not c[0].endswith("H")] + [c for c in cands if c[0].endswith("H")], complete)
        rec = {"i": i, "name": names.get(i), "recording": str(names.get(i)).split("#")[0], "slice": k, "source": branches[src]["branch"] if src else None, "arms": {}}
        for s in ARMS:
            e = sess[src].get((i, s)) if src else None
            if e is None:
                rec["arms"][s] = {"status": "MISSING"}; classes["MISSING"] += 1; per_arm[s]["MISSING"] += 1; replay[i].append(s); continue
            if e["status"] == "ok":
                if s == "ml" and not ident_ok(e): rec["arms"][s] = {"status": "IDENTITY_FAIL", "identity": e["identity"]}; ident_bad.append((i, s)); classes["IDENTITY_FAIL"] += 1; per_arm[s]["IDENTITY_FAIL"] += 1; continue
                rec["arms"][s] = {"status": "ok", "first_rung": e["first_rung"]}; per_arm[s]["ok"] += 1
                if s == "ml": ml_fr.append(e["first_rung"])
            else:
                cl = classify(e.get("error"), e.get("started"), e.get("zero_media", False)); final = cl == "HARNESS" and (e.get("attempts") or 0) >= 3
                st = "HARNESS_PERSIST" if final else ("UNCLASSIFIED" if cl == "UNCLASSIFIED" else cl + "_FAIL"); rec["arms"][s] = {"status": st, "error": str(e.get("error"))[:200], "attempts": e.get("attempts")}
                classes[st] += 1; per_arm[s][st] += 1
                if cl == "UNCLASSIFIED": unclass.append((i, s))
                if cl == "HARNESS" and not final: replay[i].append(s)
        sc = {s: scores[(src[0], src[1], i, s)] for s in ARMS if src and (src[0], src[1], i, s) in scores and rec["arms"][s]["status"] == "ok"}
        scores_out.write(json.dumps({"i": i, "name": names.get(i), "arms": sc}) + "\n"); windows.append(rec)
    scores_out.close()
    mode = max(set(ml_fr), key=ml_fr.count) if ml_fr else None; dev = sum(1 for x in ml_fr if x != mode)
    prov.update({"classes": dict(classes), "per_arm": {k_: dict(v) for k_, v in per_arm.items()}, "replay_sessions": {str(k_): v for k_, v in replay.items()}, "unclassified": [list(x) for x in unclass], "identity_failures": [list(x) for x in ident_bad],
                 "ml_first_rung_modal": mode, "ml_first_rung_deviating": dev, "ml_first_rung_deviation_pct": 100.0 * dev / max(1, len(ml_fr))})
    reasons = [n for n, c in (("unclassified failures", unclass), ("identity failures (voids the slice; re-play elsewhere)", ident_bad), ("row_sha256 mismatch", rowsha_bad), ("Chrome/torch identity not a single value", env_bad),
                              ("ML first-rung deviates on > 2% of windows", dev > 0.02 * max(1, len(ml_fr))), ("sessions never played / HARNESS failures await a re-play on r18H-<slice>", replay)) if c]
    prov["verdict_input"] = "REFUSED" if reasons else "OK"; prov["refusal_reasons"] = reasons
    (out / "replay_sessions.json").write_text(json.dumps({str(k_): v for k_, v in replay.items()})); (out / "windows.json").write_text(json.dumps(windows)); (out / "provenance.json").write_text(json.dumps(prov, indent=1))
    print(json.dumps({k_: prov[k_] for k_ in ("report_commit", "verdict_input", "refusal_reasons", "classes", "row_sha256")}, indent=1)); print("per arm:", prov["per_arm"])


if __name__ == "__main__":
    main()
