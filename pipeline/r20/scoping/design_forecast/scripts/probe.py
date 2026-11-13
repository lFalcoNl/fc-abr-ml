"""R20 design_forecast probe driver: runs an fcabr config/variant in sim15 (R19 binding evaluator, empty fidelity profile) on a list of R19 window ids,
writes scored rows (same row format as R19) and, with --fclog, per-decision forecast logs (decision time on the trace, buffer, rung, forecast table,
realised mean capacity over the forecast horizons).
  $PY -I scripts/probe.py --ids FILE --config NAME --out OUT.jsonl [--fclog OUT.npz] [--shard K/N]
Same session code path as fcabr.pipeline.screen.Stack.session; no run manifest (dev tool)."""
import argparse
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
TREE = HERE / "tree"
W3 = TREE / "pipeline/r14/w3"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", required=True)
    ap.add_argument("--config", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--fclog", default=None)
    ap.add_argument("--shard", default="0/1")
    a = ap.parse_args()
    k, n = (int(x) for x in a.shard.split("/"))
    sys.path.insert(0, str(TREE / "pipeline/r14/fcabr"))
    sys.path.insert(0, str(W3 / "cand15"))
    import numpy as np
    import run15  # noqa
    import screen

    screen.set_list("draw19")
    run15.init()
    load = screen.loader()
    wins = {w["i"]: w for w in json.loads(Path(screen.LIST).read_text())["windows"]}
    ids = [int(x) for x in Path(a.ids).read_text().replace(",", " ").split()]
    ids = [i for j, i in enumerate(ids) if j % n == k]
    out = Path(a.out)
    done = set()
    if out.exists():
        done = {json.loads(l)["i"] for l in out.open()}
    from fcabr.adapters import SimPolicy
    from fcabr.pipeline.scoring import InlineScorer
    from fcabr.pipeline.screen import raw_row
    from fcabr.variants.named import build_named
    import abr.eval.simulator as SIM

    clock = {"t": 0.0}
    _bs = SIM.build_state

    def build_state(ps, *aa, **kk):
        clock["t"] = float(ps.t_s)
        return _bs(ps, *aa, **kk)

    SIM.build_state = build_state
    scorer = InlineScorer(W3)
    logs = {}
    t00 = time.time()
    try:
        with out.open("a") as fh:
            for i in ids:
                if i in done:
                    continue
                w = wins[i]
                trace = load(w["set"], w["pos"])
                ctl = build_named(i % 5, a.config)
                rec = []
                if a.fclog:
                    f0 = ctl.forecaster.forecast
                    last = {}

                    def fc(h, f0=f0, last=last):
                        r = f0(h)
                        last["f"] = r
                        return r

                    ctl.forecaster.forecast = fc
                    d0 = ctl.decide

                    def decide(obs, d0=d0, last=last, rec=rec, ctl=ctl):
                        r = d0(obs)
                        f = last["f"]
                        rec.append((clock["t"], obs.k, obs.buffer_s, obs.last_rung, r, f.level_kbps, obs.last.goodput_kbps, obs.last.size_kbit,
                                    obs.last.time_s, obs.last.rtt_ms, np.asarray(f.rates, np.float32).copy()))
                        return r

                    ctl.decide = decide
                pol = SimPolicy(ctl)
                s = run15.sim15.run_session15(pol, pol.fetch_rule, trace, ctl.first_rung(), False, run15.SCREEN_OPTS_V2)
                row = scorer.finalize(raw_row(s, w, a.config))
                fh.write(json.dumps(row) + "\n")
                fh.flush()
                if a.fclog and rec:
                    bw = np.asarray([x.bandwidth_kbps for x in trace.samples], float)
                    tick = float(trace.tick_s)
                    grid = np.asarray(ctl.forecaster.net.grid_s, float)
                    cum = np.concatenate([[0.0], np.cumsum(np.tile(bw, 4)) * tick])
                    tt = np.arange(len(cum)) * tick

                    def mean_cap(t, g):
                        return (np.interp(t + g, tt, cum) - np.interp(t, tt, cum)) / g

                    sc = np.asarray([x[:10] for x in rec], float)
                    real = np.asarray([[mean_cap(x[0], g) for g in grid] for x in rec], np.float32)
                    logs[i] = (sc, np.stack([x[10] for x in rec]), real)
    finally:
        scorer.close()
    if a.fclog:
        idv = np.concatenate([np.full(len(v[0]), i) for i, v in logs.items()]) if logs else np.zeros(0)
        np.savez_compressed(a.fclog, win=idv, sc=np.concatenate([v[0] for v in logs.values()]), rates=np.concatenate([v[1] for v in logs.values()]),
                            real=np.concatenate([v[2] for v in logs.values()]),
                            cols=np.asarray(["t", "k", "buffer_s", "last_rung", "rung", "level", "goodput", "size_kbit", "time_s", "rtt_ms"]))
    print("DONE %d windows %.1f s" % (len(ids), time.time() - t00), flush=True)


if __name__ == "__main__":
    main()
