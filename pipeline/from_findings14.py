#!/usr/bin/env python3
"""R14 fix bundle "from findings": the confirmed high/medium audit findings that none of the five named candidates
(real-progress trigger, TCP_INFO planner, bounded SSIM term, outage forecast, comparator hardening with Fugu-linear)
covers, plus the cheap protocol/operations fixes that ride along. New module, nothing locked is edited.

Sections (each function says whether it is REAL = exercised against repository code/data, or STUB = wiring only):

  A. Comparator fairness (fairness-1, -2, -3, -4, -6)
       fetch_dashjs        REAL  dash.js v4.7.4 AbandonRequestsRule as a simulator fetch rule (drop-in for abandon.fetch_a1)
       CONSERVATIVE        REAL  the pre-stated stall-conservative setting of each planning comparator (specs)
       select_conservative REAL  the pre-stated selection rule, applied to the tune8 grid rows (physics v4, dev6)
       SendTimeBuffer      REAL  BBA/BOLA decide on min(buffer, cap - segment), as the planners already do
       RecordingTTP/BinnedTTP/fit_bias   REAL  the Fugu per-size-bin bias probe and a disclosed corrected arm
  B. Metrics (metrics-1, -2)
       p1203_input14 / p1203_variants    REAL  P.1203 inputs on the study's own ladder, 1080p display, explicit audio
  C. Protocol integrity (leakage-1, -3, -4, -5; statistics-3, -5, -6, -8)
       check_looks14, check_gate_vs_look, owner14, seed_coverage, foreign_windows, fmt_p, failure_row   REAL (pure)
  D. Operations (operations-1, -2, -4, -5)
       launch_decision, run_window_with_retry, classify_failure, quiet_watchdog, clean_profiles, disk_ok   REAL (pure,
       tested with fakes); the browser-side wiring (realplayer14/play.py, session.py successor) is NOT built here

Repository code is imported from the read-only main checkout (``use_repo``); nothing is written under it.
"""
from __future__ import annotations

import calendar
import dataclasses
import hashlib
import json
import logging
import math
import os
import re
import shutil
import sys
import threading
import time
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any

os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent


def find_repo(start: Path = HERE) -> Path:
    """The repository root: $FCABR_REPO, else the nearest ancestor of ``start`` that holds pipeline/lock_r13.py."""
    env = os.environ.get("FCABR_REPO")
    if env:
        return Path(env).resolve()
    for q in (start, *start.parents):
        if (q / "pipeline" / "lock_r13.py").is_file():
            return q
    raise SystemExit("cannot find the repository root (no ancestor holds pipeline/lock_r13.py; set FCABR_REPO)")


MAIN = find_repo()


def use_repo(repo: Path = MAIN) -> Path:
    """Put the checkout's ``abr_v2/src`` and ``pipeline`` on sys.path (imports only; nothing is written there)."""
    for p in (str(repo / "abr_v2" / "src"), str(repo / "pipeline")):
        if p in sys.path:
            sys.path.remove(p)
        sys.path.insert(0, p)
    os.environ["FINDINGS_REPO"] = str(repo)
    return repo


# =====================================================================================================  A. fairness
# ---- fairness-2: dash.js AbandonRequestsRule (v4.7.4, as transcribed in audit_fairness.md section 1.2) ----------
DASH_STABLE_BUFFER_S = 12.0       # mediaPlayerModel.getStableBufferTime(): rule skipped above it
DASH_GRACE_S = 0.5                # graceTimeThreshold: time since the first byte
DASH_MIN_SAMPLES = 5              # minLengthToAverage: progress samples (assumed reached by the grace time)
DASH_MULT = 1.8                   # abandonMultiplier, on the TOTAL estimated download time
DASH_SAFETY = 0.9                 # bandwidthSafetyFactor of the refetch quality
DASH_STEP_S = 0.25                # progress-event spacing assumed for the check times (STUB: dash.js is event driven)


def make_fetch_dashjs(bitrates_kbps: Sequence[float], *, stable_buffer_s: float = DASH_STABLE_BUFFER_S,
                      grace_s: float = DASH_GRACE_S, mult: float = DASH_MULT, safety: float = DASH_SAFETY,
                      step_s: float = DASH_STEP_S, in_startup: bool = True) -> Callable[..., Any]:
    """A fetch rule with ``abandon.fetch_a1``'s signature that behaves like dash.js's AbandonRequestsRule.

    Differences from A1 (abandon.py:89-100): (i) skipped while the buffer left (buffer_s minus the elapsed download time
    while playing) exceeds ``stable_buffer_s``; (ii) the estimate is bytes since the FIRST BYTE over the time since it,
    checked from ``grace_s`` after it, every ``step_s``; (iii) abandon when the projected TOTAL download time is at
    least ``mult`` x the segment duration (no projected-stall condition); (iv) the target is the highest rung whose
    NOMINAL bitrate is at most ``safety`` x the estimate (rung 0 if none) and the abandonment happens only if the bytes
    still to come exceed the target rung's estimated total (``bytesRemaining > estimateOtherBytesTotal``)."""
    from abr.eval.abandon import Fetch, _deliver

    kb = [float(b) for b in bitrates_kbps]

    def fetch(trace: Any, t0: float, rung: int, sizes: Sequence[float], rtt_s: float, seg_s: float, buffer_s: float,
              playing: bool, wrap: bool) -> Any:
        end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
        if rung == 0 or (not playing and not in_startup):
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
        first_byte = t0 + rtt_s
        k = grace_s
        while first_byte + k < end:
            tc = first_byte + k
            left = buffer_s - ((tc - t0) if playing else 0.0)
            if left <= stable_buffer_s:                                       # (i)
                _, got, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=tc)
                est = got / k                                                 # kbit/s since the first byte
                total = sizes[rung] / est if est > 1e-9 else float("inf")
                if total >= mult * seg_s:                                     # (iii)
                    new = 0
                    for r in range(rung - 1, 0, -1):                          # (iv) highest rung under safety x estimate
                        if kb[r] <= safety * est:
                            new = r
                            break
                    other_total = sizes[rung] * kb[new] / kb[rung]
                    if new < rung and (sizes[rung] - got) > other_total:
                        end2, _, capped2 = _deliver(trace, tc, sizes[new], rtt_s, wrap)
                        return Fetch(new, end2 - t0, end2 - tc, True, tc - t0, capped2)
            k += step_s
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)

    return fetch


# ---- fairness-1: stall-conservative comparator settings (frozen BEFORE any ML number is computed against them) -----
CONSERVATIVE: dict[str, dict[str, Any]] = {
    "robustmpc_h8": {"kind": "robustmpc8", "horizon": 8, "mu": 16.0, "startup": "own"},
    "mpc_h8": {"kind": "mpc8", "horizon": 8, "mu": 24.0, "startup": "lowest"},
    "bola_bt12": {"kind": "bola", "buffer_target_s": 12.0, "startup": "lowest"},
}
# DRAFT (T3, the owner freezes it): the claim's pool beyond R13's six. Roster label -> tune8 grid label (the label
# CONSERVATIVE's spec is built from, checked by ``conservative_consistent``). TTP-MPC is PREREG9's frozen setting.
TTP_MPC_LABEL = "ttp_mpc_p4|h5|mu16|lowest"
CONSERVATIVE_LABELS: dict[str, str] = {"robustmpc_h8": "robustmpc|h8|mu16|own", "mpc_h8": "mpc|h8|mu24|lowest",
                                       "bola_bt12": "bola|bt12|lowest"}
CONS_ROSTER = {f"cons_{k}": k for k in CONSERVATIVE_LABELS}                  # claim14 roster label -> CONSERVATIVE key
P1203_SECONDARY = ("p1203", "p1203_14", "p1203_1080")      # DRAFT: registered 4K input, R14 input, 1080p display; no pass/fail


def conservative_consistent() -> list[str]:
    """Problems (empty = consistent): every CONSERVATIVE spec must equal ``spec_from_label`` of its grid label."""
    bad = []
    for k, lab in CONSERVATIVE_LABELS.items():
        if k not in CONSERVATIVE:
            bad.append(f"{k} missing from CONSERVATIVE")
        elif spec_from_label(lab) != CONSERVATIVE[k]:
            bad.append(f"{k}: spec {CONSERVATIVE[k]} != label {lab} -> {spec_from_label(lab)}")
    bad += [f"{k} has no label" for k in CONSERVATIVE if k not in CONSERVATIVE_LABELS]
    return bad


def comparator_specs14() -> dict[str, dict[str, Any]]:
    """The claim's ten comparators in roster order: R13's six (specs13.pool), ttp_mpc (specs8, PREREG9's frozen
    setting) and cons_<k> for each CONSERVATIVE entry. Needs the repository's modules on sys.path (use_repo)."""
    import specs8
    import specs13
    pool, c8 = specs13.pool(), specs8.comparators()
    out = {c: pool[c] for c in specs13.POOL}
    out["ttp_mpc"] = c8["ttp_mpc"]
    for lab, k in CONS_ROSTER.items():
        out[lab] = CONSERVATIVE[k]
    return out


def worst_played(values: Sequence[float], higher_better: bool) -> float:
    """The ML's worst PLAYED value of a metric (the imputation of a failed window, F-statistics-3)."""
    return float(min(values) if higher_better else max(values))


def tipping_k(passes: Callable[[int], bool], k_max: int) -> int | None:
    """Smallest k in 1..k_max for which ``passes(k)`` is False (monotone: more worst-case windows only hurt the ML),
    by bisection; None if the test still passes at k_max. ``passes(0)`` is assumed True (the caller checks)."""
    if passes(k_max):
        return None
    lo, hi = 0, k_max                    # passes(lo) True, passes(hi) False
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if passes(mid):
            lo = mid
        else:
            hi = mid
    return hi


FAMILIES = {"robustmpc": "robustmpc|", "mpc": "mpc|", "bola": "bola|"}      # tune8 label prefixes
SELECT_QOE_TOL = 1.0                                                           # QoE within 1.0 of the QoE-max point


def tune8_means(repo: Path = MAIN) -> dict[str, dict[str, float]]:
    """Mean of every tune8 grid point on dev6 (1500 windows, physics v4 + A1, the tuning physics): the QoE and every
    stall metric. Reads ``p8_runs/tune8*/dev6_0_1500.jsonl`` (development rows)."""
    import glob
    acc: dict[str, dict[str, list[float]]] = {}
    seen: set[tuple[str, int]] = set()
    keys = ("qoe_lin", "stalled", "rebuffer_s", "stall_count", "longest_stall_s", "bitrate_mbps", "p1203")
    for path in sorted(glob.glob(str(repo / "pipeline" / "p8_runs" / "tune8*" / "dev6_0_1500.jsonl"))):
        with open(path) as fh:
            for line in fh:
                e = json.loads(line)
                for lab, m in e["row"]["m"].items():
                    if (lab, e["i"]) in seen:
                        continue
                    seen.add((lab, e["i"]))
                    a = acc.setdefault(lab, {k: [] for k in keys})
                    for k in keys:
                        a[k].append(float(m[k]))
    return {lab: {k: sum(v) / len(v) for k, v in a.items()} | {"n": float(len(a["qoe_lin"]))} for lab, a in acc.items()}


def select_conservative(means: dict[str, dict[str, float]], family: str, qoe_tol: float = SELECT_QOE_TOL
                        ) -> tuple[str, str]:
    """(QoE-max label, stall-conservative label): the grid point with the lowest ``stalled`` share among those whose
    pooled QoE is within ``qoe_tol`` of the QoE-max point of the family; ties by lower rebuffer_s then higher QoE.
    The rule is fixed here, before any ML-versus-comparator number is looked at."""
    labs = [k for k in means if k.startswith(FAMILIES[family])]
    best = max(labs, key=lambda k: means[k]["qoe_lin"])
    ok = [k for k in labs if means[k]["qoe_lin"] >= means[best]["qoe_lin"] - qoe_tol]
    cons = min(ok, key=lambda k: (round(means[k]["stalled"], 6), means[k]["rebuffer_s"], -means[k]["qoe_lin"]))
    return best, cons


def spec_from_label(label: str) -> dict[str, Any]:
    """A tune8 grid label ('robustmpc|h8|mu16|own', 'bola|bt12|lowest') -> its comparator spec."""
    p = label.split("|")
    if p[0] == "bola":
        return {"kind": "bola", "buffer_target_s": float(p[1][2:]), "startup": p[2]}
    return {"kind": f"{p[0]}8", "horizon": int(p[1][1:]), "mu": float(p[2][2:]), "startup": p[3]}


# ---- fairness-6: BBA / BOLA on the send-time buffer ----------------------------------------------------------------
class SendTimeBuffer:
    """Wrap a buffer-map comparator (BBA, BOLA) so it decides on min(buffer, cap - segment) while playing, the buffer
    the download will actually start with (the player idles to a full buffer first; rcabr9.py:157 and fugu13.plan do
    the same for the planners). Everything else is delegated to the wrapped policy."""

    def __init__(self, pol: Any, cap_s: float = 15.0, seg_s: float = 4.0) -> None:
        self._pol, self._lim = pol, cap_s - seg_s
        self.fetch_rule = getattr(pol, "fetch_rule", None)

    def __getattr__(self, k: str) -> Any:
        return getattr(self._pol, k)

    @property
    def name(self) -> str:
        return f"{self._pol.name}+sendbuf"

    def reset(self) -> None:
        self._pol.reset()

    def decide(self, state: Any) -> int:
        if state.playing and state.buffer_s > self._lim:
            state = dataclasses.replace(state, buffer_s=self._lim)
        return int(self._pol.decide(state))


# ---- fairness-3: Fugu TTP per-size-bin bias probe and a disclosed corrected arm ------------------------------------
SIZE_EDGES_PKT = (500.0, 1000.0, 2000.0, 3200.0, 4500.0)       # packets of 1500 B; the ladder reaches ~5.8 k
TRUNC_S = 9.75                                                  # compare truncated means (the 21st bin is an overflow)
N_BINS = len(SIZE_EDGES_PKT) + 1


def size_bin(pk: float) -> int:
    return sum(1 for e in SIZE_EDGES_PKT if pk >= e)


def trunc_mean_time(p: Any) -> Any:
    """Mean time (s) of a (n, 21) TTP output over bins 0..19 (bin j has centre 0.5 j), renormalised to those bins."""
    import numpy as np
    q = np.asarray(p)[:, :20]
    return (q * (0.5 * np.arange(20))[None, :]).sum(axis=1) / np.maximum(q.sum(axis=1), 1e-12)


class RecordingTTP:
    """Delegating wrapper around a TTP13 that records, per decision (planning step 0), the packets and truncated
    expected transmission time of every rung's candidate chunk: ``calls = [(decision index, sizes_pkt[8],
    mean_time_s[8])]``. The decision index is ``self.k``, set by ``RecordingPolicy`` before each decision."""

    def __init__(self, ttp: Any) -> None:
        self._ttp, self.calls, self.k = ttp, [], 0

    def probs(self, step: int, x: Any) -> Any:
        out = self._ttp.probs(step, x)
        if step == 0:
            self.calls.append((self.k, x[:, -1].copy(), trunc_mean_time(out)))
        return out


class RecordingPolicy:
    """Outermost wrapper of a Fugu: tags each decision for ``RecordingTTP`` and keeps the chosen rungs. With ``force``
    (rung as a function of the decision index) it plays a prescribed rung instead of Fugu's, so that every rung's chunk
    size gets an observed transmission time (Fugu alone only ever downloads the rungs it chooses)."""

    def __init__(self, pol: Any, rec: RecordingTTP, force: Callable[[int], int] | None = None) -> None:
        self._pol, self.rec, self.choices, self.force = pol, rec, [], force
        self.fetch_rule = getattr(pol, "fetch_rule", None)

    def __getattr__(self, k: str) -> Any:
        return getattr(self._pol, k)

    @property
    def name(self) -> str:
        return str(self._pol.name)

    def clear(self) -> None:
        self.choices, self.rec.calls = [], []

    def reset(self) -> None:
        self._pol.reset()

    def decide(self, state: Any) -> int:
        self.rec.k = len(self.choices)
        r = int(self._pol.decide(state))
        if self.force is not None:                  # probe mode: the TTP predicts for all rungs, the player plays ours
            r = int(self.force(len(self.choices)))
        self.choices.append(r)
        return r


class BinnedTTP:
    """TTP13 with a multiplicative time correction per chunk-size bin: each row's distribution is re-sampled on the time
    axis (bin j -> position j x c, linear split; mass beyond bin 19 leaves the first 20 bins and so lands in the
    overflow bin, as the policy computes it). ``factors[b]`` = actual / predicted truncated mean time in size bin b."""

    def __init__(self, ttp: Any, factors: Sequence[float]) -> None:
        self._ttp, self.factors = ttp, [float(f) for f in factors]

    def probs(self, step: int, x: Any) -> Any:
        import numpy as np
        out = self._ttp.probs(step, x)
        new = np.zeros_like(out)
        j = np.arange(20)
        for r in range(out.shape[0]):
            c = self.factors[size_bin(float(x[r, -1]))]
            if abs(c - 1.0) < 1e-9:
                new[r] = out[r]
                continue
            pos = j * c
            lo = np.floor(pos).astype(int)
            w = pos - lo
            for a, wa in ((lo, 1.0 - w), (lo + 1, w)):
                ok = a < 20
                np.add.at(new[r], a[ok], (out[r, :20] * wa)[ok])
        return new


def probe_pairs(rp: RecordingPolicy, rungs: Sequence[int], download_s: Sequence[float]
                ) -> list[tuple[float, float, float]]:
    """(size_pkt, predicted truncated mean s, actual s) for the decisions the TTP made whose chunk was fetched as
    chosen (rung delivered == rung chosen, so no abandonment) and finished below the truncation. The player fixes
    segment 0 itself, so decision k belongs to segment k + (len(rungs) - len(choices)), an offset of 1 in this simulator."""
    off = len(rungs) - len(rp.choices)
    assert off in (0, 1), off
    out = []
    for k, sz, mt in rp.rec.calls:
        j = k + off
        if j >= len(rungs) or rp.choices[k] != rungs[j] or download_s[j] >= TRUNC_S:
            continue
        out.append((float(sz[rungs[j]]), float(mt[rungs[j]]), float(download_s[j])))
    return out


def fit_bias(pairs: Sequence[tuple[float, float, float]], min_n: int = 8, lo: float = 0.8, hi: float = 1.6,
             min_pred_s: float = 0.5) -> dict[str, Any]:
    """Per size bin: n, mean predicted, mean actual, ratio actual/predicted and the factor used (ratio clipped to
    [lo, hi]; 1.0 when the bin has fewer than ``min_n`` points or its mean predicted time is below ``min_pred_s``:
    for tiny chunks the time is the round trip, not the transmission, and a ratio there is meaningless)."""
    rows = []
    for b in range(N_BINS):
        sel = [(p, a) for s, p, a in pairs if size_bin(s) == b]
        n = len(sel)
        mp = sum(p for p, _ in sel) / n if n else float("nan")
        ma = sum(a for _, a in sel) / n if n else float("nan")
        ratio = ma / mp if n and mp > 0 else float("nan")
        f = min(hi, max(lo, ratio)) if n >= min_n and not math.isnan(ratio) and mp >= min_pred_s else 1.0
        rows.append({"bin": b, "n": n, "pred_s": mp, "actual_s": ma, "actual_over_pred": ratio, "factor": f})
    return {"edges_pkt": SIZE_EDGES_PKT, "bins": rows, "factors": [r["factor"] for r in rows]}


def set_fugu_ttp(pol: Any, wrap: Callable[[Any], Any]) -> Any:
    """Replace the TTP inside a built Fugu (possibly under StartupLowest) by ``wrap(old)``; returns the wrapper."""
    f = getattr(pol, "inner", pol)
    f.ttp = wrap(f.ttp)
    return f.ttp


# =====================================================================================================  B. metrics-1/2
def p1203_input14(session: Any, *, display: str = "1920x1080", res_by_rung: Sequence[tuple[int, int]] | None = None,
                  audio_o21: float | None = 5.0, codec: str = "h264", fps: float = 30.0) -> dict[str, Any]:
    """P.1203 mode-0 input of a Session, parameterised. Registered input (abr.eval.extra_metrics.p1203_input): display
    3840x2160, the 144p-2160p ladder by nominal bitrate, codec h264, 30 fps, I11 empty (audio O21 = 5.0 substituted
    by the reference implementation with a warning). R14's: resolutions of the study's own ladder (ssim13.RES, what
    the SSIM table was computed at), a 1080p display, and the audio assumption explicit (``O21 = [5.0] x seconds``)."""
    from abr.eval.extra_metrics import p1203_input
    inp = p1203_input(session)
    if res_by_rung is not None:
        by_kbps = {kb: f"{w}x{h}" for kb, (w, h) in zip(session.ladder.bitrates_kbps, res_by_rung, strict=True)}
        for s in inp["I13"]["segments"]:
            s["resolution"] = by_kbps[int(s["bitrate"])]
    for s in inp["I13"]["segments"]:
        s["codec"], s["fps"] = codec, fps
    inp["IGen"]["displaySize"] = display
    if audio_o21 is not None:
        total = sum(s["duration"] for s in inp["I13"]["segments"])
        del inp["I11"]
        inp["O21"] = [float(audio_o21)] * int(math.ceil(total))
    return inp


def p1203_o46(inp: dict[str, Any]) -> float:
    """O46 of an input, with the reference implementation's logger silenced at the source (metrics-2)."""
    from itu_p1203 import P1203Standalone
    import contextlib
    import io
    logging.getLogger("itu_p1203").setLevel(logging.ERROR)
    with contextlib.redirect_stdout(io.StringIO()):
        return float(P1203Standalone(inp, quiet=True).calculate_complete()["O46"])


def p1203_variants(session: Any, which: Sequence[str] | None = None) -> dict[str, float]:
    """O46 under (reg) the registered input, (v1080) registered ladder on a 1080p display, (ssimres) the study's
    ladder resolutions on the registered 4K display, (v14) R14's input: study ladder + 1080p + explicit audio.
    ``which`` (L8) computes only the named variants (each O46 call is about 40 ms); default: all four."""
    import ssim13
    res = ssim13.RES
    make: dict[str, Callable[[], float]] = {
        "p1203_reg": lambda: p1203_o46(p1203_input14(session, display="3840x2160", audio_o21=None, codec="h264")),
        "p1203_1080": lambda: p1203_o46(p1203_input14(session, display="1920x1080", audio_o21=None)),
        "p1203_ssimres": lambda: p1203_o46(p1203_input14(session, display="3840x2160", res_by_rung=res, audio_o21=None)),
        "p1203_14": lambda: p1203_o46(p1203_input14(session, display="1920x1080", res_by_rung=res, audio_o21=5.0)),
    }
    return {k: f() for k, f in make.items() if which is None or k in which}


# =====================================================================================================  C. protocol
def check_looks14(looks: list[dict[str, Any]], kind: str) -> None:
    """Refuse (SystemExit) when ``kind`` already has a result or an abandonment, or has no 'logged' event, or has been
    logged twice. A shared check for every R14 gate (leakage-5: an abandoned look stays closed). Legacy PREREG2 lines
    without a ``kind`` are matched through the candidate hash by ``open_looks``, not here."""
    ev = [l for l in looks if l.get("kind") == kind]
    if any(l["event"] in ("result", "abandoned") for l in ev):
        done = sorted({l["event"] for l in ev if l["event"] in ("result", "abandoned")})
        raise SystemExit(f"look {kind!r} is closed ({', '.join(done)} recorded in TEST_LOOKS.jsonl)")
    if sum(1 for l in ev if l["event"] == "logged") != 1:
        raise SystemExit(f"look {kind!r} must be logged exactly once before it runs")


def open_looks(looks: list[dict[str, Any]]) -> list[str]:
    """Kinds (or PREREG ids for legacy lines) that were logged and have neither a result nor an abandonment."""
    closed_kinds = {l.get("kind") for l in looks if l["event"] in ("result", "abandoned") and l.get("kind")}
    closed_hash = {(l.get("prereg"), l.get("candidate_file_sha256")) for l in looks if l["event"] in ("result", "abandoned")}
    out = []
    for l in looks:
        if l["event"] != "logged":
            continue
        if l.get("kind"):
            if l["kind"] not in closed_kinds:
                out.append(l["kind"])
        elif (l.get("prereg"), l.get("candidate_file_sha256")) not in closed_hash:
            out.append(l["prereg"])
    return out


def effective_constants(look: dict[str, Any], later: Sequence[dict[str, Any]], keys: Sequence[str]) -> dict[str, Any]:
    """The values in force for ``keys``: the look's, overridden key by key by the LATEST committed 'amendment' event of the
    same kind that names the key (``later`` is in committed order, oldest first)."""
    eff = {k: look.get(k) for k in keys}
    for a in later:
        if a.get("event") == "amendment" and a.get("kind") == look.get("kind"):
            for k in keys:
                if k in a:
                    eff[k] = a[k]
    return eff


def check_gate_vs_look(look: dict[str, Any], later: Sequence[dict[str, Any]], *, lock_sha256: str,
                       consts: dict[str, Any]) -> None:
    """The gate refuses to run unless ITS OWN lock hash and protocol constants equal the effective ones: for each key the
    value of the latest committed 'amendment' event that names it, else the look's (leakage-1, leakage-3, F-leakage-1).
    A gate process that still holds constants an amendment has replaced is therefore refused, and so is a gate whose
    lock hash is not the effective one. A look that lacks any key of ``consts`` (or ``lock_sha256``) is refused: the
    comparison would silently skip it. ``consts`` e.g. {"machines": 50, "push_every": 3000, "order_seed": 14052,
    "windows": 6000}."""
    missing = sorted(k for k in ("lock_sha256", *consts) if k not in look)
    if missing:
        raise SystemExit(f"the committed look lacks {missing}: it cannot bind this gate; refusing")
    eff = effective_constants(look, later, ("lock_sha256", *consts))
    ok_lock = eff["lock_sha256"] == lock_sha256
    bad = {k: (eff[k], v) for k, v in consts.items() if eff[k] != v}
    if not ok_lock or bad:
        raise SystemExit(f"gate does not match the committed look: lock_ok={ok_lock}, constants differ (effective, gate): {bad}")


def owner14(i: int, machines: int, n_seeds: int = 5) -> int:
    """R14 window->machine rule: (i // n_seeds) % machines, so each machine's windows rotate through every ML seed
    (seed = i % n_seeds). RP10/RP13's i % machines is confounded with the seed whenever n_seeds divides machines."""
    return (i // n_seeds) % machines


def seed_coverage(machines: int, n_windows: int, owner: Callable[[int, int], int] = owner14, n_seeds: int = 5
                  ) -> dict[int, set[int]]:
    cov: dict[int, set[int]] = {m: set() for m in range(machines)}
    for i in range(n_windows):
        cov[owner(i, machines)].add(i % n_seeds)
    return cov


def foreign_windows(indices: Sequence[int], machine: int, machines: int, owner: Callable[[int, int], int] = owner14
                    ) -> list[int]:
    """Window indices in a shard that the machine does not own (a worker on a pre-amendment clone: leakage-1)."""
    return [i for i in indices if owner(i, machines) != machine]


def fmt_p(p: float, n_boot: int) -> str:
    """Bootstrap p with its resolution: '< 1/(n_boot+1)' at the floor (statistics-5)."""
    floor = 1.0 / (n_boot + 1)
    return f"p < {floor:.5f}" if p <= floor * 1.0000001 else f"p {p:.5f}"


def failure_row(slot: str, timeout_s: float, n_segments: int = 49, seg_s: float = 4.004,
                lowest_mbps: float = 0.2, tries: Sequence[dict[str, Any]] | None = None) -> dict[str, Any]:
    """STUB of the worst-case imputation for a slot whose window failed N times (statistics-8): lowest rung throughout,
    the whole timeout counted as one stall; linear QoE by the metric's own formula. The primary rule proposed is
    EXCLUSION with disclosure (the window leaves all slots); this row is the sensitivity analysis.

    ``tries`` is the failed row's per-attempt record ``[{attempt, slot, class, err}]`` (F-statistics-4: excluding a failed
    window from every slot favours the slot that keeps failing, so the failing slots must stay visible). The imputed row
    then carries ``failing_slots`` (how many attempts each slot failed, e.g. {"ml": 1, "bba": 2}) and ``classes``."""
    reb = float(timeout_s)
    qoe = lowest_mbps - 16.0 * reb / n_segments
    row = {"slot": slot, "imputed": True, "rebuffer_s": reb, "stall_count": 1.0, "stalled": 1.0, "qoe_lin": qoe,
           "bitrate_mbps": lowest_mbps, "longest_stall_s": reb}
    if tries is not None:
        fails: dict[str, int] = {}
        for t in tries:
            fails[str(t["slot"])] = fails.get(str(t["slot"]), 0) + 1
        row["failing_slots"] = fails
        row["classes"] = [str(t["class"]) for t in tries]
    return row


# =====================================================================================================  D. operations
LIMIT_PAT = re.compile(r"usage_limit_reached|rate_limit|too many requests|\b429\b", re.I)


def launch_decision(events: Sequence[dict[str, Any]], created: int, *, ceiling: int = 12, batch: int = 4,
                    now: float | None = None, cooldown_s: float = 6 * 3600) -> tuple[int, str]:
    """How many worker sessions the coordinator may create now (operations-1). ``events`` are the coordinator's last
    create_session/send_message results as {"t": epoch_s, "status": str|int, "text": str}. Refuse (0) after any limit
    signal inside ``cooldown_s``, or above the session ceiling; otherwise at most ``batch``. Never a way around a limit:
    it only declines to ask while the account says no."""
    now = time.time() if now is None else now
    for e in events:
        if now - float(e.get("t", 0.0)) <= cooldown_s and LIMIT_PAT.search(f"{e.get('status', '')} {e.get('text', '')}"):
            return 0, f"limit signal at t-{(now - float(e['t'])) / 60:.0f} min ({e.get('status')}): wait for the cooldown"
    if created >= ceiling:
        return 0, f"session ceiling reached ({created} >= {ceiling})"
    return min(batch, ceiling - created), "ok"


FAIL_CLASSES = (("init_fetch", re.compile(r"Failed to fetch")), ("timeout", re.compile(r"TimeoutExpired|did not finish")),
                ("quiet_hang", re.compile(r"no player event for")), ("decider_dead", re.compile(r"decider.*(dead|died)", re.I)),
                ("no_result", re.compile(r"produced no result")),
                ("conn_refused", re.compile(r"ConnectionRefused|Connection refused")),
                ("player_error", re.compile(r"player error in")))
# D11 draft: a fault of the MACHINE (the session went quiet, the network or the decider is gone) must not become a
# failed row: the lane raises, the keeper restarts the shard and the window replays unseen (F-operations-3). Only a
# fault of the WINDOW (init fetch after the retries, a player error, a session that kept reporting but hit the hard
# limit = 'timeout', anything unclassified) becomes a failed row. Phase B review M1 (2026-11-03): 'timeout' moved from
# the machine classes to the window classes, because replaying "unseen" a window whose stalliest slot needs more than the
# hard limit censors that slot's worst draws; a sick machine is caught by the escalation below instead.
MACHINE_CLASSES = frozenset({"quiet_hang", "conn_refused", "decider_dead"})
ESCALATE_LANES = 2                  # M1: this many distinct lanes with a failure ...
ESCALATE_WINDOW_S = 600.0           # ... within this many seconds stop the shard (machine-level escalation)
BACKOFF_S = (10.0, 30.0, 60.0)      # D11 draft: pause before whole-window attempt 1, 2, 3


class MachineFault(RuntimeError):
    """A machine-level failure class: stop the lane (and so the shard); never write a failed row. ``tries`` as in the
    return value of ``run_window_with_retry``."""

    def __init__(self, msg: str, tries: list[dict]) -> None:
        super().__init__(msg)
        self.tries = tries


class WindowFailure(RuntimeError):
    """A window that failed ``retries + 1`` times with window-level classes only: the caller writes a failed row."""

    def __init__(self, msg: str, tries: list[dict]) -> None:
        super().__init__(msg)
        self.tries = tries


def classify_failure(text: str) -> str:
    for name, pat in FAIL_CLASSES:
        if pat.search(text):
            return name
    return "other"


def lane_escalation(log_path: Path | str | None, since: float = 0.0, now: float | None = None,
                    lanes: int = ESCALATE_LANES, window_s: float = ESCALATE_WINDOW_S) -> list[int]:
    """M1: the distinct lanes that recorded ANY failure (every line of the keeper's ``lane_failures.log`` is
    ``<UTC> lane L window i attempt a slot S class C``) within the last ``window_s`` seconds and not before ``since``
    (the start of this play, so a restart does not re-fire on the lines that caused it). Returns the lanes when at least
    ``lanes`` of them failed (the machine is sick: the caller stops the shard), else []. A missing log, or a line that
    does not parse, counts for nothing."""
    if not log_path or not Path(log_path).is_file():
        return []
    now = time.time() if now is None else now
    seen: set[int] = set()
    for line in Path(log_path).read_text(errors="replace").splitlines():
        m = re.match(r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ) lane (\d+) ", line)
        if not m:
            continue
        t = calendar.timegm(time.strptime(m.group(1), "%Y-%m-%dT%H:%M:%SZ"))
        if t >= since and now - t <= window_s:
            seen.add(int(m.group(2)))
    return sorted(seen) if len(seen) >= lanes else []


def repair_jsonl(path: Path) -> int:
    """L3: cut a half-written last line (a process killed mid-write) off a JSON-lines file; returns the bytes removed.
    Without it every restart would crash on the truncated line and the next append would glue onto it."""
    if not path.is_file():
        return 0
    data = path.read_bytes()
    if not data or data.endswith(b"\n"):
        return 0
    cut = data.rfind(b"\n") + 1
    path.write_bytes(data[:cut])
    return len(data) - cut


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    """The complete lines of a JSON-lines file; a truncated LAST line is ignored (L3), a bad line elsewhere raises."""
    if not path.is_file():
        return []
    lines = [x for x in path.read_text().splitlines() if x.strip()]
    out = []
    for k, x in enumerate(lines):
        try:
            out.append(json.loads(x))
        except json.JSONDecodeError:
            if k == len(lines) - 1 and not path.read_text().endswith("\n"):
                continue
            raise
    return out


def run_window_with_retry(run_slot: Callable[[str, str], Any], order: Sequence[tuple[str, str]], wid: str, *,
                          retries: int = 3, log: Callable[[str], None] | None = None,
                          backoff: Sequence[float] = BACKOFF_S, sleep: Callable[[float], None] = time.sleep,
                          on_fail: Callable[[dict], None] | None = None) -> tuple[dict[str, Any], list[dict]]:
    """Play every slot of a window in ``order`` on this lane; if a session fails with a window-level class, wait
    ``backoff[attempt]`` seconds and replay the WHOLE window (same lane, same order: pairing and lane effects are
    preserved), up to ``retries`` times. Returns (results by slot, tries [{attempt, slot, class, err}]).

    ``on_fail(try)`` is called for EVERY failed attempt before anything else happens (the harness appends the keeper's
    ``lane_failures.log`` line there). A failure of a MACHINE class (``MACHINE_CLASSES``) raises ``MachineFault`` at once,
    without a replay: the machine is sick, a replay would only repeat the hang and an exclusion would be permanent. After
    the last window-level failure raises ``WindowFailure`` (both are RuntimeErrors carrying ``.tries``); the caller writes
    the failed row, which keeps every attempt's slot and class. ``run_slot(sid, policy)`` is ``harness.run_session``
    bound to the decider."""
    tries: list[dict] = []
    for attempt in range(retries + 1):
        res: dict[str, Any] = {}
        failed = None
        for slot, pol in order:
            try:
                res[slot] = run_slot(f"{wid}-{slot}" + (f"-r{attempt}" if attempt else ""), pol)
            except (RuntimeError, TimeoutError, OSError) as e:       # subprocess.TimeoutExpired is not an OSError: below
                failed = (slot, str(e))
                break
            except Exception as e:                                    # noqa: BLE001 - TimeoutExpired and friends
                if type(e).__name__ != "TimeoutExpired":
                    raise
                failed = (slot, f"TimeoutExpired: {e}")
                break
        if failed is None:
            return res, tries
        tries.append({"attempt": attempt, "slot": failed[0], "class": classify_failure(failed[1]), "err": failed[1][:300]})
        if on_fail:
            on_fail(tries[-1])
        machine = tries[-1]["class"] in MACHINE_CLASSES
        if log:
            log(f"window {wid} attempt {attempt} slot {failed[0]} failed ({tries[-1]['class']}); "
                + ("machine-level: stopping the lane" if machine else "replaying" if attempt < retries else "giving up"))
        if machine:
            raise MachineFault(f"window {wid}: slot {failed[0]} failed ({tries[-1]['class']}): machine-level fault, "
                               f"the lane stops and the window replays unseen", tries)
        if attempt < retries:
            sleep(float(backoff[min(attempt, len(backoff) - 1)]) if backoff else 0.0)
    raise WindowFailure(f"window {wid}: slot {tries[-1]['slot']} failed {retries + 1} times ({tries[-1]['class']})", tries)


def quiet_watchdog(done: threading.Event, last_event: Callable[[], float], *, hard_s: float, quiet_s: float,
                   poll_s: float = 1.0, clock: Callable[[], float] = time.time) -> str:
    """The session successor's wait: 'done' when the player reports, 'quiet' when no player event arrived for
    ``quiet_s`` (a post-restart hang then fails in minutes, not in 1100-1200 s), 'timeout' at ``hard_s``."""
    t0 = clock()
    while True:
        if done.wait(poll_s):
            return "done"
        now = clock()
        if now - t0 >= hard_s:
            return "timeout"
        if now - last_event() >= quiet_s:
            return "quiet"


def clean_profiles(tmp: Path, min_age_s: float = 3 * 3600, now: float | None = None, pattern: str = "rp_profile_*"
                   ) -> list[str]:
    """Remove browser profiles older than ``min_age_s`` (a killed session never reaches its ``finally``)."""
    now = time.time() if now is None else now
    gone = []
    for p in tmp.glob(pattern):
        try:
            if p.is_dir() and now - p.stat().st_mtime >= min_age_s:
                shutil.rmtree(p, ignore_errors=True)
                gone.append(p.name)
        except OSError:
            pass
    return gone


def disk_ok(path: str | Path, min_free_gb: float = 10.0) -> tuple[bool, float]:
    free = shutil.disk_usage(path).free / 1e9
    return free >= min_free_gb, free


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


# =====================================================================================================  E. simulator arms
STAGES = HERE / "r14" / "results_from_findings"      # L4: D1 lives under pipeline/r14 (exp_from_findings.py writes there)
SHOW = ("qoe_lin", "rebuffer_s", "stall_count", "longest_stall_s", "stalled", "startup_s", "bitrate_mbps", "ssim_db",
        "ssim_qoe", "p1203", "p1203_14", "p1203_1080", "p1203_ssimres", "abandons")
_S: dict[str, Any] = {}


def arms_def(n_seeds: int, factors: Sequence[float] | None = None) -> dict[str, dict[str, Any]]:
    """Every arm of the experiment: {"spec", "rule": a1|dashjs|own, "wrap": None|sendbuf|fugu_bc}.
    ml_s<k>       r11c seed k with its own learned rule (cand13.specs)                      [the candidate, unchanged]
    a1_<c>        R13's pool under the registered rule A1 (the status quo, for the contrasts)
    a1_ttp_mpc    PREREG9's TTP-MPC under A1 (fairness-4: the closest linear-QoE competitor)
    dj_<c>        the same comparators under the dash.js-faithful rule (fairness-2)
    cons_<c>      stall-conservative RobustMPC h8 / MPC h8 / BOLA bt12 under A1, dj_cons_<c> under dash.js (fairness-1)
    sb_bba/sb_bola  BBA and BOLA on the send-time buffer (fairness-6)
    a1_fugu_bc    Fugu with the per-size-bin bias-corrected TTP (fairness-3), when ``factors`` is given"""
    import cand13
    import specs8
    import specs13
    pool, c8 = specs13.pool(), specs8.comparators()
    ml = cand13.specs("r11c")
    A: dict[str, dict[str, Any]] = {f"ml_s{k}": {"spec": ml[f"ml_s{k}"], "rule": "own"} for k in range(n_seeds)}
    comps = {**{c: pool[c] for c in specs13.POOL}, "ttp_mpc": c8["ttp_mpc"]}
    for c, sp in comps.items():
        A[f"a1_{c}"] = {"spec": sp, "rule": "a1"}
        A[f"dj_{c}"] = {"spec": sp, "rule": "dashjs"}
    for c, sp in CONSERVATIVE.items():
        A[f"cons_{c}"] = {"spec": sp, "rule": "a1"}
        A[f"dj_cons_{c}"] = {"spec": sp, "rule": "dashjs"}
    A["sb_bba"] = {"spec": pool["bba"], "rule": "a1", "wrap": "sendbuf"}
    A["sb_bola"] = {"spec": pool["bola"], "rule": "a1", "wrap": "sendbuf"}
    if factors is not None:
        A["a1_fugu_bc"] = {"spec": pool["fugu"], "rule": "a1", "wrap": "fugu_bc", "factors": list(factors)}
    return A


def build_arm(arm: dict[str, Any]) -> Any:
    import specs13

    from abr.config import Config
    pol = specs13.build(arm["spec"])
    if arm.get("wrap") == "sendbuf":
        lad = Config().ladder
        pol = SendTimeBuffer(pol, lad.buffer_cap_s, lad.segment_duration_s)
    elif arm.get("wrap") == "fugu_bc":
        set_fugu_ttp(pol, lambda t: BinnedTTP(t, arm["factors"]))
    return pol


def rule_for(name: str) -> Any:
    from abr.config import Config
    from abr.eval import abandon
    if name == "dashjs":
        return make_fetch_dashjs(Config().ladder.bitrates_kbps)
    return abandon.fetch_a1


def play_one14(pol: Any, w: Any, tcp: dict[str, float], rule: Any, variants: bool = True, fill: float = 0.5
               ) -> tuple[dict[str, float], Any]:
    """``r13.play_one`` with the comparators' default fetch rule replaceable, the session returned, and the P.1203
    variants added. A policy's own ``fetch_rule`` (the ML's learned11) still wins over ``rule``."""
    import specs13
    from metrics13 import session_ssim
    from p4 import metrics4, sim_config

    from abr.config import Config
    from abr.eval.abandon9 import use
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    from abr.policy.fugu13 import SimTCP
    lad = Config().ladder
    f = specs13.needs_tcp(pol)
    if f is not None:
        f.bind(SimTCP(w, lad, tcp["cwnd_over_bdp"], tcp["inflight_over_cwnd"]))
    base = getattr(pol, "fetch_rule", None) or rule
    with use(penalized(base, fill)):
        s = simulate(pol, w, lad, sim_config(True))
    m = {**metrics4(s), **session_ssim(s)}
    if variants:
        m.update(p1203_variants(s))
    return m, s


def _init(split: str, pos: list[int], arms: dict[str, dict[str, Any]], variants: bool) -> None:
    import torch

    import r13
    import specs13
    torch.set_num_threads(1)
    use_repo(Path(os.environ.get("FINDINGS_REPO", str(MAIN))))
    _S.update(wins=r13.r9.windows(split, pos), pols={k: build_arm(v) for k, v in arms.items()}, arms=arms,
              tcp=specs13.tcp_stats(), variants=variants)


def _one(j: int) -> dict[str, Any]:
    w = _S["wins"][j]
    out, secs = {}, {}
    for k, p in _S["pols"].items():
        t0 = time.perf_counter()
        out[k] = play_one14(p, w, _S["tcp"], rule_for(_S["arms"][k]["rule"]), _S["variants"])[0]
        secs[k] = time.perf_counter() - t0
    return {"j": j, "name": w.name, "m": out, "secs": secs}


def done_set(path: Path) -> set[int]:
    return {json.loads(x)["i"] for x in path.read_text().splitlines() if x.strip()} if path.exists() else set()


def play_arms(split: str, pos: list[int], arms: dict[str, dict[str, Any]], out: Path, workers: int, variants: bool = True
              ) -> dict[str, float]:
    """Resumable: rows ``{"i","name","m"}`` appended per arm to out/<arm>.jsonl; an arm skips its done windows. Returns
    seconds per window per arm (this run's windows only). workers=1 runs in-process."""
    out.mkdir(parents=True, exist_ok=True)
    done = {k: done_set(out / f"{k}.jsonl") for k in arms}
    for k, v in arms.items():
        (out / f"{k}.spec.json").write_text(json.dumps(v, indent=1, default=str))
    todo = [j for j, i in enumerate(pos) if any(i not in done[k] for k in arms)]
    secs: dict[str, float] = {k: 0.0 for k in arms}
    n = 0
    if not todo:
        return secs
    fhs = {k: (out / f"{k}.jsonl").open("a") for k in arms}
    try:
        if workers <= 1:
            _init(split, pos, arms, variants)
            results = map(_one, todo)
            ex = None
        else:
            from concurrent.futures import ProcessPoolExecutor
            ex = ProcessPoolExecutor(workers, initializer=_init, initargs=(split, pos, arms, variants))
            results = ex.map(_one, todo, chunksize=1)
        t_start = time.time()
        for r in results:
            i = pos[r["j"]]
            n += 1
            for k in arms:
                if i not in done[k]:
                    fhs[k].write(json.dumps({"i": i, "name": r["name"], "m": r["m"][k]}) + "\n")
                    fhs[k].flush()
                    done[k].add(i)
                secs[k] += r["secs"][k]
            el = time.time() - t_start
            print(f"[from_findings {split}] window {i} ({n}/{len(todo)}), {el:.0f} s, eta {el / n * (len(todo) - n):.0f} s",
                  flush=True)
        if ex is not None:
            ex.shutdown()
    finally:
        for fh in fhs.values():
            fh.close()
    return {k: v / max(1, n) for k, v in secs.items()}


def load_rows(out: Path, labels: Sequence[str]) -> list[dict[str, Any]]:
    """Rows of the windows present in every label's file, in window order: [{"i","name","m": {label: metrics}}]."""
    per = {}
    for lab in labels:
        per[lab] = {e["i"]: e for e in (json.loads(x) for x in (out / f"{lab}.jsonl").read_text().splitlines() if x.strip())}
    common = sorted(set.intersection(*[set(v) for v in per.values()]))
    return [{"i": i, "name": per[labels[0]][i]["name"], "m": {lab: per[lab][i]["m"] for lab in labels}} for i in common]


def _cli(argv: Sequence[str]) -> int:
    """Operations entry points (no repository imports):
         from_findings14.py launch-check --events coordinator_events.jsonl --created N [--ceiling 12 --batch 4]
             -> prints 'GO n' (exit 0) or 'STOP reason' (exit 3); create worker sessions only on GO
         from_findings14.py clean-profiles --tmp /tmp [--min-age-h 3]        (call from the keeper tick)
         from_findings14.py disk-check --path /home/user [--min-free-gb 10]  (exit 4 below the limit)"""
    import argparse
    ap = argparse.ArgumentParser(prog="from_findings14.py")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("launch-check")
    a.add_argument("--events", required=True)
    a.add_argument("--created", type=int, required=True)
    a.add_argument("--ceiling", type=int, default=12)
    a.add_argument("--batch", type=int, default=4)
    a.add_argument("--now", type=float, default=None)
    b = sub.add_parser("clean-profiles")
    b.add_argument("--tmp", default="/tmp")
    b.add_argument("--min-age-h", type=float, default=3.0)
    c = sub.add_parser("disk-check")
    c.add_argument("--path", default=".")
    c.add_argument("--min-free-gb", type=float, default=10.0)
    n = ap.parse_args(list(argv))
    if n.cmd == "launch-check":
        p = Path(n.events)
        ev = [json.loads(x) for x in p.read_text().splitlines() if x.strip()] if p.exists() else []
        k, why = launch_decision(ev, n.created, ceiling=n.ceiling, batch=n.batch, now=n.now)
        print(f"GO {k}" if k else f"STOP {why}")
        return 0 if k else 3
    if n.cmd == "clean-profiles":
        gone = clean_profiles(Path(n.tmp), n.min_age_h * 3600)
        print(f"removed {len(gone)} profiles")
        return 0
    ok, free = disk_ok(n.path, n.min_free_gb)
    print(f"{'ok' if ok else 'REFUSE'}: {free:.1f} GB free (limit {n.min_free_gb:g})")
    return 0 if ok else 4


if __name__ == "__main__":
    sys.exit(_cli(sys.argv[1:]))
