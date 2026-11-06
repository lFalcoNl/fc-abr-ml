#!/usr/bin/env python3
"""R17 screen data assembly (A1-A3, A6, A8 and the 17:59Z/18:06Z rules, applied unchanged): windows.json + provenance.json from the INTERLEAVED blind screen run (one row per window, all arms in the row).
    python realdash14/r17_report.py --out DIR --identity-table T.json [--n 45] [--screen-set screen]
Branches claude/r17-screenH-K (full re-play), claude/r17-screen-K, claude/r17-screenR-K, each fetched on its own with its return code recorded; one source branch per window; HARNESS (exact pre-playback
messages or a log proving zero media requests; attempts >= 3 = HARNESS_PERSIST) / ARM / UNCLASSIFIED (refuse); ML identity (config, tree_sha256, frozen_verified) must equal the registered table
(labels r15, f1, f2: slot ml, ml_f1, ml_f2); first-rung mismatch over the ML arms only; row_sha256 verified (rows are blind)."""
import argparse, collections, hashlib, json, subprocess, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14"))
import score_rows as SR  # noqa: E402
from screen_report import classify, ml_first_rung_mismatch, choose_source, git, show, sha  # noqa: E402
OFF = {"rp13": 0, "rp9": 100000, "dev4": 200000}
WEEKS = ["rp13", "dev4"]; THR = "dashjs_throughput"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--identity-table", required=True); ap.add_argument("--n", type=int, default=45)
    ap.add_argument("--expect", type=int, default=416); ap.add_argument("--tag", default="r17scr"); ap.add_argument("--outdir", default="r17screen"); ap.add_argument("--list-prefix", default="r17_screen"); ap.add_argument("--branch-prefix", default="r17-screen")
    a = ap.parse_args(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True); tmp = out / "tmp"; tmp.mkdir(exist_ok=True)
    vmaf = json.loads((ROOT / "pipeline/r14/media/vmaf_table.json").read_text()); ssim = json.loads((ROOT / "pipeline/r14/media/ssim_table.json").read_text())
    ident = json.loads(Path(a.identity_table).read_text()); ident = ident.get("labels", ident); cands = [k for k in ident if k != "r15"]; labels = ["r15"] + cands
    slotof = {L: ("ml" if L == "r15" else "ml_" + L) for L in labels}; slotof[THR] = THR; keys = labels + [THR]
    lists = {w: json.loads((ROOT / f"realdash14/lists/{a.list_prefix}_{w}.json").read_text()) for w in WEEKS if (ROOT / f"realdash14/lists/{a.list_prefix}_{w}.json").exists()}
    exp_windows = [(w, i) for w in lists for i in lists[w]]; assert len(exp_windows) == a.expect, f"expected {a.expect} windows, lists give {len(exp_windows)}"
    prov = {"report_commit": git("rev-parse", "HEAD").stdout.decode().strip(), "command": " ".join(sys.argv), "n_expected_windows": len(exp_windows), "identity_table": a.identity_table, "identity_expected": ident,
            "input_hashes": {p: sha(ROOT / p) for p in [f"realdash14/lists/{a.list_prefix}_{w}.json" for w in lists] + ["realdash14/r17_report.py", "realdash14/r17_verdict.py", "realdash14/score_rows.py", "pipeline/r14/metrics/score_session.py", "realdash14/onscreen.py", "pipeline/r14/media/vmaf_table.json", "pipeline/r14/media/ssim_table.json"]}}
    prov["input_hashes"][a.identity_table] = sha(a.identity_table)
    prefixes = [a.branch_prefix, a.branch_prefix + "R", "r17H"]; branches = {}            # K1: original branch if the window is complete there, else r17H (re-play only the listed HARNESS windows)
    for pf in prefixes:
        for k in range(a.n):
            b = f"claude/{pf}-{k}"; r = git("fetch", "-q", "origin", f"+refs/heads/{b}:refs/remotes/origin/{b}")
            tip = git("rev-parse", "-q", "--verify", f"refs/remotes/origin/{b}").stdout.decode().strip() if r.returncode == 0 else None
            branches[(pf, k)] = {"branch": b, "fetch_rc": r.returncode, "tip": tip}
    prov["branches_found"] = [v["branch"] for v in branches.values() if v["tip"]]; prov["branches_missing_count"] = sum(1 for v in branches.values() if not v["tip"]); prov["tips"] = {v["branch"]: v["tip"] for v in branches.values() if v["tip"]}
    sess = {}; names = {}; rowsha_bad = rowsha_checked = 0; envs = set()
    for (pf, k), bi in branches.items():
        if not bi["tip"]: continue
        ref = f"origin/{bi['branch']}"; d = {}
        for w in lists:
            rel = f"realdash14/runs/{a.outdir}/{a.tag}_{w}_{k}.jsonl"; rb, lb = show(ref, rel), show(ref, rel + ".logs.jsonl.gz")
            if rb is None: continue
            rows = {json.loads(l)["i"]: json.loads(l) for l in rb.decode().splitlines() if l.strip()}
            cpu = {}
            for i, r in rows.items():
                names[(w, i)] = r.get("name"); envs.add(json.dumps(r.get("env"), sort_keys=True))        # G12: Chrome/torch identity per row
                for slot, arm in r["arms"].items():
                    if "error" in arm: d[(w, i, slot)] = {"status": "FAIL", "error": arm["error"], "started": False, "attempts": arm.get("attempts")}
                    else: cpu[(w, i, slot)] = arm.get("cpu_busy")
            if lb is None: continue
            lp = tmp / f"{pf}_{k}_{w}.gz"; lp.write_bytes(lb)
            for win in SR.iter_windows(lp):
                r = rows.get(win["i"])
                if r is not None and "row_sha256" in r:
                    rowsha_checked += 1; rowsha_bad += r["row_sha256"] != hashlib.sha256(json.dumps(win).encode()).hexdigest()
                for slot, Lg in win["logs"].items():
                    started = any(e["type"] == "segment_loaded" for e in Lg["events"]); reqs = ((Lg.get("extra") or {}).get("requests")) or []
                    arms, bad = SR.score_window({"i": win["i"], "logs": {slot: Lg}}, vmaf, ssim); meta = ((Lg.get("extra") or {}).get("meta")) or {}; cand = meta.get("candidate") or {}
                    dec = [x["ms"] for x in (Lg.get("extra") or {}).get("decisions", []) if "ms" in x]
                    base = {"cpu_busy": cpu.get((w, win["i"], slot)), "started": started, "ts": reqs[0].get("start") if reqs else None, "wait_ms": meta.get("wait_ms"), "dec_ms_med": float(np.median(dec)) if dec else None}
                    if slot in arms and not bad:
                        sc = arms[slot]; d[(w, win["i"], slot)] = {**base, "status": "ok", "rebuffer_ratio": sc["rebuffer_ratio"], "vmaf_mean": sc["vmaf_mean"], "first_rung": sc.get("first_rung"),
                                                                    "identity": (cand.get("config"), cand.get("tree_sha256"), cand.get("frozen_verified")) if slot.startswith("ml") else None}
                    else: d[(w, win["i"], slot)] = {**base, "status": "FAIL", "error": "unscorable log", "started": started, "zero_media": (not started and not reqs)}
        sess[(pf, k)] = d
    prov["row_sha256"] = {"checked": rowsha_checked, "mismatch": int(rowsha_bad)}; prov["env_values"] = sorted(envs); env_bad = len(envs) != 1 or "null" in envs        # G12: a single Chrome/torch identity per run
    def idok(L, e):
        return L == THR or bool(e.get("identity") and e["identity"][0] == ident[L]["config"] and e["identity"][1] == ident[L]["tree_sha256"] and e["identity"][2] is True)
    windows = []; classes = collections.Counter(); replay = []; unclass = []; ident_bad = []
    for w in lists:
        for j, i in enumerate(lists[w]):
            k = j % a.n; cands_b = [(pf, k) for pf in prefixes if sess.get((pf, k))]
            complete = lambda src: all((sess[src].get((w, i, slotof[L])) or {}).get("status") == "ok" and idok(L, sess[src][(w, i, slotof[L])]) for L in keys)  # noqa: E731
            src = choose_source(cands_b, complete)
            rec = {"week": w, "i": i + OFF[w], "name": names.get((w, i)), "recording": str(names.get((w, i))).split("#")[0], "slice": k, "source": branches[src]["branch"] if src else None,
                   "source_kind": (("screenH" if src[0] == "r17H" else ("screenR" if src[0].endswith("R") else "original")) if src else None), "arms": {}}
            rec["reassigned"] = rec["source_kind"] != "original"
            for L in keys:
                e = sess[src].get((w, i, slotof[L])) if src else None
                if e is None: rec["arms"][L] = {"status": "UNCLASSIFIED", "reason": "no row"}; unclass.append((w, i, L)); classes["UNCLASSIFIED"] += 1; continue
                if e["status"] == "ok":
                    if not idok(L, e): rec["arms"][L] = {"status": "IDENTITY_FAIL", "identity": e["identity"]}; ident_bad.append((w, i, L)); classes["IDENTITY_FAIL"] += 1; continue
                    rec["arms"][L] = {x: e[x] for x in ("status", "rebuffer_ratio", "vmaf_mean", "first_rung", "ts", "wait_ms", "dec_ms_med", "cpu_busy")}
                else:
                    cl = classify(e.get("error"), e.get("started"), e.get("zero_media", False)); final = cl == "HARNESS" and (e.get("attempts") or 0) >= 3
                    rec["arms"][L] = {"status": ("HARNESS_PERSIST" if final else cl + "_FAIL") if cl != "UNCLASSIFIED" else "UNCLASSIFIED", "error": str(e.get("error"))[:200], "attempts": e.get("attempts")}
                    classes["HARNESS_PERSIST" if final else cl] += 1
                    if cl == "HARNESS" and not final: replay.append({"slice": k, "arm": L, "window": i + OFF[w], "week": w, "branch": branches[src]["branch"]})
                    if cl == "UNCLASSIFIED": unclass.append((w, i, L))
            rec["first_rung_mismatch"] = ml_first_rung_mismatch(rec["arms"], set(labels))
            windows.append(rec)
    prov["failure_classes"] = dict(classes); prov["replay_list_harness"] = replay; prov["unclassified"] = [list(x) for x in unclass]; prov["identity_failures"] = [list(x) for x in ident_bad]
    prov["ml_first_rung_mismatch_windows"] = [r["i"] for r in windows if r["first_rung_mismatch"]]; prov["windows_by_source_kind"] = dict(collections.Counter(r["source_kind"] for r in windows))
    prov["verdict_input"] = "REFUSED" if (unclass or rowsha_bad or ident_bad or env_bad or len(windows) != a.expect) else ("PENDING_HARNESS_REPLAY" if replay else "OK")
    prov["refusal_reasons"] = [x for x, c in (("unclassified missing sessions", unclass), ("row_sha256 mismatch", rowsha_bad), ("identity failures", ident_bad), ("Chrome/torch identity not a single value (G12)", env_bad), ("HARNESS failures await a full-window re-play on screenH-<slice>", replay)) if c]
    t0 = {}
    for r in windows:
        ts = [v.get("ts") for v in r["arms"].values() if v.get("ts")]
        if ts: t0.setdefault(r["slice"], []).append(min(ts))
    smin = {k_: min(v) for k_, v in t0.items()}; diag = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in windows:
        for key, v in r["arms"].items():
            if v.get("status") != "ok": continue
            for m, val in (("cpu_busy", v.get("cpu_busy")), ("wait_ms", v.get("wait_ms")), ("decision_ms_med", v.get("dec_ms_med")), ("start_offset_min", (v["ts"] - smin[r["slice"]]) / 60000.0 if v.get("ts") else None)):
                if val is not None: diag[(key, r["source_kind"])][m].append(val)
    prov["A6_diagnostic"] = {f"{k_[0]}|{k_[1]}": {m: {"n": len(v), "median": float(np.median(v)), "p95": float(np.percentile(v, 95))} for m, v in d.items()} for k_, d in diag.items()}
    rp = collections.defaultdict(set)
    for x in replay: rp[x["week"]].add(x["window"] - OFF[x["week"]])
    (out / "replay_windows.json").write_text(json.dumps({w: sorted(v) for w, v in rp.items()}))        # K1: the re-play covers ONLY these windows (raw list ids per week)
    (out / "windows.json").write_text(json.dumps(windows)); (out / "provenance.json").write_text(json.dumps(prov, indent=1))
    print(json.dumps({k_: prov[k_] for k_ in ("report_commit", "verdict_input", "refusal_reasons", "failure_classes", "windows_by_source_kind", "row_sha256")}, indent=1)); print("branches found", len(prov["branches_found"]), "| replays", len(replay), "| ML first-rung mismatch windows", len(prov["ml_first_rung_mismatch_windows"]))


if __name__ == "__main__":
    main()
