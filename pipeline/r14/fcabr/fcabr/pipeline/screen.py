"""The screen stage: every window of a list through one fcabr configuration in the evaluation simulator, scored
inline, recorded under a run manifest and cached by content.

    python3 -I -m fcabr.pipeline screen --w3 W3_ROOT --list d300 --config CONFIG [--shard K/N] [--out DIR] [--cache DIR]

The evaluation world (sim15 with the screen options), the window loader and the scoring code come from the
experimental stack at ``--w3`` (``<root>/pipeline/r14/w3``). Their files are pinned by sha256 in the run identity.
The ML arm is the fcabr controller (``fcabr.adapters.SimPolicy``); the instance of window ``i`` is ``i mod 5``
(imod). A row has the fields of the experimental screen's final rows (``i, name, stratum, key, v, m, alt, st,
metrics, m_mode``) plus ``run_key``; ``secs`` is replaced by the per-row cache status.
"""

from __future__ import annotations

import itertools
import json
import sys
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from fcabr.pipeline.cache import RowCache, row_key, trace_sha256
from fcabr.pipeline.manifest import close_run, done_keys, identity, open_run, refuse_stray_env
from fcabr.pipeline.scoring import InlineScorer

N_SEGMENTS = 50  # the evaluation session (sim14.K)
STACK_CODE = ("sim15/sim15.py", "sim14/sim14.py", "cand15/screen.py", "cand15/run15.py", "sim15/score_main.py",
              "cand15/stage0.py")  # fmt: skip


@dataclass(frozen=True)
class ScreenArgs:
    w3: Path
    list_name: str
    config: str
    shard: tuple[int, int]
    out: Path
    cache: Path | None


def raw_row(session: Any, window: dict[str, Any], key: str) -> dict[str, Any]:
    """The experimental screen's raw row of a session, unscored (scoring recomputes ``m``, ``alt`` from ``st``)."""
    rb = [float(x) for x in session.rebuffer_s]
    m = {
        "unscored": True,
        "stall_duration_s": sum(rb),
        "startup_time_s": float(session.startup_s),
        "stall_count": float(sum(1 for x in rb if x > 1e-6)),
        "rebuffer_ratio": sum(rb) / (sum(rb) + 2.0 * N_SEGMENTS),
        "worst_stall_s": max(rb),
    }
    s15 = session.sim15
    keep = ("requests", "redo_requests", "redo_bytes", "total_bytes", "episodes", "applied", "blocked", "wasted_redo")
    st: dict[str, Any] = {k: v for k, v in s15.items() if k in keep}
    rg = list(session.rungs)
    st["upswitches"] = sum(1 for a, b in itertools.pairwise(rg) if b > a)
    st["abandons"] = int(session.abandons)
    st["first_rung"] = int(s15["seq"][0][1])
    st["copies"] = [[[r, round(t, 6)] for r, t in c] for c in s15["copies"]]
    st["playhead"] = [[round(t, 6), round(p, 6)] for t, p in s15["playhead"]]
    return {"i": window["i"], "name": window["name"], "stratum": window["stratum"], "key": key, "v": 2,
            "m": m, "alt": {}, "st": st}  # fmt: skip


class Stack:
    """The evaluation world and window loader of an experimental-stack checkout."""

    def __init__(self, w3: Path, list_name: str) -> None:
        sys.path[:0] = [str(w3 / "cand15")]
        import run15
        import screen

        screen.set_list(list_name)
        run15.init()
        self.run15, self.screen = run15, screen
        self.load = screen.loader()
        self.windows: list[dict[str, Any]] = json.loads(screen.LIST.read_text())["windows"]
        self.list_file = Path(screen.LIST)

    def session(self, config: str, window: dict[str, Any]) -> tuple[Any, str]:
        from fcabr.adapters import SimPolicy

        trace = self.load(window["set"], window["pos"])
        ts = trace_sha256([s.bandwidth_kbps for s in trace.samples], [s.rtt_ms for s in trace.samples])
        from fcabr.variants.named import build_named  # any variant family; plain names build Controller.build unchanged

        ctl = build_named(window["i"] % 5, config)
        pol = SimPolicy(ctl)
        sim15 = self.run15.sim15
        s = sim15.run_session15(pol, pol.fetch_rule, trace, ctl.first_rung(), False, self.run15.SCREEN_OPTS_V2)
        return s, ts


def run(a: ScreenArgs) -> Iterator[dict[str, Any]]:
    """Screen the shard; yields each row (computed, cached or already written)."""
    refuse_stray_env()
    stack = Stack(a.w3, a.list_name)
    root = a.w3
    ident = identity(
        "screen",
        a.config,
        inputs=[stack.list_file],
        code=[root / c for c in STACK_CODE],
        seeds="imod",
        shard=a.shard,
        params={"list": a.list_name, "session_segments": N_SEGMENTS},
    )
    k, n = a.shard
    out = a.out / f"{a.config}.s{k}of{n}.jsonl"
    man = open_run(out, ident)
    done = done_keys(out, man["run_key"], ("i",))
    cache = RowCache(a.cache) if a.cache else None
    scorer = InlineScorer(root)
    try:
        with out.open("a") as fh:
            for w in stack.windows:
                if w["i"] % n != k or (w["i"],) in done:
                    continue
                trace = stack.load(w["set"], w["pos"])
                ts = trace_sha256([s.bandwidth_kbps for s in trace.samples], [s.rtt_ms for s in trace.samples])
                ck = row_key(ident, w, ts, w["i"] % 5, a.list_name)
                row = cache.get(ck) if cache else None
                status = "hit"
                if row is None:
                    s, _ = stack.session(a.config, w)
                    row = scorer.finalize(raw_row(s, w, a.config))
                    status = "computed"
                    if cache:
                        cache.put(ck, row)
                rec = {**row, "run_key": man["run_key"], "cache": status}
                fh.write(json.dumps(rec) + "\n")
                fh.flush()
                yield rec
    finally:
        scorer.close()
    close_run(out)
