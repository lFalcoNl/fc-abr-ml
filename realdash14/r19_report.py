#!/usr/bin/env python3
"""R19 data assembly (ported from r18_report.py; R19_PREREG §5, §10; the verdict code r19_verdict.py is written on claude/r19-prereg and reads windows.json + scores.jsonl.gz + provenance.json + replay_sessions.json): windows.json + scores.jsonl.gz + provenance.json + replay_sessions.json from the blind run.
    python realdash14/r19_report.py --out DIR --n 60 --draw-dir DIR_WITH_draw19.json_AND_DRAW19.json [--expect 6000] [--identity FILE]
The arm list and every ML identity come from pipeline/r19/IDENTITY_R19.json (r19_identity.py): the single ML slot `ml` (R19n; no R15 slot in the browser) is the ML slot for every rule below.
Branches claude/r19-K (original), claude/r19R-K (reassigned), claude/r19H-K (re-play); each fetched on its own with its return code; ONE source branch per window (all arms of a window from one branch, K1): the first
branch on which no arm still needs a re-play. A branch holding an IDENTITY_FAIL is void for its whole slice.
Per (window, arm): ok | HARNESS (exact pre-playback messages / a log with zero media requests, attempts < 3: re-play) | HARNESS_PERSIST (attempts >= 3: final, complete case) | ARM (never re-played; "player error", "produced no
result", Fugu 1100 s timeout, torn logs of a started session) | UNCLASSIFIED (refuse) | IDENTITY_FAIL (ML (config, tree_sha256, frozen_verified) != its table entry: never ARM, never imputed, voids the slice) | MISSING (never played:
listed for re-play). verdict_input is OK only if every one of the expect x len(arms) (window, arm) pairs is a row or a classified failure, exactly one Chrome/torch identity value exists, every used log is vouched for by a row_sha256 (an unmatched log is ignored and its window is MISSING -> refused or re-played; counted as row_sha256.unmatched_logs_ignored) and the ML first-rung
deviates on <= 2% of windows. replay_sessions.json = {window: [arms]} (HARNESS + MISSING only) for r19_run.sh R19_REPLAY_LIST."""
import argparse, collections, gzip, hashlib, json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14"))
import r19_identity as ID  # noqa: E402
from screen_report import classify, choose_source, git, show, sha  # noqa: E402
PREFIXES = ("r19", "r19R", "r19H")
ROW_STEM = {"r19R": "r19"}      # post-freeze tooling fix (DECISIONS 2026-11-09 14:30): reassigned-slice rows are saved as r19_K.jsonl on claude/r19R-K (REASSIGN line has no R19_TAGX); only slice K's own file is read
import os
DUP_POLICY = os.environ.get("R19_DUP_POLICY", "first")      # a re-played window never replaces its first complete copy (R17 K1; registered 2026-11-07): first = binding, last = sensitivity
DUP = [0]; UNMATCHED = [0]
IDENT_ERR = ("differs from the frozen manifest", "has no config in RD14_ML_CONFIGS", "frozen manifest")      # decider refusals of an ML session = IDENTITY_FAIL, never ARM
HARNESS_EXACT = ("late start", "did not start", "Address already in use", "init.mp4 is not available")
PRIMARY = ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean")


def cause_of(err, started=False):
    """Short cause label of a failed session for the accounting (denominator 6000, per arm and cause)."""
    e = (err or "")
    for x in HARNESS_EXACT:
        if x in e: return x
    for x, lab in (("did not finish", "did not finish (timeout)"), ("player error", "player error"), ("produced no result", "produced no result"), ("unscorable", "unscorable log")):
        if x in e.lower(): return lab
    return "other"


class GitSource:
    """Default source: the local clone's origin. A test substitutes any object with fetch(branch)->tip|None and show(ref, rel)->bytes|None."""
    def fetch(self, b):
        r = git("fetch", "-q", "origin", f"+refs/heads/{b}:refs/remotes/origin/{b}")
        return git("rev-parse", "-q", "--verify", f"refs/remotes/origin/{b}").stdout.decode().strip() if r.returncode == 0 else None
    def show(self, ref, rel): return show(ref, rel)


def default_score(win, slot, vmaf, ssim):
    import score_rows as SR
    arms, bad = SR.score_window({"i": win["i"], "logs": {slot: win["logs"][slot]}}, vmaf, ssim)
    return (arms.get(slot) if not bad else None)


def load_sessions(src, n, tmp, score_fn, prefixes=PREFIXES):
    """-> (sess {(pf,k): {(i, slot): entry}}, scores {(pf,k,i,slot): score}, names {i: name}, meta). entry: status ok|FAIL (+identity, first_rung | error, started, zero_media, attempts)."""
    import score_rows as SR
    branches = {}
    for pf in prefixes:
        for k in range(n):
            b = f"claude/{pf}-{k}"; branches[(pf, k)] = {"branch": b, "tip": src.fetch(b)}
    sess, scores, names, envs, chk, bad = {}, {}, {}, set(), 0, 0
    for (pf, k), bi in branches.items():
        if not bi["tip"]: continue
        ref = f"origin/{bi['branch']}"; rel = f"realdash14/runs/r19/{ROW_STEM.get(pf, pf)}_{k}.jsonl"; rb, lb = src.show(ref, rel), src.show(ref, rel + ".logs.jsonl.gz")
        if rb is None: continue
        d = {}; rows = {}; rows_all = collections.defaultdict(list)
        for l in rb.decode().splitlines():
            if l.strip():
                r = json.loads(l); DUP[0] += r["i"] in rows; rows_all[r["i"]].append(r)
                if DUP_POLICY == "last" or r["i"] not in rows: rows[r["i"]] = r
        used = {}                                                               # window id -> the (row, log) pair that verifies; the first verified pair wins (registered 2026-11-07, see DECISIONS)
        if lb is not None:
            lp = tmp / f"{pf}_{k}.gz"; lp.write_bytes(lb)
            for win in SR.iter_windows(lp):
                if win["i"] in used and DUP_POLICY == "first": continue          # later copy of a re-played window
                h = hashlib.sha256(json.dumps(win).encode()).hexdigest()
                m = next((r for r in rows_all.get(win["i"], []) if r.get("row_sha256") == h), None)
                if m is None:
                    UNMATCHED[0] += 1; bad += 1; continue                                 # a log that no row of the file vouches for (damaged/torn copy): not used; the window is re-played if no verified copy exists
                chk += 1; used[win["i"]] = (m, win)
        for i, r in rows.items():
            if i in used: r = used[i][0]
            names[i] = r.get("name"); envs.add(json.dumps(r.get("env"), sort_keys=True))
            for slot, arm in r["arms"].items():
                if "error" in arm: d[(i, slot)] = {"status": "FAIL", "error": arm["error"], "started": False, "attempts": arm.get("attempts")}
        for i, (m, win) in used.items():
            for slot, Lg in win["logs"].items():
                started = any(e["type"] == "segment_loaded" for e in Lg["events"]); reqs = ((Lg.get("extra") or {}).get("requests")) or []
                sc = score_fn(win, slot); cand = ((((Lg.get("extra") or {}).get("meta")) or {}).get("candidate")) or {}
                if sc is not None and all((sc.get("primary") or {}).get(mm) is not None for mm in PRIMARY):
                    d[(win["i"], slot)] = {"status": "ok", "first_rung": sc.get("first_rung"), "identity": (cand.get("config"), cand.get("tree_sha256"), cand.get("frozen_verified")) if slot.startswith("ml") else None}
                    scores[(pf, k, win["i"], slot)] = sc
                else: d[(win["i"], slot)] = {"status": "FAIL", "error": "unscorable log", "started": started, "zero_media": (not started and not reqs), "attempts": None}
        sess[(pf, k)] = d
    return sess, scores, names, {"branches": branches, "row_sha256": {"checked": chk, "unmatched_logs_ignored": int(bad)}, "envs": sorted(envs)}


def assemble(sess, scores, names, ident, expect, n, draw=None, prefixes=PREFIXES, branches=None):
    """Pure assembly. draw = {i: {"stratum", "month"}} (from draw19.json by list id). Returns (windows, score_lines, prov_part, replay, reasons)."""
    ARMS = ID.arms(ident); MLS = ID.ml_slots(ident); draw = draw or {}
    ident_ok = lambda slot, e: bool(e.get("identity") and tuple(e["identity"]) == ID.expected_tuple(ident, slot))  # noqa: E731
    def klass(e):
        if e["status"] == "ok": return "ok"
        cl = classify(e.get("error"), e.get("started"), e.get("zero_media", False))
        return "HARNESS_PERSIST" if cl == "HARNESS" and (e.get("attempts") or 0) >= 3 else cl
    void = {}                                                                         # branch (pf, k) -> [(i, slot)] identity failures: the whole slice is void on that branch
    for key, d in sess.items():
        for (i, slot), e in d.items():
            if slot not in MLS: continue
            if (e["status"] == "ok" and not ident_ok(slot, e)) or (e["status"] == "FAIL" and any(x in str(e.get("error")) for x in IDENT_ERR)): void.setdefault(key, []).append((i, slot))

    def needs_replay(src, i):
        return any(((sess[src].get((i, s)) is None) or klass(sess[src][(i, s)]) == "HARNESS") for s in ARMS)
    windows, lines = [], []; classes = collections.Counter(); per_arm = {s: collections.Counter() for s in ARMS}; causes = {s: collections.Counter() for s in ARMS}
    replay = collections.defaultdict(list); unclass, ident_bad, fr = [], [], {s: [] for s in MLS}; fr_cross = 0
    for i in range(expect):
        k = i % n                                                                      # strided slices: list id % N == K
        cands = [(pf, k) for pf in prefixes if sess.get((pf, k)) is not None and (pf, k) not in void]
        src = choose_source(cands, lambda c: not needs_replay(c, i))
        dd = draw.get(i, {}); rec = {"i": i, "name": names.get(i), "recording": str(names.get(i)).split("#")[0], "slice": k, "source": (f"claude/{src[0]}-{src[1]}" if src else None), "stratum": dd.get("stratum"), "month": dd.get("month"), "arms": {}}
        for s in ARMS:
            e = sess[src].get((i, s)) if src else None
            if e is None:
                rec["arms"][s] = {"status": "MISSING"}; classes["MISSING"] += 1; per_arm[s]["MISSING"] += 1; replay[i].append(s); continue
            if e["status"] == "ok":
                rec["arms"][s] = {"status": "ok", "first_rung": e["first_rung"]}; per_arm[s]["ok"] += 1
                if s in MLS: fr[s].append(e["first_rung"])
            else:
                cl = classify(e.get("error"), e.get("started"), e.get("zero_media", False)); final = cl == "HARNESS" and (e.get("attempts") or 0) >= 3
                st = "HARNESS_PERSIST" if final else ("UNCLASSIFIED" if cl == "UNCLASSIFIED" else cl)
                rec["arms"][s] = {"status": st, "cause": cause_of(e.get("error"), e.get("started")), "error": str(e.get("error"))[:200], "attempts": e.get("attempts")}
                classes[st] += 1; per_arm[s][st] += 1; causes[s][f"{st}:{rec['arms'][s]['cause']}"] += 1
                if cl == "UNCLASSIFIED": unclass.append((i, s))
                if st == "HARNESS": replay[i].append(s)
        if len(MLS) == 2:
            a_, b_ = (rec["arms"][s].get("first_rung") for s in MLS)
            fr_cross += a_ is not None and b_ is not None and a_ != b_
        sc = {s: scores[(src[0], src[1], i, s)] for s in ARMS if src and (src[0], src[1], i, s) in scores and rec["arms"][s]["status"] == "ok"}
        lines.append({"i": i, "name": names.get(i), "arms": sc}); windows.append(rec)
    for key, lst in void.items():
        ident_bad += [(key[0], key[1], i, s) for i, s in lst]; classes["IDENTITY_FAIL"] += len(lst)
        for i, s in lst: per_arm[s]["IDENTITY_FAIL"] += 1
    fr_dev = {}
    for s in MLS:
        mode = max(set(fr[s]), key=fr[s].count) if fr[s] else None; fr_dev[s] = {"modal": mode, "deviating": sum(1 for x in fr[s] if x != mode), "n": len(fr[s])}
    frpct = {s: 100.0 * v["deviating"] / max(1, expect) for s, v in fr_dev.items()}
    part = {"classes": dict(classes), "per_arm": {s: dict(v) for s, v in per_arm.items()}, "causes": {s: dict(v) for s, v in causes.items()}, "unclassified": [list(x) for x in unclass], "identity_failures": [list(map(str, x)) for x in ident_bad],
            "void_branches": sorted(f"claude/{pf}-{k}" for pf, k in void), "ml_first_rung": fr_dev, "ml_first_rung_deviation_pct_of_windows": frpct, "ml_cross_slot_first_rung_mismatch_windows": fr_cross,
            "replay_sessions": {str(k_): v for k_, v in replay.items()}}
    reasons = [r for r, c in (("unclassified failures", unclass), ("identity failures (voids the slice; re-play elsewhere)", ident_bad),
                              ("ML first-rung deviates on > 2% of windows", any(v > 2.0 for v in frpct.values()) or fr_cross > 0.02 * expect),
                              ("sessions never played / HARNESS failures await a re-play on r19H-<slice>", replay)) if c]
    return windows, lines, part, replay, reasons


def natural_slow_share(rec):
    """DRAW19.json: an explicit natural_slow_share if present, else the pooled first-week share eligible_slow_all / (eligible_slow_all + eligible_normal_all) over the months of the draw (extension keys 'x' excluded)."""
    if rec.get("natural_slow_share") is not None: return float(rec["natural_slow_share"])
    ms = [v for k, v in (rec.get("months") or {}).items() if not k.endswith("x")]
    es, en = sum(v["eligible_slow_all"] for v in ms), sum(v["eligible_normal_all"] for v in ms)
    if not ms or es + en == 0: raise SystemExit("DRAW19.json: no natural_slow_share and no per-month eligible counts")
    return es / (es + en)


def load_draw(draw_dir, expect):
    d = Path(draw_dir); dj = json.loads((d / "draw19.json").read_text()); rec = json.loads((d / "DRAW19.json").read_text())
    ws = dj["windows"]
    if len(ws) != expect or [int(w["i"]) for w in ws] != list(range(expect)): raise SystemExit(f"draw19.json: windows are not exactly 0..{expect - 1}")
    meta = {int(w["i"]): {"stratum": w["stratum"], "month": w.get("month")} for w in ws}
    shas = {f: sha(d / f) for f in ("draw19.json", "DRAW19.json", "draw19_windows.sha256")}
    npz = (d / "draw19_windows.sha256").read_text().split()[0]
    if dj.get("npz_sha256") != npz: raise SystemExit("draw19.json npz_sha256 != draw19_windows.sha256")
    shas["draw19_windows.npz"] = npz                                              # M2: the npz sha the launch line pins (declared by the draw, equal in both files)
    return meta, natural_slow_share(rec), shas


def main(argv=None, src=None, score_fn=None):
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--n", type=int, default=60); ap.add_argument("--expect", type=int, default=6000); ap.add_argument("--draw-dir", required=True)
    ap.add_argument("--identity", default=None); a = ap.parse_args(argv); out = Path(a.out); out.mkdir(parents=True, exist_ok=True); tmp = out / "tmp"; tmp.mkdir(exist_ok=True)
    ident = ID.load(a.identity); ARMS = ID.arms(ident); src = src or GitSource(); draw, nat, draw_shas = load_draw(a.draw_dir, a.expect)
    if score_fn is None:
        vmaf = json.loads((ROOT / "pipeline/r14/media/vmaf_table.json").read_text()); ssim = json.loads((ROOT / "pipeline/r14/media/ssim_table.json").read_text()); score_fn = lambda w, s: default_score(w, s, vmaf, ssim)  # noqa: E731
    prov = {"report_commit": git("rev-parse", "HEAD").stdout.decode().strip(), "command": " ".join(sys.argv), "n_expected_windows": a.expect, "arms": ARMS, "n_expected_sessions": a.expect * len(ARMS),
            "identity_table": {s: ident[s] for s in ident}, "identity_table_sha256": ID.table_sha(a.identity), "draw_files_sha256": draw_shas, "natural_slow_share": nat,
            "input_hashes": {p: sha(ROOT / p) for p in [q for q in ("realdash14/r19_report.py", "realdash14/r19_verdict.py", "realdash14/r19_identity.py", "realdash14/score_rows.py", "pipeline/r14/metrics/score_session.py", "realdash14/onscreen.py", "pipeline/r14/media/vmaf_table.json", "pipeline/r14/media/ssim_table.json") if (ROOT / q).exists()]}}   # r19_verdict.py is written on claude/r19-prereg and added at the freeze
    sess, scores, names, meta = load_sessions(src, a.n, tmp, score_fn)
    prov["tips"] = {v["branch"]: v["tip"] for v in meta["branches"].values() if v["tip"]}; prov["branches_missing_count"] = sum(1 for v in meta["branches"].values() if not v["tip"]); prov["duplicate_window_rows"] = DUP[0]; prov["unmatched_logs"] = UNMATCHED[0]; prov["dup_policy"] = DUP_POLICY; prov["row_sha256"] = meta["row_sha256"]; prov["env_values"] = meta["envs"]
    windows, lines, part, replay, reasons = assemble(sess, scores, names, ident, a.expect, a.n, draw)
    prov.update(part)
    if len(meta["envs"]) != 1 or "null" in meta["envs"]: reasons.append("Chrome/torch identity not a single value")
    prov["verdict_input"] = "REFUSED" if reasons else "OK"; prov["refusal_reasons"] = reasons
    with gzip.open(out / "scores.jsonl.gz", "wt") as fh:
        for l in lines: fh.write(json.dumps(l) + "\n")
    (out / "replay_sessions.json").write_text(json.dumps(part["replay_sessions"])); (out / "windows.json").write_text(json.dumps(windows)); (out / "provenance.json").write_text(json.dumps(prov, indent=1))
    print(json.dumps({k_: prov[k_] for k_ in ("report_commit", "verdict_input", "refusal_reasons", "classes", "row_sha256")}, indent=1)); print("per arm:", prov["per_arm"])
    return prov


if __name__ == "__main__":
    main()
