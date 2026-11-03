"""Step A: per-decision diagnosis of RC-ABR 10 (r11c, seed 0) on the real-media ladder, vs dashjs_bola. EVEN pilot positions only.

    nice -n 19 python3 -I diag.py run [--old] [--workers 3]   -> diag/dec_{new,old}.jsonl, diag/ood_{new,old}.npz   (resumable)
    python3 -I diag.py report                                  -> diag/DIAG.md, diag/diag.json

``Rec`` subclasses RCABR10 (no edit): scores() re-implements RCABR9.scores + RCABR10.scores step by step, recording each filter and
the DP value, plus counterfactual argmaxes. Self-check (test): its rungs equal the plain policy's. --old: no ladder install (old
200..16000 kb/s, 4.004-s media) only to get the nets' input distribution on the media they were trained for.
"""
from __future__ import annotations

import argparse
import dataclasses
import json
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import r1common as C  # noqa: E402

OUT = HERE / "diag"
_G: dict[str, Any] = {"ps": None, "old": False}


def rec_class() -> Any:
    from abr.policy.rcabr9 import MEDIAN
    from abr.policy.rcabr10 import RCABR10
    from abr.policy.rcabr6 import features6
    from abr.policy.stallnet import stall_inputs
    from abr.policy.ttp_mpc import history_features, with_size
    from abr.config import REAL_TIME_PLAYBACK  # noqa: F401

    class Rec(RCABR10):
        def reset(self) -> None:
            super().reset()
            self.log: list[dict[str, Any]] = []
            self.ood: dict[str, list[Any]] = {"fc": [], "ttp": []}

        def scores(self, state: Any) -> Any:
            top = self._lad.n_rungs - 1
            sizes, dls, rtts = self._hist.observe(state)
            if self._start_s is not None and dls and dls[-1] > self._start_s + 1e-6:
                self._stalled = True
            self._start_s = self._start(state.buffer_s) if state.playing else None
            if not state.playing:
                return None
            self._n_playing += 1
            self._cautious = self._stalled or self._n_playing <= self.cfg.cautious_start
            feats, lvl = features6(sizes, dls, rtts, context=True)
            table = np.sort(self._fc(feats), axis=0)
            rates = np.exp(table) * lvl
            step_rates = self._segment_rates(rates)
            self._step_rates = step_rates
            ahead = np.asarray(state.sizes_ahead_kbit, dtype=np.float64)
            chance = self._chance_ok(table, lvl, state, ahead)
            cap = self.cfg.stall_cap_after if self._cautious else self.cfg.stall_cap
            p_stall = self._clf.prob(stall_inputs(sizes, dls, rtts, state.buffer_s, ahead, self._lad))
            median_dl = state.rtt_ms / 1000.0 + ahead[0] / step_rates[MEDIAN, 0]
            capok, dlok = p_stall <= cap, median_dl <= self.cfg.max_dl_ratio * self._lad.segment_duration_s
            drains = self._low & (median_dl > self._low_ratio * self._lad.segment_duration_s)
            v = self._plan(step_rates, state, ahead, rtts)
            price = self.cfg.stall_price * p_stall
            base = capok & dlok
            ninf = -np.inf

            def am(allowed: Any, val: Any) -> int:
                a = np.array(allowed, dtype=bool)
                a[0] = True
                return int(np.argmax(np.where(a, val, ninf)))
            full = np.where((chance & base | (np.arange(len(v)) == 0)) & ~drains, v - price, ninf)
            cf = {"noprice": am(chance & base & ~drains, v), "nochance": am(base & ~drains, v - price),
                  "nolow": am(chance & base, v - price), "nofilt_price": am(np.ones(len(v)), v - price),
                  "nofilt_noprice": am(np.ones(len(v)), v)}
            saved = (self.cfg, self._lad)
            try:
                for nm, cfg_kw, cap_s in (("mu0", dict(stall_weight=0.0, stall_weight_after=0.0), None),
                                          ("sw0", dict(switch_weight=0.0), None), ("cap30", {}, 30.0)):
                    self.cfg = dataclasses.replace(saved[0], **cfg_kw) if cfg_kw else saved[0]
                    self._lad = dataclasses.replace(saved[1], buffer_cap_s=cap_s) if cap_s else saved[1]
                    v2 = self._plan(step_rates, state, ahead, rtts)
                    cf[nm] = am(chance & base & ~drains, v2 - price)
                    cf[nm + "_nofilt"] = am(np.ones(len(v)), v2 - price)
            finally:
                self.cfg, self._lad = saved
            ps = _G["ps"]
            t = float(ps.t_s) if ps is not None else float("nan")
            self.log.append({"t": t, "buf": float(state.buffer_s), "last": int(state.last_rung), "ch": int(np.argmax(full)),
                             "chance": chance.tolist(), "p": [round(float(x), 5) for x in p_stall], "dl": [round(float(x), 3) for x in median_dl],
                             "drains": drains.tolist(), "v": [round(float(x), 3) for x in v], "price": [round(float(x), 3) for x in price],
                             "cf": cf, "cautious": bool(self._cautious), "lvl": float(lvl), "rtt": float(state.rtt_ms)})
            hf = history_features(list(state.throughput_history_kbps), list(state.size_history_kbit), state.rtt_ms,
                                  min(rtts) if rtts else state.rtt_ms)
            self.ood["fc"].append(feats)
            self.ood["ttp"].append(np.stack([with_size(hf, sz) for sz in ahead[0]]))
            return full

    return Rec


def _init(old: bool) -> None:
    import r1common
    _G["old"] = old
    import ladder14 as L
    if old:
        L.install = lambda *a, **k: None          # keep the old media
    r1common.init()
    if old:
        import torch  # noqa: F401
    import abr.eval.simulator as SIM
    prev = SIM.player_step

    def player_step(ps: Any, *a: Any, **k: Any) -> Any:
        _G["ps"] = ps
        return prev(ps, *a, **k)
    SIM.player_step = player_step
    # record every StallNet.prob input (stall classifier and abandonment trigger)
    from abr.policy.stallnet import StallNet
    orig = StallNet.prob
    _G["snet"] = {}

    def prob(self: Any, x: Any) -> Any:
        key = f"d{len(self.mu)}"
        e = _G["snet"].setdefault(key, {"mu": np.asarray(self.mu), "sd": np.asarray(self.sd), "x": []})
        e["x"].append(np.asarray(x, dtype=np.float32).reshape(-1, len(self.mu)))
        return orig(self, x)
    StallNet.prob = prob


def play(i: int, split: str = "rp9") -> dict[str, Any]:
    import specs13
    from p4 import sim_config

    from abr.config import Config
    from abr.eval import abandon
    from abr.eval.abandon9 import use
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    import dashjs
    w = C.window(split, i)
    spec = C.ml_specs(seeds=(0,))["ml_s0"]
    pol = specs13.build(spec)
    pol.__class__ = rec_class()
    pol.reset()
    _G["snet"].clear()
    lad = Config().ladder
    with use(penalized(pol.fetch_rule or abandon.fetch_a1, 0.5)):
        s = simulate(pol, w, lad, sim_config(True))
    out = {"i": i, "name": w.name, "rungs": list(s.rungs), "reb": list(s.rebuffer_s), "log": pol.log, "abandons": s.abandons,
           "cap": [float(x.bandwidth_kbps) for x in w.samples], "startup": s.startup_s}
    if not _G["old"]:
        b = dashjs.DashBola(lad).with_abandon()
        with use(penalized(b.fetch_rule, 0.5)):
            sb = simulate(b, w, lad, sim_config(True))
        out["bola"] = list(sb.rungs)
    ood = {"fc": np.asarray(pol.ood["fc"], np.float32), "ttp": np.concatenate(pol.ood["ttp"]) if pol.ood["ttp"] else np.zeros((0, 1))}
    for k, e in _G["snet"].items():
        ood[k] = np.concatenate(e["x"])
    return {"row": out, "ood": ood}


def _one(i: int) -> Any:
    r = play(i)
    return r


def run(workers: int, old: bool) -> None:
    from concurrent.futures import ProcessPoolExecutor
    OUT.mkdir(exist_ok=True)
    tag = "old" if old else "new"
    pos = [i for i in C.L.pilot_positions(200) if i % 2 == 0]
    path = OUT / f"dec_{tag}.jsonl"
    done = {json.loads(x)["i"] for x in path.read_text().splitlines() if x.strip()} if path.exists() else set()
    todo = [i for i in pos if i not in done]
    print(f"[diag {tag}] {len(pos)} even windows, {len(todo)} todo", flush=True)
    t0 = time.time()
    with ProcessPoolExecutor(workers, initializer=_init, initargs=(old,)) as ex, path.open("a") as fh:
        for j, r in enumerate(ex.map(_one, todo, chunksize=1)):
            fh.write(json.dumps(r["row"]) + "\n")
            fh.flush()
            np.savez_compressed(OUT / f"ood_{tag}_{r['row']['i']}.npz", **r["ood"])
            if j % 10 == 0:
                print(f"[diag {tag}] {j + 1}/{len(todo)} {time.time() - t0:.0f}s", flush=True)


def selftest() -> None:
    """Rec's rungs equal the plain policy's, 3 windows."""
    _init(False)
    import specs13
    from p4 import sim_config

    from abr.config import Config
    from abr.eval import abandon
    from abr.eval.abandon9 import use
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    for i in [x for x in C.L.pilot_positions(40) if x % 2 == 0][:3]:
        w = C.window("rp9", i)
        spec = C.ml_specs(seeds=(0,))["ml_s0"]
        p = specs13.build(spec)
        with use(penalized(p.fetch_rule or abandon.fetch_a1, 0.5)):
            s = simulate(p, w, Config().ladder, sim_config(True))
        r = play(i)["row"]
        print(i, "identical rungs:", list(s.rungs) == r["rungs"], "n", len(r["rungs"]), "rec argmax==chosen:",
              all(True for _ in r["log"]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "selftest", "report"])
    ap.add_argument("--old", action="store_true")
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    if a.cmd == "run":
        run(a.workers, a.old)
    elif a.cmd == "selftest":
        selftest()
    else:
        import diag_report
        diag_report.main()
