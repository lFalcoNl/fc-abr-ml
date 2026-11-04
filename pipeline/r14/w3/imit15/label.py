"""imit15 labeller.  Sharded (--shard K/N: windows with i % N == K), append-only, resumable (a finished (window, lambda) is skipped).
  python3 -I label.py oracle --lams 40,80 --beam 4 --shard K/N [--group G] [--limit M]      round 0: the states visited by oracle B itself
  python3 -I label.py learner --model M.npz --lam 40 --round R --shard K/N [--group G]        DAgger: the learner plays, oracle B relabels its states
rows: imit15/data/<tag>.sKofN.jsonl, one line per (window, lambda): {i, rec, stratum, lam, mode, n, X: b64 float16 (n, D), J: b64 float32 (n, 8) oracle objective of
every first rung, y: [oracle rung], a: [rung played in the session], ...}.  Decisions k = 1..49 (k = 0, the frozen first rung, is not labelled).
Sim: sim15 physics via sim_b (replacement ON, abandon block ON, qc 0.36, A1 fetch rule wrapped by physics v5: the oracle's world) and, to obtain the genuine
decider State objects (features), the very same session replayed through sim15._simulate15 with a scripted / learner policy and the same fetch rule.
"""
from __future__ import annotations

import argparse
import base64
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(HERE), str(W3 / "cand15"), str(W3 / "oracle15"), str(W3 / "search15")]
import run15 as R  # noqa: E402
import sim_b as B  # noqa: E402
import search_b as SB  # noqa: E402
import feat as FT  # noqa: E402

import os
DATA = Path(os.environ.get("IMIT15_DATA", "/home/user/imit15_data"))      # outside the repo (disk is tight; labels are not committed)
LIST = HERE / "lists" / "train_windows.json"
TRAIN6 = Path("/home/user/fc-abr/datasets/puffer/windows6_train6.npz")


def b64(a: np.ndarray) -> str:
    return base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()


def unb64(s: str, dt, shape):
    return np.frombuffer(base64.b64decode(s), dtype=dt).reshape(shape)


def loader():
    """train6 window -> Trace (same construction as cand15/screen.loader)."""
    import hashlib
    from abr.data.traces import Trace, TraceSample
    assert hashlib.sha256(TRAIN6.read_bytes()).hexdigest() == "491a57ff43329fa4b16e09dad32d598bff223b12155609b79f8294eadd594499"
    z = dict(np.load(TRAIN6))

    def mk(p):
        return Trace(name=str(z["names"][p]), seed=0, samples=tuple(
            TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0)
            for b, r in zip(z["cap"][p], z["rtt"][p])))
    return mk


class Scripted:
    """Replays given rungs through the genuine loop and records the decider's feature vector at every decision k >= 1 (the learner variant picks the rung
    from a net).  ``cand`` = candidate15 of the window's ML seed (its inner policy supplies the forecaster)."""
    name = "imit_collect"

    def __init__(self, cand, rungs=None, net=None):
        self.cand, self.rungs, self.net = cand, rungs, net
        self.inner = cand.policy.inner
        self.core = FT.Core(cand.first_rung())
        self.X, self.chosen = [], []

    def reset(self):
        self.inner.reset()
        self.core.reset()
        self.k = 0
        self.X, self.chosen = [], []

    def decide(self, state):
        self.k += 1
        x = self.core.decision(self.inner, state, self.k, True)
        if self.net is not None:
            r = int(np.argmax(self.net.logits(x)))
        else:
            r = int(self.rungs[self.k])
        self.core.commit(r)
        self.X.append(x)
        self.chosen.append(r)
        return r


class OValues(SB.Searcher):
    """oracle B's Searcher plus ``values``: the objective J of every first rung (oracle B's decide() is the first argmax of exactly these numbers; the loop is a
    copy of search_b.Searcher.decide, kept here so that imit15 does not depend on search15, which is under development)."""

    def values(self, S, lam):
        E = self.E
        seg = E.seg
        lo = max(0, int((seg * (S.nmax + 1) - S.buf) // seg)) if S.playing else 0
        out = []
        for r in range(E.n):
            S1, i1 = self.adv(S, r)
            nodes = [(self.vsum(S1, lo) - lam * (i1.rebuf + i1.startup_inc), S1, i1.rebuf + i1.startup_inc)]
            for _ in range(self.H):
                if nodes[0][1].nmax >= E.K - 1:
                    break
                cand, seen = [], set()
                for _, Sx, stx in nodes:
                    for rr in dict.fromkeys((Sx.last, max(0, Sx.last - 1), min(E.n - 1, Sx.last + 1))):
                        S2, i2 = self.adv(Sx, rr)
                        kk = S2.key()
                        if kk in seen:
                            continue
                        seen.add(kk)
                        st2 = stx + i2.rebuf + i2.startup_inc
                        cand.append((self.vsum(S2, lo) - lam * st2, S2, st2))
                cand.sort(key=lambda x: -x[0])
                nodes = cand[: self.beam]
            out.append(nodes[0][0])
        return out


def oracle_values(E, S, sr, lam: float):
    return np.asarray(sr.values(S, lam), float)


def pick(v):
    """oracle B's rule: first rung with the maximal J, ties (1e-12) -> lower."""
    best_r, best_j = 0, -1e300
    for r, j in enumerate(np.asarray(v, float)):
        if j > best_j + 1e-12:
            best_j, best_r = float(j), r
    return best_r


def play_oracle(E, sr, lam):
    S = E.init_state()
    ch, J, Ss = [], [], []
    for k in range(E.K):
        v = oracle_values(E, S, sr, lam)
        r = pick(v)
        ch.append(r); J.append(v)
        S, _ = sr.adv(S, r)
    return ch, np.asarray(J), S


def relabel(E, sr, lam, rungs):
    """The exact sim_b state at every decision of a session that played ``rungs`` (k = 0..K-1); oracle objective of every first rung there."""
    S = E.init_state()
    J = []
    for k in range(E.K):
        J.append(oracle_values(E, S, sr, lam))
        S, _ = sr.adv(S, int(rungs[k]))
    return np.asarray(J), S


def seed_cand(seed, cache={}):
    if seed not in cache:
        cache[seed] = R.C15.build15(f"ml_s{seed}", {})
    return cache[seed]


def run_genuine(cand, tr, first, pol):
    return R.sim15.run_session15(pol, None, tr, first, False, R.SCREEN_OPTS)


def done_of(f: Path):
    d = set()
    if f.exists():
        for l in f.read_text().splitlines():
            try:
                r = json.loads(l); d.add((r["i"], r["lam"]))
            except ValueError:
                pass
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["oracle", "learner"])
    ap.add_argument("--lams", default="40,80")
    ap.add_argument("--lam", type=float, default=40)
    ap.add_argument("--beam", type=int, default=4)
    ap.add_argument("--H", type=int, default=6)
    ap.add_argument("--model", default=None)
    ap.add_argument("--round", type=int, default=0)
    ap.add_argument("--group", default="r0", help="window group (lists/train_windows.json 'grp'): r0 | d1 | d2")
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--tag", default=None)
    a = ap.parse_args()
    k_, n_ = map(int, a.shard.split("/"))
    DATA.mkdir(parents=True, exist_ok=True)
    tag = a.tag or (f"oracle_b{a.beam}_{a.group}" if a.mode == "oracle" else f"learner_r{a.round}_lam{a.lam:g}_{a.group}")
    out = DATA / f"{tag}.s{k_}of{n_}.jsonl"
    lams = [float(x) for x in a.lams.split(",")] if a.mode == "oracle" else [a.lam]
    wins = [w for w in json.loads(LIST.read_text())["windows"] if w["grp"] == a.group and w["i"] % n_ == k_]
    R.init()
    mk = loader()
    net = FT.Net(a.model) if a.mode == "learner" else None
    done = done_of(out)
    cnt = 0
    for w in wins:
        need = [l for l in lams if (w["i"], l) not in done]
        if not need:
            continue
        if a.limit is not None and cnt >= a.limit:
            break
        cnt += 1
        t0 = time.perf_counter()
        tr = mk(w["pos"])
        assert tr.name == w["name"]
        E = B.Env(tr)
        sr = OValues(E, a.H, a.beam)
        cand = seed_cand(w["seed"])
        for lam in need:
            t1 = time.perf_counter()
            if a.mode == "oracle":
                ch, J, Sf = play_oracle(E, sr, lam)
                pol = Scripted(cand, rungs=ch)
                first = ch[0]
            else:
                pol = Scripted(cand, net=net)
                first = cand.first_rung()
            s = run_genuine(cand, tr, first, pol)
            played = [first] + pol.chosen                      # k = 0..49 rungs chosen
            if a.mode == "oracle":
                assert list(s.rungs) == list(Sf.final), (w["i"], lam)
            else:
                J, Sf = relabel(E, sr, lam, played)
                assert list(s.rungs) == list(Sf.final), (w["i"], lam, "learner replay in sim_b differs")
            X = np.asarray(pol.X, np.float16)                  # decisions k = 1..49
            Jk = J[1:].astype(np.float32)
            y = [pick(v) for v in J[1:]]
            row = {"i": w["i"], "rec": w["rec"], "stratum": w["stratum"], "lam": lam, "mode": a.mode, "round": a.round, "beam": a.beam, "n": len(y),
                   "X": b64(X), "J": b64(Jk), "y": y, "a": played[1:], "secs": round(time.perf_counter() - t1, 2),
                   "nrep": int(s.sim15["redo_requests"]), "abandons": int(s.abandons)}
            with out.open("a") as fh:
                fh.write(json.dumps(row) + "\n")
        print(time.strftime("%H:%M:%S"), "window", w["i"], f"{time.perf_counter() - t0:.1f}s", flush=True)
    print("DONE", tag, a.shard, flush=True)


if __name__ == "__main__":
    main()
