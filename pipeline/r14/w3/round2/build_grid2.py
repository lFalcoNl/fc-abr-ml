"""Write round2/grid.json: variants as deltas from g8, per-seed full specs, canonical-JSON sha256, code sha256, sample, selection rule."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R1 = HERE.parent / "round1"
sys.path.insert(0, str(R1))
import r1common as C  # noqa: E402

LAM = 0.09441                     # round 1's lam_comparable (g8)
REL = HERE.parent / "released_l14"
# id, delta from g8 (overrides: spec fields; lam: absolute lam), why
DEFS = [
    ("h1", {"lam": 2 * LAM}, "Step A: lam x2 flips 7-10% of the below-comparator decisions up (4.3% of all decisions up, 0.3% down), +0.58 VMAF per decision"),
    ("h2", {"lam": 4 * LAM}, "Step A: lam x4 flips 14-19% of below-comparator decisions up (8.6% up, 0.4% down), +0.95 VMAF per decision"),
    ("h3", {"overrides": {"switch_weight": 2.0}}, "Step A: switch_weight x2: 17% of g8's switching decisions stay on the last rung (fewer of the 7.7 reversals/session), +0.33 VMAF/decision"),
    ("h4", {"overrides": {"switch_weight": 4.0}}, "Step A: switch_weight x4: 26% of switching decisions held, +0.42 VMAF/decision (switch cost also stops down-switches)"),
    ("h5", {"overrides": {"stall_weight": 24.0}, "lam": 2 * LAM}, "safe end: stall_weight back to 24 (round-1 g0 value) with lam x2; Step A mu24lam2 flips 4-5% up, 3.4% down"),
    ("h6", {"overrides": {"low_dl_ratio": 1.0}}, "Step A: the RC-ABR 10 low-rung no-drain cap (rungs <= 1500 kb/s need median dl <= 0.75 seg) is the blocker of 14%/8% of below-MPC/BBA decisions and 45%/25% of those at buffer 12-20 s (slow-link plateau); no-cap counterfactual +2.98 VMAF/decision; ratio 1.0 is RC-ABR 10's own default"),
    ("h7", {"overrides": {"switch_weight": 2.0}, "lam": 4 * LAM}, "lam x4 with switch_weight 2: VMAF weight up and fewer oscillations"),
    ("h8", {"overrides": {"switch_weight": 2.0, "low_dl_ratio": 1.0}, "lam": 4 * LAM}, "h7 plus the relaxed low-rung cap (all three Step A levers)"),
]
DROPPED = {
    "risk_tau 0.2": "Step A: the chance constraint forbids the comparator's rung T in 2.1% (MPC) / 3.4% (BBA) of below-comparator decisions; tau 0.2 flips 1.0%/1.4%; nochance 1.4%/1.7% -> not a lever",
    "planner told the real buffer cap (30 s at top, 12 otherwise)": "Step A: cap_real flips 1.3%/2.0% of below-comparator decisions, moves 5.7% of all decisions DOWN (1.7% up in the 18.5% of decisions with buffer > 12 s), mean VMAF -0.14 per decision -> makes the planner more conservative, not a lever (cap_real+lam2 is dominated by lam2)",
    "stall_weight < 12 / price x0": "mu0 flips 73-76% of below-comparator decisions (+5.2 VMAF/decision) but removes the stall term entirely; rebuffer is the metric g8 already ties; not tried in this round (lead's list does not include it)",
}


def canon(o) -> str:
    return json.dumps(o, sort_keys=True, separators=(",", ":"))


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    g1 = json.loads((R1 / "grid.json").read_text())
    g8 = next(v for v in g1["variants"] if v["id"] == "g8")
    base_ov, base_ps, base_var = g8["overrides"], g8["price_scale"], g8["variant"]
    assert base_var == {"startup": "dp6", "lam": LAM} and base_ov == {"stall_weight": 12.0} and base_ps == 0.5
    variants = []
    for vid, delta, why in DEFS:
        ov = {**base_ov, **delta.get("overrides", {})}
        var = {**base_var, "lam": delta.get("lam", LAM)}
        seeds = {}
        for s in range(5):
            spec = C.ml_specs(ov, seeds=(s,))[f"ml_s{s}"]
            spec["stall_price"] = spec["stall_price"] * base_ps
            seeds[f"ml_s{s}"] = spec
        e = {"id": vid, "why": why, "delta_from_g8": delta, "overrides": ov, "price_scale": base_ps, "variant": var, "specs": seeds,
             "sha256": hashlib.sha256(canon({"variant": var, "specs": seeds}).encode()).hexdigest()}
        variants.append(e)
    g8e = {"id": "g8", "note": "round-1 pick, rows reused from round1/runs (g8_s0..s4.jsonl.gz); spec sha256 = round1 grid.json's", "sha256": g8["sha256"], "variant": base_var, "overrides": base_ov, "price_scale": base_ps}
    smp = json.loads(C.SAMPLE.read_text())
    g = {
        "round": "R14 W3 round 2, Step B grid (development only; dev-train = EVEN positions)",
        "base": "g8 of round1/grid.json = cand13.specs('r11c') + startup dp6 + stall_weight 12 + stall_price x0.5 + VMAF-aware q (lam 0.09441); every variant below is a delta from g8; nets unchanged",
        "reference": g8e,
        "variants": variants,
        "dropped_after_step_a": DROPPED,
        "sample": {"file": "../round1/devtrain_sample.json", "sha256": sha(C.SAMPLE), "note": "unchanged from round 1: 150 'all' + 150 'hard' even-position windows"},
        "arms": {"ml": "variant x seed", "comparators": ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu"],
                 "descriptive_only": ["released_bba", "released_mpc"],
                 "reused_rows": {"dashjs_*, g8_s0..s4": "pipeline/r14/w3/round1/runs/*.jsonl.gz", "released_*": "pipeline/r14/w3/released_l14/rows/*.jsonl.gz (all 300 sample cells present, checked)"}},
        "stages": {"1": "8 variants x seed 0 x 300 windows; est. 8 x 300 x 1.4 s = ~3400 CPU-s, 3 workers nice 19 (~20 min). No new comparator rows needed.",
                   "2": "the stage-1 selected variant on seeds 1-4 (4 x 300 x 1.4 s = ~1700 CPU-s); g8 seeds 1-4 reused from round 1. Reported as 5-seed means, selected vs g8 vs all six comparators.",
                   "workers": 3, "nice": 19},
        "metrics": "pipeline/r14/w3/ladder14/real_metrics.metrics14 (full session ~100 segments); primary yin_qoe, vmaf_mean, rebuffer_ratio",
        "selection_rule": ("Stage 1 (seed 0, 300 windows). Per stratum s in {all, hard}, comparator c in {dashjs_throughput, dashjs_bola, released_robustmpc, released_fugu}, "
                           "primary p in {yin_qoe, vmaf_mean, -rebuffer_ratio}: d = paired per-window diff (ML minus comparator), z = sign_p * mean(d)/SD(d), cells with SD(d)=0 skipped. "
                           "score(variant) = min over the 24 cells of z. A cell is 'losing' if its 95% window-bootstrap CI (4000 resamples, rng seed 14) of mean(d) lies wholly on the comparator's side "
                           "(yin_qoe, vmaf_mean: hi < 0; rebuffer_ratio: lo > 0). feasible = no losing cell. Selected = the feasible variant with max score; if none is feasible, the variant with max score overall "
                           "(losing cells reported). Pool = the 8 new variants (g8 is the reference, scored and shown, never 'selected'). released_bba and released_mpc cells are computed and reported but "
                           "do not enter score or feasibility. Stage 2: the selected variant on seeds 1-4 plus g8 seeds 1-4 (reused); the same table on the 5-seed mean."),
        "code_sha256": {f: sha(HERE / f) for f in ("build_grid2.py", "grid_run2.py", "grid_analyze2.py", "diag2.py", "diag2_report.py")},
        "round1_code_sha256": {f: sha(R1 / f) for f in ("r1common.py", "variants.py", "grid_run.py", "grid_analyze.py")},
        "released_code_sha256": {"released_l14.py": sha(REL / "released_l14.py")},
        "ladder14_sha256": g1["ladder14_sha256"],
        "status": "NOT RUN: awaiting LEDGER line",
    }
    (HERE / "grid.json").write_text(json.dumps(g, indent=1))
    print({v["id"]: v["sha256"][:12] for v in variants})


if __name__ == "__main__":
    main()
