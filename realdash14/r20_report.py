#!/usr/bin/env python3
"""R20 browser report builder (port of r19_report.py; R20_PREREG V4.1 sections 3, 11, 12): windows.json + scores.jsonl.gz + provenance.json +
replay_sessions.json + replay_windows.json from the blind browser run, in the format realdash14/r20_verdict.py reads (--run browser).

    python3 realdash14/r20_report.py --out DIR --draw-dir DIR_WITH_draw20.json_AND_DRAW20.json [--W 44] [--identity FILE]
                                     [--launch-json-sha256 SHA --launch-npz-sha256 SHA]

Windows: the browser tier of draw20.json ("browser": true; list ids are NOT contiguous); stratum, month and name per window from draw20.json;
natural_slow_share from DRAW20.json; draw_files_sha256 of draw20.json, DRAW20.json, draw20_windows.sha256 (+ draw20.json.sha256 when present) and the
npz sha the draw declares. Arms: the 7 slots of pipeline/r20/IDENTITY_R20.json (r20_kit_identity.load refuses unless ml is R19n and r15 frozen R15); the ML
slots (identity-checked) are ml and r15.

Branches claude/r20-K (original), claude/r20R-K (reassigned slice), claude/r20H-K (re-play), K < W, each fetched on its own; rows file
realdash14/runs/r20/<pf>-<K>.jsonl (+ .logs.jsonl.gz), the r20_run.sh TAG. The R20 split is by expected duration (r20_slices.py), not strided,
so every branch is searched for every window. ONE source branch per window (all arms of a window from one branch; R19 K1): the first branch in
the order r20, r20R, r20H (within a prefix: lowest K) holding a row of the window in which every arm is present, as a scored result OR a
classified failure (ARM, HARNESS_PERSIST, UNCLASSIFIED). Only a missing arm or a HARNESS failure with attempts < 3 makes a branch "need a re-play"
and pass the window to the next branch, so an ARM failure on r20 is never replaced by a later clean r20R / r20H row. A branch holding an
IDENTITY_FAIL is void for its whole slice. Within one rows file, DUP_POLICY=first (a re-played window never replaces its first copy; R20_DUP_POLICY=last
is the sensitivity) and the first (row, log) pair whose row_sha256 verifies is used.

Per (window, arm) as R19: ok | HARNESS (exact pre-playback messages / a log with zero media requests, attempts < 3: re-play) | HARNESS_PERSIST
(attempts >= 3: final) | ARM (never re-played: "player error", "produced no result", "did not finish" timeout, an unscorable log of a started session)
| UNCLASSIFIED (refuse) | IDENTITY_FAIL (ML (config, tree_sha256, frozen_verified) != the table, or a decider identity refusal; Pensieve weights_sha256
!= the table model_sha256 (R20 addition: R19 had no Pensieve arm); never ARM, never imputed, voids the slice) | MISSING (never played: re-play).

verdict_input is OK only if every (window, arm) pair of the browser tier is a row or a classified failure, exactly one Chrome/torch identity
value (env) and exactly one kit_sha exist over the rows read (as R19 for env), every row carries env_hardware, candidate_overlay is null and warmup_on is
true on every row, every used log is vouched for by a row_sha256, no row names a window outside the browser tier or a slot outside the
table, every row's window name equals draw20.json, the launch-line shas (when given) equal the draw files, and the ML first rung deviates on
<= 2 % of windows. replay_windows.json = sorted window ids to re-play whole (prereg 11; r20_run.sh R20_REPLAY_LIST), replay_sessions.json = {i: [arms]}."""
import argparse
import collections
import gzip
import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14"))
import r20_kit_identity as ID  # noqa: E402
from screen_report import classify, choose_source, git, show, sha  # noqa: E402

PREFIXES = ("r20", "r20R", "r20H")
DUP_POLICY = os.environ.get("R20_DUP_POLICY", "first")      # as R19: first = binding, last = sensitivity
IDENT_ERR = ("differs from the frozen manifest", "has no config in RD14_ML_CONFIGS", "frozen manifest")      # decider refusals of an ML session = IDENTITY_FAIL, never ARM
HARNESS_EXACT = ("late start", "did not start", "Address already in use", "init.mp4 is not available")
PRIMARY = ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean")
INPUTS = ("realdash14/r20_report.py", "realdash14/r20_verdict.py", "realdash14/r20_kit_identity.py", "realdash14/screen_report.py", "realdash14/score_rows.py",
          "pipeline/r14/metrics/score_session.py", "realdash14/onscreen.py", "pipeline/r14/media/vmaf_table.json", "pipeline/r14/media/ssim_table.json",
          "pipeline/r20/IDENTITY_R20.json")


def rows_rel(pf, k):
    return f"realdash14/runs/r20/{pf}-{k}.jsonl"


def cause_of(err, started=False):
    """Short cause label of a failed session for the accounting (as R19)."""
    e = (err or "")
    for x in HARNESS_EXACT:
        if x in e:
            return x
    for x, lab in (("did not finish", "did not finish (timeout)"), ("player error", "player error"), ("produced no result", "produced no result"), ("unscorable", "unscorable log")):
        if x in e.lower():
            return lab
    return "other"


# ------------------------------------------------------------------ identity (r20_kit_identity table)
def load_ident(path=None):
    return ID.load(path)


def arms(ident):
    return list(ID.arms_of(ident))


def ml_slots(ident):
    return list(ID.ml_of(ident))


def table_sha(path=None):
    return hashlib.sha256(Path(path or ID.TABLE).read_bytes()).hexdigest()


def expected_tuple(ident, slot):
    if slot == "pensieve":
        return (ident["pensieve"].get("model_sha256"),)
    return (ident[slot]["config"], ident[slot]["tree_sha256"], True)


def identity_of(slot, row_arm, cand):
    """Identity tuple of a played session from its log's candidate meta; a row value that disagrees with the log makes it fail."""
    if slot == "pensieve":
        w = cand.get("weights_sha256")
        if row_arm.get("weights_sha256") not in (None, w):
            return ("row/log weights_sha256 disagree",)
        return (w,)
    t = (cand.get("config"), cand.get("tree_sha256"), cand.get("frozen_verified"))
    for k, v in (("config", t[0]), ("tree_sha256", t[1])):
        if k in row_arm and row_arm[k] != v:
            return ("row/log identity disagree", None, None)
    return t


# ------------------------------------------------------------------ sources
class GitSource:
    """Default source: the local clone's origin. A test substitutes any object with fetch(branch)->tip|None and show(ref, rel)->bytes|None."""
    def fetch(self, b):
        r = git("fetch", "-q", "origin", f"+refs/heads/{b}:refs/remotes/origin/{b}")
        return git("rev-parse", "-q", "--verify", f"refs/remotes/origin/{b}").stdout.decode().strip() if r.returncode == 0 else None

    def show(self, ref, rel):
        return show(ref, rel)


def default_score(win, slot, vmaf, ssim):
    import score_rows as SR
    a, bad = SR.score_window({"i": win["i"], "logs": {slot: win["logs"][slot]}}, vmaf, ssim)
    return (a.get(slot) if not bad else None)


def load_sessions(src, W, tmp, score_fn, ident, prefixes=PREFIXES):
    """-> (sess {(pf,k): {(i, slot): entry}}, scores {(pf,k,i,slot): score}, names {(pf,k,i): name}, rowmeta {(pf,k,i): row fields}, meta).
    entry: status ok (+identity, first_rung) | FAIL (error, started, zero_media, attempts)."""
    import score_rows as SR
    IDS = set(ml_slots(ident)) | {"pensieve"}
    branches = {}
    for pf in prefixes:
        for k in range(W):
            b = f"claude/{pf}-{k}"
            branches[(pf, k)] = {"branch": b, "tip": src.fetch(b)}
    sess, scores, names, rowmeta = {}, {}, {}, {}
    cnt = collections.Counter()
    for (pf, k), bi in branches.items():
        if not bi["tip"]:
            continue
        ref = f"origin/{bi['branch']}"
        rel = rows_rel(pf, k)
        rb, lb = src.show(ref, rel), src.show(ref, rel + ".logs.jsonl.gz")
        if rb is None:
            continue
        d, rows, rows_all = {}, {}, collections.defaultdict(list)
        for ln in rb.decode().splitlines():
            if ln.strip():
                r = json.loads(ln)
                cnt["duplicate_window_rows"] += r["i"] in rows
                rows_all[r["i"]].append(r)
                if DUP_POLICY == "last" or r["i"] not in rows:
                    rows[r["i"]] = r
        used = {}                                                       # window id -> the verified (row, log) pair; the first verified pair wins (as R19)
        if lb is not None:
            lp = tmp / f"{pf}_{k}.gz"
            lp.write_bytes(lb)
            for win in SR.iter_windows(lp):
                if win["i"] in used and DUP_POLICY == "first":
                    continue
                h = hashlib.sha256(json.dumps(win).encode()).hexdigest()
                m = next((r for r in rows_all.get(win["i"], []) if r.get("row_sha256") == h), None)
                if m is None:
                    cnt["unmatched_logs_ignored"] += 1
                    continue
                cnt["checked"] += 1
                used[win["i"]] = (m, win)
        for i, r in rows.items():
            if i in used:
                r = used[i][0]
            names[(pf, k, i)] = r.get("name")
            rowmeta[(pf, k, i)] = {"env": r.get("env"), "env_hardware": r.get("env_hardware"), "kit_sha": r.get("kit_sha"),
                                   "candidate_overlay": r.get("candidate_overlay", "absent"), "warmup_on": r.get("warmup_on"), "slots": sorted(r.get("arms") or {})}
            for slot, arm in (r.get("arms") or {}).items():
                if "error" in arm:
                    d[(i, slot)] = {"status": "FAIL", "error": arm["error"], "started": False, "attempts": arm.get("attempts")}
        for i, (m, win) in used.items():
            for slot, Lg in win["logs"].items():
                started = any(e["type"] == "segment_loaded" for e in Lg["events"])
                reqs = ((Lg.get("extra") or {}).get("requests")) or []
                sc = score_fn(win, slot)
                cand = ((((Lg.get("extra") or {}).get("meta")) or {}).get("candidate")) or {}
                if sc is not None and all((sc.get("primary") or {}).get(mm) is not None for mm in PRIMARY):
                    d[(i, slot)] = {"status": "ok", "first_rung": sc.get("first_rung"),
                                    "identity": identity_of(slot, (m.get("arms") or {}).get(slot) or {}, cand) if slot in IDS else None}
                    scores[(pf, k, i, slot)] = sc
                else:
                    d[(i, slot)] = {"status": "FAIL", "error": "unscorable log", "started": started, "zero_media": (not started and not reqs), "attempts": None}
        sess[(pf, k)] = d
    return sess, scores, names, rowmeta, {"branches": branches, "row_sha256": {"checked": cnt["checked"], "unmatched_logs_ignored": cnt["unmatched_logs_ignored"]},
                                          "duplicate_window_rows": cnt["duplicate_window_rows"]}


# ------------------------------------------------------------------ assembly (pure)
def assemble(sess, scores, names, rowmeta, ident, draw, prefixes=PREFIXES):
    """draw = {i: {"stratum", "month", "name"}} for the browser windows (draw20.json). -> (windows, score_lines, prov_part, replay, reasons)."""
    ARMS = arms(ident)
    MLS = ml_slots(ident)
    IDS = MLS + ["pensieve"]
    order = {pf: n for n, pf in enumerate(prefixes)}
    ident_ok = lambda slot, e: bool(e.get("identity") and tuple(e["identity"]) == expected_tuple(ident, slot))  # noqa: E731

    def klass(e):
        if e["status"] == "ok":
            return "ok"
        cl = classify(e.get("error"), e.get("started"), e.get("zero_media", False))
        return "HARNESS_PERSIST" if cl == "HARNESS" and (e.get("attempts") or 0) >= 3 else cl

    void = {}                                                           # branch -> [(i, slot)] identity failures: the whole slice is void on that branch
    for key, d in sess.items():
        for (i, slot), e in d.items():
            if slot not in IDS:
                continue
            if (e["status"] == "ok" and not ident_ok(slot, e)) or (e["status"] == "FAIL" and slot in MLS and any(x in str(e.get("error")) for x in IDENT_ERR)):
                void.setdefault(key, []).append((i, slot))

    def needs_replay(src, i):
        return any(((sess[src].get((i, s)) is None) or klass(sess[src][(i, s)]) == "HARNESS") for s in ARMS)

    holders = collections.defaultdict(list)                             # window -> branches holding a row/session of it, in K1 order
    for key in sorted(sess, key=lambda c: (order[c[0]], c[1])):
        for i in {i for (i, _s) in sess[key]} | {i for (pf, k, i) in names if (pf, k) == key}:
            holders[i].append(key)
    windows, lines = [], []
    classes = collections.Counter()
    per_arm = {s: collections.Counter() for s in ARMS}
    causes = {s: collections.Counter() for s in ARMS}
    replay = collections.defaultdict(list)
    unclass, ident_bad, fr = [], [], {s: [] for s in MLS}
    fr_cross, multi, name_bad = 0, 0, []
    for i in sorted(draw):
        cands = [c for c in holders.get(i, []) if c not in void]
        multi += any(sum(1 for c in holders.get(i, []) if c[0] == pf) > 1 for pf in prefixes)
        src = choose_source(cands, lambda c: not needs_replay(c, i))
        dd = draw[i]
        if src and names.get((src[0], src[1], i)) not in (None, dd.get("name")):
            name_bad.append(i)
        nm = dd.get("name")
        rec = {"i": i, "name": nm, "recording": str(nm).split("#")[0], "slice": (src[1] if src else None), "source": (f"claude/{src[0]}-{src[1]}" if src else None),
               "stratum": dd.get("stratum"), "month": dd.get("month"), "arms": {}}
        for s in ARMS:
            e = sess[src].get((i, s)) if src else None
            if e is None:
                rec["arms"][s] = {"status": "MISSING"}
                classes["MISSING"] += 1
                per_arm[s]["MISSING"] += 1
                replay[i].append(s)
                continue
            if e["status"] == "ok":
                rec["arms"][s] = {"status": "ok", "first_rung": e["first_rung"]}
                per_arm[s]["ok"] += 1
                if s in MLS:
                    fr[s].append(e["first_rung"])
            else:
                cl = classify(e.get("error"), e.get("started"), e.get("zero_media", False))
                final = cl == "HARNESS" and (e.get("attempts") or 0) >= 3
                st = "HARNESS_PERSIST" if final else ("UNCLASSIFIED" if cl == "UNCLASSIFIED" else cl)
                rec["arms"][s] = {"status": st, "cause": cause_of(e.get("error"), e.get("started")), "error": str(e.get("error"))[:200], "attempts": e.get("attempts")}
                classes[st] += 1
                per_arm[s][st] += 1
                causes[s][f"{st}:{rec['arms'][s]['cause']}"] += 1
                if cl == "UNCLASSIFIED":
                    unclass.append((i, s))
                if st == "HARNESS":
                    replay[i].append(s)
        if len(MLS) >= 2:
            frs = {rec["arms"][s].get("first_rung") for s in MLS if rec["arms"][s].get("first_rung") is not None}
            fr_cross += len(frs) > 1
        sc = {s: scores[(src[0], src[1], i, s)] for s in ARMS if src and (src[0], src[1], i, s) in scores and rec["arms"][s]["status"] == "ok"}
        lines.append({"i": i, "name": nm, "arms": sc})
        windows.append(rec)
    for key, lst in void.items():
        ident_bad += [(key[0], key[1], i, s) for i, s in lst]
        classes["IDENTITY_FAIL"] += len(lst)
        for i, s in lst:
            per_arm[s]["IDENTITY_FAIL"] += 1
    n = len(draw)
    fr_dev = {}
    for s in MLS:
        mode = max(set(fr[s]), key=fr[s].count) if fr[s] else None
        fr_dev[s] = {"modal": mode, "deviating": sum(1 for x in fr[s] if x != mode), "n": len(fr[s])}
    frpct = {s: 100.0 * v["deviating"] / max(1, n) for s, v in fr_dev.items()}
    outside = sorted({i for (pf, k, i) in names} - set(draw))
    unreg = sorted({s for m in rowmeta.values() for s in m["slots"]} - set(ARMS))
    part = {"classes": dict(classes), "per_arm": {s: dict(v) for s, v in per_arm.items()}, "causes": {s: dict(v) for s, v in causes.items()},
            "unclassified": [list(x) for x in unclass], "identity_failures": [list(map(str, x)) for x in ident_bad],
            "void_branches": sorted(f"claude/{pf}-{k}" for pf, k in void), "ml_first_rung": fr_dev, "ml_first_rung_deviation_pct_of_windows": frpct,
            "ml_cross_slot_first_rung_mismatch_windows": fr_cross, "windows_on_several_branches_of_one_prefix": multi,
            "rows_outside_browser_tier": len(outside), "rows_outside_browser_tier_first": outside[:10], "unregistered_slots": unreg,
            "row_name_differs_from_draw": name_bad[:10], "row_name_differs_from_draw_count": len(name_bad),
            "replay_sessions": {str(k_): v for k_, v in replay.items()}, "replay_windows": sorted(replay)}
    reasons = [r for r, c in (("unclassified failures", unclass), ("identity failures (voids the slice; re-play elsewhere)", ident_bad),
                              ("ML first-rung deviates on > 2% of windows", any(v > 2.0 for v in frpct.values()) or fr_cross > 0.02 * n),
                              ("sessions never played / HARNESS failures await a re-play on r20H-<K>", replay),
                              ("rows of windows outside the draw20.json browser tier", outside), ("rows name slots outside the identity table", unreg),
                              ("row window name differs from draw20.json", name_bad)) if c]
    return windows, lines, part, replay, reasons


def run_values(used_meta):
    """Per-run row fields over every row read (as R19 for env; one row per window and file after DUP_POLICY): env, env_hardware, kit_sha, candidate_overlay, warmup_on. -> (prov part, reasons)."""
    def distinct(key):
        c = collections.Counter(json.dumps(m.get(key), sort_keys=True) for m in used_meta)
        return sorted(c), c
    envs, _ = distinct("env")
    hw, hwc = distinct("env_hardware")
    kits, _ = distinct("kit_sha")
    co, _ = distinct("candidate_overlay")
    wu, _ = distinct("warmup_on")
    part = {"env_values": envs, "env_hardware": [json.loads(x) for x in hw if x != "null"], "env_hardware_rows": {x: hwc[x] for x in hw},
            "env_hardware_missing_rows": hwc.get("null", 0), "kit_sha": json.loads(kits[0]) if len(kits) == 1 else None, "kit_sha_values": [json.loads(x) for x in kits],
            "candidate_overlay_values": [json.loads(x) for x in co], "warmup_on_values": [json.loads(x) for x in wu]}
    reasons = []
    if len(envs) != 1 or "null" in envs:
        reasons.append("Chrome/torch identity not a single value")
    if hwc.get("null", 0) or not part["env_hardware"]:
        reasons.append(f"env_hardware missing on {hwc.get('null', 0)} rows (prereg 12)")
    if len(kits) != 1 or "null" in kits:
        reasons.append(f"kit_sha not a single value over the rows: {part['kit_sha_values'][:3]}")
    if co != ["null"]:
        reasons.append(f"candidate_overlay is not null on every row (7-arm kit): {co[:3]}")
    if wu != ["true"]:
        reasons.append(f"warmup_on is not true on every row: {wu}")
    return part, reasons


# ------------------------------------------------------------------ draw
def load_draw20(draw_dir, browser_only=True):
    """-> (meta {i: {stratum, month, name}}, natural_slow_share, draw_files_sha256). browser_only: the browser tier (browser run); else all windows (simulator)."""
    d = Path(draw_dir)
    dj = json.loads((d / "draw20.json").read_text())
    rec = json.loads((d / "DRAW20.json").read_text())
    ws = dj["windows"]
    ids = [int(w["i"]) for w in ws]
    if len(set(ids)) != len(ids):
        raise SystemExit("draw20.json: window ids are not unique")
    sel = [w for w in ws if w.get("browser")] if browser_only else ws
    if browser_only and len(sel) != dj.get("n_browser"):
        raise SystemExit(f"draw20.json: {len(sel)} browser windows != n_browser {dj.get('n_browser')}")
    if not browser_only and len(sel) != dj.get("n"):
        raise SystemExit(f"draw20.json: {len(sel)} windows != n {dj.get('n')}")
    meta = {int(w["i"]): {"stratum": w["stratum"], "month": w.get("month"), "name": w.get("name")} for w in sel}
    if rec.get("natural_slow_share") is None:
        raise SystemExit("DRAW20.json: no natural_slow_share")
    shas = {f: sha(d / f) for f in ("draw20.json", "DRAW20.json", "draw20_windows.sha256")}
    if (d / "draw20.json.sha256").exists():
        shas["draw20.json.sha256"] = sha(d / "draw20.json.sha256")
        if (d / "draw20.json.sha256").read_text().split()[0] != shas["draw20.json"]:
            raise SystemExit("draw20.json sha256 != draw20.json.sha256")
    npz = (d / "draw20_windows.sha256").read_text().split()[0]
    if dj.get("npz_sha256") != npz:
        raise SystemExit("draw20.json npz_sha256 != draw20_windows.sha256")
    shas["draw20_windows.npz"] = npz                                    # the npz sha the launch line pins (declared by the draw, equal in both files)
    return meta, float(rec["natural_slow_share"]), shas


def main(argv=None, src=None, score_fn=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--W", type=int, default=44)
    ap.add_argument("--draw-dir", required=True)
    ap.add_argument("--identity", default=None)
    ap.add_argument("--launch-json-sha256", default=None)
    ap.add_argument("--launch-npz-sha256", default=None)
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    tmp = out / "tmp"
    tmp.mkdir(exist_ok=True)
    ident = load_ident(a.identity)
    ARMS = arms(ident)
    src = src or GitSource()
    draw, nat, draw_shas = load_draw20(a.draw_dir)
    if score_fn is None:
        vmaf = json.loads((ROOT / "pipeline/r14/media/vmaf_table.json").read_text())
        ssim = json.loads((ROOT / "pipeline/r14/media/ssim_table.json").read_text())
        score_fn = lambda w, s: default_score(w, s, vmaf, ssim)  # noqa: E731
    prov = {"run": "browser", "report_commit": git("rev-parse", "HEAD").stdout.decode().strip(), "command": " ".join(sys.argv), "n_expected_windows": len(draw),
            "arms": ARMS, "n_expected_sessions": len(draw) * len(ARMS), "identity_table": {s: ident[s] for s in ident}, "identity_table_sha256": table_sha(a.identity),
            "draw_files_sha256": draw_shas, "natural_slow_share": nat, "W": a.W, "prefixes": list(PREFIXES),
            "launch_shas": {"draw20.json": a.launch_json_sha256, "draw20_windows.npz": a.launch_npz_sha256},
            "input_hashes": {p: sha(ROOT / p) for p in INPUTS if (ROOT / p).exists()}}
    sess, scores, names, rowmeta, meta = load_sessions(src, a.W, tmp, score_fn, ident)
    prov["tips"] = {v["branch"]: v["tip"] for v in meta["branches"].values() if v["tip"]}
    prov["branches_missing_count"] = sum(1 for v in meta["branches"].values() if not v["tip"])
    prov["duplicate_window_rows"] = meta["duplicate_window_rows"]
    prov["unmatched_logs"] = meta["row_sha256"]["unmatched_logs_ignored"]
    prov["dup_policy"] = DUP_POLICY
    prov["row_sha256"] = meta["row_sha256"]
    windows, lines, part, replay, reasons = assemble(sess, scores, names, rowmeta, ident, draw)
    prov.update(part)
    rv, rr = run_values(list(rowmeta.values()))
    prov.update(rv)
    reasons += rr
    for f, want in (("draw20.json", a.launch_json_sha256), ("draw20_windows.npz", a.launch_npz_sha256)):
        if want is not None and want != draw_shas[f]:
            reasons.append(f"launch_mismatch: {f} sha256 {draw_shas[f]} != launch line {want}")
    prov["verdict_input"] = "REFUSED" if reasons else "OK"
    prov["refusal_reasons"] = reasons
    with gzip.open(out / "scores.jsonl.gz", "wt") as fh:
        for ln in lines:
            fh.write(json.dumps(ln) + "\n")
    (out / "replay_sessions.json").write_text(json.dumps(part["replay_sessions"]))
    (out / "replay_windows.json").write_text(json.dumps(part["replay_windows"]) + "\n")
    (out / "windows.json").write_text(json.dumps(windows))
    (out / "provenance.json").write_text(json.dumps(prov, indent=1))
    print(json.dumps({k_: prov[k_] for k_ in ("report_commit", "verdict_input", "refusal_reasons", "classes", "row_sha256")}, indent=1))
    print("per arm:", prov["per_arm"])
    return prov


if __name__ == "__main__":
    main()
