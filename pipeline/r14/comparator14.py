"""R14 fix candidate "comparator hardening" (fix_comparator_hardening.md): model code.

Nothing here edits a locked file; the module imports the repository (the read-only checkout) and is imported by
``exp_comparator_hardening.py`` (and, for the browser, by a ``realplayer14`` control.py through ``from_name``).

REAL (used by every arm of the experiment, parity-tested in ``test_comparator14.py`` and in the experiment's dry run):

* ``FuguObjective``: Puffer's Fugu (``abr.policy.fugu13.FuguPolicy``: the TTP, the stochastic-MPC value iteration, the
  ban rule, the planning buffer) with the OBJECTIVE of the dynamic programme made a parameter. ``objective="ssim"``
  (rebuffer price 20, switching 1, quality = SSIM dB) is Fugu exactly as ``fugu13`` runs it (parity: identical rungs);
  ``objective="linear"`` is the "Fugu-linear" arm: the same TTP, the same DP, the same bans, but quality = the nominal
  rung bitrate in Mb/s, rebuffer price ``mu`` (default 16) per second, switching price 1 per Mb/s, i.e. exactly the
  per-chunk terms of the linear QoE the study scores (``metrics3._qoe``). Optional ``bias``: a per-size-bin
  stretch of the TTP's time distribution (the disclosed bias-corrected arm; mean-preserving re-binning).
  Optional ``record``: pairs (size, TTP-predicted mean time, actual time) of the chunks decided and delivered, used to
  fit the bias table (``fit_bias``).
* ``SendBuffer``: a wrapper that gives BBA / BOLA the buffer at which the download will START,
  ``min(buffer, cap - segment)``, as the planners already get (fairness-6).
* ``build14`` / ``from_name``: spec -> policy, name -> spec (the names a browser control.py would resolve).

STUB / NOT DONE: no browser binding is written (the harness decider is a separate process; ``realplayer14`` would call
``build14``), the dash.js abandonment rule (fairness-2) and a retrained TTP (fairness-3's first option) are NOT here.
"""
from __future__ import annotations

import json
import sys
from dataclasses import replace
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import NDArray

def _find_repo() -> Path:
    import os
    env = os.environ.get("FCABR_REPO")
    if env:
        return Path(env).resolve()
    for q in Path(__file__).resolve().parents:
        if (q / "pipeline" / "lock_r13.py").is_file():
            return q
    raise SystemExit("cannot find the repository root (no ancestor holds pipeline/lock_r13.py; set FCABR_REPO)")


MAIN = _find_repo()
for _p in (str(MAIN / "abr_v2" / "src"), str(MAIN / "pipeline")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from abr.config import REAL_TIME_PLAYBACK, Config  # noqa: E402
from abr.policy.base import State  # noqa: E402
from abr.policy.fugu13 import (BAN_PROB, DIM_IN, DIM_OUT, FUTURE, PKT, ST_PROB_EPS, TTP13,  # noqa: E402
                               UNIT_BUF, FuguPolicy)

# bin k of the TTP's output is centred on 0.5 k s (bin 0 is [0, 0.25) s); bin 20 (>= 9.75 s) is taken as 10 s, the
# convention of the audit's probe (audit_fairness.md 1.3) so that predicted means are comparable with it
BIN_CENTRES_S = np.minimum(0.5 * np.arange(DIM_OUT), 10.0)
SIZE_EDGES_PKTS = (1000.0, 2200.0, 3000.0, 4000.0)       # bins of the audit's probe: <1000, 1000-2200, 2200-3000, 3000-4000, >4000
RATIO_CLIP = (0.8, 1.6)
MIN_BIN_N = 30
ADD_BELOW_S = 0.8                                        # below this predicted mean the correction is additive
MAX_SHIFT_S = 1.0


def size_bin(pkts: float) -> int:
    return int(np.searchsorted(np.asarray(SIZE_EDGES_PKTS), pkts, side="right"))


def stretch(p: NDArray[Any], c: float, shift_s: float = 0.0) -> NDArray[Any]:
    """Map the time axis of one TTP output distribution (21 bins) t -> c t + shift_s, preserving the mean (mass at bin
    k moves to index c k + shift_s / 0.5, split linearly between its neighbours; the open tail bin 20 stays).
    (c, shift) = (1, 0) is the identity."""
    if abs(c - 1.0) < 1e-12 and abs(shift_s) < 1e-12:
        return p
    out = np.zeros_like(p)
    out[DIM_OUT - 1] = p[DIM_OUT - 1]
    for k in range(DIM_OUT - 1):
        x = c * k + shift_s / 0.5
        if x >= DIM_OUT - 1:                                   # beyond the last finite bin: into the open tail
            out[DIM_OUT - 1] += p[k]
            continue
        x = max(x, 0.0)
        lo = int(np.floor(x))
        w = x - lo
        out[lo] += p[k] * (1.0 - w)
        out[lo + 1] += p[k] * w
    return out


class FuguObjective(FuguPolicy):
    """Fugu with a parametrised objective (module doc). ``bias`` is {"edges": [...], "stretch": [c_0 .. c_4]}."""

    def __init__(self, ttp: TTP13, ladder: Any, ssim_db_table: list[list[float]], name: str = "fugu14",
                 horizon: int = FUTURE, objective: str = "ssim", mu: float | None = None, sw: float = 1.0,
                 bias: dict[str, Any] | None = None, record: bool = False) -> None:
        if objective not in ("ssim", "linear"):
            raise ValueError(objective)
        n_seg = len(ssim_db_table[0])
        table = (ssim_db_table if objective == "ssim"
                 else [[float(b) / 1000.0] * n_seg for b in ladder.bitrates_kbps])      # nominal Mb/s, metrics3._qoe
        super().__init__(ttp, ladder, table, name=name, horizon=horizon)
        self.objective = objective
        self.mu = float(mu if mu is not None else (20.0 if objective == "ssim" else 16.0))
        self.sw = float(sw)
        self.bias = bias
        self.record = record
        # (size pkts, raw TTP-predicted mean s, actual s, predicted mean after the bias stretch); persists over reset
        self.pairs: list[tuple[float, float, float, float]] = []
        self._pending: tuple[int, float, float, float] | None = None
        self._step0: tuple[NDArray[Any], NDArray[Any], NDArray[Any]] | None = None

    def reset(self) -> None:
        super().reset()
        self._pending = None

    # --------------------------------------------------------------------------------------------- decide / plan
    def decide(self, state: State) -> int:
        if self.record and self._pending is not None and state.size_history_kbit and state.download_history_s:
            r0, size0, pred0, corr0 = self._pending
            if int(state.last_rung) == r0:                     # delivered what was decided (not an abandoned refetch)
                self.pairs.append((size0, pred0, float(state.download_history_s[-1]), corr0))
        self._pending = None
        r = super().decide(state)
        if self.record and self._step0 is not None:
            sizes0, means0, corr0 = self._step0
            self._pending = (int(r), float(sizes0[r]), float(means0[r]), float(corr0[r]))
        return r

    def _corrected(self, out: NDArray[Any], size_pkts: NDArray[Any]) -> NDArray[Any]:
        if not self.bias:
            return out
        res = np.empty_like(out)
        for f in range(out.shape[0]):
            b = size_bin(float(size_pkts[f]))
            res[f] = stretch(out[f], float(self.bias["stretch"][b]), float(self.bias.get("shift_s", [0.0] * 9)[b]))
        return res

    def plan(self, past: list[Any], now: Any, state: State, seg_index: int, last_ssim: float | None) -> int:
        """``FuguPolicy.plan`` with (i) the optional bias stretch of each step's TTP output and (ii) the recorded
        raw step-0 prediction; otherwise line for line the parent's."""
        n_f = self.lad.n_rungs
        ahead = state.sizes_ahead_kbit
        H = min(self.horizon, len(ahead)) if ahead else self.horizon
        sizes = np.asarray([ahead[min(i, len(ahead) - 1)] if ahead else
                            [b * self.lad.segment_duration_s for b in self.lad.bitrates_kbps] for i in range(H)],
                           dtype=np.float64) * 1000.0 / 8.0 / PKT
        ssims = np.asarray([[self._ssim(f, seg_index + i) for f in range(n_f)] for i in range(H)])
        raw = np.asarray(self.raw_input(past, now), dtype=np.float64)
        prob = np.zeros((H, n_f, DIM_OUT))
        ban = np.zeros((H, n_f), dtype=bool)
        self._step0 = None
        for i in range(H):
            x = np.repeat(raw[None, :], n_f, axis=0)
            x[:, DIM_IN - 1] = sizes[i]
            out = self.ttp.probs(i, x)
            raw_mean = out @ BIN_CENTRES_S if (i == 0 and self.record) else None
            out = self._corrected(out, sizes[i])
            if raw_mean is not None:
                self._step0 = (sizes[0].copy(), raw_mean, out @ BIN_CENTRES_S)
            p = np.where(out[:, :DIM_OUT - 1] < ST_PROB_EPS, 0.0, out[:, :DIM_OUT - 1])
            good = p.sum(axis=1)
            prob[i, :, :DIM_OUT - 1] = p
            prob[i, :, DIM_OUT - 1] = 1.0 - good
            ban[i] = good < BAN_PROB
            if ban[i].all():
                j = int(np.argmin(sizes[i]))
                ban[i, j] = False
                prob[i, j] = 0.0
                prob[i, j, DIM_OUT - 1] = 1.0
        buf = state.buffer_s
        if self.a1_start and REAL_TIME_PLAYBACK and state.playing:
            buf = min(buf, self.lad.buffer_cap_s - self.lad.segment_duration_s)
        b0 = min(self.n_buf, int((max(buf, 0.0) + UNIT_BUF * 0.5) / UNIT_BUF))
        return self._dp(prob, ban, ssims, b0, last_ssim)

    def _dp(self, prob: NDArray[Any], ban: NDArray[Any], ssims: NDArray[Any], b0: int, last_ssim: float | None
            ) -> int:
        """``FuguPolicy._dp`` with the rebuffer price ``self.mu`` and the switching price ``self.sw`` (the parent
        hard-codes 20 and 1); ssim objective, mu 20, sw 1 is the parent's DP."""
        H, n_f, _ = prob.shape
        B = self.n_buf + 1
        st = np.arange(DIM_OUT)
        b = np.arange(B)
        reb = st[None, :] - b[:, None]
        nxt = np.minimum(np.maximum(-reb, 0) + self.chunk_len, self.n_buf)
        real_reb = np.maximum(reb, 0) * UNIT_BUF
        v = np.repeat(ssims[H - 1][None, :], B, axis=0)
        for i in range(H - 1, -1, -1):
            cont = np.einsum("gs,bsg->bg", prob[i], v[nxt] - self.mu * real_reb[:, :, None])
            cont = np.where(ban[i][None, :], -np.inf, cont)
            if i == 0:
                pen = 0.0 if last_ssim is None else self.sw * np.abs(last_ssim - ssims[0])
                return int(np.argmax(cont[b0] - pen))
            diff = self.sw * np.abs(ssims[i - 1][:, None] - ssims[i][None, :])
            v = ssims[i - 1][None, :] + (cont[:, None, :] - diff[None, :, :]).max(axis=2)
        raise AssertionError


def fit_bias(pairs: list[tuple[float, ...]]) -> dict[str, Any]:
    """Per-size-bin correction of the TTP's time distribution from (size, raw predicted mean, actual) pairs.
    A bin with fewer than MIN_BIN_N chunks is left alone (identity). Where the bin's mean predicted time is at least
    ADD_BELOW_S the correction is multiplicative, stretch = sum(actual) / sum(predicted) clipped to RATIO_CLIP (the
    audit's probe ratio pred/actual of 0.78-0.80 on the top rungs is a stretch of 1.25-1.28); below it (small chunks, whose
    time is dominated by the round trip) it is additive, shift = mean(actual) - mean(predicted) clipped to [0, MAX_SHIFT_S]."""
    a = np.asarray(pairs, dtype=np.float64).reshape(len(pairs), -1)[:, :3]   # size, raw predicted mean, actual
    n_bins = len(SIZE_EDGES_PKTS) + 1
    idx = np.asarray([size_bin(s) for s in a[:, 0]], dtype=int)
    stretch_, shift_, count, pred, act = [], [], [], [], []
    for k in range(n_bins):
        m = idx == k
        n = int(m.sum())
        count.append(n)
        pm, am = (float(a[m, 1].mean()), float(a[m, 2].mean())) if n else (float("nan"), float("nan"))
        pred.append(pm)
        act.append(am)
        c, sh = 1.0, 0.0
        if n >= MIN_BIN_N:
            if pm >= ADD_BELOW_S:
                c = float(min(max(am / max(pm, 1e-9), RATIO_CLIP[0]), RATIO_CLIP[1]))
            else:
                sh = float(min(max(am - pm, 0.0), MAX_SHIFT_S))
        stretch_.append(c)
        shift_.append(sh)
    return {"edges": list(SIZE_EDGES_PKTS), "stretch": stretch_, "shift_s": shift_, "n": count, "pred_mean_s": pred,
            "actual_mean_s": act, "pairs": int(len(a)), "min_bin_n": MIN_BIN_N, "clip": list(RATIO_CLIP),
            "add_below_s": ADD_BELOW_S, "max_shift_s": MAX_SHIFT_S}


# ------------------------------------------------------------------------------------------------ send-time buffer
class SendBuffer:
    """BBA / BOLA decide on the buffer the download will start with: ``min(buffer, cap - segment)`` while playing
    (fairness-6; the planners have had this since A1: ``fugu13.py`` docstring, ``rcabr9``)."""

    def __init__(self, inner: Any, ladder: Any = None) -> None:
        lad = ladder or Config().ladder
        self.inner, self.cap = inner, float(lad.buffer_cap_s - lad.segment_duration_s)
        self.name = f"{inner.name}+sendbuf"

    def reset(self) -> None:
        self.inner.reset()

    def decide(self, state: State) -> int:
        if REAL_TIME_PLAYBACK and state.playing and state.buffer_s > self.cap:
            state = replace(state, buffer_s=self.cap)
        return int(self.inner.decide(state))


# ------------------------------------------------------------------------------------------------ specs and building
def _pa() -> Any:
    import planner_ablation
    return planner_ablation


def fugu_spec(objective: str = "ssim", mu: float | None = None, startup: str = "lowest", bias: str | None = None,
              horizon: int = 5) -> dict[str, Any]:
    s: dict[str, Any] = {"kind": "fugu14", "ttp": "pipeline/p13/fugu_ttp.json", "objective": objective,
                         "startup": startup, "horizon": horizon}
    if mu is not None:
        s["mu"] = float(mu)
    if bias:
        s["bias"] = bias
    return s


def comparator_specs(bias_dir: Path | None = None) -> dict[str, dict[str, Any]]:
    """The comparators of the hardening experiment, by label (the R13 pool and TTP-MPC are NOT repeated here)."""
    import specs13
    import specs8
    pool = specs13.pool()
    bf = (lambda n: str(bias_dir / f"bias_{n}.json")) if bias_dir else (lambda n: None)   # noqa: E731
    return {
        # Fugu with its real objective, re-chosen / corrected in the ways fairness-3 / fairness-10 ask
        "fugu_own": fugu_spec("ssim", startup="own"),
        "fugu_bc": fugu_spec("ssim", bias=bf("fugu")),
        # Fugu-linear: Puffer's planner on the linear QoE the study scores
        "fugulin": fugu_spec("linear", mu=16.0),
        "fugulin_mu32": fugu_spec("linear", mu=32.0),
        "fugulin_bc": fugu_spec("linear", mu=16.0, bias=bf("fugulin")),
        # stall-conservative frozen settings (fairness-1: tune8 grid points the audit names)
        "mpc_h8": {"kind": "mpc8", "horizon": 8, "mu": 24.0, "startup": "lowest"},
        "robustmpc_h8": {"kind": "robustmpc8", "horizon": 8, "mu": 16.0, "startup": "own"},
        "bola_bt12": {"kind": "bola", "buffer_target_s": 12.0, "startup": "lowest"},
        # decision-time vs send-time buffer for BBA and BOLA (fairness-6)
        "bba_send": {"kind": "sendbuf", "inner": pool["bba"]},
        "bola_send": {"kind": "sendbuf", "inner": specs8.comparators()["bola"]},
    }


def from_name(name: str) -> dict[str, Any]:
    """Names a ``realplayer14`` control.py would resolve: a hardening comparator label (``fugulin``, ``fugu_bc`` ...,
    with the bias tables in ``results_comparator_hardening/bias_*.json``) or ``trig14:<label>:s<k>`` = that comparator
    given r11c seed k's learned trigger."""
    import os
    here = Path(__file__).resolve().parent
    specs = comparator_specs(Path(os.environ.get("CH_BIAS_DIR", str(here / "results_comparator_hardening" / "full"))))
    if name.startswith("trig14:"):
        _, label, seed = name.split(":")
        import cand13
        return _pa().with_trigger(specs[label], cand13.specs("r11c")[f"ml_{seed}"])
    return specs[name]


def build14(spec: dict[str, Any]) -> Any:
    """A fugu14 / sendbuf spec here (the trigger keys of ``planner_ablation.with_trigger`` are honoured for fugu14);
    anything else through ``planner_ablation.build`` (which falls through to ``specs13.build`` / ``r11.build``)."""
    pa = _pa()
    kind = spec.get("kind")
    if kind == "sendbuf":
        return SendBuffer(build14(spec["inner"]))
    if kind != "fugu14":
        return pa.build(spec)
    import metrics13
    from startup_fairness import StartupLowest
    lad = Config().ladder
    bias = None
    if spec.get("bias"):
        p = Path(spec["bias"])
        if not p.exists():
            raise FileNotFoundError(f"bias table {p} missing (run the experiment's fit stage first)")
        bias = json.loads(p.read_text())
    pol: Any = FuguObjective(TTP13.load(Path(pa.REPO) / spec["ttp"]), lad, metrics13.table(), name=str(spec.get("name", "fugu14")),
                             horizon=int(spec.get("horizon", 5)), objective=spec["objective"], mu=spec.get("mu"),
                             bias=bias, record=bool(spec.get("record", False)))
    pol.fetch_rule = None
    pol = StartupLowest(pol) if spec.get("startup", "own") == "lowest" else pol
    if "abandon" in spec:                                      # comparator + the ML's trigger (fairness-5)
        from abr.eval.abandon11 import fetch_learned11
        from abr.policy.stallnet import StallNet
        rule, args = spec["abandon"]
        if rule != "learned11":
            raise ValueError("only learned11 is attached")
        ts, margin, fill, guard, min_k, smk, persist = args
        pol = pa.Tracked13(pol)
        pol.fetch_rule = fetch_learned11(pol, StallNet(str(Path(pa.REPO) / spec["abandon_net"])),
                                         float(spec["abandon_threshold"]) * float(ts), float(margin), float(fill),
                                         float(guard), float(min_k), float(smk), int(persist))
    return pol
