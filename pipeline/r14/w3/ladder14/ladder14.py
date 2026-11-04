"""ladder14: the R14 real-media ladder (Tears of Steel, 8 rungs, 2-s segments) injected into the existing simulator.

NOTHING existing is edited. ``install()`` replaces ``abr.config.Config.__init__`` (one wrapper, in this process only) so that
``Config()`` without an explicit ``ladder`` returns the R14 ladder. Every place that does ``Config().ladder`` (r13.play_one,
from_findings14.play_one14, released14.bind_sim, specs13.build, r11/r10/r9.build -> RCABR9 constructors, p4.sim_config, ...) then
sees the real media with no further change; modules that did ``from abr.config import Config`` at import time hold the same class
object, so the patch reaches them too. Call ``install()`` BEFORE building any policy.

Source of the media numbers: pipeline/r14/media/vmaf_table.json (origin/main 0f036a5; copied here byte-identical, sha256
c6f41c3b...; 76 segments x 8 rungs, segment_s 2.0, VMAF vmaf_v0.6.1, sizes_bytes from the encode).

    bitrates_kbps  = per-rung mean of the real sizes (145.2, 360.5, 717.7, 1081.0, 1964.8, 2946.0, 4418.0, 5902.2), not the
                     nominal 145..6000 targets (they differ by < 2.1 %).
    real_sizes     = sizes_bytes * 8 / 1000 (kbit) per segment; the simulator indexes ``segment_index % 76`` (it plays ~100
                     segments of a 240 s window, so the 76-segment excerpt loops once; the VMAF table is indexed the same way).
    segment_duration_s = 2.0.
    buffer scheduling (DECISIONS 22:45Z, coordinator): all arms use dash.js default limits: the player requests the next segment only
                     while buffer < target, target = BUFFER_TARGET_S (12, stableBufferTime) or TOP_TARGET_S (30,
                     bufferTimeAtTopQuality) when the last rung played is the top rung. Implemented by wrapping
                     simulator.player_step (not editing it): the original is called with a ladder whose buffer_cap_s = target + seg_s,
                     so its "wait until one more segment fits" rule waits until buffer <= target and the buffer after a download is
                     <= target + seg. Source: the vendored tree has Settings.js only (streaming.buffer.bufferTimeAtTopQuality 30,
                     bufferTimeDefault 18 in the v5 line); ScheduleController/BufferController (v4 _shouldScheduleNextRequest /
                     getBufferTarget: top quality -> bufferTimeAtTopQuality, else stableBufferTime) are NOT vendored, so the
                     12/30 values and the "wait until buffer < target" rule are the coordinator's statement, not verified here.
                     The ML PLANNER (rcabr9/stallnet read Config().ladder.buffer_cap_s) is told cap = 12 (the Config ladder
                     carries buffer_cap_s = 12.0); at the top rung the true limit is 30 and the planner does not know: OPEN ITEM.
                     startup_buffer_s keeps 6.0 (open assumption).

Assumptions in the existing code that are tied to the OLD media (4.004-s segments, 200..16000 kb/s ladder, 59-segment
sessions) are listed in ASSUMPTIONS below and in README_ladder14.md.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
from dataclasses import replace
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
TABLE_PATH = HERE / "vmaf_table.json"
TABLE_SHA256 = "c6f41c3ba249f9f054ccd70a34e47390563410710136c59522f1b6ea5364567e"
# The code base: a read-only worktree of origin/claude/r14-fable (8709918) with from_findings14, released14, the built Puffer
# adapter and the TTP weights. Its abr_v2/src is byte-identical to this branch's (diff -rq clean).
BASE = Path(os.environ.get("LADDER14_BASE", "/home/user/fc-abr-fable"))
MAIN = Path(os.environ.get("LADDER14_MAIN", "/home/user/fc-abr"))   # realplayer11/runs/*.indices.json (exclusion lists)

ASSUMPTIONS = [
    ("abr.config.Config().ladder (default_factory with_real_sizes -> old 4.004-s manifest)", "replaced by install()"),
    ("simulator.player_step / next_segment_size / sizes_ahead: seg_s = ladder.segment_duration_s, real_sizes[rung][idx % len]",
     "generic; works unchanged with 2.0 s and 76-entry rows"),
    ("simulator.n_segments_for: int((duration - 40) / seg_s): 100 segments for a 240 s window (49 at 4.004 s)",
     "generic; sessions loop the 76-segment excerpt once; metrics are per-segment means. m50 = first 50 segments (~100 s)"),
    ("simulator REAL_TIME_PLAYBACK full-buffer wait uses ladder.buffer_cap_s", "OVERRIDDEN by install(): player_step wrapped, target 12 s / 30 s at top rung; planners see cap 12 (open item)"),
    ("features/schema.py: FeatureSpec('bitrate_kbps', scale 16000), next_size_kbit scale, throughput scales", "NOT handled: ML nets get "
     "inputs in a different range (top rung 5.9 Mb/s vs 16 Mb/s). Pilot = unchanged nets; this is the out-of-distribution risk"),
    ("rcabr9/rcabr8/rcabr10: q = bitrates_kbps/1000 Mb/s in the planning QoE with stall_weight 24 / stall_price 458.1 / "
     "low_kbps 1500 / max_dl_ratio 100 (tuned on the 200..16000 ladder)", "NOT handled: unchanged specs; weights are in Mb/s units"),
    ("rcabr9._start/ buffer_cap_s - segment_duration_s: planner start buffer min(buffer, cap - seg)", "generic"),
    ("stallnet.features: log(size/(lvl*seg_s)), r/(n_rungs-1), buffer/10; abandon9/10/11 contexts: same", "generic in seg_s and "
     "n_rungs; the nets were trained at 4.004 s / 8 rungs, so seg-size features are shifted (log 2x)"),
    ("abandon.fetch_a1 MIN_ELAPSED_S = 1.0 s evaluation grid, ABANDON_MULTIPLIER x seg_s", "generic in seg_s but the 1-s grid is "
     "coarse for a 2-s segment (at most 1-2 checks); not changed"),
    ("physics5.penalized / queue_kbit: link queue from the window's median capacity", "independent of the ladder"),
    ("metrics13.session_ssim / metrics13.table(): SSIM table of the OLD media indexed seg % len", "NOT meaningful on the new ladder: "
     "ssim_db / ssim_qoe of play_one are NOT used; real_metrics.metrics14 replaces them (VMAF)"),
    ("p4.metrics4 -> metrics3.metrics14: P1203_LADDER / _HD_UTIL keyed by old bitrates, nominal sizes, 4.004-s", "NOT used; "
     "real_metrics.metrics14 recomputes everything from the session + vmaf_table"),
    ("released14.media_table / PufferArm: vduration = round(seg_s * 90000) (180000, whole number), sizes from ladder.real_sizes, "
     "SSIM from pipeline/p13/ssim_ladder.json (OLD media, 8 rungs, seg % len)", "SSIM is the gap: see GAP below"),
    ("fugu13 / LinearBBA / Puffer MPC: chunk length, SSIM-dB utility, TTP bins in 0.5 s units, Puffer trained on 2.002-s chunks",
     "Puffer chunk is 2.002 s: 2.0 s is a closer fit than the old 4.004 s"),
]

GAP_SSIM = (
    "Puffer's released RobustMPC, linear BBA and Fugu all maximise SSIM-dB (abr/mpc.cc:88-101, linear_bba.cc:30-79, "
    "puffer_ttp.cc): released14 passes the per-chunk SSIM index from pipeline/p13/ssim_ladder.json (measured on the OLD "
    "320x180/intel-iot clip, indexed seg % len). The real media has VMAF (vmaf_v0.6.1) only; no SSIM was computed (the source "
    "film and the encodes are not on this machine). Feeding VMAF as an 'SSIM' needs a made-up mapping, so the released arms "
    "are NOT part of the faithful comparator set. robustmpc_vq / fugu_vq are an explicitly labelled PROXY (descriptive only)."
)


def table() -> dict[str, Any]:
    raw = TABLE_PATH.read_bytes()
    if hashlib.sha256(raw).hexdigest() != TABLE_SHA256:
        raise RuntimeError("vmaf_table.json differs from the committed origin/main copy")
    return json.loads(raw)


_T = table()
N_RUNGS = len(_T["ladder_kbps"])
N_SEG = len(_T["per_segment"]["0"])
SEG_S = float(_T["segment_s"])
SIZES_BYTES = tuple(tuple(int(x) for x in _T["sizes_bytes"][str(r)]) for r in range(N_RUNGS))
SIZES_KBIT = tuple(tuple(b * 8 / 1000.0 for b in row) for row in SIZES_BYTES)
BITRATES_KBPS = tuple(round(sum(row) * 8 / 1000.0 / (len(row) * SEG_S), 3) for row in SIZES_BYTES)
VMAF = tuple(tuple(float(x) for x in _T["per_segment"][str(r)]) for r in range(N_RUNGS))
RESOLUTION = tuple(_T["resolution"][str(r)] for r in range(N_RUNGS))
NOMINAL_KBPS = tuple(_T["ladder_kbps"])


def make_ladder(buffer_cap_s: float | None = None, startup_buffer_s: float | None = None) -> Any:
    """The R14 LadderConfig. Cap / startup default to the current Config's (15.0 / 6.0, open assumption)."""
    from abr.config import LadderConfig
    base = LadderConfig()
    return replace(base, bitrates_kbps=BITRATES_KBPS, segment_duration_s=SEG_S, real_sizes=SIZES_KBIT,
                   buffer_cap_s=base.buffer_cap_s if buffer_cap_s is None else float(buffer_cap_s),
                   startup_buffer_s=base.startup_buffer_s if startup_buffer_s is None else float(startup_buffer_s))


_INSTALLED: dict[str, Any] = {}
BUFFER_TARGET_S, TOP_TARGET_S = 12.0, 30.0


def target_s(last_rung: int, n_rungs: int) -> float:
    return TOP_TARGET_S if last_rung == n_rungs - 1 else BUFFER_TARGET_S


def install(buffer_cap_s: float | None = None, startup_buffer_s: float | None = None) -> Any:
    """Make ``Config()`` (without explicit ladder) carry the R14 ladder, for the rest of this process. Idempotent."""
    import abr.config as C
    lad = make_ladder(BUFFER_TARGET_S if buffer_cap_s is None else buffer_cap_s, startup_buffer_s)
    if "step" not in _INSTALLED:
        import abr.eval.simulator as SIM
        _INSTALLED["step"] = SIM.player_step
        step = _INSTALLED["step"]

        def player_step(ps: Any, trace: Any, ladder: Any, rung: int, abandon: bool = False) -> Any:
            tgt = target_s(ps.last_rung, ladder.n_rungs)
            return step(ps, trace, replace(ladder, buffer_cap_s=tgt + ladder.segment_duration_s), rung, abandon)

        SIM.player_step = player_step         # simulate() resolves player_step from the module globals
    if "orig" not in _INSTALLED:
        _INSTALLED["orig"] = C.Config.__init__
        orig = _INSTALLED["orig"]

        def __init__(self: Any, *a: Any, **k: Any) -> None:
            if not a and "ladder" not in k:
                k["ladder"] = _INSTALLED["ladder"]
            orig(self, *a, **k)

        C.Config.__init__ = __init__          # type: ignore[method-assign]
    _INSTALLED["ladder"] = lad
    return lad


def paths(extra: tuple[str, ...] = ()) -> None:
    """sys.path for a worker: this directory, the base worktree's abr_v2/src, pipeline, pipeline/r14 (released14's own
    sys.path.insert order is kept: its REPO is the base worktree)."""
    sys.dont_write_bytecode = True
    for p in (BASE / "pipeline" / "r14", BASE / "pipeline", BASE / "abr_v2" / "src", HERE, *map(Path, extra)):
        if str(p) not in sys.path:
            sys.path.insert(0, str(p))


def exclusion_indices() -> set[int]:
    ex: set[int] = set()
    for t in ("r10b_obs", "r11c_pilot"):
        ex |= set(json.loads((MAIN / "realplayer11" / "runs" / f"{t}.indices.json").read_text()))
    return ex


def pilot_positions(n: int = 200) -> list[int]:
    ex = exclusion_indices()
    return [i for i in range(0, 500) if i not in ex][:n]
