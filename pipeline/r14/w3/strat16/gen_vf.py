"""strat16 value-function data generator.  Sharded (--shard K/N: chunks with chunk_index % N == K), resumable (a finished chunk file is skipped), compact.
  python3 -I gen_vf.py --n 300 --group r0 --out /home/user/vf15_data/pilot --eps 0,0.25 --shard 0/1 [--chunk 10] [--lam 40]

Windows: imit15/lists/train_windows.json (train6 positions 0-7999 and 10000-29999, recordings of sel / conf / reserve_fresh excluded; built by imit15/make_windows.py),
group --group, the first n/2 slow + n/2 normal in list order.  Behaviour policy: srch H6 beam4 cvar P05_P20_P50 + rq (the 'srch b4 + rq' cell), played in sim15 physics
(cand15 screen options).  Episode e of a window uses exploration probability eps[e]: at a decision, with probability eps the rung is drawn from softmax(J_comb / T),
T = 15 VMAF points, instead of the argmax (the candidate's own bookkeeping sees the executed rung, as the search is stateless apart from it).
Per decision k = 1..49: the imit15 feature vector (float16 exact: feat.build rounds to float16), the decider-observable features only.  Per session: the realised per-segment
VMAF of the FINAL rung and the stall charged to each segment (the reward r_j = vmaf_j - lam * stall_j is formed at training time, any lam).
One npz per chunk (float16 X (n,155), int index arrays, float32 rewards): ~0.3 MB per 10 windows x 2 episodes.  Output directory is outside the repo."""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(HERE), str(W3 / "imit15"), str(W3 / "cand15"), str(W3 / "oracle15"), str(W3 / "search15")]
import run15 as R  # noqa: E402
import feat as FT  # noqa: E402
import label as LB  # noqa: E402  (loader of train6 windows)

LIST = W3 / "imit15" / "lists" / "train_windows.json"
BEHAVIOUR = {"rq": 1, "srch": 1, "srch_lam": 40, "srch_H": 6, "srch_beam": 4, "srch_q": "P05_P20_P50", "srch_risk": "cvar"}
TEMP = 15.0


class Tap:
    """Policy wrapper: runs the candidate's own policy, then records imit15's feature vector of the decision (k = 1..49)."""

    def __init__(self, cand):
        self.cand, self.pol = cand, cand.policy
        self.core = FT.Core(cand.first_rung())
        self.X = []
        self.name = self.pol.name if hasattr(self.pol, "name") else "tap"

    def reset(self):
        self.pol.reset()
        self.core.reset()
        self.k = 0
        self.X = []

    def decide(self, state):
        self.k += 1
        r = self.pol.decide(state)
        # the candidate has observed the download (History.observe) inside decide: tap the forecaster table without observing again
        x = self.core.decision(self.pol.inner, state, self.k, False)
        self.core.commit(r)
        self.X.append(x)
        return r


def explorer(cand, eps: float, rng):
    sr = cand.policy._srch
    if not hasattr(sr, "_orig_choose"):
        sr._orig_choose = sr.choose
    orig = sr._orig_choose

    def choose(traces, S):
        r = orig(traces, S)
        if eps > 0 and rng.random() < eps:
            c = np.asarray(sr.last["comb"], float)
            p = np.exp((c - c.max()) / TEMP)
            p /= p.sum()
            r = int(rng.choice(len(c), p=p))
            sr.last["rung"] = r
        return r
    sr.choose = choose


def play(cand, tr, eps, seed):
    explorer(cand, eps, np.random.default_rng(seed))
    tap = Tap(cand)
    s = R.sim15.run_session15(tap, cand.fetch_rule, tr, cand.first_rung(), False, R.SCREEN_OPTS)
    import ladder14 as L
    rg = [int(x) for x in s.rungs]
    vm = np.array([L.VMAF[r][j % len(L.VMAF[r])] for j, r in enumerate(rg)], np.float32)
    st = np.array([float(x) for x in s.rebuffer_s], np.float32)
    X = np.asarray(tap.X, np.float16)
    assert len(X) == len(rg) - 1 == 49, (len(X), len(rg))
    return X, vm, st, s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=300)
    ap.add_argument("--group", default="r0")
    ap.add_argument("--out", required=True)
    ap.add_argument("--eps", default="0,0.25")
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--chunk", type=int, default=10)
    ap.add_argument("--limit", type=int, default=None, help="stop after this many NEW chunks")
    a = ap.parse_args()
    k_, n_ = map(int, a.shard.split("/"))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    eps = [float(x) for x in a.eps.split(",")]
    allw = [w for w in json.loads(LIST.read_text())["windows"] if w["grp"] == a.group]
    wins = [w for st in ("slow", "normal") for w in [x for x in allw if x["stratum"] == st][: a.n // 2]]
    chunks = [wins[i:i + a.chunk] for i in range(0, len(wins), a.chunk)]
    R.init()
    mk = LB.loader()
    newc = 0
    for ci, ws in enumerate(chunks):
        if ci % n_ != k_:
            continue
        f = out / f"c{ci:04d}.npz"
        if f.exists():
            continue
        if a.limit is not None and newc >= a.limit:
            break
        newc += 1
        t0 = time.perf_counter()
        Xs, S_vm, S_st, S_win, S_ep, S_rec, dX_s, dX_k = [], [], [], [], [], [], [], []
        for w in ws:
            tr = mk(w["pos"])
            assert tr.name == w["name"]
            cand = R.C15.build15(f"ml_s{w['seed']}", {**BEHAVIOUR, "srch_lam": BEHAVIOUR["srch_lam"]})
            for e, ep in enumerate(eps):
                X, vm, st, _ = play(cand, tr, ep, 1000 * w["i"] + e)
                si = len(S_vm)
                S_vm.append(vm); S_st.append(st); S_win.append(w["i"]); S_ep.append(e); S_rec.append(w["rec"])
                Xs.append(X); dX_s.append(np.full(len(X), si, np.int32)); dX_k.append(np.arange(1, len(X) + 1, dtype=np.int8))
        tmp = out / f"c{ci:04d}.tmp.npz"
        np.savez_compressed(tmp, X=np.concatenate(Xs), sess=np.concatenate(dX_s), k=np.concatenate(dX_k), vmaf=np.stack(S_vm), stall=np.stack(S_st),
                            win=np.array(S_win, np.int32), ep=np.array(S_ep, np.int8), rec=np.array(S_rec), eps=np.array(eps, np.float32))
        tmp.rename(f)
        print(time.strftime("%H:%M:%S"), f"chunk {ci}/{len(chunks)} {len(ws)} windows x {len(eps)} episodes {time.perf_counter() - t0:.1f}s", flush=True)
    print("DONE", a.shard, flush=True)


if __name__ == "__main__":
    main()
