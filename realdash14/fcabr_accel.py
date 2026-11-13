"""R20 decision-latency fix (pilot 2 S5; DECISIONS 2026-11-13 07:56 item 1): a compiled, bit-identical implementation of
``fcabr.batch_search._transfer`` (the request-duration kernel of the planner's batch search, about 40 % of a decision), installed at run
time by the decision service when RD14_FCABR_ACCEL=1, for EVERY ML arm alike (R19n, R20b, R15 use the same batch search).

Why bit-identical: ``_transfer`` is elementwise. For each element the numpy code performs a fixed sequence of IEEE-754 double operations
(add, subtract, multiply, divide, floor, compare, max) whose result does not depend on how the elements are batched; ``np.subtract.accumulate``
over a chunk of ticks is the sequential subtraction ``rem -= capacity`` tick by tick. This kernel performs exactly the same operations, in
the same order, one element at a time, compiled by numba in nopython mode with ``fastmath=False`` (no reassociation, no contraction to FMA)
and ``error_model='numpy'`` (IEEE results for division by zero, as numpy). Elements that stop are not evaluated further (numpy evaluates
the remaining ticks of a chunk and discards them; discarded values never reach the output).

The frozen fcabr tree is NOT modified (its files and tree hashes are unchanged and still verified); only the module attribute
``fcabr.batch_search._transfer`` is replaced in the decision service process, so ``_request`` calls the compiled kernel.
Proof of identity: realdash14/tests/test_fcabr_accel.py (random and adversarial inputs, bitwise equal outputs) and the decision replays in
pipeline/r20/selfcheck/LATENCY.md (every ML arm, logged browser states, every rung identical with and without the kernel).
    import fcabr_accel; fcabr_accel.install()      # after fcabr is importable; compiles once (about 1-2 s) before any session
"""
from __future__ import annotations

import hashlib
from pathlib import Path

import numpy as np

CHUNK = 16
_ORIG = None


def _build():
    import numba

    @numba.njit(cache=False, fastmath=False, error_model="numpy", nogil=True)
    def kernel(kbps, pidx, t0, size, rtt_s, capped_end, max_dl):
        n = t0.shape[0]
        n_ticks = kbps.shape[1]
        out = np.empty(n, dtype=np.float64)
        for e in range(n):
            p = pidx[e]
            a0 = t0[e]
            t = a0 + rtt_s
            rem = size[e]
            # first, possibly partial, tick
            i = np.floor(t)
            tick_end = i + 1.0
            bw = kbps[p, np.int64(i) % n_ticks]
            dt = tick_end - t
            if not (dt >= 1e-6):                      # np.maximum(1e-6, x): x if x > 1e-6 else 1e-6, NaN propagates
                dt = 1e-6 if not np.isnan(dt) else dt
            bdt = bw * dt
            fin = bdt >= rem
            if fin:
                t_new = t + rem / bw
                rem = 0.0
            else:
                t_new = tick_end
                rem = rem - bdt
            capped = t_new - a0 > max_dl
            if fin or capped or rem <= 1e-9:
                t_end, c_end = t_new, capped
            else:
                t_act = t_new
                rem_act = rem
                done = False
                while not done:
                    ti = np.int64(t_act)
                    before = rem_act
                    for j in range(CHUNK):
                        c = kbps[p, (ti + j) % n_ticks]
                        start = t_act + np.float64(j)
                        fin_j = c >= before
                        if fin_j:
                            t_after = start + before / c
                        else:
                            t_after = start + 1.0
                        cap_j = t_after - a0 > max_dl
                        empty_j = before <= 1e-9
                        if fin_j or cap_j or empty_j:
                            if empty_j:
                                t_end, c_end = start, False
                            else:
                                t_end, c_end = t_after, cap_j
                            done = True
                            break
                        before = before - c
                    if not done:
                        t_act = t_act + np.float64(CHUNK)
                        rem_act = before
            if capped_end and c_end:
                out[e] = (a0 + max_dl) - a0
            else:
                out[e] = t_end - a0
        return out

    return kernel


_KERNEL = None


def transfer(kbps, pidx, t0, size, rtt_s, capped_end):
    """Drop-in replacement of fcabr.batch_search._transfer (same signature, same result, bit for bit)."""
    from fcabr.ttp import MAX_DOWNLOAD_S
    return _KERNEL(np.ascontiguousarray(kbps, dtype=np.float64), np.ascontiguousarray(pidx, dtype=np.int64),
                   np.ascontiguousarray(t0, dtype=np.float64), np.ascontiguousarray(size, dtype=np.float64), float(rtt_s), bool(capped_end),
                   float(MAX_DOWNLOAD_S))


def install() -> dict:
    """Compile the kernel, check it against the original on a fixed random batch, and replace fcabr.batch_search._transfer."""
    global _KERNEL, _ORIG
    import fcabr.batch_search as bs
    if _ORIG is None:
        _ORIG = bs._transfer
    if _KERNEL is None:
        _KERNEL = _build()
    rng = np.random.default_rng(20)
    kb = rng.uniform(50.0, 9000.0, size=(4, 240))
    kb[1, 10:200] = rng.uniform(1e-6, 30.0, size=190)                     # outage-like path: long transfers through many chunks
    for capped_end in (True, False):
        pid = rng.integers(0, 4, size=2000)
        t0 = rng.uniform(0.0, 300.0, size=2000)
        sz = rng.uniform(10.0, 50000.0, size=2000)
        a, b = _ORIG(kb, pid, t0, sz, 0.04, capped_end), transfer(kb, pid, t0, sz, 0.04, capped_end)
        if not np.array_equal(a.view(np.int64), b.view(np.int64)):
            raise RuntimeError("fcabr_accel: compiled transfer differs from fcabr.batch_search._transfer; not installed")
    bs._transfer = transfer
    import numba
    return {"fcabr_accel": True, "module_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), "numba": numba.__version__}


def uninstall() -> None:
    import fcabr.batch_search as bs
    if _ORIG is not None:
        bs._transfer = _ORIG
