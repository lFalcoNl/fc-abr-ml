"""
u2_selector.py -- FC-ABR 2.0 experiment U2: the LEARNED constrained in-set
selector and its shared feature extractor.

Integrity contract
-------------------
The SAFETY object (the soft buffer-reachability certificate, certified_safe_set_soft
in the frozen soft_certificate.py) stays NON-learned. This module only replaces the
greedy-top in-set rule with a supervised selector whose logits are HARD-MASKED to the
certified-safe set before argmax, so every action this policy can emit is provably in
the same safe set the greedy baseline uses. The selector is trained by imitation of a
clairvoyant-DP target projected onto the safe set (see u2_target_gen.py); its held-out
generalization (train {7,42,123} -> gate 999) is the only evidence it is not eval-fit.

This file is NEW; it does not modify precursor_certificate.py or soft_certificate.py.

Feature parity
--------------
build_selector_features() is the SINGLE feature path used by BOTH the target-generation
recording rollout and the LearnedSelectorPolicy at inference, so there is no train/serve
skew. Every feature is CAUSAL (a function of already-measured telemetry, the buffer, and
the current certified-safe set); none reads the future.
"""
from __future__ import annotations

import os
import sys

import numpy as np
import torch
import torch.nn as nn

_HERE = os.path.dirname(os.path.abspath(__file__))
_FCABR = os.path.dirname(_HERE)
_PEN = os.path.join(os.path.dirname(_FCABR), "scopus", "pensieve")
for _p in (_FCABR, _PEN):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from sim import A_DIM, SEGMENT_DURATION_S, BUFFER_THRESH_S  # noqa: E402
from soft_certificate import certified_safe_set_soft  # noqa: E402

BPS_PER_MBPS = 1e6
GHIST = 4  # short throughput-history length carried into the feature vector


# --------------------------------------------------------------------------- #
# 1. Shared causal feature extractor (train == inference)
# --------------------------------------------------------------------------- #

def _safe_stats(safe_mask):
    sr = np.nonzero(safe_mask)[0]
    if sr.size:
        return int(sr.max()), int(sr.min()), int(sr.size)
    return 0, 0, 0


def build_selector_features(b0, bw_lcb, rtt_ub, last_quality, safe_mask, hist):
    """Fixed-length causal feature vector for the in-set selector.

    Inputs are exactly what SoftPrecursorFCABRPolicy computes internally at a
    decision: buffer b0 (s), LCB goodput bw_lcb (bits/s or None on cold start),
    rtt upper bound rtt_ub (s), last_quality (rung int), the certified-safe mask,
    and the LCB's telemetry history `hist` (list of tel dicts, oldest..newest).
    """
    top, bot, size = _safe_stats(safe_mask)
    lcb_valid = 1.0 if (bw_lcb is not None) else 0.0
    bw = (float(bw_lcb) / BPS_PER_MBPS) if bw_lcb is not None else 0.0  # Mb/s

    if hist:
        last = hist[-1]
        g_all = np.array([h["g_bps"] for h in hist], dtype=np.float64) / BPS_PER_MBPS
        g_recent = [float(v) for v in g_all[-GHIST:]]
    else:
        last = {"queue_ms": 0.0, "loss_frac": 0.0, "cross_frac": 0.0,
                "jitter_ms": 0.0, "rtt_ms": 0.0, "g_bps": 0.0}
        g_all = np.array([0.0])
        g_recent = []
    g_pad = [0.0] * (GHIST - len(g_recent)) + g_recent  # oldest-first, zero-padded

    feats = [
        float(b0),                       # buffer (s)
        bw,                              # LCB goodput (Mb/s)
        float(rtt_ub),                   # rtt upper bound (s)
        float(last_quality) / 7.0,       # last rung (normalised)
        top / 7.0,                       # top of certified-safe set
        bot / 7.0,                       # bottom of certified-safe set
        size / float(A_DIM),             # safe-set size
        lcb_valid,                       # cold-start indicator
        float(last["queue_ms"]) / 100.0,   # latest precursor telemetry
        float(last["loss_frac"]),
        float(last["cross_frac"]),
        float(last["jitter_ms"]) / 100.0,
        float(last["rtt_ms"]) / 100.0,
        g_pad[0], g_pad[1], g_pad[2], g_pad[3],  # short throughput history (Mb/s)
        float(g_all.mean()),
        float(g_all.min()),
        float(g_all.std()),
    ]
    return np.asarray(feats, dtype=np.float64)


def feature_dim():
    return 8 + 5 + GHIST + 3


FEATURE_NAMES = [
    "buffer_s", "bw_lcb_mbps", "rtt_ub_s", "last_quality", "top_safe", "bottom_safe",
    "safe_set_size", "lcb_valid", "queue_ms", "loss_frac", "cross_frac", "jitter_ms",
    "rtt_ms",
] + [f"g_hist_{i}" for i in range(GHIST)] + ["g_mean", "g_min", "g_std"]


# --------------------------------------------------------------------------- #
# 2. The small in-set selector MLP
# --------------------------------------------------------------------------- #

class SelectorMLP(nn.Module):
    """features -> logits over the 8 rungs (2 hidden layers by default)."""

    def __init__(self, in_dim, hidden=(64, 64), n_out=A_DIM):
        super().__init__()
        layers = []
        d = in_dim
        for h in hidden:
            layers += [nn.Linear(d, h), nn.ReLU()]
            d = h
        layers += [nn.Linear(d, n_out)]
        self.net = nn.Sequential(*layers)

    def forward(self, x):
        return self.net(x)


def save_selector(path, model, scaler, cfg):
    torch.save(model.state_dict(), path + ".pt")
    np.savez(path + ".scaler.npz", mu=scaler["mu"], sd=scaler["sd"])
    import json
    json.dump(cfg, open(path + ".json", "w"), indent=2, default=float)


def load_selector(path):
    import json
    cfg = json.load(open(path + ".json"))
    model = SelectorMLP(cfg["in_dim"], tuple(cfg["hidden"]))
    model.load_state_dict(torch.load(path + ".pt", map_location="cpu"))
    model.eval()
    sc = np.load(path + ".scaler.npz")
    scaler = {"mu": sc["mu"], "sd": sc["sd"]}
    return model, scaler, cfg


# --------------------------------------------------------------------------- #
# 3. Safe-set projection of a DP-optimal rung (the imitation target)
# --------------------------------------------------------------------------- #

def project_to_safe(dp_rung, safe_mask):
    """min(dp_rung, top_safe) then the nearest safe rung <= that (spec U2)."""
    sr = np.nonzero(safe_mask)[0]
    if sr.size == 0:
        return 0  # empty safe set -> rung-0 fallback (matches SoftPrecursorFCABRPolicy)
    top = int(sr.max())
    capped = min(int(dp_rung), top)
    cand = sr[sr <= capped]
    return int(cand.max()) if cand.size else int(sr.min())


# --------------------------------------------------------------------------- #
# 4. The learned constrained in-set policy
# --------------------------------------------------------------------------- #

class LearnedSelectorPolicy:
    """FC-ABR 2.0 U2 policy: identical LCB + soft certificate + up-cap as
    SoftPrecursorFCABRPolicy, but the in-set rung comes from a supervised selector
    whose logits are HARD-MASKED to the certified-safe set (non-safe rungs -> -inf)
    before argmax. Safety is preserved by construction.

    Calling convention matches the sim: __call__(state, obs, last_quality) -> int.
    """

    def __init__(self, video_sizes, lcb, selector, scaler, horizon=5, smooth=True,
                 max_up=3, tau=1.0):
        self.size_bits = np.asarray(video_sizes, dtype=np.float64) * 8.0
        self.n_chunks = self.size_bits.shape[1]
        self.lcb = lcb
        self.selector = selector
        self.scaler = scaler
        self.horizon = int(horizon)
        self.smooth = bool(smooth)
        self.max_up = int(max_up)
        self.tau = float(tau)
        # CUMULATIVE safety counters -- persist across episodes (reset() is called
        # once per episode by the eval harness, so per-episode counters alone would
        # only retain the last episode).
        self.cum_actions = 0
        self.cum_mask_violations = 0
        self.cum_empty_safe = 0
        self.reset()

    def reset(self):
        if hasattr(self.lcb, "reset"):
            self.lcb.reset()
        self.i = 0
        self.log = []
        # per-episode safety accounting
        self.n_actions = 0
        self.n_mask_violations = 0       # chosen (post-cap) outside a non-empty safe set
        self.n_empty_safe = 0

    def _horizon_sizes(self, start_idx):
        idx = [(start_idx + n) % self.n_chunks for n in range(self.horizon)]
        return self.size_bits[:, idx]

    def __call__(self, state, obs, last_quality):
        tel = obs.get("tel") if isinstance(obs, dict) else None
        if tel is not None and obs.get("delay", 0.0) > 0.0:
            self.lcb.observe(tel)
            self.i += 1
        bw_lcb = self.lcb.lcb()
        rtt_ub = self.lcb.rtt_ub() if hasattr(self.lcb, "rtt_ub") else 0.0
        b0 = float(obs["buffer"])
        sizes_h = self._horizon_sizes(self.i)
        safe = certified_safe_set_soft(b0, bw_lcb, rtt_ub, sizes_h, self.horizon, self.tau)
        sr = np.nonzero(safe)[0]
        top = int(sr.max()) if sr.size else 0

        feat = build_selector_features(b0, bw_lcb, rtt_ub, last_quality, safe, self.lcb.hist)
        x = (feat - self.scaler["mu"]) / self.scaler["sd"]
        with torch.no_grad():
            logits = self.selector(torch.tensor(x, dtype=torch.float32)[None, :]).numpy()[0]
        masked = np.where(safe, logits, -np.inf)
        if np.isfinite(masked).any():
            chosen_pre = int(np.argmax(masked))
        else:
            chosen_pre = 0  # empty safe set -> rung-0 fallback (same as greedy)

        chosen = chosen_pre
        if self.smooth and chosen > last_quality + self.max_up:
            chosen = last_quality + self.max_up  # same up-cap; down-shifts uncapped

        # ---- safety accounting (the mask must hold on every action) ----------
        self.n_actions += 1
        self.cum_actions += 1
        if sr.size == 0:
            self.n_empty_safe += 1
            self.cum_empty_safe += 1
        elif chosen not in sr:
            self.n_mask_violations += 1
            self.cum_mask_violations += 1

        self.log.append({
            "i": self.i, "buffer_before": b0,
            "bw_lcb_bps": float(bw_lcb) if bw_lcb is not None else None,
            "rtt_ub_s": float(rtt_ub), "certified_top": top,
            "safe_set_size": int(sr.size), "chosen_pre_cap": int(chosen_pre),
            "chosen": int(chosen), "last_quality": int(last_quality),
        })
        return int(chosen)
