"""Collect forecaster quantile tables vs realised capacity along the ML's own sim15 sessions (anchor c0.4_gnone_q0).  Development only.

For every playing decision of every window of LIST: the planner's sorted table (15 quantile rows x 12 horizons, log relative capacity), its level, the
decision origin t0 on the trace (decision clock + the real-time wait down to the buffer target: where the planner puts t0), the realised mean trace
capacity over [t0, t0 + GRID[j]] for each horizon j, the online slow flag (W4b on the goodputs measured so far incl. the last download), and the realised
delivered rate of the next segment at the chosen rung (size / (download time - rtt) from t0, i.e. what step_rates[:, 0] predicts).
  python3 -I collect.py LIST.json OUT.npz [--limit N] [--lv '{...}']
Read-only taps (inner._fc, inner.scores instance attributes, simulator._sample_at, rcabr9.features6): decisions are untouched; restored afterwards.
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path.insert(0, str(W3 / "cand15"))
sys.path.insert(0, str(HERE))
import screen as S  # noqa: E402
import run15 as R  # noqa: E402
import rq  # noqa: E402

ANCHOR = {"repl_scale": 0.4, "repl_guard": None, "qc_s": 0.0}


def cum_fn(trace):
    bw = np.array([s.bandwidth_kbps for s in trace.samples], float)
    tick = float(trace.tick_s)
    cs = np.concatenate([[0.0], np.cumsum(bw * tick)])
    total, n = cs[-1], len(bw)

    def C(t):
        t = np.asarray(t, float)
        q, r = np.divmod(t, n * tick)
        i = np.minimum((r / tick).astype(int), n - 1)
        return q * total + cs[i] + bw[i] * (r - i * tick)
    return C


def run_window(tr, seed, lv):
    import abr.eval.simulator as SIM
    import abr.policy.rcabr9 as R9
    import ladder14 as L
    from abr.eval.simulator import _download
    c = R.cand15(seed, lv)
    pol, inner = c.policy, c.policy.inner
    recs: list[dict] = []
    last_t = [0.0]
    orig = {"sample_at": SIM._sample_at, "features6": R9.features6}
    inst_fc, inst_scores = inner.__dict__.get("_fc"), inner.__dict__.get("scores")
    fc0, sc0 = inner._fc, inner.scores

    def sample_at(trace, t):
        last_t[0] = t
        return orig["sample_at"](trace, t)

    def features6(*a, **k):
        f, lvl = orig["features6"](*a, **k)
        recs[-1]["lvl"] = float(lvl)
        return f, lvl

    def fc(feats):
        t = fc0(feats)
        recs[-1]["table"] = np.sort(np.asarray(t, float), axis=0)
        return t

    def scores(state):
        buf, last = float(state.buffer_s), int(state.last_rung)
        thr = list(pol._thr) + [float(state.throughput_kbps)]
        recs.append({"t_top": last_t[0], "wait": max(0.0, buf - L.target_s(last, pol.n_rungs)) if state.playing else 0.0, "buf": buf, "playing": bool(state.playing),
                     "slow": int(pol._slow_of(thr)), "size0": [float(x) for x in state.sizes_ahead_kbit[0]], "rtt": float(state.rtt_ms) / 1000.0})
        return sc0(state)
    SIM._sample_at, R9.features6, inner._fc, inner.scores = sample_at, features6, fc, scores
    try:
        s = R.ml_session(tr, seed, lv)
    finally:
        SIM._sample_at, R9.features6 = orig["sample_at"], orig["features6"]
        if inst_fc is None:
            inner.__dict__.pop("_fc", None)
        else:
            inner._fc = inst_fc
        if inst_scores is None:
            inner.__dict__.pop("scores", None)
        else:
            inner.scores = inst_scores
    log = pol.log
    recs = [r for r in recs if "table" in r]
    assert len(recs) == len(log), (len(recs), len(log))
    C = cum_fn(tr)
    out = []
    for r, lg in zip(recs, log):
        t0 = r["t_top"] + r["wait"]
        R_real = (C(t0 + rq.GRID) - C(t0)) / rq.GRID
        size = pol.size_at(lg["rung"], lg["k"])             # real size (the anchor augments row 0 of the state it gives the planner)
        dl = _download(tr, t0, size, r["rtt"])[0]
        out.append(dict(table=r["table"], lvl=r["lvl"], t0=t0, R=R_real, slow=r["slow"], k=lg["k"], buf=r["buf"], rung=lg["rung"],
                        rate_next=size / max(dl - r["rtt"], 1e-3)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("list")
    ap.add_argument("out")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--lv", default=None)
    a = ap.parse_args()
    lv = json.loads(a.lv) if a.lv else ANCHOR
    S.LIST = Path(a.list)
    wins = json.loads(S.LIST.read_text())["windows"]
    if a.limit:
        wins = wins[:a.limit]
    R.init()
    mk = S.loader()
    cols: dict[str, list] = {k: [] for k in ("table", "lvl", "t0", "R", "slow", "k", "buf", "rung", "rate_next", "win", "stratum", "rec")}
    t_start = time.time()
    for n, w in enumerate(wins):
        tr = mk(w["set"], w["pos"])
        assert tr.name == w["name"]
        rows = run_window(tr, w["seed"], lv)
        for r in rows:
            for k in ("table", "lvl", "t0", "R", "slow", "k", "buf", "rung", "rate_next"):
                cols[k].append(r[k])
            cols["win"].append(w["i"])
            cols["stratum"].append(1 if w["stratum"] == "slow" else 0)
            cols["rec"].append(w.get("rec", w["name"].split("#")[0]))
        if n % 100 == 0:
            print(n, len(wins), f"{time.time() - t_start:.0f}s", len(cols["win"]), flush=True)
    np.savez_compressed(a.out, table=np.asarray(cols["table"], np.float32), lvl=np.asarray(cols["lvl"]), t0=np.asarray(cols["t0"]), R=np.asarray(cols["R"], np.float32),
                        slow=np.asarray(cols["slow"], np.int8), k=np.asarray(cols["k"], np.int16), buf=np.asarray(cols["buf"], np.float32), rung=np.asarray(cols["rung"], np.int8),
                        rate_next=np.asarray(cols["rate_next"], np.float32), win=np.asarray(cols["win"], np.int32), stratum=np.asarray(cols["stratum"], np.int8),
                        rec=np.asarray(cols["rec"]))
    print("done", len(wins), "windows", len(cols["win"]), "decisions", f"{time.time() - t_start:.0f}s")


if __name__ == "__main__":
    main()
