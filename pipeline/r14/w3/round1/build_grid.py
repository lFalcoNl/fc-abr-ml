"""Write grid.json: every Step-B variant's full per-seed spec, its canonical-JSON sha256, the dev-train sample, selection rule."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import r1common as C  # noqa: E402
import variants as V  # noqa: E402

LAM = round(V.lam_comparable(), 6)
ST = {"startup": "dp6"}
DEFS = [
    ("g0", {}, None, None, "cand13 r11c unchanged (reference)"),
    ("g1", {}, None, ST, "Step A: startup fill is rung 0 for 3 segments = -108 of -72 kb/s ML-minus-BOLA deficit"),
    ("g2", {"stall_weight": 12.0}, None, ST, "A: dp:stall_weight is 45% of the fast-link below-top blocks (mu=0 flips 52%)"),
    ("g3", {}, 0.5, ST, "A: stall_price (458*p_stall) blocks 42% of fast-link below-top decisions (noprice flips 42%)"),
    ("g4", {"stall_weight": 12.0}, 0.5, ST, "g2+g3"),
    ("g5", {"switch_weight": 0.5}, None, ST, "A: switch cost alone flips 10% (sw0)"),
    ("g6", {"risk_tau": 0.2}, None, ST, "A: chance constraint forbids the top rung in 46 of 319 slow-link decisions (and 3 fast-link)"),
    ("g7", {}, None, {**ST, "lam": LAM}, "VMAF-aware q: Yin bitrate term + lam*meanVMAF, lam makes the ranges comparable (lam=0 is g1)"),
    ("g8", {"stall_weight": 12.0}, 0.5, {**ST, "lam": LAM}, "g4+g7"),
    ("g9", {"stall_weight": 12.0, "risk_tau": 0.2}, 0.5, ST, "g4+g6"),
    ("g10", {"stall_weight": 6.0}, 0.25, ST, "aggressive: stall_weight 6, price x0.25"),
]
NOT = {"max_dl_ratio / stall_cap / stall_cap_after": "not binding in r11c (100 / 1.0 / 1.0): nothing to relax",
       "RCABR10 low_kbps/low_dl_ratio": "low-rung cap never flips a fast-link decision (nolow 0.000)",
       "planner buffer cap 12 vs 30-at-top": "cap30 flips 0 of 31 fast-link below-top decisions; at k>=20 ML is at the top 99.97%: dropped",
       "abandon thr_scale": "ML abandons 0.017/session; abandonment does not hold back higher rungs; dropped",
       "horizon": "no evidence from A"}


def canon(o) -> str:
    return json.dumps(o, sort_keys=True, separators=(",", ":"))


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    variants = []
    for vid, ov, ps, var, why in DEFS:
        seeds = {}
        for s in range(5):
            spec = C.ml_specs(ov, seeds=(s,))[f"ml_s{s}"]
            if ps:
                spec["stall_price"] = spec["stall_price"] * ps
            seeds[f"ml_s{s}"] = spec
        e = {"id": vid, "why": why, "overrides": ov, "variant": var, "specs": seeds}
        if ps:
            e["price_scale"] = ps
        e["sha256"] = hashlib.sha256(canon({"variant": var, "specs": seeds}).encode()).hexdigest()
        variants.append(e)
    smp = json.loads(C.SAMPLE.read_text())
    g = {
        "round": "R14 W3 round 1, Step B grid (development only; dev-train = EVEN positions)",
        "base": "cand13.specs('r11c') = RC-ABR 10 (rcabr9+rcabr10), nets unchanged; per-seed specs in each variant (full spec, canonical JSON sha256)",
        "variants": variants,
        "knobs_not_in_grid": NOT,
        "lam_comparable": LAM,
        "lam_note": "lam = (q_max-q_min [Mb/s]) / (meanVMAF_max-meanVMAF_min) over the 8 rungs; lam 0 == g1",
        "sample": {"file": "devtrain_sample.json", "sha256": sha(C.SAMPLE), "positions": {k: smp[k] for k in ("all", "hard")}},
        "arms": {"ml": "variant x seed", "comparators": ["dashjs_throughput", "dashjs_bola"], "descriptive_only": ["robustmpc_vq"]},
        "stages": {"1": "all 11 variants, seed 0, 300 windows (150 'all' + 150 'hard') + comparators; est. 11 x 300 x 1.3 s = 4290 CPU-s + ~100 s comparators",
                   "2": "g0 and the stage-1 selected variant, seeds 1-4: 2 x 4 x 300 x 1.3 s = 3120 CPU-s; reported as 5-seed mean. Total ~2.1 CPU-h of the ~2 h budget: "
                        "the full 11 variants x 5 seeds (6 CPU-h) is cut to seed 0 for screening + 5-seed confirmation of the winner and g0",
                   "workers": 3, "nice": 19},
        "metrics": "pipeline/r14/w3/ladder14/real_metrics.metrics14 (full session ~100 segments); primary yin_qoe, rebuffer_ratio, vmaf_mean",
        "selection_rule": ("Per stratum (all, hard) and comparator (dashjs_throughput, dashjs_bola) and primary metric (yin_qoe, vmaf_mean higher-better; "
                           "rebuffer_ratio lower-better), d = paired window diff (ML seed-mean minus comparator), z = sign * mean(d)/SD(d) (cells with SD 0 skipped). "
                           "score(setting) = min over those cells of z. Feasible = no primary cell with its 95% window-bootstrap CI (4000 resamples, seed 14) wholly on "
                           "the comparator's side. Select the feasible setting with max score; if none is feasible, max score overall and the losing cells are reported. "
                           "Stage 1 uses seed 0 only; the stage-1 winner is confirmed on 5 seeds against g0. robustmpc_vq is descriptive only."),
        "code_sha256": {f: sha(HERE / f) for f in ("r1common.py", "variants.py", "grid_run.py", "grid_analyze.py", "make_sample.py", "build_grid.py")},
        "ladder14_sha256": {f: sha(C.LAD / f) for f in ("ladder14.py", "pilot.py", "real_metrics.py", "dashjs.py", "vmaf_table.json")},
        "status": "NOT RUN: awaiting LEDGER line",
    }
    (HERE / "grid.json").write_text(json.dumps(g, indent=1))
    print({v["id"]: v["sha256"][:12] for v in variants}, LAM)


if __name__ == "__main__":
    main()
