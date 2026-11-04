"""sim14 scoring through W2's pinned metric code (no re-implementation).

PINNED FILES: metrics_pinned/{cta2066,yin_qoe,score_session,p1203_inputs}.py are byte-identical copies of
pipeline/r14/metrics/*.py at origin/claude/r14-w2 ab26f3578927468af02306bbefbc87bb3092eabd (W2's branch head when this was written).
AUTHORITY (updated): origin/main pipeline/r14/metrics/MANIFEST.sha256 (main commit 52751f7e) is the pin. ``manifest()`` fetches and reads it with
`git show origin/main:...`; if git fails it uses the committed copy metrics_pinned/MANIFEST.sha256 (bytes of 52751f7e). ``verify()`` checks
metrics_pinned/*.py against it and refuses (RuntimeError) on any mismatch; PINS below is only a cross-check and must equal the manifest.

THE FALSE "UNCHANGED" HEADERS (ladder14/w2_yin_qoe.py and ladder14/w2_cta2066.py line 1, "Vendored UNCHANGED from origin/claude/r14-w2
58371180...", and real_metrics.py's "vendored unchanged"): the truth, checked with git, is
  w2_yin_qoe.py   = yin_qoe.py of W2 1a8a5c1f/e6a2ce2c/58371180/ab26f357 (identical in all four) plus the added header line: true.
  w2_cta2066.py   = cta2066.py of W2 1a8a5c1f ONLY (the first version); it is NOT the 58371180 file the header names: that one (and
                    ab26f357) adds the worst_stall_s / worst_segment_bitrate_kbps / worst_switch_step_rungs fields, which the
                    vendored copy lacks. So "UNCHANGED from 58371180" is false for cta2066 (the file is also only a reference; nothing imports it).
  ladder14 never used W2's CTA code; its metrics14 recomputes the quantities, and only yin_qoe is called. The headers sit in
  ladder14/, which this task does not edit; sim14 does not use those copies: it scores with metrics_pinned/ (the real, sha256-checked files).
``session_log(session, K)`` turns a simulator Session into W2's event log (EVENT_LOG_FORMAT.md; no event log exists in the simulator):
  play_request t=0; first_frame at startup_s (the download time of segment 0, the simulator's startup = 1 segment = 2 s buffered);
  segment_loaded index k, rung, bytes (the real encode size ladder14.SIZES_BYTES[rung][k]), media_duration_s 2.0;
  quality_change when the rung differs from the previous segment's; a stall `waiting` .. `playing` pair of length rebuffer_s[k] at
  wall time ff + 2k + earlier stall time (when segment k's download outlasts the buffer the buffer is empty, so exactly k segments
  have played); session_end media_time_s = 2K (every one of the K simulated segments counts as played, the harness convention).
``score14(session, K=50)`` = score_session.score(log, vmaf_table) + the aliases the gate code uses; includes the worst_* fields.
"""
from __future__ import annotations

import hashlib
import subprocess
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
PIN_DIR = HERE / "metrics_pinned"
W2_REF = "origin/claude/r14-w2"
W2_COMMIT = "ab26f3578927468af02306bbefbc87bb3092eabd"
PINS = {
    "cta2066.py": "50e5a4a70a07e7dcfc9c1786a6673eed2f62cbc9100b4159455ec087f963e17b",
    "yin_qoe.py": "c46cbcf72a1583cd15c7fd0204112ab9cb326e0821b93960ada69899de055588",
    "score_session.py": "a2b8cfbf69992f6ce3eff475f5ded242b0cb5d26eeacf04ee0195a7d7ed92bc8",
    "p1203_inputs.py": "001f64c06c065f74db1d983b0a8d0a960c2b99d6ad162742ec826510a7fc3e31",
}
K = 50
SEG_S = 2.0
_M: dict[str, Any] = {}


MANIFEST_REF = "origin/main"
MANIFEST_PATH = "pipeline/r14/metrics/MANIFEST.sha256"
MANIFEST_COMMIT = "52751f7ed8b65984f84b09a85cab4e500bb74223"      # main commit that introduced the manifest (the committed copy is its bytes)
_SRC: dict[str, str] = {}


def parse_manifest(text: str) -> dict[str, str]:
    """`sha256sum` lines -> {basename: sha256} for the files directly under pipeline/r14/metrics/."""
    out = {}
    for line in text.splitlines():
        if line.strip():
            sha, path = line.split(None, 1)
            path = path.strip().lstrip("*")
            if path.startswith("pipeline/r14/metrics/") and "/" not in path[len("pipeline/r14/metrics/"):]:
                out[path.rsplit("/", 1)[1]] = sha
    return out


def manifest(repo: Path | None = None, fetch: bool = True) -> dict[str, str]:
    """The pins: origin/main's MANIFEST.sha256 (after a fetch); if git fails, the committed copy metrics_pinned/MANIFEST.sha256
    (bytes of main 52751f7e). The source used is recorded in score14._SRC['source']."""
    repo = repo or HERE.parents[3]
    try:
        if fetch:
            subprocess.run(["git", "-C", str(repo), "fetch", "origin", "main"], capture_output=True, check=True, timeout=60)
        raw = subprocess.run(["git", "-C", str(repo), "show", f"{MANIFEST_REF}:{MANIFEST_PATH}"], capture_output=True, check=True, timeout=60).stdout
        _SRC["source"] = f"git {MANIFEST_REF}"
    except Exception as e:                                          # no network / no ref: the committed copy
        raw = (PIN_DIR / "MANIFEST.sha256").read_bytes()
        _SRC["source"] = f"committed copy metrics_pinned/MANIFEST.sha256 ({type(e).__name__})"
    return parse_manifest(raw.decode())


def verify(pin_dir: Path | None = None, pins: dict[str, str] | None = None) -> None:
    """Check metrics_pinned/* against the manifest (and PINS equals the manifest: cross-check); refuse (RuntimeError) on any mismatch."""
    pin_dir = pin_dir or PIN_DIR
    man = pins if pins is not None else manifest()
    for name, sha in PINS.items():
        if man.get(name) != sha:
            raise RuntimeError(f"score14.PINS[{name}] {sha} != manifest {man.get(name)}; refusing to run")
    for name, sha in man.items():
        if not name.endswith(".py"):
            continue
        f = pin_dir / name
        if not f.exists():
            if name in PINS:
                raise RuntimeError(f"pinned metric file {name} missing; refusing to run")
            continue                                                # a manifest file we do not vendor (e.g. tests/ or compute_vmaf.py)
        got = hashlib.sha256(f.read_bytes()).hexdigest()
        if got != sha:
            raise RuntimeError(f"pinned metric file {name} differs from the manifest: {got} != {sha}; refusing to run")


def verify_against_git(repo: Path | None = None, ref: str = MANIFEST_REF) -> dict[str, bool]:
    """sha256 of `git show <ref>:pipeline/r14/metrics/<f>` equals the manifest's entry."""
    repo = repo or HERE.parents[3]
    man = manifest(repo, fetch=False)
    out = {}
    for name in PINS:
        raw = subprocess.run(["git", "-C", str(repo), "show", f"{ref}:pipeline/r14/metrics/{name}"], capture_output=True, check=True).stdout
        out[name] = hashlib.sha256(raw).hexdigest() == man[name]
    return out


def load() -> Any:
    """Verify the pins, then import W2's score_session (and through it cta2066, yin_qoe, p1203_inputs) from metrics_pinned/."""
    if "ss" not in _M:
        if "verified" not in _M:
            verify()
            _M["verified"] = True
        sys.dont_write_bytecode = True
        sys.path.insert(0, str(PIN_DIR))
        import cta2066
        import score_session
        import yin_qoe
        for mod, name in ((cta2066, "cta2066.py"), (yin_qoe, "yin_qoe.py"), (score_session, "score_session.py")):
            assert Path(mod.__file__).resolve() == (PIN_DIR / name).resolve(), (mod.__file__, name)
        _M["ss"], _M["cta"] = score_session, cta2066
    return _M["ss"]


def session_log(session: Any, k_seg: int = K) -> list[dict[str, Any]]:
    import ladder14 as L
    n = len(session.rungs)
    if k_seg > L.N_SEG:
        raise AssertionError(f"K={k_seg} > {L.N_SEG}: the 76-segment excerpt would loop")
    if n < k_seg:
        raise ValueError(f"session has {n} < K={k_seg} segments")
    rungs, rebuf = list(session.rungs[:k_seg]), [float(x) for x in session.rebuffer_s[:k_seg]]
    ff_ms = float(session.startup_s) * 1e3
    log: list[dict[str, Any]] = [{"t": 0.0, "type": "play_request"}, {"t": ff_ms, "type": "first_frame"}, {"t": ff_ms, "type": "playing"}]
    stall_so_far = 0.0
    prev = None
    for k, (r, rb) in enumerate(zip(rungs, rebuf, strict=True)):
        wall = ff_ms + (SEG_S * k + stall_so_far) * 1e3
        if rb > 1e-6:
            log += [{"t": wall, "type": "waiting"}, {"t": wall + rb * 1e3, "type": "playing"}]
            stall_so_far += rb
        if prev is not None and prev != r:
            log.append({"t": wall, "type": "quality_change", "from_rung": prev, "to_rung": r})
        log.append({"t": wall + 1e-3, "type": "segment_loaded", "index": k, "rung": r, "bytes": int(L.SIZES_BYTES[r][k]),
                    "media_duration_s": SEG_S, "t_request_ms": wall})
        prev = r
    end = ff_ms + (SEG_S * k_seg + stall_so_far) * 1e3
    log.append({"t": end, "type": "session_end", "media_time_s": SEG_S * k_seg})
    log.sort(key=lambda e: e["t"])
    return log


def score14(session: Any, k_seg: int = K, with_p1203: bool = True) -> dict[str, Any]:
    import ladder14 as L
    ss = load()
    import logging
    logging.disable(logging.WARNING)                  # itu_p1203 warns "O21 has no scores" (no audio track) on every call
    try:
        m = ss.score(session_log(session, k_seg), L.table(), list(L.BITRATES_KBPS))
    finally:
        logging.disable(logging.NOTSET)
    if not with_p1203:
        m["p1203_o46"] = None
    m.update({"yin_qoe": m["yin_qoe_bitrate"], "stall_s": m["stall_duration_s"], "startup_s": m["startup_time_s"],
              "bitrate_kbps": m["delivered_bitrate_kbps"], "switches": m["switch_count"], "p1203": m["p1203_o46"],
              "n_segments": float(k_seg), "abandons": float(session.abandons)})
    return m
