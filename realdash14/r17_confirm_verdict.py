#!/usr/bin/env python3
"""R17 confirmation verdict (R17_PREREG §5): ONE look, blind, never-read data. Tier S (winner + Thr, N_S windows) gives primary 1 = winner-Thr rebuffer; Tier G (500 windows: winner, Thr, BOLA, RobustMPC,
Fugu) gives primaries 2-10 (the other nine of R15's browser primaries, analysis14 19fbb188 via the fcabr gate). BROWSER BAR: each of the 10 primaries reaches z >= 2.5 in the registered direction. Fugu runs under
R15's 3-attempt rule (main run + 2 retries; a session failed after 3 attempts is recorded with its cause and the window dropped by analysis14; > 2% dropped is a reported deviation). QUALIFIES only if the browser bar
AND the simulator CONF (W3's result, --sim-conf JSON {"gate_holds": bool, "secondary_ok": bool}) both pass.
    verify (no scoring):  python realdash14/r17_confirm_verdict.py --mode verify --winner-config C --winner-tree T --s-slices NS --s-expect N_S --g-slices NG --g-expect 500 [--retries-g 2,3] [--retries-s 2,3]
    unseal (ONCE):        ... --mode unseal --g-npz PREFIX_G --sim-conf FILE --out DIR
Branches claude/r17-confS-K, claude/r17-confG-K, claude/r17-conf<T>-retry<A>; rows must be blind (no summary), row_sha256 verified, one ML identity = the winner."""
import argparse, hashlib, json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14")); sys.path.insert(0, str(ROOT / "pipeline" / "r14")); sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "fcabr"))
ARMS = {"S": {"ml", "dashjs_throughput"}, "G": {"ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"}}
ZBAR = 2.5
from screen_report import classify  # noqa: E402
GN = {"robustmpc": "released_robustmpc", "fugu": "released_fugu"}


def show(ref, rel):
    r = subprocess.run(["git", "show", f"{ref}:{rel}"], cwd=ROOT, capture_output=True); return r.stdout if r.returncode == 0 else None


LOWER = {"rebuffer_ratio"}                                   # primary metrics: lower is better (the others, yin_qoe_bitrate and vmaf_mean, higher is better)


def impute(arms):
    """C1: an ARM-failed arm gets, on each primary metric, the WORST value among the arms that played that window (all other metrics: the score dict of the worst-rebuffer arm)."""
    worst_arm = max(arms.values(), key=lambda m: m["rebuffer_ratio"]); fake = dict(worst_arm)
    for k in ("rebuffer_ratio", "yin_qoe_bitrate", "vmaf_mean"):
        vals = [m[k] for m in arms.values()]; fake[k] = max(vals) if k in LOWER else min(vals)
    return fake


def collect(tier, n, expect, retries, wcfg, wtree, tmp):
    import score_rows as SR
    arms_exp = ARMS[tier]; fails, rows, wins, ident = [], {}, {}, set(); env_rows = {}; tmp.mkdir(parents=True, exist_ok=True)
    def fetch(b): return subprocess.run(["git", "fetch", "-q", "origin", f"+refs/heads/{b}:refs/remotes/origin/{b}"], cwd=ROOT, capture_output=True).returncode == 0
    def read(b, tag, into_rows, into_wins, label):
        if not fetch(b): fails.append(f"{label}: branch {b} missing"); return
        ref = f"origin/{b}"; rb, lb = show(ref, f"realdash14/runs/r17conf/{tag}.jsonl"), show(ref, f"realdash14/runs/r17conf/{tag}.jsonl.logs.jsonl.gz")
        if rb is None or lb is None: fails.append(f"{label}: files missing"); return
        rr = {json.loads(l)["i"]: json.loads(l) for l in rb.decode().splitlines() if l.strip()}; lp = tmp / f"{tag}.gz"; lp.write_bytes(lb)
        for w in SR.iter_windows(lp):
            r = rr.get(w["i"])
            if r is None: fails.append(f"{label} window {w['i']}: log without row"); continue
            if r.get("row_sha256") != hashlib.sha256(json.dumps(w).encode()).hexdigest(): fails.append(f"{label} window {w['i']}: row_sha256 mismatch")
            into_rows.setdefault(w["i"], {"i": w["i"], "name": r.get("name"), "arms": {}}); env_rows[(label, w["i"])] = r; into_wins.setdefault(w["i"], {"i": w["i"], "logs": {}})
            for slot, L in w["logs"].items():
                into_wins[w["i"]]["logs"][slot] = L
            for slot, a in r["arms"].items():
                into_rows[w["i"]]["arms"][slot] = a
                if "summary" in a: fails.append(f"{label} window {w['i']} {slot}: summary text in a blind row")
    for k in range(n): read(f"claude/r17-conf{tier}-{k}", f"r17conf{tier}_{k}", rows, wins, f"slice {k}")
    for att in retries:
        rr, ww = {}, {}; read(f"claude/r17-conf{tier}-retry{att}", f"r17conf{tier}_retry{att}", rr, ww, f"retry {att}")
        for i, w in ww.items():
            if i not in wins: fails.append(f"retry {att} window {i}: not in the main run"); continue
            for slot, L in w["logs"].items():
                if slot in wins[i]["logs"] and "error" not in rows[i]["arms"].get(slot, {}): continue          # an arm that ran fine is never overwritten
                if "error" in rr[i]["arms"].get(slot, {}): continue
                wins[i]["logs"][slot] = L; rows[i]["arms"][slot] = rr[i]["arms"][slot]
    failed, imputed, replay = {}, {}, []                      # C1 (DECISIONS 18:06Z rules): HARNESS -> re-play up to 3 attempts; ARM -> impute the window's worst arm on each primary metric;
    for i, w in sorted(wins.items()):                         # Fugu keeps R15's 3-attempt complete-case rule (failed_sessions); no separate ARM-count rule
        for slot in sorted(arms_exp - set(w["logs"])):
            err = (rows[i]["arms"].get(slot) or {}).get("error"); att = (rows[i]["arms"].get(slot) or {}).get("attempts")
            if not err: fails.append(f"tier {tier} window {i}: arm {slot} missing without a recorded error"); continue
            cl = classify(err, False, False)
            if cl == "UNCLASSIFIED": fails.append(f"tier {tier} window {i} {slot}: UNCLASSIFIED failure ({str(err)[:80]})")
            elif cl == "HARNESS" and len(retries) < 2 and (att or 0) < 3: replay.append({"tier": tier, "window": i, "arm": slot})       # re-play (HARNESS only), up to 3 attempts in all
            elif cl == "HARNESS" or slot == "fugu": failed.setdefault(i, {})[slot] = {"attempts": 3, "cause": str(err)[:300], "class": "HARNESS_PERSIST" if cl == "HARNESS" else "ARM(fugu)"}
            else: imputed.setdefault(i, {})[slot] = {"cause": str(err)[:300]}                                                          # ARM, not Fugu: imputed (worst arm per primary metric)
    if replay: fails.append(f"tier {tier}: HARNESS failures await a re-play (<= 3 attempts): {replay[:6]}{'...' if len(replay) > 6 else ''}")
    for i, r in rows.items():
        for s, a in r["arms"].items():
            if "error" in a and s in wins.get(i, {}).get("logs", {}): fails.append(f"tier {tier} window {i} {s}: error")
    fr = [rows[i]["arms"]["ml"].get("first_rung") for i in rows if "ml" in rows[i]["arms"] and "error" not in rows[i]["arms"]["ml"]]
    if fr:
        mode = max(set(fr), key=fr.count); dev = sum(1 for x in fr if x != mode)
        if dev > 0.02 * len(fr): fails.append(f"tier {tier}: {dev} of {len(fr)} ML first-rung values differ from the modal rung {mode} (> 2%)")      # n3: ML first-rung check
    envs = {json.dumps(r.get("env"), sort_keys=True) for r in env_rows.values()}
    if len(envs) != 1 or "null" in envs: fails.append(f"tier {tier}: Chrome/torch identity is not a single value ({len(envs)} values)")             # G12
    if len(wins) != expect: fails.append(f"tier {tier}: {len(wins)} windows, expected {expect}")
    if ident != {(wcfg, wtree, True)}: fails.append(f"tier {tier}: ML identity {sorted(map(str, ident))} != the registered winner ({wcfg}, {wtree[:12]}, True)")
    return fails, rows, wins, failed, imputed


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--mode", choices=("verify", "unseal"), required=True)
    ap.add_argument("--winner-config", required=True); ap.add_argument("--winner-tree", required=True)
    ap.add_argument("--s-slices", type=int, required=True); ap.add_argument("--s-expect", type=int, required=True); ap.add_argument("--g-slices", type=int, required=True); ap.add_argument("--g-expect", type=int, default=500)
    ap.add_argument("--retries-s", default=""); ap.add_argument("--retries-g", default=""); ap.add_argument("--g-npz", default=""); ap.add_argument("--sim-conf", default=""); ap.add_argument("--out", default=""); ap.add_argument("--B", type=int, default=4000)
    a = ap.parse_args(); tmp = Path("/tmp/claude-0/r17_confirm")
    if a.mode == "unseal":                                       # C3: early read-only check (a failed verify does not consume the look); the marker is written after verify passes
        for m_ in (Path(a.out) / "UNSEAL_ONCE_MARKER.json", Path.home() / ".r17_confirm_unsealed"):
            if m_.exists(): print(f"UNSEAL REFUSED: {m_} exists (the confirmation is a single look; no re-run)"); sys.exit(3)
    fs, rs, ws, fl_s, im_s = collect("S", a.s_slices, a.s_expect, [x for x in a.retries_s.split(",") if x], a.winner_config, a.winner_tree, tmp / "S")
    fg, rg, wg, fl_g, im_g = collect("G", a.g_slices, a.g_expect, [x for x in a.retries_g.split(",") if x], a.winner_config, a.winner_tree, tmp / "G")
    print(f"tier S {len(ws)}/{a.s_expect} windows, failed-after-3 {fl_s or 'none'}, imputed {im_s or 'none'}; tier G {len(wg)}/{a.g_expect} windows, failed-after-3 {fl_g or 'none'}, imputed {im_g or 'none'}")
    if fs or fg: print("VERIFY FAIL: " + " | ".join((fs + fg)[:10])); sys.exit(1)
    dropped_pct = 100.0 * len(fl_g) / max(1, len(wg)); print(f"tier G windows with a failed-after-3 session: {len(fl_g)} ({dropped_pct:.1f}%){' -> REPORTED DEVIATION (> 2%)' if dropped_pct > 2 else ''}")
    if a.mode == "verify": print("VERIFY PASS (nothing scored)"); return
    # C3: --mode unseal runs ONCE: refuse if a marker exists (in --out and in the home directory); the marker is written before any statistic is computed
    out_marker = Path(a.out) / "UNSEAL_ONCE_MARKER.json"; home_marker = Path.home() / ".r17_confirm_unsealed"
    for m_ in (out_marker, home_marker):
        if m_.exists(): print(f"UNSEAL REFUSED: {m_} exists (the confirmation is a single look; no re-run)"); sys.exit(3)
    Path(a.out).mkdir(parents=True, exist_ok=True)
    marker = json.dumps({"utc": __import__("time").strftime("%Y-%m-%dT%H:%M:%SZ", __import__("time").gmtime()), "command": " ".join(sys.argv), "winner": a.winner_config})
    out_marker.write_text(marker); home_marker.write_text(marker)
    import numpy as np
    import score_rows as SR
    import fcabr.analysis as FA
    from fcabr.pipeline import gate as FG
    import screen_verdict as SV
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    vmaf = json.loads((ROOT / "pipeline/r14/media/vmaf_table.json").read_text()); ssim = json.loads((ROOT / "pipeline/r14/media/ssim_table.json").read_text())
    z = np.load(a.g_npz + ".npz", allow_pickle=True); strat = {int(i): str(s) for i, s in zip(z["ids"], z["stratum"])}
    # tier S: primary 1 = winner - Thr rebuffer (advantage = Thr - ML, positive = ML better), recording-clustered bootstrap, B = 4000 (--B, as registered), seed 17
    sx, rec = [], []
    for i in sorted(ws):
        arms, bad = SR.score_window(ws[i], vmaf, ssim)
        if i in fl_s: continue                                     # HARNESS_PERSIST on a tier S arm: complete-case, the window is left out (reported)
        for slot in im_s.get(i, {}): arms[slot] = impute(arms)     # ARM failure: worst-arm imputation
        if bad or set(arms) != ARMS["S"]: print(f"UNSEAL ABORT: tier S window {i} did not score"); sys.exit(1)
        sx.append(arms["dashjs_throughput"]["rebuffer_ratio"] - arms["ml"]["rebuffer_ratio"]); rec.append(str(rs[i]["name"]).split("#")[0])
    SV.boot.__defaults__ = (a.B, 17, None); p1 = SV.boot(sx, rec, a.B); p1z = p1["z"]
    # tier G: analysis14 via the fcabr gate; primaries 2-10 = the nine tests other than thr:rebuffer_ratio
    by_arm = {s: [] for s in ("ml", "dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu")}; frows = []
    for i in sorted(wg):
        arms, bad = SR.score_window(wg[i], vmaf, ssim)
        for slot in im_g.get(i, {}): arms[slot] = impute(arms)     # ARM failure (not Fugu): worst-arm imputation on each primary metric
        miss = ARMS["G"] - set(arms) - set(fl_g.get(i, {}))
        if bad or miss or set(arms) != ARMS["G"] - set(fl_g.get(i, {})): print(f"UNSEAL ABORT: tier G window {i} did not score"); sys.exit(1)
        if i not in strat: print(f"UNSEAL ABORT: window {i} not in {a.g_npz}.npz"); sys.exit(1)
        for s in arms: by_arm[GN.get(s, s)].append({"i": i, "name": rg[i]["name"], "m": arms[s], "stratum": strat[i]})
    class _A:
        def __init__(self, m): self._m = m
        def __getattr__(self, k): return getattr(self._m, k)
        def analyse(self, rws, *args, **kw):
            for r in rws:
                if r["i"] in fl_g: r["failed_sessions"] = fl_g[r["i"]]
            if fl_g: kw["allow_incomplete"] = True
            return self._m.analyse(rws, *args, **kw)
    res = FG.gate(_A(FA.scorer()), by_arm, seed=17, b=a.B); pz = dict(res["primary_z"]); pz.pop("dashjs_throughput:rebuffer_ratio", None)
    primaries = {"primary1_winner_minus_Thr_rebuffer(tierS)": p1z, **{k: v for k, v in pz.items()}}
    bar = len(primaries) == 10 and all(v is not None and v >= ZBAR for v in primaries.values())
    sim = json.loads(Path(a.sim_conf).read_text()) if a.sim_conf else None; sim_ok = bool(sim and sim.get("gate_holds") and sim.get("secondary_ok"))
    verdict = {"browser_bar_pass": bar, "min_z": min(v for v in primaries.values() if v is not None), "primary_z": primaries, "tierS": {"n": len(ws), "adv_mean": p1["mean"], "ci95": p1["ci95"], "z": p1z, "failed_after_3": fl_s}, "tierG_gate_holds_analysis14": res["gate_holds"],
               "tierG_failed_after_3": {str(k): v for k, v in fl_g.items()}, "tierG_dropped_pct": dropped_pct, "sim_conf": sim, "sim_conf_pass": sim_ok, "QUALIFIES": bool(bar and sim_ok), "winner": {"config": a.winner_config, "tree_sha256": a.winner_tree},
               "verdict_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(), "command": " ".join(sys.argv)}
    (out / "confirm_verdict.json").write_text(json.dumps(verdict, indent=1, default=float)); (out / "gate_tierG.json").write_text(json.dumps(res, indent=1, default=str))
    print("PRIMARY z:", {k: round(v, 2) for k, v in primaries.items()}); print(f"BROWSER BAR (all 10 z >= {ZBAR}): {'PASS' if bar else 'FAIL'} | simulator CONF: {'PASS' if sim_ok else ('FAIL/missing')} | QUALIFIES: {verdict['QUALIFIES']}")
    sys.exit(0 if verdict["QUALIFIES"] else 1)


if __name__ == "__main__":
    main()
