"""R14 X1: sharded copy of recal15/collect.py (W3) for (A) the ensemble rq refit and (B) the Fugu-parity information gate.  Development only.
run_window is collect.run_window with two read-only additions (decisions untouched): the forecaster input feats of the decision, and Fugu's SimTCP readings.
Same windows (recal15/lists/cal_train6.json: train6 positions only, no SEL/CONF/reserve recording), same anchor (c0.4_gnone_q0, seed = pos % 5), same columns, plus
  feats (n, 28)  features6(context=True) given to the forecaster at this decision
  tcp   (n, 3)   what SimTCP (abr/policy/fugu13.py:129-139) would hand Fugu for the chunk about to be chosen: trace capacity at t_dec - 1 ms (kbit/s),
                 trace RTT at the send time t_dec + wait (ms), min trace RTT over every second up to the send time (ms); t_dec = end of the last download.
  python3 -I collect_x1.py OUT_PREFIX --shard K/N [--lv JSON]  -> OUT_PREFIX.sKofN.npz ;  python3 -I collect_x1.py OUT_PREFIX --merge N -> OUT_PREFIX.npz"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

W3 = Path(__file__).resolve().parents[1] / "w3"
sys.path.insert(0, str(W3 / "cand15"))
sys.path.insert(0, str(W3 / "recal15"))
import collect as CO  # noqa: E402
import screen as S  # noqa: E402
import run15 as R  # noqa: E402
import rq  # noqa: E402
import os  # noqa: E402
N4 = bool(os.environ.get("X1_N4"))                     # N4 pre-filter: also record the 8 intra-download progress inputs (x1/n4feat.py)
N4SERVE = bool(os.environ.get("X1_N4SERVE"))           # N4 model: 36-input forecasters (R15_FC_DIR) get the inputs from the session's requests
if N4 or N4SERVE:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import n4feat  # noqa: E402

LIST = W3 / "recal15" / "lists" / "cal_train6.json"


def run_window(tr, seed, lv):
    import abr.eval.simulator as SIM
    import abr.policy.rcabr9 as R9
    import ladder14 as L
    from abr.eval.simulator import _download
    c = R.cand15(seed, lv)
    pol, inner = c.policy, c.policy.inner
    recs = []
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
        recs[-1]["feats"] = np.asarray(feats, np.float32).copy()
        if N4:
            recs[-1]["n4"] = n4feat.n4(n4feat._REC["recs"], C4, recs[-1]["lvl"])
        return t

    def scores(state):
        buf, last = float(state.buffer_s), int(state.last_rung)
        thr = list(pol._thr) + [float(state.throughput_kbps)]
        recs.append({"t_top": last_t[0], "wait": max(0.0, buf - L.target_s(last, pol.n_rungs)) if state.playing else 0.0, "buf": buf, "playing": bool(state.playing),
                     "slow": int(pol._slow_of(thr)), "rtt": float(state.rtt_ms) / 1000.0,
                     "dl": float(state.download_history_s[-1]) if state.download_history_s else 0.0})
        return sc0(state)
    C4 = n4feat.cum(tr) if N4 else None
    SIM._sample_at, R9.features6, inner._fc, inner.scores = sample_at, features6, fc, scores
    try:
        R.ml_session(tr, seed, lv)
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
    C = CO.cum_fn(tr)
    bw = np.array([s.bandwidth_kbps for s in tr.samples], float)
    rt = np.array([s.rtt_ms for s in tr.samples], float)
    nT = len(bw)
    out, seen = [], []
    for r, lg in zip(recs, log):
        t0 = r["t_top"] + r["wait"]
        R_real = (C(t0 + rq.GRID) - C(t0)) / rq.GRID
        size = pol.size_at(lg["rung"], lg["k"])
        dl = _download(tr, t0, size, r["rtt"])[0]
        tcp = (bw[int(max(0.0, r["t_top"] - 1e-3)) % nT], rt[int(t0) % nT], float(rt[:min(nT, int(t0) + 1)].min()))
        w_ = max(1e-6, min(r["rtt"], r["dl"] - r["rtt"])) if r["dl"] > 0 else 1.0     # R1: last min(RTT, transfer) of the previous download
        seen.append(r["rtt"])
        r1 = ((C(r["t_top"]) - C(r["t_top"] - w_)) / w_, r["rtt"] * 1000.0, min(seen) * 1000.0, r["dl"])
        out.append(dict(table=r["table"], lvl=r["lvl"], t0=t0, R=R_real, slow=r["slow"], k=lg["k"], buf=r["buf"], rung=lg["rung"],
                        rate_next=size / max(dl - r["rtt"], 1e-3), feats=r["feats"], tcp=tcp, t_top=r["t_top"], r1=r1,
                        n4=r.get("n4", [0.0] * 8)))
    return out


KEYS = ("table", "lvl", "t0", "R", "slow", "k", "buf", "rung", "rate_next", "feats", "tcp", "t_top", "r1", "n4")
DT = {"table": np.float32, "R": np.float32, "slow": np.int8, "k": np.int16, "buf": np.float32, "rung": np.int8, "rate_next": np.float32, "feats": np.float32}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--lv", default=None)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--merge", type=int, default=None)
    ap.add_argument("--list", default=str(LIST))
    a = ap.parse_args()
    if a.merge:
        zs = [dict(np.load(f"{a.out}.s{k}of{a.merge}.npz")) for k in range(a.merge)]
        np.savez_compressed(f"{a.out}.npz", **{c: np.concatenate([z[c] for z in zs]) for c in zs[0]})
        print("merged", sum(len(z["win"]) for z in zs))
        return
    k, n = map(int, a.shard.split("/"))
    lv = json.loads(a.lv) if a.lv else CO.ANCHOR
    S.LIST = Path(a.list)
    wins = [w for w in json.loads(S.LIST.read_text())["windows"] if w["i"] % n == k][:a.limit]
    R.init()
    if N4 or N4SERVE:
        n4feat.install_tap()
    if N4SERVE:
        n4feat.install_forecaster()
    if os.environ.get("X1_EXT"):                           # R15: extended train6 (train6 lc-zeroed + train15x), sha-checked; same Trace construction as screen.loader
        import hashlib
        from abr.data.traces import Trace, TraceSample
        f = Path(os.environ["X1_EXT"])
        assert hashlib.sha256(f.read_bytes()).hexdigest().startswith("c34505cd0393ea16"), "extended train6 differs from W3's EXT_SHA"
        ze = dict(np.load(f))

        def mk(s_, p_):
            assert s_ == "train6"
            return Trace(name=str(ze["names"][p_]), seed=0, samples=tuple(TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0,
                         jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0) for b, r in zip(ze["cap"][p_], ze["rtt"][p_])))
    else:
        mk = S.loader()
    cols = {c: [] for c in KEYS + ("win", "stratum", "rec")}
    t_start = time.time()
    for j, w in enumerate(wins):
        tr = mk(w["set"], w["pos"])
        assert tr.name == w["name"]
        for r in run_window(tr, w["seed"], lv):
            for c in KEYS:
                cols[c].append(r[c])
            cols["win"].append(w["i"])
            cols["stratum"].append(1 if w["stratum"] == "slow" else 0)
            cols["rec"].append(w.get("rec", w["name"].split("#")[0]))
        if j % 50 == 0:
            print(j, len(wins), f"{time.time() - t_start:.0f}s", len(cols["win"]), flush=True)
    np.savez_compressed(f"{a.out}.s{k}of{n}.npz", **{c: np.asarray(v, DT.get(c)) for c, v in cols.items()})
    print("done", len(wins), "windows", len(cols["win"]), "decisions", f"{time.time() - t_start:.0f}s", flush=True)


if __name__ == "__main__":
    main()
