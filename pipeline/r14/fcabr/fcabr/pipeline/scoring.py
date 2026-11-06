"""Inline scoring (PIPELINE_SPEED A10): turn a raw screen row into its final scored form in one call.

A raw row is what the screen writes per session: ``screen.play_one_v2`` produces ``m``, ``alt`` and ``st``, where
``st`` holds the per-index copies, their arrival times and the playhead. The scoring pipeline was three passes over
committed rows, each recomputing the metrics from ``st``:

1. ``rescore_main``: main's metrics (``score_main.rescore_row``); ``metrics = "main@<commit>"``;
2. ``rescore_v4``: the V4 primary on-screen rule (``score_main.rescore_row_v4``); ``m_mode = "onscreen_primary"``;
3. ``add_split``: the |dSSIM| switch / rung-mix split of the V4 primary copy (``score_main.ssim_split``).

:func:`finalize` applies the same three functions in the same order, with the same per-row consistency checks, so a
row comes out of the screen already final, with no rewrite of the rows files. The scoring code is the experimental
stack's ``sim15/score_main.py`` (main's vendored metrics) and ``cand15/stage0.py``. They are loaded by path from the
stack root and pinned by sha256 in the run identity (``Scorer.files``).

Process isolation: the scoring code vendors main's metric modules under the same module names the simulator's
sim14 pins (``cta2066``, ``score_session``, ``yin_qoe``), and refuses to share a process with them. The screen
therefore scores through :class:`InlineScorer`, which keeps one ``spawn``ed worker process with only the scoring
code loaded, and sends it each raw row. The code that runs is the same, so the results are the same.
"""

from __future__ import annotations

import importlib.util
import multiprocessing as mp
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

STALL_FIELDS = ("stall_duration_s", "startup_time_s", "stall_count", "rebuffer_ratio")


def _load(name: str, path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


class Scorer:
    """The scoring chain of an experimental-stack checkout (``<root>/pipeline/r14/w3``)."""

    def __init__(self, w3: Path) -> None:
        self.files = [w3 / "sim15" / "score_main.py", w3 / "cand15" / "stage0.py"]
        if str(w3 / "sim15") not in sys.path:
            sys.path.insert(0, str(w3 / "sim15"))  # stage0 imports score_main by name
        self.sm = _load("score_main", self.files[0])
        self.stage0 = _load("stage0", self.files[1])

    @property
    def tag(self) -> str:
        return str(self.sm.V4_TAG)

    def finalize(self, row: dict[str, Any]) -> dict[str, Any]:
        """The fully scored row (main metrics, V4 primary, switch/rung-mix split) of a raw screen row."""
        sm = self.sm
        r = dict(row)
        # 1. main's metrics (rescore_main.py)
        old = r["m"]
        m, alt = sm.rescore_row(r)
        for f in (*STALL_FIELDS, "worst_stall_s"):
            if abs(m[f] - old[f]) >= 2e-4:
                raise AssertionError(f"window {r['i']}: {f} {m[f]} vs simulator {old[f]}")
        r.update(
            m=m, alt=alt, **({} if old.get("unscored") else {"m_pin52751f7e": old}), metrics="main@" + sm.MAIN_COMMIT
        )
        # 2. V4 primary on-screen rule (rescore_v4.py)
        m4, alt4 = sm.rescore_row_v4(r)
        for f in STALL_FIELDS:
            if abs(m4[f] - r["m"][f]) >= 1e-9:
                raise AssertionError(f"window {r['i']}: {f} changed by the V4 rule")
        r.update(m=m4, alt=alt4, m_mode="onscreen_primary", metrics=sm.V4_TAG)
        # 3. |dSSIM| switch / rung-mix split (add_split.py)
        rg = self.stage0.v4_rungs(r)
        sp = sm.ssim_split(rg, list(range(len(rg))))
        if abs(sp["ssim_db_switch_part"] + sp["ssim_db_rungmix_part"] - r["m"]["ssim_db_abs_change"]) >= 1e-9:
            raise AssertionError(f"window {r['i']}: split does not add up")
        r["m"] = {**r["m"], **sp}
        return r


_WORKER: dict[str, Scorer] = {}


def _init(w3: str) -> None:
    _WORKER["scorer"] = Scorer(Path(w3))


def _finalize(row: dict[str, Any]) -> dict[str, Any]:
    return _WORKER["scorer"].finalize(row)


class InlineScorer:
    """``Scorer.finalize`` in a dedicated worker process (usable from a process that runs the simulator)."""

    def __init__(self, w3: Path) -> None:
        self._pool = mp.get_context("spawn").Pool(1, initializer=_init, initargs=(str(w3),))

    def finalize(self, row: dict[str, Any]) -> dict[str, Any]:
        out: dict[str, Any] = self._pool.apply(_finalize, (row,))
        return out

    def close(self) -> None:
        self._pool.close()
        self._pool.join()
