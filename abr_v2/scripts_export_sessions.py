#!/usr/bin/env python3
"""Export every session as per-segment records, so the QoE can be recomputed by anyone.

One record per segment: the rung, its nominal bitrate, the stall incurred fetching it, the
download time, and whether playback had started before the fetch (False during the startup
fill). That is everything any linear-QoE variant needs, including the ones that charge the
startup wait, which the project's own scorer does not.

Usage: PYTHONPATH=src ../.venv-ml/bin/python scripts_export_sessions.py <model.pt> <suite> <out.json>
       suite: val (synthetic + real validation) or heldout (synthetic + real held-out)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, "src")
import abr.eval.simulator as simmod  # noqa: E402
from abr.cli import _roster  # noqa: E402
from abr.config import Config  # noqa: E402
from abr.data.real_traces import eval_suite, train_val_suites  # noqa: E402
from abr.data.scenarios import build_suite  # noqa: E402

_REC: list[dict] = []
_orig_step = simmod.player_step


def _recording_step(ps, trace, ladder, rung):
    playing_before = bool(ps.playing)
    res = _orig_step(ps, trace, ladder, rung)
    _REC.append({"rung": int(rung), "bitrate_kbps": float(ladder.bitrates_kbps[rung]),
                 "rebuffer_s": float(res.rebuffer_s), "download_s": float(res.download_time_s),
                 "playing_before": playing_before})
    return res


def main() -> None:
    model, which, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    cfg = Config()
    repo = Path(".").resolve().parent
    if which == "val":
        _, real = train_val_suites(repo)
        suites = {"synthetic": build_suite(cfg.seeds.val, duration_s=240), "real": real}
    else:
        suites = {"synthetic": build_suite(cfg.seeds.eval, duration_s=240), "real": eval_suite(repo)}
    roster = _roster(cfg, model)
    simmod.player_step = _recording_step       # record every segment the harness simulates
    payload = {"model": str(model), "suite": which,
               "ladder_kbps": list(cfg.ladder.bitrates_kbps),
               "segment_duration_s": cfg.ladder.segment_duration_s, "sessions": []}
    try:
        for sname, traces in suites.items():
            for name, pol in roster.items():
                for t in traces:
                    _REC.clear()
                    simmod.simulate(pol, t, cfg.ladder, simmod.SimConfig(policy=cfg.policy))
                    payload["sessions"].append({"substrate": sname, "controller": name,
                                                "episode": f"{t.name}#{t.seed}",
                                                "segments": list(_REC)})
    finally:
        simmod.player_step = _orig_step
    out.write_text(json.dumps(payload), encoding="utf-8")
    print(f"{len(payload['sessions'])} sessions -> {out}")


if __name__ == "__main__":
    main()
