"""Gate cells (coordinator 14:56Z; LEDGER_X2.md section GATE): the pick at K=76 (R15_PLAN_K=76, g8c) on SEL 1200, ML instance = window i mod 5 (registered imod),
with one of:
  hys<mu>   decider rung = argmax_r (comb[r] - mu * 1[r != last])  (first-step hysteresis on the pick's combined search value; ties lower)
  sc<x>     planner switch cost in SSIM units: inside every rollout of the pick's search (first step and continuations) the objective is charged
            w * |SSIM_dB[r][i] - SSIM_dB[prev][i-1]| per new segment i requested at rung r after rung prev, w = x * 6.859 VMAF points per dB
            (6.859 = least-squares slope of the ladder's mean VMAF on its mean SSIM dB; x = 1 is Fugu's own weight 1 on |dSSIM| relative to SSIM).
            SSIM table = origin/main pipeline/r14/media/ssim_table.json (the scorer's).  Replacement chains are not charged (approximation).
Rows (cand15 v2 layout, + seed, lat, dev) -> cand15/runs/x2gate/x2g_<cell>.s<k>of<n>.jsonl.  Then rescore_main_keys + rescore_v4, assemble.py, score_gate14.
  R15_PLAN_K=76 R15_SELNPZ=... python3 -I cell_sel.py K/N CELL"""
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
X2 = HERE.parent
sys.path[:0] = [str(X2)]
import harness as H  # noqa: E402
import student as ST  # noqa: E402

OUT = X2.parent / "w3" / "cand15" / "runs" / "x2gate"
SLOPE = 6.859
SSIM = Path(os.environ.get("X2_SSIM", "/home/user/data/ssim_table.json"))


def install_sc(w: float) -> None:
    import srch15 as SR
    tab = json.loads(SSIM.read_text())["ssim_db"]
    ss = [[float(v) for v in tab[str(r)]] for r in range(8)]
    n_idx = len(ss[0])

    def pen(prev: int, r: int, i: int) -> float:
        if i <= 0:
            return 0.0
        return w * abs(ss[r][i % n_idx] - ss[prev][(i - 1) % n_idx])

    class SCValues(SR.RungValues):
        def values(self, S, lam):
            E = self.E
            seg = E.seg
            lo = max(0, int((seg * (S.nmax + 1) - S.buf) // seg)) if S.playing else 0
            out = []
            tvon = self.tv or self.tvr
            for r in range(E.n):
                S1, i1 = self.adv(S, r)
                p1 = pen(S.last, r, S.nmax + 1)
                nodes = [(self.vsum(S1, lo) - lam * (i1.rebuf + i1.startup_inc) - p1, S1, i1.rebuf + i1.startup_inc, p1)]
                for _ in range(self.H):
                    if nodes[0][1].nmax >= E.K - 1:
                        break
                    cand, seen = [], set()
                    for _, Sx, stx, px in nodes:
                        kids = (Sx.last, max(0, Sx.last - 1), min(E.n - 1, Sx.last + 1)) if self.jump == 1 else \
                            tuple([Sx.last] + [min(E.n - 1, max(0, Sx.last + d)) for a in range(1, self.jump + 1) for d in (-a, a)])
                        for rr in dict.fromkeys(kids):
                            S2, i2 = self.adv(Sx, rr)
                            kk = S2.key()
                            if kk in seen:
                                continue
                            seen.add(kk)
                            st2 = stx + i2.rebuf + i2.startup_inc
                            p2 = px + pen(Sx.last, rr, Sx.nmax + 1)
                            cand.append((self.vsum(S2, lo) - lam * st2 - p2, S2, st2, p2))
                    cand.sort(key=(lambda x: -x[0]) if not tvon else (lambda x: -(x[0] + self.tvf(x[1]))))
                    nodes = cand[: self.beam]
                out.append(nodes[0][0] + (self.tvf(nodes[0][1]) if tvon else 0.0))
            return out
    SR.RungValues = SCValues


def main():
    k, n = map(int, sys.argv[1].split("/"))
    cell = sys.argv[2]
    assert os.environ.get("R15_PLAN_K") == "76"
    H.init()
    S, R = H.S, H.R
    key = f"x2g_{cell}"
    lv = dict(H._LV)
    if cell.startswith("hys"):
        mu = float(cell[3:])

        def dec(rec, probe):
            return ST.first_max(np.asarray(rec["comb"], float) - mu * (np.arange(8) != int(rec["last"])))
    elif cell.startswith("sc"):
        install_sc(float(cell[2:]) * SLOPE)
        dec = "pick"
    elif cell == "pick":
        dec = "pick"
    else:
        raise ValueError(cell)
    S.VARIANTS[key] = lv
    info = {}

    def ml_session(w_, seed, lv_, o=None):
        recs, s = H.run(w_, seed, dec, label=False, lv=lv)
        info["lat"] = [r["lat"] for r in recs]
        info["dev"] = sum(int(r["r"] != r["r_pick"]) for r in recs)
        return s
    R.ml_session = ml_session
    mk = S.loader()
    OUT.mkdir(parents=True, exist_ok=True)
    f = OUT / f"{key}.s{k}of{n}.jsonl"
    done = {json.loads(l)["i"] for l in f.read_text().splitlines() if l.strip()} if f.exists() else set()
    for w in json.loads(S.LIST.read_text())["windows"]:
        if w["i"] % n != k or w["i"] in done:
            continue
        tr = mk(w["set"], w["pos"])
        assert tr.name == w["name"]
        t1 = time.perf_counter()
        sd = w["i"] % 5
        m, alt, st = S.play_one_v2(tr, key, sd)
        L = np.asarray(info["lat"])
        row = {"i": w["i"], "name": w["name"], "stratum": w["stratum"], "key": key, "v": 2, "m": m, "alt": alt, "st": st, "seed": sd,
               "secs": round(time.perf_counter() - t1, 3), "lat": [float(np.percentile(L, 50)), float(np.percentile(L, 99)), float(L.max())], "dev": info["dev"]}
        with f.open("a") as fh:
            fh.write(json.dumps(row) + "\n")
    print("DONE", key, k, n, flush=True)


if __name__ == "__main__":
    main()
