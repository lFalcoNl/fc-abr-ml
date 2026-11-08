"""Program F1 shared definitions: paths, grids, observable-input schema, folds, slow rules, capacity targets.  Development only.

Everything here is pure numpy/stdlib except `repo_imports()` (adds the repo's abr package to sys.path).
"""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent.parent
PIPE = W3.parent.parent
REPO = PIPE.parent
CACHE = Path("/home/user/fc-abr/datasets/puffer")

TAUS = np.asarray([0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98, 0.99])     # = rcabr6.TAUS6
GRID = np.asarray([1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 40, 48], dtype=np.float64)                      # = rcabr6.LONG_GRID_S
NQ, NH = len(TAUS), len(GRID)
Q = {"P01": 0, "P02": 1, "P05": 2, "P10": 3, "P20": 4, "P50": 7, "P80": 10, "P95": 12}               # row index in TAUS
SEQ_LEN = 32
# raw per-download token columns (what a browser player observes per request: Resource Timing + its own state)
TOK_COLS = ("size_kbit", "dl_s", "rtt_ms", "buf_after_s", "aband", "rung", "idle_before_s")
N_TOK = len(TOK_COLS)
# decision-level scalars (player state at the decision)
SCAL_COLS = ("elapsed_s", "buffer_s", "playing", "last_rung", "n_downloads", "cum_stall_s", "n_abandons")
N_SCAL = len(SCAL_COLS)
N_FEAT6C = 28                      # features6(context=True): 2*8 + 5 + 7
LVL_IDX = 16                       # feats6[16] = log(lvl / 1000)
N_FOLDS = 5
SELECT_RANGE = range(8000, 10000)  # TRAIN-select: never in a bank
N_POS = 30000
TRAIN6_POSITIONS = [p for p in range(N_POS) if p not in SELECT_RANGE]
WIN_S = 240                        # train6 windows: 240 s at 1 s ticks


def repo_imports() -> None:
    """Make `abr`, forecast8 / roster8 / puffer6 / ml4 importable (as pipeline/forecast8.py does)."""
    for p in (str(PIPE), str(REPO / "abr_v2" / "src")):
        if p not in sys.path:
            sys.path.insert(0, p)


def recording_of(name: str) -> str:
    return str(name).split("#")[0]


def _h(s: str) -> int:
    return int(hashlib.sha1(s.encode()).hexdigest()[:8], 16)


def fold_of(rec: str, n_folds: int = N_FOLDS) -> int:
    """Group-k-fold id of a recording: a pure function of its name (a recording is never split across folds)."""
    return _h(rec) % n_folds


def es_holdout(rec: str, frac_den: int = 10) -> bool:
    """Early-stopping holdout membership (independent hash of the recording): 1 in `frac_den` recordings."""
    return _h("es|" + rec) % frac_den == 0


def lvl_of_feats(feats6: np.ndarray) -> np.ndarray:
    """Reference level (kbit/s) recovered from features6 (tail element log(lvl/1000))."""
    return 1000.0 * np.exp(np.asarray(feats6)[..., LVL_IDX].astype(np.float64))


def slow_of(thr: list[float] | np.ndarray) -> bool:
    """W4b on the measured goodputs seen so far (candidate15.ReplAwarePolicy._slow_of): min 4-download mean < 1500 or median < 6000 kbit/s."""
    if len(thr) == 0:
        return False
    a = np.asarray(thr, float)
    m8 = np.convolve(a, np.ones(4) / 4, "valid").min() if len(a) >= 4 else a.mean()
    return bool(m8 < 1500 or np.median(a) < 6000)


def w4b_window(cap: np.ndarray) -> bool:
    """Ground-truth stratum of a window: W4b on the first 100 s of its capacity trace (recal15/calpool.w4b)."""
    c = np.asarray(cap[:100], float)
    return bool(np.convolve(c, np.ones(8) / 8, "valid").min() < 1500 or np.median(c) < 6000)


def cum_fn(cap: np.ndarray, tick: float = 1.0):
    """C(t) = integral of the (wrapping) capacity trace from 0 to t, kbit (the idea of recal15/collect.cum_fn)."""
    bw = np.asarray(cap, float)
    cs = np.concatenate([[0.0], np.cumsum(bw * tick)])
    total, n = cs[-1], len(bw)

    def C(t):
        t = np.asarray(t, float)
        q, r = np.divmod(t, n * tick)
        i = np.minimum((r / tick).astype(int), n - 1)
        return q * total + cs[i] + bw[i] * (r - i * tick)
    return C


def targets(cap: np.ndarray, t0: np.ndarray, lvl: np.ndarray, tick: float = 1.0) -> tuple[np.ndarray, np.ndarray]:
    """(y, valid): y[n, j] = log(max(mean capacity over [t0, t0 + GRID[j]], 1) / lvl) (the trace wraps, as the simulator's
    REAL_TIME_PLAYBACK does and as recal15/collect.py does); valid[n, j] = the interval lies inside the window (no wrap)."""
    C = cum_fn(cap, tick)
    t0 = np.asarray(t0, float)[:, None]
    R = (C(t0 + GRID[None, :]) - C(t0)) / GRID[None, :]
    y = np.log(np.maximum(R, 1.0) / np.asarray(lvl, float)[:, None])
    return y.astype(np.float32), (t0 + GRID[None, :] <= len(cap) * tick + 1e-9)


def seq_inputs(tok: np.ndarray, n_valid: np.ndarray, lvl: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Derived per-download model inputs.  tok (B, L, N_TOK) raw (front zero-padded, newest last), n_valid (B,), lvl (B,) kbit/s.
    -> x (B, L, 9), mask (B, L) bool (True = real download).
    x: log size (Mbit), log dl_s, rtt/100, log transfer goodput / lvl (clipped +-6; goodput as features6.transfer_goodputs),
       log(transfer time), buffer_after/30, aband, rung/5, log1p(idle_before_s).  Padded steps are zero."""
    tok = np.asarray(tok, np.float64)
    L = tok.shape[1]
    mask = np.arange(L)[None, :] >= (L - np.asarray(n_valid)[:, None])
    size, dl, rtt, buf, ab, rung, idle = (tok[..., i] for i in range(N_TOK))
    transfer = np.maximum(np.maximum(dl - rtt / 1000.0, 0.5 * dl), 1e-3)
    gp = size / transfer
    lvl = np.asarray(lvl, np.float64)[:, None]
    x = np.stack([np.log(np.maximum(size, 1.0) / 1000.0), np.log(np.maximum(dl, 1e-3)), rtt / 100.0,
                  np.clip(np.log(np.maximum(gp, 1.0) / lvl), -6, 6), np.log(transfer), buf / 30.0, ab, rung / 5.0,
                  np.log1p(np.maximum(idle, 0.0))], axis=-1)
    x = np.where(mask[..., None], x, 0.0)
    return x.astype(np.float32), mask
