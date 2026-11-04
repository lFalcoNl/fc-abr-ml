"""candidate15: a replacement-aware wrapper around a built candidate14 Candidate (the ML arm).  Development only.

Why: dash.js 4.7.4 fastSwitch re-downloads already buffered segments after an up-switch (sim15/SOURCE.md R2/R3), and the W1 `svc:` arms are
consulted once per NEW segment and keep the rung through the replacement (R4).  The planner (ml10 = RCABR10 -> RCABR9) prices the next segment
as ``rtt + size/rate``; the replacement is extra transfer time with no buffer gain, and the 0.36 s dead time of a quality change is lost time.
This wrapper tells the planner so, by a STATE TRANSFORM ONLY: the policy's ``State.sizes_ahead_kbit`` row 0 (the next segment's size at every rung;
the single place RCABR9/10 read it for the download-time model, the chance rollout, the stall classifier, the TTP size input and the plan)
is increased per rung q by

    aug(q) = repl_scale * R(q) * [q triggers a replacement]  +  qc_s * thr_kbps * [q != rung of segment k-1]        (kbit)

R(q) = sum over the indices floor((p+3)/2) .. k-1 of the real size at rung q;  p = playhead = 2*k - buffer_s  (segment_s = 2; the buffer
is first capped at the buffer target (12 s, 30 s when the last rung is the top rung) because the simulator decides before its wait for the
buffer to drop under the target; the browser decider consults only below the target, so there the cap is a no-op).
q triggers a replacement iff  q > rung of segment k-1 (an up-switch)  and  cov = floor((p+3)/2) <= k-1  and  rung buffered at cov < q  and
buffer_s >= 3 s   (dash.js StreamProcessor._prepareForFastQualitySwitch, SOURCE.md R2).  The wrapper keeps its own record of the rung of the
latest request of every index 0..k-1: ``state.last_rung`` for index k-1 (the rung actually played, after an abandonment), the replaced indices
take the new rung after each decision that triggered a replacement.

``repl_guard`` X (None | 8 | 12): if buffer_s < X, rungs that would trigger a replacement are not allowed: the chosen rung is capped to the
highest non-triggering rung (= max(rung of k-1, rung buffered at cov) when the replacement conditions hold, no cap otherwise).

Further levers (all default off; off = bit-identical to sw15):
  bola_floor X (8 | 12): if buffer_s < X the chosen rung is capped at the dash.js 4.7.4 BOLA rung for the current buffer
      (BolaRule.js getQualityFromBufferLevel with the sim14/dashjs14.py constants, stableBufferTime 12, declared bandwidths, no placeholder).
  step_up (1) [+ dwell_s, step_scope]: at most +step_up rungs over the last rung per decision; after an up-switch decision no further up-switch
      for dwell_s seconds of media ((k - k_upswitch) * 2 s < dwell_s).  step_scope "slow": only while the session so far is slow-classified
      (W4b rule on the measured goodput of the downloads seen: min mean over 4 consecutive downloads (8 s of media; the mean of all if fewer)
      < 1500 kb/s or median < 6000 kb/s); "always": every decision.
  chance_eps e (0.02 | 0.05 | 0.1): replace the planner's argmax by: the highest-utility rung (the planner's scores) whose stall-net probability
      (the planner's own p_stall per rung, tapped from its stall classifier, i.e. the stall_p0 mechanism of r6common) is < e, else rung 0.
Order: augmentation -> planner (chance_eps or argmax) -> repl_guard cap -> bola_floor cap -> step/dwell cap.

repl_scale = 0, repl_guard = None, qc_s = 0 (and the levers above off) passes the original State object to the policy: decisions are bit-identical to the wrapped
candidate (tests/test_equiv15.py).  The abandonment rule (``fetch_rule``) is the wrapped candidate's own, bound to the inner policy, which sees
the augmented state: its session context (forecast tables) is therefore the one of the augmented decision.

    import candidate15
    cand = candidate15.build15("ml_s2", {"repl_scale": 1.0, "repl_guard": 8, "qc_s": 0.36})     # sw15 base, or build15(spec, levers, base_variant, base_shared)
    cand.reset(); rung = cand.decide(state, k)       # k = index of the segment decided (1, 2, ...); optional, counted from reset() if omitted
    cand.fetch_rule, cand.first_rung(), cand.policy  # as candidate14.Candidate (policy = the wrapper, has reset/decide/name)
"""
from __future__ import annotations

import dataclasses
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path.insert(0, str(W3 / "sim14"))
import candidate14 as CAND14  # noqa: E402
import ladder14 as L  # noqa: E402

SEG_S = 2.0
SAFE_S = 1.5 * SEG_S          # dash.js safeBufferLevel = 1.5 x fragment duration = 3 s
GUARDS = (None, 8, 12)
SCALES = (0.0, 0.5, 1.0)
QCS = (0.0, 0.36)
BASE_VARIANT = W3 / "sim14" / "frozen" / "sw15_variant.json"
BASE_SHARED = W3 / "sim14" / "frozen" / "r14_shared_sw15.json"
LEVER_KEYS = ("repl_scale", "repl_guard", "qc_s", "bola_floor", "step_up", "dwell_s", "step_scope", "chance_eps")
BOLA_FLOORS = (None, 8, 12)
STEP_SCOPES = ("slow", "always")


def norm_levers(lv: dict[str, Any] | None) -> dict[str, Any]:
    lv = dict(lv or {})
    bad = set(lv) - set(LEVER_KEYS)
    if bad:
        raise ValueError(f"unknown lever(s) {sorted(bad)}")
    out = {"repl_scale": float(lv.get("repl_scale", 0.0)), "repl_guard": lv.get("repl_guard"), "qc_s": float(lv.get("qc_s", 0.0))}
    for k in ("repl_guard", "bola_floor", "step_up", "chance_eps"):
        v = lv.get(k)
        out[k] = None if v in (None, "none", "None", 0, 0.0) else float(v)
    out["dwell_s"] = float(lv.get("dwell_s", 0.0))
    out["step_scope"] = lv.get("step_scope", "slow")
    if out["step_scope"] not in STEP_SCOPES:
        raise ValueError(f"step_scope {out['step_scope']!r}")
    if out["repl_scale"] < 0 or out["qc_s"] < 0 or out["dwell_s"] < 0 or any(out[k] is not None and out[k] < 0 for k in ("repl_guard", "bola_floor", "step_up", "chance_eps")):
        raise ValueError(f"negative lever in {out}")
    return out


class ReplAwarePolicy:
    """abr Policy wrapper: reset/decide/name, plus ``log`` (per-decision diagnostics) and the own-decision record."""

    def __init__(self, inner: Any, levers: dict[str, Any], first_rung: int, n_rungs: int | None = None,
                 sizes: Any = None) -> None:
        self.inner = inner
        self.lv = norm_levers(levers)
        self._first = int(first_rung)
        self.n_rungs = n_rungs or L.N_RUNGS
        self.sizes = L.SIZES_KBIT if sizes is None else sizes            # sizes[rung][index % len] kbit: the planner's own size table
        self.log: list[dict[str, Any]] = []
        self.reset()

    @property
    def name(self) -> str:
        return self.inner.name + "+repl15"

    def __getattr__(self, a: str) -> Any:                                  # session_context(policy) etc. read the inner policy's attributes
        if a in ("inner", "lv"):
            raise AttributeError(a)
        return getattr(self.inner, a)

    def reset(self) -> None:
        self.inner.reset()
        self.rungs: list[int] = [self._first]        # rung of the latest executed request of every buffered index 0..k-1
        self._thr: list[float] = []                  # measured goodput of every download seen (for the slow classification)
        self._k_up = -10 ** 6                        # index of the last up-switch decision
        self._pending: tuple[int, int, int, list[int]] | None = None   # (k, chosen rung, rung of k-1 before it, replaced rungs before it)
        self.k = 1
        self.log = []

    # ---- the replacement model -------------------------------------------------------------------------------
    def size_at(self, q: int, idx: int) -> float:
        row = self.sizes[q]
        return float(row[idx % len(row)])

    def playhead(self, k: int, buffer_s: float, last_rung: int) -> float:
        """p = 2*k - buffer, the buffer first capped at the dash.js buffer target of the last rung (the simulator waits down to it before
        requesting; a browser consultation happens below the target already)."""
        return SEG_S * k - min(buffer_s, L.target_s(last_rung, self.n_rungs))

    def trigger_info(self, k: int, buffer_s: float, last_rung: int) -> tuple[int, float, int | None]:
        """(cov, p, rung buffered at cov or None if no replacement can start): the replacement start index and the rung found there."""
        p = self.playhead(k, buffer_s, last_rung)
        cov = int((p + SAFE_S) // SEG_S)
        if buffer_s >= SAFE_S and 0 <= cov <= k - 1:
            return cov, p, self.rungs[cov]
        return cov, p, None

    def bola_rung(self, buffer_s: float) -> int:
        if "_bola" not in self.__dict__:
            import dashjs14 as D
            from abr.config import Config
            self.__dict__["_bola"] = D.DashJs14(Config().ladder, "bola", abandon=False)
        return int(self._bola.bola_from_buffer(float(buffer_s)))

    def slow_classified(self) -> bool:
        t = self._thr
        if not t:
            return False
        import numpy as np
        a = np.asarray(t, float)
        m8 = np.convolve(a, np.ones(4) / 4, "valid").min() if len(a) >= 4 else a.mean()
        return bool(m8 < 1500 or np.median(a) < 6000)

    def decide(self, state: Any, k: int | None = None) -> int:
        k = self.k if k is None else int(k)
        if k != self.k:                                                    # the caller owns k (e.g. the browser decider after a skipped consult)
            if k < 1 or k > len(self.rungs) + 1:
                raise ValueError(f"k={k} but {len(self.rungs)} indices recorded")
            self.k = k
        del self.rungs[k:]                                                 # indices >= k are not buffered
        while len(self.rungs) < k:
            self.rungs.append(state.last_rung)
        # A predicted replacement may not have happened: dash.js refuses an up-switch for 10 s after an abandonment (AbandonRequestsRule state
        # ABANDON_LOAD, sim15 `abandon_block`), and then the segment is requested at the OLD rung.  The decider only sees that the played rung of
        # k-1 is not the one it chose; if it is not above the rung before the decision, the up-switch was refused: undo the replaced indices.
        pend, self._pending = self._pending, None
        if pend is not None and pend[0] == k - 1 and int(state.last_rung) <= pend[2] and int(state.last_rung) != pend[1]:
            for i, r in enumerate(pend[3]):
                self.rungs[k - 1 - len(pend[3]) + i] = r
        self.rungs[k - 1] = int(state.last_rung)                           # the played rung of segment k-1 (after any abandonment)
        lv, n = self.lv, self.n_rungs
        last = int(state.last_rung)
        cov, p, rb = self.trigger_info(k, state.buffer_s, last)
        trig = [rb is not None and q > last and q > rb for q in range(n)]
        aug = [0.0] * n
        repl_kbit = [0.0] * n
        if rb is not None and lv["repl_scale"] > 0:
            for q in range(n):
                if trig[q]:
                    repl_kbit[q] = sum(self.size_at(q, i) for i in range(cov, k))
                    aug[q] += lv["repl_scale"] * repl_kbit[q]
        if lv["qc_s"] > 0:
            thr = float(state.throughput_kbps)
            for q in range(n):
                if q != last:
                    aug[q] += lv["qc_s"] * thr
        st = state
        if any(aug):
            row0 = tuple(float(s) + a for s, a in zip(state.sizes_ahead_kbit[0], aug))
            st = dataclasses.replace(state, sizes_ahead_kbit=(row0,) + tuple(state.sizes_ahead_kbit[1:]))
        if lv["chance_eps"] is not None:
            sc = self.inner.scores(st)
            if sc is None:
                rung = 0
            else:
                p = getattr(self.inner._clf, "last", None)
                ok = np.isfinite(sc) & ((np.asarray(p, float) < lv["chance_eps"]) if p is not None else True)
                rung = int(np.argmax(np.where(ok, sc, -np.inf))) if ok.any() else 0
        else:
            rung = int(self.inner.decide(st))
        rung = max(0, min(n - 1, rung))
        capped_from = None
        if lv["repl_guard"] is not None and state.buffer_s < lv["repl_guard"] and rb is not None:
            cap = max(last, rb)                                            # highest rung that does not trigger a replacement
            if rung > cap:
                capped_from, rung = rung, cap
        self._thr.append(float(state.throughput_kbps))
        if lv["bola_floor"] is not None and state.buffer_s < lv["bola_floor"]:
            rung = min(rung, self.bola_rung(state.buffer_s))
        if lv["step_up"] is not None and (lv["step_scope"] == "always" or self.slow_classified()):
            rung = min(rung, last + int(lv["step_up"]))
            if (k - self._k_up) * SEG_S < lv["dwell_s"]:
                rung = min(rung, last)
        if rung > last:
            self._k_up = k
        will = rb is not None and rung > last and rung > rb
        if will:
            self._pending = (k, rung, last, list(self.rungs[cov:k]))
            for i in range(cov, k):
                self.rungs[i] = rung
        self.log.append({"k": k, "p": p, "cov": cov, "buffer_s": state.buffer_s, "last": last, "rb": rb, "rung": rung,
                         "replace": bool(will), "repl_kbit": repl_kbit[rung] if will else 0.0, "capped_from": capped_from,
                         "aug_kbit": aug[rung]})
        self.k = k + 1
        return rung


class Candidate15:
    """Same surface as candidate14.Candidate (policy, fetch_rule, reset, decide, first_rung, decide_first), replacement aware."""

    def __init__(self, base: Any, levers: dict[str, Any]) -> None:
        self.base, self.levers = base, norm_levers(levers)
        self.policy = ReplAwarePolicy(base.policy, self.levers, base.first_rung(), base.n_rungs)
        self.spec, self.key, self.n_rungs = base.spec, base.key, base.n_rungs

    @property
    def fetch_rule(self) -> Any:
        return self.base.fetch_rule

    def first_rung(self) -> int:
        return self.base.first_rung()

    def decide_first(self) -> int:
        return self.base.decide_first()

    def reset(self) -> None:
        self.policy.reset()

    def decide(self, state: Any, k: int | None = None) -> int:
        return self.policy.decide(state, k)


def build15(spec: str | int | dict[str, Any], levers: dict[str, Any] | None = None, base_variant: str | Path | dict[str, Any] | None = None,
            base_shared: str | Path | None = None) -> Candidate15:
    """Build candidate14 (default sw15) and wrap it."""
    base = CAND14.build(spec, base_variant or BASE_VARIANT, base_shared or (BASE_SHARED if base_variant is None else None))
    return Candidate15(base, levers or {})


# ---- freeze format (like sim14/frozen): <name>_variant.json + r15_shared_<name>.json ---------------------------------
def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def freeze15(levers: dict[str, Any], name: str, out_dir: str | Path | None = None, base_variant: Path = BASE_VARIANT,
             base_shared: Path = BASE_SHARED) -> tuple[Path, Path]:
    """Write cand15/frozen/<name>_variant.json (id, levers, base variant path + sha256) and r15_shared_<name>.json (its own sha256 over the
    canonical JSON without the field; pins candidate15.py, candidate14.py, the base variant and the base shared config)."""
    lv = norm_levers(levers)
    out = Path(out_dir) if out_dir else HERE / "frozen"
    out.mkdir(parents=True, exist_ok=True)
    rel = lambda p: str(Path(p).resolve().relative_to(W3))  # noqa: E731
    var = {"id": name, "kind": "candidate15", "levers": lv, "base_variant": rel(base_variant),
           "base_variant_file_sha256": _sha(Path(base_variant).read_bytes()), "base_shared": rel(base_shared),
           "base_shared_file_sha256": _sha(Path(base_shared).read_bytes())}
    vp = out / f"{name}_variant.json"
    vp.write_text(json.dumps(var, indent=1, sort_keys=True) + "\n")
    cfg = {"name": f"r15_shared_{name}", "what": "shared frozen config of the R15 replacement-aware ML candidate (wrapper over candidate14)",
           "variant_file_sha256": _sha(vp.read_bytes()), "levers": lv,
           "constants": {"segment_s": SEG_S, "safe_buffer_s": SAFE_S, "buffer_target_s": L.BUFFER_TARGET_S, "top_target_s": L.TOP_TARGET_S,
                         "n_rungs": L.N_RUNGS, "real_sizes_sha256": _sha(CAND14.canon(L.SIZES_KBIT).encode())},
           "code_sha256": {"cand15/candidate15.py": _sha(Path(__file__).read_bytes()),
                           "sim14/candidate14.py": _sha(Path(CAND14.__file__).read_bytes())}}
    cfg["sha256"] = CAND14.config_sha(cfg)
    sp = out / f"r15_shared_{name}.json"
    sp.write_text(json.dumps(cfg, indent=1, sort_keys=True) + "\n")
    return vp, sp


def build_frozen15(spec: str | int | dict[str, Any], variant_json: str | Path, shared_json: str | Path) -> Candidate15:
    """Build from a frozen pair; refuses on any hash mismatch (config sha256, variant file, candidate15.py / candidate14.py, base files)."""
    cfg = CAND14.load_frozen(shared_json)                       # checks the config's own sha256
    vp = Path(variant_json)
    if _sha(vp.read_bytes()) != cfg["variant_file_sha256"]:
        raise RuntimeError("variant file differs from the frozen config")
    var = json.loads(vp.read_text())
    if norm_levers(var["levers"]) != cfg["levers"]:
        raise RuntimeError("levers differ between variant and shared config")
    here = {"cand15/candidate15.py": Path(__file__), "sim14/candidate14.py": Path(CAND14.__file__)}
    for k, want in cfg["code_sha256"].items():
        if _sha(here[k].read_bytes()) != want:
            raise RuntimeError(f"{k} differs from the frozen config")
    bv, bs = W3 / var["base_variant"], W3 / var["base_shared"]
    if _sha(bv.read_bytes()) != var["base_variant_file_sha256"] or _sha(bs.read_bytes()) != var["base_shared_file_sha256"]:
        raise RuntimeError("base variant / base shared config differ from the frozen ones")
    if cfg["constants"]["real_sizes_sha256"] != _sha(CAND14.canon(L.SIZES_KBIT).encode()):
        raise RuntimeError("size table differs from the frozen one")
    return build15(spec, var["levers"], bv, bs)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["freeze"])
    ap.add_argument("name")
    ap.add_argument("--repl-scale", type=float, default=0.0)
    ap.add_argument("--repl-guard", default="none")
    ap.add_argument("--qc-s", type=float, default=0.0)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    print(*freeze15({"repl_scale": a.repl_scale, "repl_guard": a.repl_guard, "qc_s": a.qc_s}, a.name, a.out))
