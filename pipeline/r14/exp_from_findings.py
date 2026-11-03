#!/usr/bin/env python3
"""R14 experiment "from findings": fairness (fairness-1/2/3/4/6) and metric (metrics-1/2) fixes for the comparison, and the
self-tests of the protocol/operations fixes (leakage-1/3/4/5, statistics-3/5/6/8, operations-1/2/4/5). See
fix_from_findings.md. Simulator physics v5 (fill 0.5), R13's pool and metrics, development data only.

    cd /home/user/fc-abr/abr_v2 && python -B ../../fc-abr-r14/pipeline/r14/exp_from_findings.py --dry     # <= 5 windows, minutes
    cd /home/user/fc-abr/abr_v2 && python -B /home/user/fc-abr-r14/pipeline/r14/exp_from_findings.py --full # estimate + command
    nohup setsid python -B /home/user/fc-abr-r14/pipeline/r14/exp_from_findings.py --run --stage all --workers 3 \\
        > /home/user/fc-abr-r14/pipeline/r14/results_from_findings/run.log 2>&1 &

Stages (``--run``; each is resumable per window and per arm, safe under nohup/setsid and re-launch after a kill):
  probe  Fugu TTP bias per chunk-size bin on rp9's ODD windows (natural play and a forced rung cycle), fits the factors,
         then measures the ratios again on the EVEN eval windows with the corrected TTP -> fugu_bias.json
  arms   ML r11c (5 seeds) and every comparator arm (A1 / dash.js rule / stall-conservative / send-time buffer /
         bias-corrected Fugu / TTP-MPC) on rp9's EVEN windows, all with the P.1203 variants -> arms/<label>.jsonl
  grid   the tune8 sub-grid of the three planning comparators (46 points) under physics v5 on `trainsel` (dev6's cache
         is not on this machine) with every stall metric; the pre-stated selection rule is re-applied -> grid/
  score  per-arm means, ML-minus-arm paired contrasts (claim13's recording-clustered bootstrap), tests lost per
         comparator set -> score.json

Nothing sealed is read: splits are checked against r13.DEV_SPLITS ('rp9' = RP9's week, burned since LEDGER R11-start;
'trainsel'); the main checkout is imported read-only; all output goes under pipeline/r14/results_from_findings/.
"""
from __future__ import annotations

import argparse
import json
import logging
import os
import sys
import time
from pathlib import Path

os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import from_findings14 as ff  # noqa: E402

ff.use_repo()
logging.getLogger("itu_p1203").setLevel(logging.ERROR)     # the reference P.1203 prints a warning per scored session (metrics-2)
OUT = ff.STAGES
SPLIT, GRID_SPLIT = "rp9", "trainsel"
DRY_EVAL = [0, 163, 861, 1693, 1800]      # 163, 861, 1693: windows where RobustMPC, MPC and BOLA all stalled (p10_runs/comps_f0.5/rp9)
DRY_FIT = [101, 701, 1301, 1901, 2501]
FULL_EVAL, FULL_FIT, FULL_GRID = 1500, 600, 1000
GRID_FAMILIES = ("robustmpc|", "mpc|", "bola|")
DRY_GRID_LABELS = ("robustmpc|h3|mu16|lowest", "robustmpc|h8|mu16|own", "bola|bt6|lowest", "bola|bt12|lowest")


def eval_pos(n: int) -> list[int]:
    return list(range(0, 3000, 2))[:n]


def fit_pos(n: int) -> list[int]:
    return list(range(1, 3000, 2))[:n]


def say(*a: object) -> None:
    print(*a, flush=True)


# ---------------------------------------------------------------------------------------------------------- probe
def probe_pairs_on(split: str, pos: list[int], ttp_wrap, tag: str) -> list[tuple[float, float, float]]:
    """(size, predicted, actual) pairs of Fugu's TTP on ``pos``: natural play and a forced rung cycle (rung = k mod 8
    shifted by the window index), pooled. ``ttp_wrap``: None (the TTP as shipped) or a function giving the corrected TTP."""
    import r13
    import specs13
    tcp = specs13.tcp_stats()
    wins = r13.r9.windows(split, pos)
    arm = ff.arms_def(0)["a1_fugu"]
    pairs: list[tuple[float, float, float]] = []
    for mode in ("natural", "cycle"):
        pol = ff.build_arm(arm)
        if ttp_wrap is not None:
            ff.set_fugu_ttp(pol, ttp_wrap)
        rec = ff.set_fugu_ttp(pol, ff.RecordingTTP)
        for n, w in enumerate(wins):
            force = None if mode == "natural" else (lambda k, n=n: (k + n) % 8)
            rp = ff.RecordingPolicy(pol, rec, force)
            rp.clear()
            _, s = ff.play_one14(rp, w, tcp, ff.rule_for("a1"), variants=False)
            pairs += ff.probe_pairs(rp, s.rungs, s.download_s)
    say(f"[probe {tag}] {len(wins)} windows, {len(pairs)} (size, predicted, actual) pairs")
    return pairs


def stage_probe(dry: bool, n_fit: int, n_eval: int) -> list[float]:
    path = OUT / ("dry" if dry else "full") / "fugu_bias.json"
    if path.exists():
        say(f"[probe] resuming: {path} exists")
        return json.loads(path.read_text())["fit"]["factors"]
    fit = ff.fit_bias(probe_pairs_on(SPLIT, DRY_FIT if dry else fit_pos(n_fit), None, "fit"))
    fac = fit["factors"]
    ev_pos = DRY_EVAL if dry else eval_pos(n_eval)[:300]
    before = ff.fit_bias(probe_pairs_on(SPLIT, ev_pos, None, "eval, TTP as shipped"), min_pred_s=0.0)
    after = ff.fit_bias(probe_pairs_on(SPLIT, ev_pos, lambda t: ff.BinnedTTP(t, fac), "eval, corrected TTP"), min_pred_s=0.0)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"fit": fit, "eval_before": before, "eval_after": after,
                                "note": "ratio = mean actual / mean predicted truncated transmission time (< 9.75 s); "
                                        "bins with n < 8 or predicted < 0.5 s keep factor 1"}, indent=1))
    say("size bin (packets)      fit n  fit ratio  factor | eval n  ratio before -> after")
    edges = ["<500", "500-1000", "1000-2000", "2000-3200", "3200-4500", ">=4500"]
    for b in range(ff.N_BINS):
        f, e0, e1 = fit["bins"][b], before["bins"][b], after["bins"][b]
        say(f"  {edges[b]:>10s}        {f['n']:6d}  {f['actual_over_pred']:9.3f}  {f['factor']:6.3f} | {e0['n']:6d}  "
            f"{e0['actual_over_pred']:7.3f} -> {e1['actual_over_pred']:.3f}")
    return fac


# ---------------------------------------------------------------------------------------------------------- stages
def stage_arms(dry: bool, n_eval: int, workers: int, factors: list[float]) -> dict[str, float]:
    pos = DRY_EVAL if dry else eval_pos(n_eval)
    arms = ff.arms_def(1 if dry else 5, factors)
    return ff.play_arms(SPLIT, pos, arms, OUT / ("dry" if dry else "full") / "arms", 1 if dry else workers, True)


def grid_labels(dry: bool) -> list[str]:
    if dry:
        return list(DRY_GRID_LABELS)
    return [k for k in ff.tune8_means() if k.startswith(GRID_FAMILIES)]


def stage_grid(dry: bool, n_grid: int, workers: int) -> dict[str, float]:
    labels = grid_labels(dry)
    arms = {lab: {"spec": ff.spec_from_label(lab), "rule": "a1"} for lab in labels}
    pos = list(range(0, 1000, 200)) if dry else list(range(n_grid))
    return ff.play_arms(GRID_SPLIT, pos, arms, OUT / ("dry" if dry else "full") / "grid", 1 if dry else workers, False)


def means(rows: list[dict], lab: str, keys=ff.SHOW) -> dict[str, float]:
    return {k: sum(r["m"][lab][k] for r in rows) / len(rows) for k in keys if k in rows[0]["m"][lab]}


def report_grid(dry: bool) -> None:
    d = OUT / ("dry" if dry else "full") / "grid"
    labels = grid_labels(dry)
    if not all((d / f"{lab}.jsonl").exists() for lab in labels):
        return
    rows = ff.load_rows(d, labels)
    say(f"\n[grid] physics v5 + A1 on {GRID_SPLIT}, {len(rows)} windows (v4 dev6 means are in tune8_means; this is the v5 replay)")
    say(f"  {'grid point':28s} {'qoe':>7s} {'stalled':>8s} {'rebuf s':>8s} {'stalls':>7s} {'longest':>8s} {'Mb/s':>6s}")
    mm = {lab: means(rows, lab) for lab in labels}
    for lab in labels:
        m = mm[lab]
        say(f"  {lab:28s} {m['qoe_lin']:7.3f} {m['stalled']:8.4f} {m['rebuffer_s']:8.4f} {m['stall_count']:7.4f} "
            f"{m['longest_stall_s']:8.3f} {m['bitrate_mbps']:6.2f}")
    if not dry:
        for fam in ("robustmpc", "mpc", "bola"):
            best, cons = ff.select_conservative(mm, fam)
            say(f"  rule re-applied under v5, {fam}: QoE-max {best}; stall-conservative {cons} "
                f"(frozen: {json.dumps(ff.CONSERVATIVE[{'robustmpc': 'robustmpc_h8', 'mpc': 'mpc_h8', 'bola': 'bola_bt12'}[fam]])})")


# ---------------------------------------------------------------------------------------------------------- score
SETS = {
    "A1 pool (registered status quo)": ["a1_fugu", "a1_bba", "a1_mpc", "a1_robustmpc", "a1_bola", "a1_pensieve_puffer"],
    "dash.js rule": ["dj_fugu", "dj_bba", "dj_mpc", "dj_robustmpc", "dj_bola", "dj_pensieve_puffer"],
    "stall-conservative (A1)": ["cons_robustmpc_h8", "cons_mpc_h8", "cons_bola_bt12"],
    "stall-conservative (dash.js)": ["dj_cons_robustmpc_h8", "dj_cons_mpc_h8", "dj_cons_bola_bt12"],
    "send-time buffer BBA/BOLA": ["sb_bba", "sb_bola"],
    "TTP-MPC (fairness-4)": ["a1_ttp_mpc", "dj_ttp_mpc"],
    "bias-corrected Fugu": ["a1_fugu_bc"],
}
TEST_KEYS = ("qoe_lin", "rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled", "p1203", "p1203_14",
             "p1203_1080", "startup_s", "bitrate_mbps", "ssim_db")


def stage_score(dry: bool) -> dict:
    import numpy as np

    import claim13
    d = OUT / ("dry" if dry else "full") / "arms"
    ml_labs = [f"ml_s{k}" for k in range(1 if dry else 5)]
    comps = [c for c in sum(SETS.values(), []) if (d / f"{c}.jsonl").exists()]
    rows = ff.load_rows(d, ml_labs + comps)
    cl = [claim13.recording_of(r["name"]) for r in rows]
    for k in ("p1203_14", "p1203_1080", "p1203_ssimres"):
        claim13.HIGHER.setdefault(k, True)
    say(f"\n[score] {len(rows)} windows ({SPLIT}), ML = mean of {len(ml_labs)} seed(s); per-arm means")
    show = ("qoe_lin", "rebuffer_s", "stall_count", "stalled", "bitrate_mbps", "ssim_db", "p1203", "p1203_14", "abandons")
    say(f"  {'arm':24s}" + "".join(f"{k:>11s}" for k in show))
    for lab in [*ml_labs, *comps]:
        m = means(rows, lab)
        say(f"  {lab:24s}" + "".join(f"{m.get(k, float('nan')):11.4f}" for k in show))
    res: dict = {"n_windows": len(rows), "sets": {}}
    mlcol = {k: np.mean([[r["m"][x][k] for r in rows] for x in ml_labs], axis=0) for k in TEST_KEYS}
    for sname, labs in SETS.items():
        labs = [c for c in labs if c in comps]
        if not labs:
            continue
        res["sets"][sname] = {}
        say(f"\n  set: {sname}  (tests are claim13's; 'lost' = a registered-type test the ML does not pass; at n={len(rows)} "
            f"windows {'plumbing only' if dry else 'descriptive, not a registered look'})")
        for c in labs:
            lost, diffs = [], {}
            for k in TEST_KEYS:
                b = np.array([r["m"][c][k] for r in rows])
                t = claim13.one(mlcol[k], b, k, cl, claim13.ALPHA, claim13.SEED_DECIDE)
                diffs[k] = (t["diff"], t["p"], t["pass"])
                if not t["pass"]:
                    lost.append(k)
            res["sets"][sname][c] = {k: {"diff": v[0], "p": v[1], "pass": v[2]} for k, v in diffs.items()}
            say(f"    vs {c:22s} lost {len(lost)} of {len(TEST_KEYS)}: " + (", ".join(
                f"{k} {diffs[k][0]:+.3f} p{diffs[k][1]:.3f}" for k in lost) or "none"))
    (OUT / ("dry" if dry else "full")).mkdir(parents=True, exist_ok=True)
    (OUT / ("dry" if dry else "full") / "score.json").write_text(json.dumps(res, indent=1))
    return res


# ---------------------------------------------------------------------------------------------------------- dry/full
def write_s11_line() -> None:
    import test_from_findings14 as T
    p = OUT / "TEST_LOOKS_append_s11.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(T.S11_LINE) + "\n")
    say(f"[proposal] append-only line for the coordinator to add to TEST_LOOKS.jsonl (NOT appended here): {p}")


def run_tests() -> bool:
    import test_from_findings14 as T
    say("== self-tests (pure + repository)")
    res = T.run_all(repo=True)
    for n, ok, d in res:
        say(("  PASS " if ok else "  FAIL ") + n + " :: " + d.splitlines()[0][:420])
    return all(ok for _, ok, _ in res)


def estimate(secs: dict[str, float], gsecs: dict[str, float], workers: int) -> dict[str, float]:
    arms5 = ff.arms_def(5, [1.0] * ff.N_BINS)
    per_win = sum(secs.get(k, secs.get("ml_s0", 0.0) if k.startswith("ml_s") else 0.0) for k in arms5)
    arms_h = FULL_EVAL * per_win / workers / 3600
    fam = [k for k in ff.tune8_means() if k.startswith(GRID_FAMILIES)]
    gper = sum(gsecs.values()) / max(1, len(gsecs))
    grid_h = FULL_GRID * gper * len(fam) / workers / 3600
    probe_h = (FULL_FIT * 2 + 300 * 4) * 0.15 / 3600
    return {"arms_h": arms_h, "grid_h": grid_h, "probe_h": probe_h, "total_h": arms_h + grid_h + probe_h,
            "n_arms": len(arms5), "per_window_s": per_win, "grid_points": len(fam), "grid_s_per_window_point": gper}


def cmd_full(secs: dict[str, float] | None, gsecs: dict[str, float] | None, workers: int) -> None:
    if secs is None:                                       # measure on a 1-window mini run if --full is called alone
        say("[full] timing the arms on 1 dry window (not saved) ...")
        import shutil
        tmp = OUT / "_timing"
        shutil.rmtree(tmp, ignore_errors=True)
        secs = ff.play_arms(SPLIT, [0], ff.arms_def(1, [1.0] * ff.N_BINS), tmp / "arms", 1, True)
        for k in range(1, 5):
            secs[f"ml_s{k}"] = secs["ml_s0"]
        labs = [k for k in ff.tune8_means() if k.startswith(GRID_FAMILIES)][::6]
        gsecs = ff.play_arms(GRID_SPLIT, [0, 1], {lab: {"spec": ff.spec_from_label(lab), "rule": "a1"} for lab in labs},
                             tmp / "grid", 1, False)
        shutil.rmtree(tmp, ignore_errors=True)
    e = estimate(secs, gsecs or {}, workers)
    say(f"\n[full] {e['n_arms']} arms x {FULL_EVAL} rp9 even windows ({e['per_window_s']:.1f} s per window over all arms incl. "
        f"P.1203 variants) / {workers} workers = {e['arms_h']:.2f} h")
    say(f"[full] grid: {e['grid_points']} points x {FULL_GRID} {GRID_SPLIT} windows x {e['grid_s_per_window_point']:.2f} s / "
        f"{workers} workers = {e['grid_h']:.2f} h; probe {e['probe_h']:.2f} h")
    say(f"[full] estimated wall time on this machine: {e['total_h']:.1f} h  (CPU-hours {e['total_h'] * workers:.1f})")
    say("[full] NOTE: ~8 CPU-hours of simulator work; launch it on a machine that is not coordinating RP13, or when the owner agrees")
    say("[full] launch (detached, resumable; re-run the same line after any kill):")
    say("  cd /home/user/fc-abr/abr_v2 && mkdir -p /home/user/fc-abr-r14/pipeline/r14/results_from_findings && \\\n"
        f"  nohup setsid python -B /home/user/fc-abr-r14/pipeline/r14/exp_from_findings.py --run --stage all --workers {workers} \\\n"
        "    > /home/user/fc-abr-r14/pipeline/r14/results_from_findings/run.log 2>&1 < /dev/null &")
    say("[full] browser pilot (NOT part of this script; needs a worker machine with Chromium and mahimahi, about 15 h):\n"
        "  cd /home/user/fc-abr/abr_v2 && python ../realplayer13/pilot13.py --windows step5 --tag r14_pool_rp9 --lanes 8   "
        "# 600 RP9-week windows, 7 slots (rp13risk-2)")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry", action="store_true", help="<= 5 development windows; self-tests; prints everything")
    g.add_argument("--full", action="store_true", help="print the runtime estimate and the exact detached command")
    g.add_argument("--run", action="store_true", help="run stages for real (long); resumable")
    ap.add_argument("--stage", default="all", choices=["all", "probe", "arms", "grid", "score"])
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--n-eval", type=int, default=FULL_EVAL)
    ap.add_argument("--n-fit", type=int, default=FULL_FIT)
    ap.add_argument("--n-grid", type=int, default=FULL_GRID)
    a = ap.parse_args()
    t0 = time.time()
    if a.full:
        cmd_full(None, None, a.workers)
        return 0
    if a.dry:
        say(f"== dry run: {len(DRY_EVAL)} rp9 eval windows {DRY_EVAL}, fit windows {DRY_FIT}; code and inputs from {ff.MAIN} (read-only)")
        ok = run_tests()
        write_s11_line()
        m = ff.tune8_means()
        say("\n== fairness-1: tune8 grid on dev6 (physics v4, 1500 windows) and the pre-stated selection rule")
        say(f"  {'point':28s} {'qoe':>7s} {'stalled':>8s} {'rebuf s':>8s} {'stalls':>7s}")
        for fam in ("robustmpc", "mpc", "bola"):
            best, cons = ff.select_conservative(m, fam)
            for lab in (best, cons):
                x = m[lab]
                say(f"  {lab:28s} {x['qoe_lin']:7.3f} {x['stalled']:8.4f} {x['rebuffer_s']:8.4f} {x['stall_count']:7.4f}"
                    f"   <- {'QoE-max (frozen in PREREG9)' if lab == best else 'stall-conservative (new)'}")
        say("\n== fairness-3: Fugu TTP bias probe (fit windows -> factors; eval windows before/after)")
        fac = stage_probe(True, 0, 0)
        say("\n== arms: ML r11c seed 0 and every comparator arm, 5 windows, physics v5")
        secs = stage_arms(True, 0, 1, fac)
        say("\n== grid: 4 sub-grid points, 5 trainsel windows (code path only)")
        gsecs = stage_grid(True, 0, 1)
        report_grid(True)
        stage_score(True)
        say(f"\n== seconds per window per arm (this dry run): " + ", ".join(f"{k} {v:.2f}" for k, v in secs.items()))
        cmd_full(secs, gsecs, a.workers)
        say(f"\n== dry run done in {time.time() - t0:.0f} s; self-tests {'ALL PASS' if ok else 'FAILED'}")
        return 0 if ok else 1
    # --run
    from r13 import DEV_SPLITS
    assert SPLIT in DEV_SPLITS and GRID_SPLIT in DEV_SPLITS
    fac = [1.0] * ff.N_BINS
    if a.stage in ("all", "probe"):
        fac = stage_probe(False, a.n_fit, a.n_eval)
    elif (OUT / "full" / "fugu_bias.json").exists():
        fac = json.loads((OUT / "full" / "fugu_bias.json").read_text())["fit"]["factors"]
    if a.stage in ("all", "arms"):
        stage_arms(False, a.n_eval, a.workers, fac)
    if a.stage in ("all", "grid"):
        stage_grid(False, a.n_grid, a.workers)
        report_grid(False)
    if a.stage in ("all", "score"):
        stage_score(False)
    say(f"[run] done in {(time.time() - t0) / 3600:.2f} h")
    return 0


if __name__ == "__main__":
    sys.exit(main())
