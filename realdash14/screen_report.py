#!/usr/bin/env python3
"""R16 browser screen, data assembly (audit items A1-A3, A6, A8; DECISIONS 17:50Z). Produces windows.json (one record per expected window: single source branch, per-arm status and the
values the rules need) + provenance.json (branches found/missing, tip SHAs, report commit, command line, input hashes, failure classification, re-play list, A6 diagnostic). The rules
themselves (a)-(d), imputation, sensitivities, advancement live in screen_verdict.py.
    python realdash14/screen_report.py --set primary|secondary --out DIR [--identity-table T.json] [--earlier-r15 FILE]
primary: branches claude/r14-w1-screenH-K (full re-plays, preferred when complete), -screen-K and -screenR-K (K<45), lists screen_primary_{rp13,rp9,dev4} (610 windows), 7 arms (r15 ML, c1a, c1b, c2a, c4 + Thr + BOLA from the r15 run).
secondary: claude/r14-w1-screen2-K (K<30), lists screen200_{rp13,rp9} (200 windows). Every branch is fetched on its own and its return code recorded.
A3: all arms of a window come from ONE branch (screen-K if complete there, else screenR-K); never mixed. A2: a missing/failed session is HARNESS (no media request was made), ARM (playback
started: incl. the 1100 s timeout and torn logs) or UNCLASSIFIED (missing row: the report refuses verdict input). A8: ML identity must equal the registered table, frozen_verified True."""
import argparse, collections, hashlib, json, subprocess, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14"))
import score_rows as SR  # noqa: E402
OFF = {"rp13": 0, "rp9": 100000, "dev4": 200000}
SETS = {"primary": dict(prefixes=["screenH", "screen", "screenR"], n=45, lists="screen_primary", weeks=["rp13", "rp9", "dev4"], expect=610),
        "secondary": dict(prefixes=["screen2H", "screen2"], n=30, lists="screen200", weeks=["rp13", "rp9"], expect=200)}
HARNESS_EXACT = ("late start", "did not start", "Address already in use", "init.mp4 is not available")      # play14 pre-playback harness errors, verbatim (DECISIONS 18:06Z)


BASE = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
LABEL_CFG = {"r15": BASE, "c1a": BASE + "_bm0.3", "c1b": BASE + "_bm0.6", "c2a": BASE + "_bro0.0188", "c4": BASE + "_rfB4_m0.2"}


def git(*a, cwd=ROOT):
    return subprocess.run(["git", *a], cwd=cwd, capture_output=True)


def show(ref, rel):
    r = git("show", f"{ref}:{rel}"); return r.stdout if r.returncode == 0 else None


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest() if Path(p).exists() else None


def classify(err, started, zero_media=False):
    """HARNESS only for the exact pre-playback messages of play14 or a log proving zero media requests. "player error ..." and "produced no result" are ARM unless the log proves zero media
    requests; playback started (segments loaded) is ARM; anything else is UNCLASSIFIED (the report refuses verdict input)."""
    e = err or ""
    if started: return "ARM"
    if zero_media: return "HARNESS"
    if any(x in e for x in HARNESS_EXACT): return "HARNESS"
    if "did not finish" in e.lower() or "player error" in e.lower() or "produced no result" in e.lower(): return "ARM"
    return "UNCLASSIFIED"


def ml_first_rung_mismatch(arms, ml_keys):
    """Segment-0 identity over the ML arms only (r15 vs candidates). Comparators legitimately start lower on ultra-slow links, so they never decide this."""
    return len({v.get("first_rung") for k, v in arms.items() if k in ml_keys and v.get("status") == "ok" and v.get("first_rung") is not None}) > 1


def choose_source(cands, is_complete):
    """A3: all arms of a window come from ONE branch: the first candidate (screen-K before screenR-K) on which every arm is complete, else the first one that exists."""
    full = [c for c in cands if is_complete(c)]
    return full[0] if full else (cands[0] if cands else None)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--set", choices=list(SETS), required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--labels", default="r15,c1a,c1b,c2a,c4"); ap.add_argument("--identity-table", default=""); ap.add_argument("--earlier-r15", default="")
    ap.add_argument("--smoke", action="store_true", help="test mode on the kit smoke branch (screen-smoke-0): no window-count assertion"); ap.add_argument("--allow-unregistered-identity", action="store_true", help="use the table derived from the kit tree (until R16-V registers its table)")
    a = ap.parse_args(); S = dict(SETS[a.set]);
    if a.smoke: S.update(prefixes=["screen-smoke"], n=1)
    labels = a.labels.split(","); out = Path(a.out); out.mkdir(parents=True, exist_ok=True); tmp = out / "tmp"; tmp.mkdir(exist_ok=True)
    vmaf = json.loads((ROOT / "pipeline/r14/media/vmaf_table.json").read_text()); ssim = json.loads((ROOT / "pipeline/r14/media/ssim_table.json").read_text())
    lists = {w: json.loads((ROOT / f"realdash14/lists/{S['lists']}_{w}.json").read_text()) for w in S["weeks"] if (ROOT / f"realdash14/lists/{S['lists']}_{w}.json").exists()}
    exp_windows = [(w, i) for w in lists for i in lists[w]]
    assert len(exp_windows) == S["expect"], f"expected {S['expect']} windows, lists give {len(exp_windows)}"
    if a.smoke: S["expect"] = len(exp_windows)
    prov = {"set": a.set, "report_commit": git("rev-parse", "HEAD").stdout.decode().strip(), "command": " ".join(sys.argv), "n_expected_windows": len(exp_windows),
            "input_hashes": {str(p): sha(ROOT / p) for p in [f"realdash14/lists/{S['lists']}_{w}.json" for w in lists] + ["realdash14/screen_report.py", "realdash14/screen_verdict.py", "realdash14/score_rows.py", "pipeline/r14/metrics/score_session.py", "realdash14/onscreen.py", "pipeline/r14/media/vmaf_table.json", "pipeline/r14/media/ssim_table.json"]}}
    if a.earlier_r15: prov["input_hashes"][a.earlier_r15] = sha(a.earlier_r15)
    # identity table (A8)
    if a.identity_table:
        ident = json.loads(Path(a.identity_table).read_text()); ident = ident.get("labels", ident); prov["input_hashes"][a.identity_table] = sha(a.identity_table); prov["identity_table"] = "registered:" + a.identity_table
    elif a.allow_unregistered_identity:
        sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "fcabr")); from fcabr.variants import named
        ident = {L: {"config": LABEL_CFG[L], "tree_sha256": named.tree_sha256(LABEL_CFG[L])} for L in labels}; prov["identity_table"] = "UNREGISTERED: derived from the kit tree"
    else:
        raise SystemExit("refusing: pass --identity-table (R16-V's registered table) or --allow-unregistered-identity")
    prov["identity_expected"] = ident
    # A1: fetch each branch on its own
    branches = {}
    for pf in S["prefixes"]:
        for k in range(S["n"]):
            b = f"claude/r14-w1-{pf}-{k}"
            r = git("fetch", "-q", "origin", f"+refs/heads/{b}:refs/remotes/origin/{b}")
            tip = git("rev-parse", "-q", "--verify", f"refs/remotes/origin/{b}").stdout.decode().strip() if r.returncode == 0 else None
            branches[(pf, k)] = {"branch": b, "fetch_rc": r.returncode, "tip": tip}
    prov["branches_found"] = [v["branch"] for v in branches.values() if v["tip"]]; prov["branches_missing"] = [v["branch"] for v in branches.values() if not v["tip"]]
    prov["tips"] = {v["branch"]: v["tip"] for v in branches.values() if v["tip"]}
    # read sessions per branch
    sess = {}                                     # (prefix,k) -> {(label,week,i,slot): dict}
    names = {}; cpu = {}
    rowsha_bad = 0; rowsha_checked = 0
    for (pf, k), bi in branches.items():
        if not bi["tip"]: continue
        ref = f"origin/{bi['branch']}"; d = {}
        for L in labels:
            for w in lists:
                rel = f"realdash14/runs/screen/screen_{L}_{w}_{k}.jsonl"; rb, lb = show(ref, rel), show(ref, rel + ".logs.jsonl.gz")
                if rb is None: continue
                rows = {json.loads(l)["i"]: json.loads(l) for l in rb.decode().splitlines() if l.strip()}
                for i_, r_ in rows.items(): names[(w, i_)] = r_.get("name")
                for i, r in rows.items():
                    for slot, arm in r["arms"].items():
                        if "error" in arm:
                            d[(L, w, i, slot)] = {"status": "FAIL", "error": arm["error"], "started": False, "attempts": arm.get("attempts")}
                        else:
                            cpu[(L, w, i, slot)] = arm.get("cpu_busy")
                lp = tmp / f"{pf}_{k}_{L}_{w}.gz"
                if lb is not None:
                    lp.write_bytes(lb)
                    for win in SR.iter_windows(lp):
                        r = rows.get(win["i"])
                        if r is not None and "row_sha256" in r:
                            rowsha_checked += 1
                            if r["row_sha256"] != hashlib.sha256(json.dumps(win).encode()).hexdigest(): rowsha_bad += 1
                        for slot, Lg in win["logs"].items():
                            started = any(e["type"] == "segment_loaded" for e in Lg["events"])
                            arms, bad = SR.score_window({"i": win["i"], "logs": {slot: Lg}}, vmaf, ssim)
                            reqs = ((Lg.get("extra") or {}).get("requests")) or []
                            ts = reqs[0].get("start") if reqs else None
                            meta = (((Lg.get("extra") or {}).get("meta")) or {})
                            cand = meta.get("candidate") or {}
                            dec = [x["ms"] for x in (Lg.get("extra") or {}).get("decisions", []) if "ms" in x]
                            base = {"cpu_busy": cpu.get((L, w, win["i"], slot)), "started": started, "ts": ts, "wait_ms": meta.get("wait_ms"), "dec_ms_med": float(np.median(dec)) if dec else None, "dec_ms_p95": float(np.percentile(dec, 95)) if dec else None}
                            if slot in arms and not bad:
                                sc = arms[slot]
                                d[(L, w, win["i"], slot)] = {**base, "status": "ok", "rebuffer_ratio": sc["rebuffer_ratio"], "vmaf_mean": sc["vmaf_mean"], "first_rung": sc.get("first_rung"),
                                                             "identity": (cand.get("config"), cand.get("tree_sha256"), cand.get("frozen_verified")) if slot == "ml" else None}
                            else:
                                d[(L, w, win["i"], slot)] = {**base, "status": "FAIL", "error": "unscorable log", "started": started, "zero_media": (not started and not reqs), "attempts": None}
        sess[(pf, k)] = d
    prov["row_sha256"] = {"checked": rowsha_checked, "mismatch": rowsha_bad, "note": "rows of non-blind runs carry no row_sha256" if not rowsha_checked else ""}
    # per window: single source (A3), classification (A2), identity (A8)
    slots = lambda L: ["ml", "dashjs_throughput", "dashjs_bola"] if L == "r15" else ["ml"]  # noqa: E731
    armkey = lambda L, slot: L if slot == "ml" else slot  # noqa: E731
    windows = []; classes = collections.Counter(); replay = []; ident_bad = []; unclass = []; per_arm_fail = collections.defaultdict(collections.Counter)
    pos_run = 0; seen_slice_pos = collections.defaultdict(int)
    for w in lists:
        for j, i in enumerate(lists[w]):
            k = j % S["n"]; pos = (sum(len(lists[x][k::S["n"]]) for x in lists if list(lists).index(x) < list(lists).index(w)) + (j // S["n"]))
            cands = [(pf, k) for pf in S["prefixes"] if sess.get((pf, k))]
            def complete(src):
                dd = sess[src]; ok = True
                for L in labels:
                    for sl in slots(L):
                        e = dd.get((L, w, i, sl))
                        if not e or e["status"] != "ok": return False
                        if sl == "ml" and not (e["identity"] and e["identity"][0] == ident[L]["config"] and e["identity"][1] == ident[L]["tree_sha256"] and e["identity"][2] is True): return False
                return True
            src = choose_source(cands, complete)
            rec = {"week": w, "i": i + OFF[w], "pos": pos, "name": names.get((w, i)), "recording": str(names.get((w, i))).split("#")[0], "slice": k, "source": branches[src]["branch"] if src else None, "source_tip": branches[src]["tip"] if src else None, "source_kind": ("original" if src and src[0] in ("screen", "screen2") else (src[0] if src else None)), "reassigned": bool(src and src[0] not in ("screen", "screen2")), "arms": {}}
            for L in labels:
                for sl in slots(L):
                    key = armkey(L, sl); e = sess[src].get((L, w, i, sl)) if src else None
                    if e is None:
                        rec["arms"][key] = {"status": "UNCLASSIFIED", "reason": "no row for this (arm, window) on the source branch"}; unclass.append((w, i, key)); classes["UNCLASSIFIED"] += 1; per_arm_fail[key]["UNCLASSIFIED"] += 1; continue
                    if e["status"] == "ok":
                        if sl == "ml" and not (e["identity"] and e["identity"][0] == ident[L]["config"] and e["identity"][1] == ident[L]["tree_sha256"] and e["identity"][2] is True):
                            rec["arms"][key] = {"status": "IDENTITY_FAIL", "identity": e["identity"]}; ident_bad.append((w, i, key)); classes["IDENTITY_FAIL"] += 1; per_arm_fail[key]["IDENTITY_FAIL"] += 1; continue
                        rec["arms"][key] = {k_: e[k_] for k_ in ("status", "rebuffer_ratio", "vmaf_mean", "first_rung", "ts", "wait_ms", "dec_ms_med", "dec_ms_p95", "cpu_busy")}
                    else:
                        cl = classify(e.get("error"), e.get("started"), e.get("zero_media", False)); final = cl == "HARNESS" and (e.get("attempts") or 0) >= 3
                        rec["arms"][key] = {"status": ("HARNESS_PERSIST" if final else cl + "_FAIL") if cl != "UNCLASSIFIED" else "UNCLASSIFIED", "error": str(e.get("error"))[:200], "attempts": e.get("attempts")}
                        classes["HARNESS_PERSIST" if final else cl] += 1; per_arm_fail[key]["HARNESS_PERSIST" if final else cl] += 1
                        if cl == "HARNESS" and not final: replay.append({"slice": k, "arm": key, "window": i + OFF[w], "week": w, "branch": branches[src]["branch"], "attempts": e.get("attempts")})   # re-play the WHOLE window (7 arms, one host) on screenH-<slice>
                        if cl == "UNCLASSIFIED": unclass.append((w, i, key))
            rec["first_rung_mismatch"] = ml_first_rung_mismatch(rec["arms"], set(labels))              # MAIN: ML arms only
            rec["first_rung_mismatch_all_arms"] = len({v.get("first_rung") for v in rec["arms"].values() if v.get("status") == "ok" and v.get("first_rung") is not None}) > 1   # sensitivity only
            windows.append(rec)
    prov["failure_classes"] = dict(classes); prov["failures_per_arm"] = {k_: dict(v) for k_, v in per_arm_fail.items()}; prov["replay_list_harness"] = replay
    prov["unclassified"] = [list(x) for x in unclass]; prov["identity_failures"] = [list(x) for x in ident_bad]
    nores = {"per_arm": collections.Counter(), "per_source_kind": collections.Counter()}
    for r in windows:
        for key, v in r["arms"].items():
            if "produced no result" in str(v.get("error", "")): nores["per_arm"][key] += 1; nores["per_source_kind"][r["source_kind"]] += 1
    prov["no_result_rows"] = {k_: dict(v_) for k_, v_ in nores.items()}
    fr_arm = collections.Counter()
    for r in windows:
        base_r = r["arms"].get("r15", {}).get("first_rung")
        for L in labels:
            v = r["arms"].get(L, {})
            if L != "r15" and v.get("status") == "ok" and base_r is not None and v.get("first_rung") is not None and v["first_rung"] != base_r: fr_arm[L] += 1
    prov["ml_first_rung_mismatch_per_arm_vs_r15"] = dict(fr_arm)
    prov["first_rung_mismatch_windows"] = [r["i"] for r in windows if r["first_rung_mismatch"]]; prov["first_rung_mismatch_all_arms_windows_sensitivity"] = len([r for r in windows if r["first_rung_mismatch_all_arms"]])
    prov["windows_by_source"] = dict(collections.Counter(r["source"] for r in windows)); prov["mixed_source_windows"] = 0
    prov["verdict_input"] = "REFUSED" if (unclass or rowsha_bad or ident_bad or len(windows) != S["expect"]) else ("PENDING_HARNESS_REPLAY" if replay else "OK")
    prov["refusal_reasons"] = [x for x, c in (("unclassified missing sessions", unclass), ("row_sha256 mismatch", rowsha_bad), ("identity failures present (sessions refused)", ident_bad), ("HARNESS failures (attempts < 3) await a full-window re-play on screenH-<slice>", replay)) if c]
    # A6: arm-order diagnostic from non-outcome fields (cpu_busy is not logged)
    t0 = {}
    for r in windows:
        ts = [v.get("ts") for v in r["arms"].values() if v.get("ts")]
        if ts: t0.setdefault(r["slice"], []).append(min(ts))
    smin = {k_: min(v) for k_, v in t0.items()}
    diag = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in windows:
        host = r["source_kind"]
        for key, v in r["arms"].items():
            if v.get("status") != "ok": continue
            if v.get("ts"): diag[(key, host)]["start_offset_min"].append((v["ts"] - smin[r["slice"]]) / 60000.0)
            if v.get("wait_ms") is not None: diag[(key, host)]["wait_ms"].append(v["wait_ms"])
            if v.get("cpu_busy") is not None: diag[(key, host)]["cpu_busy"].append(v["cpu_busy"])
            if v.get("dec_ms_med") is not None: diag[(key, host)]["decision_ms_med"].append(v["dec_ms_med"])
    prov["A6_arm_order_diagnostic"] = {"note": "non-outcome fields: cpu_busy (play14 rows, arms[slot].cpu_busy), session start offset within the slice (min), wait_ms, per-decision latency (ML)",
                                       "by_label_host": {f"{k_[0]}|{k_[1]}": {m: {"n": len(v), "median": float(np.median(v)), "p95": float(np.percentile(v, 95))} for m, v in d.items()} for k_, d in diag.items()}}
    (out / "windows.json").write_text(json.dumps(windows)); (out / "provenance.json").write_text(json.dumps(prov, indent=1))
    print(json.dumps({k_: prov[k_] for k_ in ("set", "report_commit", "verdict_input", "refusal_reasons", "failure_classes", "windows_by_source", "row_sha256")}, indent=1))
    print("branches found", len(prov["branches_found"]), "missing", len(prov["branches_missing"]), "| harness replays", len(replay), "| first_rung_mismatch windows", len(prov["first_rung_mismatch_windows"]))


if __name__ == "__main__":
    main()
