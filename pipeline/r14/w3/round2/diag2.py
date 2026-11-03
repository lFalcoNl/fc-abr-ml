"""Round 2 Step A: where does g8's VMAF go? g8 seed 0 vs released_mpc and released_bba on the 150 'hard' even windows of round 1's sample.

    nice -n 19 python3 -I diag2.py run [--workers 3]   -> diag/dec.jsonl.gz-to-be (resumable, one row per window)
    python3 -I diag2.py report                          -> diag/DIAG2.md, diag/diag2.json
``Inst`` subclasses g8's planner class (nothing existing is edited): scores() calls the unchanged super().scores() (so the rungs are the
plain policy's; self-checked against the plain policy on 3 windows) and records the chance mask, the stall classifier p, the DP values
and counterfactual DP values / argmaxes (single-term changes: stall_weight 0, switch_weight 0/x2/x4, lam x2/x4, stall_weight 24 + lam x2,
real buffer cap 30/12, no price, no chance constraint, risk_tau 0.2).
"""
from __future__ import annotations

import argparse
import dataclasses
import json
import sys
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
R1 = HERE.parent / "round1"
sys.path.insert(0, str(R1))
sys.path.insert(0, str(HERE.parent / "released_l14"))
import r1common as C  # noqa: E402

OUT = HERE / "diag"
_S: dict[str, Any] = {}
LAM = 0.09441
CMPS = ["released_mpc", "released_bba"]


class _Prob:
    def __init__(self, base: Any, owner: Any) -> None:
        self._b, self._o = base, owner

    def prob(self, x: Any) -> Any:
        p = self._b.prob(x)
        self._o._p_last = np.array(p, dtype=float).copy()
        return p

    def __getattr__(self, n: str) -> Any:
        return getattr(self._b, n)


def inst_class(base: type) -> type:
    import ladder14 as L
    import variants as V
    from abr.policy.rcabr6 import TAUS6

    mv = V.mean_vmaf()
    br = np.asarray(L.BITRATES_KBPS, dtype=float) / 1000.0

    class Inst(base):                                    # type: ignore[valid-type, misc]
        @contextmanager
        def _cf(self, mu: float | None = None, sw: float | None = None, lam: float | None = None, cap: float | None = None):
            saved = (self.cfg, self._q, self._lad)
            try:
                kw = {}
                if mu is not None:
                    kw["stall_weight"] = mu
                    kw["stall_weight_after"] = max(mu, self.cfg.stall_weight_after) if mu > self.cfg.stall_weight_after else self.cfg.stall_weight_after
                if sw is not None:
                    kw["switch_weight"] = sw
                if kw:
                    self.cfg = dataclasses.replace(self.cfg, **kw)
                if lam is not None:
                    self._q = br + lam * mv
                if cap is not None:
                    self._lad = dataclasses.replace(self._lad, buffer_cap_s=cap)
                yield
            finally:
                self.cfg, self._q, self._lad = saved

        def reset(self) -> None:
            super().reset()
            self.log: list[dict[str, Any]] = []
            if not isinstance(self._clf, _Prob):
                self._clf = _Prob(self._clf, self)
            self._rec: dict[str, Any] = {}

        def _chance_ok(self, table: Any, lvl: float, state: Any, sizes: Any) -> Any:
            ok = super()._chance_ok(table, lvl, state, sizes)
            saved = self._risk_idx
            try:
                self._risk_idx = float(np.interp(0.2, TAUS6, np.arange(len(TAUS6))))
                self._rec["chance02"] = super()._chance_ok(table, lvl, state, sizes).tolist()
            finally:
                self._risk_idx = saved
            self._rec["chance"] = ok.tolist()
            return ok

        def _plan(self, step_rates: Any, state: Any, sizes: Any, rtts: Any) -> Any:
            v = super()._plan(step_rates, state, sizes, rtts)
            self._rec["v"] = np.asarray(v, float)
            top = self._lad.n_rungs - 1
            real_cap = (30.0 if state.last_rung == top else 12.0) + self._lad.segment_duration_s
            sw1 = self.cfg.switch_weight
            cfs = {"mu0": dict(mu=0.0), "sw0": dict(sw=0.0), "sw2": dict(sw=2 * sw1), "sw4": dict(sw=4 * sw1),
                   "lam2": dict(lam=2 * LAM), "lam4": dict(lam=4 * LAM), "mu24lam2": dict(mu=24.0, lam=2 * LAM),
                   "mu24": dict(mu=24.0), "cap_real": dict(cap=real_cap), "cap_real_lam2": dict(cap=real_cap, lam=2 * LAM)}
            for nm, kw in cfs.items():
                with self._cf(**kw):
                    self._rec["v_" + nm] = np.asarray(super()._plan(step_rates, state, sizes, rtts), float)
            return v

        def scores(self, state: Any) -> Any:
            self._rec = {}
            out = super().scores(state)
            r = self._rec
            if out is None or "v" not in r:
                self.log.append({"none": True})
                return out
            n = len(out)
            ahead = np.asarray(state.sizes_ahead_kbit, float)
            p = self._p_last
            price = self.cfg.stall_price * p
            mdl = state.rtt_ms / 1000.0 + ahead[0] / self._step_rates[1 if False else self._median(), 0]
            drains = self._low & (mdl > self._low_ratio * self._lad.segment_duration_s)
            chance = np.array(r["chance"], bool)
            c02 = np.array(r["chance02"], bool)
            idx0 = np.arange(n) == 0
            allowed = np.isfinite(out)
            recon = bool(np.array_equal(allowed, (chance | idx0) & ~drains))
            ninf = -np.inf

            def am(mask: Any, val: Any) -> int:
                return int(np.argmax(np.where(mask | idx0, val, ninf)))
            ok_ch = (chance | idx0) & ~drains
            cf = {"actual": int(np.argmax(out)), "noprice": am(ok_ch, r["v"]), "nochance": am(~drains, r["v"] - price),
                  "tau02": am((c02 | idx0) & ~drains, r["v"] - price), "nodrain": am(chance, r["v"] - price)}
            for k in r:
                if k.startswith("v_"):
                    cf[k[2:]] = am(ok_ch, r[k] - price)
            # cap_real also relaxes the stall classifier / chance inputs only through the planner (they read the same ladder): not modelled
            self.log.append({"buf": float(state.buffer_s), "playing": bool(state.playing), "last": int(state.last_rung),
                             "chance": r["chance"], "c02": r["chance02"], "drains": drains.tolist(), "recon": recon,
                             "p": [round(float(x), 5) for x in p], "v": [round(float(x), 3) for x in r["v"]],
                             "price": [round(float(x), 3) for x in price], "cf": cf, "rtt": float(state.rtt_ms)})
            return out

        def _median(self) -> int:
            from abr.policy.rcabr9 import MEDIAN
            return MEDIAN

    return Inst


def _init() -> None:
    C.init()
    import pilot
    pilot._S.update(r9=C._W["r9"], tcp=C._W["tcp"], pols={})
    import released_l14 as R
    _S["R"] = R
    g = json.loads((R1 / "grid.json").read_text())
    _S["g8"] = next(v for v in g["variants"] if v["id"] == "g8")


def build_g8(instrument: bool) -> Any:
    v = _S["g8"]
    spec = C.ml_specs(v["overrides"], seeds=(0,))["ml_s0"]
    spec["stall_price"] = spec["stall_price"] * v["price_scale"]
    pol = C.build_ml(spec, v["variant"])
    if instrument:
        inner = getattr(pol, "inner", pol)
        inner.__class__ = inst_class(type(inner))
        inner.reset()
    return pol


def play_g8(w: Any, instrument: bool = True) -> tuple[Any, Any]:
    from p4 import sim_config

    from abr.config import Config
    from abr.eval import abandon
    from abr.eval.abandon9 import use
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    pol = build_g8(instrument)
    with use(penalized(pol.fetch_rule or abandon.fetch_a1, 0.5)):
        s = simulate(pol, w, Config().ladder, sim_config(True))
    return s, getattr(pol, "inner", pol)


def play_cmp(name: str, w: Any) -> dict[str, Any]:
    R = _S["R"]
    pol, rule = R.build_released_l14(name)
    bufs: list[float] = []
    orig = pol.decide

    def decide(state: Any) -> int:
        bufs.append(float(state.buffer_s))
        return orig(state)
    pol.decide = decide
    out = R.play_window(pol, rule, w, C._W["tcp"])
    s = out["session"]
    return {"rungs": list(s.rungs), "reb": [float(x) for x in s.rebuffer_s], "buf": bufs, "startup": float(s.startup_s)}


def _one(task: tuple[str, int]) -> dict[str, Any]:
    split, i = task
    w = C.window(split, i)
    s, inner = play_g8(w)
    row = {"split": split, "i": i, "rungs": list(s.rungs), "reb": [float(x) for x in s.rebuffer_s], "startup": float(s.startup_s),
           "log": inner.log, "cap": [float(x.bandwidth_kbps) for x in w.samples]}
    for c in CMPS:
        row[c] = play_cmp(c, w)
    return row


def run(workers: int) -> None:
    from concurrent.futures import ProcessPoolExecutor
    OUT.mkdir(exist_ok=True)
    smp = json.loads(C.SAMPLE.read_text())
    cells = [(s, i) for s, i in smp["hard"]]
    path = OUT / "dec.jsonl"
    done = {(e["split"], e["i"]) for e in map(json.loads, path.read_text().splitlines() if path.exists() and path.read_text().strip() else [])}
    todo = [c for c in cells if tuple(c) not in done]
    print(f"[diag2] {len(cells)} hard windows, {len(todo)} todo", flush=True)
    t0 = time.time()
    with ProcessPoolExecutor(workers, initializer=_init) as ex, path.open("a") as fh:
        for j, r in enumerate(ex.map(_one, todo, chunksize=1)):
            fh.write(json.dumps(r) + "\n")
            fh.flush()
            if j % 10 == 0:
                print(f"[diag2] {j + 1}/{len(todo)} {time.time() - t0:.0f}s", flush=True)


def selftest() -> None:
    """Inst's rungs equal the plain g8 policy's; reconstruction of the allowed mask matches."""
    _init()
    smp = json.loads(C.SAMPLE.read_text())
    for split, i in smp["hard"][:3] + smp["hard"][40:41]:
        w = C.window(split, i)
        s0, _ = play_g8(w, False)
        s1, inner = play_g8(w, True)
        ok = list(s0.rungs) == list(s1.rungs)
        lg = [d for d in inner.log if "cf" in d]
        print(split, i, "identical rungs:", ok, "n", len(s0.rungs), "log", len(inner.log), "recon", all(d["recon"] for d in lg),
              "actual==chosen(playing)", all(d["cf"]["actual"] == r for d, r in zip(inner.log[-len(lg):], s1.rungs[-len(lg):]) if d.get("playing")) if lg else None, flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "selftest", "report"])
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    if a.cmd == "run":
        run(a.workers)
    elif a.cmd == "selftest":
        selftest()
    else:
        import diag2_report
        diag2_report.main()
