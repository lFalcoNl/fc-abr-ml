"""R19 binding bar (R19_PREREG.md §3): the ONE place the bar logic lives; imported by realdash14/r19_verdict.py (browser) and
pipeline/r14/w3/r19/score_r19_sim.py (simulator).  Its sha256 is pinned in the freeze entry.

Bar of a run (DECISIONS 2026-11-08 10:40 / 10:55 / 13:50) = PRIMARIES AND NON-INFERIORITY:
  1. primaries: all 10 analysis14 primary cells Holm-rejected (analysis14's primary_all_rejected) AND the per-test z >= zbar on every one
     (browser 2.81, simulator 4.0).  analysis14's gate_holds / secondary_ok are NOT part of the bar (10:55: the NI bar replaces the 80-cell rule);
     they are reported by the callers as information.
  2. NI: 12 cells = 4 comparators x {startup_time_s <= 0.25 s worse, stall_count <= 0.05 worse, vmaf_p5 <= 1.0 worse}, pooled over strata.  ML advantage
     d (positive = ML better); one-sided 95%: the 0.05-quantile of the recording-clustered bootstrap distribution of mean(d) must exceed -margin; the
     decision uses Holm over the 12 at ALPHA of p = (1 + #{bootstrap mean + margin <= 0}) / (B + 1).
`ni_bar` is a port of claude/r19-sim pipeline/r19/score_r19.py ni_bar (same arithmetic; the dev scoring of NI_BAR.md used it).
"""
from __future__ import annotations

import numpy as np

ALPHA = 0.05
ZBAR = {"browser": 2.81, "simulator": 4.0}
NI_MARGINS = {"startup_time_s": 0.25, "stall_count": 0.05, "vmaf_p5": 1.0}
NI_COMPS = (("dashjs_throughput", "dashjs_throughput"), ("dashjs_bola", "dashjs_bola"), ("robustmpc", "released_robustmpc"), ("fugu", "released_fugu"))
N_PRIMARY, N_NI = 10, 12


def vec(A, rows, ids, m):
    """Per-window metric m of rows[i]["m"] as a float vector (NaN where missing)."""
    return np.array([np.nan if (x := A._metric(rows[i]["m"], m)) is None else x for i in ids], dtype=float)


class NIIncomplete(ValueError):
    """A non-inferiority input vector is missing or non-finite on a window of `ids` (M4): the NI bar is REFUSED, never passed."""


def assert_complete(v, ids, what: str) -> None:
    """M4: the vector must be finite on every window of `ids` (n_valid == len(ids))."""
    n_valid = int(np.isfinite(v).sum())
    if len(v) != len(ids) or n_valid != len(ids):
        raise NIIncomplete(f"{what}: {n_valid} finite values for {len(ids)} windows (missing or non-finite metric)")


def ni_bar(A, ml, comps, ids, boot, alpha: float = ALPHA) -> dict:
    """12 non-inferiority cells.  ml: {i: {"m": score}}; comps: {analysis-name: {i: {"m": score}}} keyed dashjs_throughput / dashjs_bola /
    released_robustmpc / released_fugu; boot: analysis14.Boot over the recordings of `ids`.  Returns {"cells", "all_noninferior_holm", "all_noninferior_95"}."""
    cells, diffs = [], []
    if not len(ids):
        raise NIIncomplete("ni_bar: no windows")
    for cname, key in NI_COMPS:
        for m, mg in NI_MARGINS.items():
            vm, vc = vec(A, ml, ids, m), vec(A, comps[key], ids, m)
            assert_complete(vm, ids, f"ML {m}")                  # M4: a missing metric must never pass as an all-zero bootstrap
            assert_complete(vc, ids, f"{cname} {m}")
            diffs.append(A.advantage(vm, vc, m))
            cells.append((cname, m, mg))
    out = []
    for (c, m, mg), d, bm in zip(cells, diffs, boot.means_many(diffs)):
        lo = float(np.quantile(bm, 0.05))
        out.append({"comparator": c, "metric": m, "margin": mg, "advantage": float(d.mean()), "lower95_onesided": lo, "headroom": lo + mg,
                    "p_inferior": (1 + int(np.sum(bm + mg <= 0.0))) / (len(bm) + 1)})
    adj, _ = A.holm([o["p_inferior"] for o in out], alpha)
    for o, a in zip(out, adj):
        o["p_holm"], o["noninferior_holm"], o["noninferior_95"] = a, bool(a <= alpha), bool(o["lower95_onesided"] > -o["margin"])
    return {"cells": out, "all_noninferior_holm": len(out) == N_NI and all(o["noninferior_holm"] for o in out),
            "all_noninferior_95": all(o["noninferior_95"] for o in out)}


def primaries_ok(primary_all_rejected, primary_z: dict, zbar: float) -> tuple[bool, dict]:
    """(pass, detail): exactly 10 cells, every z present and >= zbar, and analysis14's primary_all_rejected true."""
    ok_z = len(primary_z) == N_PRIMARY and all(v is not None and v >= zbar for v in primary_z.values())
    return bool(primary_all_rejected) and ok_z, {"n_cells": len(primary_z), "primary_all_rejected": bool(primary_all_rejected), "all_z_ge_bar": ok_z, "zbar": zbar,
                                              "min_z": min((v for v in primary_z.values() if v is not None), default=None),
                                              "cells_below_bar": sorted(k for k, v in primary_z.items() if v is None or v < zbar)}


def run_bar(kind: str, primary_all_rejected, primary_z: dict, ni: dict) -> dict:
    """The binding bar of one run (kind = browser | simulator) from analysis14's primary output and `ni_bar`'s output."""
    p_ok, p_detail = primaries_ok(primary_all_rejected, primary_z, ZBAR[kind])
    n_ok = bool(ni["all_noninferior_holm"])
    return {"kind": kind, "primaries_pass": p_ok, "primaries": p_detail, "ni_pass": n_ok,
            "ni_cells_failed": sorted(f"{o['comparator']}:{o['metric']}" for o in ni["cells"] if not o["noninferior_holm"]), "bar_pass": p_ok and n_ok}


def ni_power(se: float, margin: float, effects, zcrit: float = 1.6449) -> dict | None:
    """Power of one NI cell tested last in the Holm order (alpha 0.05, one-sided): Phi((a + margin)/se - zcrit) at the pre-named true advantages a.  No observed-effect power."""
    import math
    if not se or se <= 0:
        return None
    Phi = lambda x: 0.5 * math.erfc(-x / math.sqrt(2.0))  # noqa: E731
    return {f"effect_{a:+g}": float(Phi((a + margin) / se - zcrit)) for a in effects}
