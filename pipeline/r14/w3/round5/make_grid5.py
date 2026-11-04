"""Write round5/grid.json."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R1, R2, R3, R4 = (HERE.parent / f"round{i}" for i in (1, 2, 3, 4))
sys.path.insert(0, str(HERE))
import build_grid5 as B  # noqa: E402


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    variants = B.build(defs=B.GRID_DEFS)
    g4 = json.loads((R4 / "grid_v2.json").read_text())
    n2 = next(v for v in g4["variants"] if v["id"] == "n2")
    g = {
        "round": "R14 W3 round 5, Step B grid (development only; dev-train = EVEN positions).",
        "base": "n2 of round4/grid_v2.json (= k3 + low_dl_ratio 2.0 + dp0); every variant is a delta from n1/n2/n5 of round4 plus the startup fill cap (variant key fill_cap)",
        "reference": {"id": "n2", "sha256": n2["sha256"], "note": "rows reused from round4/runs/n2_s0.jsonl (stage 1); stage 2 needs n2 seeds 1-4, to be run"},
        "variants": variants,
        "levers": {"L1": "fill_cap c: in the startup fill (state.playing False, dp0 path) rung r > 0 allowed only if median-forecast download time rtt + size/step_rates[MEDIAN,0] <= c x 2 s; rung 0 always (round5/r5common.py)",
                   "L2": "retrained TTP nets: seed k -> /home/user/fc-abr-ml/pipeline/r14/w3/retrain/out/V1/ttp/ttp8_parity14_s{5+k}.npz (same mapping as ttp8_parity_s{5+k}); DROPPED, see lever check"},
        "lever_check": "check/CHECK5.md (seed 0; 150 hard + 150 all windows)",
        "dropped_after_lever_check": {
            "L2 (retrained TTP)": "no startup effect (+-0.02 s), hard VMAF vs base -0.24 [-0.39,-0.10] (n1) / -0.25 [-0.39,-0.11] (n2), hard rebuffer worse: n2+L2 LOSS vs robustmpc, dashjs_bola and dashjs_throughput; changes 145-146 of 150 hard decisions' outcomes",
            "fill cap 0.05": "practically identical to 0.1 (rung-0 fill); not carried"},
        "no_variant_passes_strictly": "every fill-cap variant adds a LOSS cell (all/released_fugu/vmaf_mean, on n2; hard/dashjs_bola/rebuffer_ratio on n1); the grid is therefore exploratory: startup gain vs VMAF cost",
        "sample": {"file": "../round1/devtrain_sample.json", "sha256": sha(R1 / "devtrain_sample.json"), "note": "unchanged from rounds 1-4"},
        "arms": g4["arms"],
        "stages": {"1": "variants x seed 0 x 300 windows, 3 workers nice 19", "2": "the selected variant on seeds 1-4 (n2 seeds 1-4 reused or run for the reference); 5-seed means",
                   "reported_not_scored": "rebuffer_ratio and startup_s vs all 6 arms per stratum (gate tables as in grid_analyze4.py)"},
        "target": "startup not worse than the 6 arms (no LOSS cell on either stratum) while keeping n2's scored cells; hard/released_fugu/vmaf_mean as close to 0 as possible",
        "selection_rule": g4["selection_rule"].replace("k3 is the reference", "n2 is the reference").replace("k3 seeds 1-4", "n2 seeds 1-4"),
        "code_sha256": {f: sha(HERE / f) for f in ("build_grid5.py", "make_grid5.py", "r5common.py", "run5.py", "lever_check5.py")},
        "round4_code_sha256": {f: sha(R4 / f) for f in ("r4common.py", "build_grid4.py", "grid_run4.py", "grid_analyze4.py", "lever_check_v2.py", "diag_startup.py", "grid_v2.json")},
        "round3_code_sha256": {f: sha(R3 / f) for f in ("r3common.py", "variants3.py", "grid_analyze3.py")},
        "round2_code_sha256": {f: sha(R2 / f) for f in ("grid_analyze2.py",)},
        "round1_code_sha256": {f: sha(R1 / f) for f in ("r1common.py", "variants.py")},
        "status": "NOT RUN: awaiting LEDGER line",
    }
    (HERE / "grid.json").write_text(json.dumps(g, indent=1))
    print({v["id"]: v["sha256"][:12] for v in variants})


if __name__ == "__main__":
    main()
