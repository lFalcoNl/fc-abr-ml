"""Write round7/plan.json."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path.insert(0, str(HERE))
import arms7  # noqa: E402


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    A = arms7.arms()
    plan = {
        "round": "R14 W3 round 7: re-baseline under simulator v2 (development only; dev-train = EVEN positions)",
        "simulator_v2": {
            "change": "playback starts after ONE segment (startup_buffer_s 2.0, was 6.0); chunk 0 at rung 2 for the dash.js arms (dashjs_throughput, dashjs_bola), rung 0 for ML and released_*; all else as ladder14 (12 s / 30 s buffer targets, segment 2.0 s)",
            "source": "W1: dash.js 4.7.4 unmodified, 14/14 sessions, dash.all.debug.js:31543-31551 (initialBufferLevel NaN); stableBufferTime 12, bufferTimeAtTopQuality 30, stallThreshold 0.3",
            "implementation": "round7/sim7.py: ladder14.install(startup_buffer_s=2.0) + player_step wrapper (FIRST rung); ladder14/ not edited",
            "check": "CHECK3.md: 3 hard windows x 7 arms: startup_s == first segment's download time (incl. rtt), buffer 2.0 s before segment 1, chunk-0 rung 2 (dash.js) / 0 (others): all pass",
            "notes": ["the simulator already forces rung 0 at segment 0 for physics v4 without consulting the policy, so under a 1-segment start the ML startup fill (dp6/dp0) can no longer act: k3, k3_nodp and n1 differ only through the dp attribute and are expected to give identical rows (n1 = k3 + dp0 = k3 behaviourally); k3_nodp is run as the coordinator asked and as a control",
                      "the earlier released_l14 rows, round1-4 runs and every dev-train number so far are under the 6-s start and are NOT reused; all arms are re-run"]},
        "arms": A,
        "sample": {"file": "../round1/devtrain_sample.json", "sha256": sha(W3 / "round1/devtrain_sample.json"), "note": "300 windows (150 all + 150 hard), even positions only"},
        "stages": {"1": "6 comparators + ML g0, h2, k3, n1, n2, k3_nodp, seed 0, 300 windows, 3 workers, nice 19 (run7.py play --stage 1)",
                   "2": "the ML variant with the best stage-1 score (analyze7.py --stage 1 -> selected7.json) on seeds 1-4; 5-seed means (analyze7.py --stage 2)"},
        "selection_rule": json.loads((W3 / "round2/grid.json").read_text())["selection_rule"].replace("h2 is the reference", "no variant is the reference; all six ML arms are in the pool").replace("Pool = the 8 new variants (g8 is the reference, scored and shown, never 'selected')", "Pool = g0, h2, k3, n1, n2, k3_nodp (no reference arm; all are selectable)").replace("plus g8 seeds 1-4 (reused)", "only (no reference arm)"),
        "code_sha256": {f: sha(HERE / f) for f in ("sim7.py", "arms7.py", "check3.py", "run7.py", "analyze7.py", "make_plan7.py")},
        "reused_code_sha256": {f: sha(W3 / f) for f in ("round1/r1common.py", "round1/variants.py", "round2/grid_analyze2.py", "round3/r3common.py", "round3/variants3.py", "round4/r4common.py", "released_l14/released_l14.py", "ladder14/ladder14.py", "ladder14/pilot.py", "ladder14/dashjs.py")},
        "status": "NOT RUN: awaiting LEDGER line",
    }
    (HERE / "plan.json").write_text(json.dumps(plan, indent=1))
    print(sha(HERE / "plan.json"))


if __name__ == "__main__":
    main()
