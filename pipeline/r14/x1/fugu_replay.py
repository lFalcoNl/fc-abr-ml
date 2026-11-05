"""R14 X1 B-fix test (LEDGER_X1 amendment 2): released Fugu replayed in sim15 on the burned browser windows with ORIG vs R1 TCP emulation; per-segment
first-request rung vs the browser's.  Sim: the window's trace, Fugu's browser start rung, planning horizon bound to the video (R15_PLAN_K=76, as the
browser decider), sim15 replacement on, released arm (no abandonment), indices 1..49 compared (0 = start rung).
  R15_PLAN_K=76 python3 -I fugu_replay.py BURNED.json W1RO OUT.jsonl [--shard K/N]"""
import argparse, dataclasses, json, os, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent / "w3"
sys.path[:0] = [str(W3 / "cand15"), str(W3 / "v1bola"), str(HERE)]
import screen as S  # noqa: E402
import run15 as R  # noqa: E402
import v1lib as V  # noqa: E402
import simtcp_r1  # noqa: E402
import simtcp_clock  # noqa: E402  (audit R3 C1: modes c / r1c on sim15's real clock)

N_CMP = 50


def browser_first(f):
    out = {}
    for q in f["extra"]["requests"]:
        out.setdefault(int(q["index"]), int(q["rung"]))
    return out


def sim_first(s):
    out = {}
    for idx, r in s.sim15["seq"]:
        out.setdefault(int(idx), int(r))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("burned"); ap.add_argument("w1"); ap.add_argument("out"); ap.add_argument("--shard", default="0/1")
    a = ap.parse_args()
    assert os.environ.get("R15_PLAN_K") == "76"
    k, n = map(int, a.shard.split("/"))
    L = [x for j, x in enumerate(json.load(open(a.burned))) if j % n == k]
    byrun = {}
    for x in L:
        byrun.setdefault(x["run"], {})[x["i"]] = x
    R.init()
    import abr.policy.fugu13 as F
    ORIG = F.SimTCP
    simtcp_clock.install()
    MODES = os.environ.get("X1_MODES", "orig,r1,c,r1c").split(",")
    done = set()
    if Path(a.out).exists():
        done = {(json.loads(l)["run"], json.loads(l)["i"]) for l in open(a.out)}
    import numpy as np
    sys.path[:0] = ["/home/user/fc-abr/pipeline"]
    from puffer4 import CACHE
    from abr.data.traces import Trace, TraceSample
    z = {s: dict(np.load(CACHE / f"windows6_{s}.npz")) for s in ("rp13", "rp9")}

    def mkw(s, p):
        d = z[s]
        return Trace(name=str(d["names"][p]), seed=0, samples=tuple(TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0,
                     packet_loss=0.0, cross_traffic=0.0) for b, r in zip(d["cap"][p], d["rtt"][p])))
    with open(a.out, "a") as fh:
        for run, m in sorted(byrun.items()):
            kind = run.split("_")[0]
            for d in V.iter_windows(Path(f"{a.w1}/realdash14/results/{kind}/{run}.jsonl.logs.jsonl.gz")):
                x = m.get(d["i"])
                if x is None or "fugu" not in d["logs"] or (run, d["i"]) in done:
                    continue
                b = browser_first(d["logs"]["fugu"])
                tr = mkw(x["set"], x["pos"])
                rec = {"run": run, "i": d["i"], "set": x["set"], "pos": x["pos"], "slow": x["slow"], "rec": tr.name.split("#")[0], "b": [b.get(j) for j in range(N_CMP)]}
                o = dataclasses.replace(R.SCREEN_OPTS, puffer_first_rung=b.get(0, 0))
                for nm in MODES:
                    simtcp_clock.set_mode(nm)
                    try:
                        s = R.sim15.session("released_fugu", tr, 0, o)
                    finally:
                        simtcp_clock.set_mode("orig")
                    sf = sim_first(s)
                    rec[nm] = [sf.get(j) for j in range(N_CMP)]
                fh.write(json.dumps(rec) + "\n"); fh.flush()
    print("DONE", a.shard, flush=True)


if __name__ == "__main__":
    main()
