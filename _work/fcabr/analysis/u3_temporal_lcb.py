"""
u3_temporal_lcb.py -- FC-ABR 2.0 experiment U3: a TEMPORAL (GRU) throughput
predictor in place of the quantile MLP, keeping the EXACT conformal machinery so
the LCB is (hopefully) tighter at the SAME coverage.

Design contract (mirrors precursor_lcb.py so nothing downstream changes):
  * Same causal telemetry WINDOW (window = 8), but fed as a SEQUENCE, not the
    hand-crafted flattened feature vector. Per timestep, the six raw precursor
    signals the MLP hand-derives slopes/velocities from:
        [ g_bps/1e6 (Mb/s), rtt_ms/100, queue_ms/100, loss_frac, cross_frac,
          jitter_ms/100 ]
    The GRU learns the temporal structure (velocity/acceleration/trend) itself.
  * Same quantile TARGET as the current head: the alpha-quantile (alpha = delta_head
    = 0.1, exactly as models/lcb_precursor.json) of the label
        y = min effective channel goodput over the next H = 5 chunks (Mb/s),
    trained with the SAME pinball loss. So the one-sided CQR offset applies unchanged.
  * Same one-sided CQR calibration: score s_i = q_hat(x_i) - y_i, offset Q =
    ceil((1-delta)(n+1))/n empirical quantile (method="higher"). This is a verbatim
    copy of precursor_lcb.cqr_lower_offset's numeric core -- coverage >= 1-delta by
    construction for ANY predictor (Romano-Patterson-Candes 2019).
  * Same online API as PrecursorLCB: .observe(tel) / .lcb() / .rtt_ub() / .reset() /
    .point(), a settable .q offset, and .model / .scaler so the gate recalibrates q
    exactly as eval_soft.py / p7_control_mu16.py do for the MLP.

Held-out discipline: the GRU is trained on TRAINING seeds {7,42,123}, CQR-calibrated
on {123}, gated on {999}. The eight evaluation seeds are never loadable (loader guard).
"""

from __future__ import annotations

import json
import os
import sys

import numpy as np
import torch
import torch.nn as nn
from torch.nn.utils.rnn import pack_padded_sequence

_HERE = os.path.dirname(os.path.abspath(__file__))
_FCABR = os.path.dirname(_HERE)
_PEN = os.path.join(os.path.dirname(_FCABR), "scopus", "pensieve")
for _p in (_FCABR, _PEN):
    if _p not in sys.path:
        sys.path.insert(0, _p)

BPS_PER_MBPS = 1e6
N_STEP_FEATS = 6          # g, rtt, queue, loss, cross, jitter  (per timestep)
WINDOW = 8                # same telemetry window as precursor_lcb


# --------------------------------------------------------------------------- #
# 1. Per-timestep causal features (raw precursor signals, MLP-consistent units)
# --------------------------------------------------------------------------- #

def _step_vec(tel: dict) -> list:
    """The six raw precursor signals for one chunk, in the same units the MLP's
    build_features uses (Mb/s, 100 ms, fractions). The GRU derives temporal
    structure (velocity/accel/trend) internally."""
    return [
        tel["g_bps"] / BPS_PER_MBPS,   # Mb/s
        tel["rtt_ms"] / 100.0,
        tel["queue_ms"] / 100.0,
        tel["loss_frac"],
        tel["cross_frac"],
        tel["jitter_ms"] / 100.0,
    ]


def seq_from_hist(hist: list) -> np.ndarray | None:
    """(T, 6) float array from a telemetry window (oldest..newest). Returns None
    on cold start (< 2 chunks) -- byte-identical cold-start rule to
    precursor_lcb.build_features, so the certificate sees the same rung-0 cold
    start for both LCBs."""
    if hist is None or len(hist) < 2:
        return None
    return np.asarray([_step_vec(h) for h in hist], dtype=np.float64)


# --------------------------------------------------------------------------- #
# 2. GRU quantile head + pinball loss (same pinball objective as the MLP)
# --------------------------------------------------------------------------- #

class GRUQuantile(nn.Module):
    """Small GRU over the telemetry sequence -> one scalar quantile (Mb/s)."""

    def __init__(self, in_dim: int = N_STEP_FEATS, hidden: int = 64,
                 layers: int = 1):
        super().__init__()
        self.hidden = int(hidden)
        self.layers = int(layers)
        self.gru = nn.GRU(in_dim, hidden, num_layers=layers, batch_first=True)
        self.head = nn.Linear(hidden, 1)

    def forward(self, x, lengths=None):
        """x: (B, Lmax, in_dim). lengths: (B,) true lengths (packs padding away).
        Returns (B,) quantile prediction from the last real hidden state."""
        if lengths is not None:
            packed = pack_padded_sequence(x, lengths.cpu(), batch_first=True,
                                          enforce_sorted=False)
            _, h_n = self.gru(packed)
        else:
            _, h_n = self.gru(x)
        last = h_n[-1]                      # (B, hidden) last layer final state
        return self.head(last).squeeze(-1)


def pinball_loss(pred, target, alpha: float):
    """Identical to precursor_lcb.pinball_loss."""
    e = target - pred
    return torch.mean(torch.maximum(alpha * e, (alpha - 1.0) * e))


# --------------------------------------------------------------------------- #
# 3. Sequence scaler + padding
# --------------------------------------------------------------------------- #

def fit_step_scaler(seqs: list) -> dict:
    """Per-feature mean/std over ALL timesteps of ALL training sequences."""
    allsteps = np.concatenate([s for s in seqs], axis=0)
    mu = allsteps.mean(0)
    sd = allsteps.std(0)
    sd[sd < 1e-8] = 1.0
    return {"mu": mu, "sd": sd}


def _pad_batch(seqs: list, scaler: dict):
    """List of (T_i, 6) -> (padded (B, Lmax, 6) tensor, lengths tensor). Real
    timesteps are standardized; padding is zeros (ignored by pack_padded_sequence)."""
    mu, sd = scaler["mu"], scaler["sd"]
    lengths = np.array([len(s) for s in seqs], dtype=np.int64)
    Lmax = int(lengths.max())
    B = len(seqs)
    padded = np.zeros((B, Lmax, N_STEP_FEATS), dtype=np.float32)
    for i, s in enumerate(seqs):
        padded[i, : len(s)] = (s - mu) / sd
    return torch.tensor(padded), torch.tensor(lengths)


def fit_gru_quantile(seqs: list, y: np.ndarray, alpha: float, hidden: int = 64,
                     layers: int = 1, epochs: int = 300, lr: float = 3e-3,
                     weight_decay: float = 1e-4, batch: int = 256, seed: int = 0,
                     verbose: bool = False):
    """Fit a GRU to the alpha-quantile of y (Mb/s). Returns (model, scaler)."""
    torch.manual_seed(seed)
    np.random.seed(seed)
    scaler = fit_step_scaler(seqs)
    yt_all = np.asarray(y, dtype=np.float32)

    model = GRUQuantile(N_STEP_FEATS, hidden=hidden, layers=layers)
    opt = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=weight_decay)
    n = len(seqs)
    idx = np.arange(n)
    for ep in range(epochs):
        np.random.shuffle(idx)
        model.train()
        tot = 0.0
        for s in range(0, n, batch):
            b = idx[s:s + batch]
            bseqs = [seqs[j] for j in b]
            xb, lb = _pad_batch(bseqs, scaler)
            yb = torch.tensor(yt_all[b])
            opt.zero_grad()
            pred = model(xb, lb)
            loss = pinball_loss(pred, yb, alpha)
            loss.backward()
            opt.step()
            tot += float(loss) * len(b)
        if verbose and (ep % 50 == 0 or ep == epochs - 1):
            print(f"    epoch {ep:4d}  pinball={tot / n:.4f}")
    model.eval()
    return model, scaler


def predict_gru(model, scaler, seqs: list, batch: int = 4096) -> np.ndarray:
    """Quantile prediction (Mb/s) for a list of (T,6) sequences."""
    out = np.empty(len(seqs), dtype=np.float64)
    model.eval()
    with torch.no_grad():
        for s in range(0, len(seqs), batch):
            bseqs = seqs[s:s + batch]
            xb, lb = _pad_batch(bseqs, scaler)
            out[s:s + len(bseqs)] = model(xb, lb).numpy()
    return out


# --------------------------------------------------------------------------- #
# 4. One-sided CQR offset -- VERBATIM numeric core of precursor_lcb.cqr_lower_offset
# --------------------------------------------------------------------------- #

def cqr_offset_from_preds(q_hat: np.ndarray, ycal: np.ndarray, delta: float) -> float:
    """Q so that L(x)=q_hat(x)-Q has P(y>=L)>=1-delta. Byte-identical formula to
    precursor_lcb.cqr_lower_offset (only the predictor differs)."""
    scores = np.asarray(q_hat) - np.asarray(ycal)
    n = len(scores)
    if n == 0:
        return 0.0
    level = min(1.0, np.ceil((1.0 - delta) * (n + 1)) / n)
    return float(np.quantile(scores, level, method="higher"))


# --------------------------------------------------------------------------- #
# 5. Online LCB -- SAME API as precursor_lcb.PrecursorLCB
# --------------------------------------------------------------------------- #

class TemporalLCB:
    """GRU-backed drop-in replacement for PrecursorLCB. observe/lcb/rtt_ub/reset,
    a settable .q conformal offset, and .model/.scaler for gate recalibration."""

    def __init__(self, model, scaler, cqr_offset: float, window: int = WINDOW,
                 floor_bps: float = 1e4, rtt_window: int = 4,
                 rtt_inflate: float = 1.0):
        self.model = model
        self.scaler = scaler
        self.q = float(cqr_offset)
        self.window = int(window)
        self.floor_bps = float(floor_bps)
        self.rtt_window = int(rtt_window)
        self.rtt_inflate = float(rtt_inflate)
        self.reset()

    def reset(self):
        self.hist: list = []

    def observe(self, tel: dict):
        self.hist.append(dict(tel))
        if len(self.hist) > self.window:
            self.hist.pop(0)

    def lcb(self) -> float | None:
        seq = seq_from_hist(self.hist)
        if seq is None:
            return None
        pred_mbps = float(predict_gru(self.model, self.scaler, [seq])[0])
        lb_mbps = pred_mbps - self.q
        return max(self.floor_bps, lb_mbps * BPS_PER_MBPS)

    def rtt_ub(self) -> float:
        """Conservative recent RTT bound (s) -- identical to PrecursorLCB.rtt_ub."""
        if not self.hist:
            return 0.0
        recent = [h["rtt_ms"] for h in self.hist[-self.rtt_window:]]
        return (max(recent) * self.rtt_inflate) / 1000.0

    def point(self) -> float | None:
        if not self.hist:
            return None
        return float(np.mean([h["g_bps"] for h in self.hist]))

    def recalibrate(self, seqs: list, ycal: np.ndarray, delta: float) -> float:
        """Set self.q from calibration sequences, exactly as the gate does."""
        q_hat = predict_gru(self.model, self.scaler, seqs)
        self.q = cqr_offset_from_preds(q_hat, ycal, delta)
        return self.q


# --------------------------------------------------------------------------- #
# 6. Persistence
# --------------------------------------------------------------------------- #

def save_temporal_lcb(path: str, model, scaler, cqr_offset: float, cfg: dict):
    torch.save(model.state_dict(), path + ".pt")
    np.savez(path + ".scaler.npz", mu=scaler["mu"], sd=scaler["sd"])
    meta = {"cqr_offset": float(cqr_offset),
            "hidden": int(model.hidden), "layers": int(model.layers), **cfg}
    json.dump(meta, open(path + ".json", "w"), indent=2, default=float)


def load_temporal_lcb(path: str, window: int = WINDOW) -> TemporalLCB:
    meta = json.load(open(path + ".json"))
    model = GRUQuantile(N_STEP_FEATS, hidden=int(meta.get("hidden", 64)),
                        layers=int(meta.get("layers", 1)))
    model.load_state_dict(torch.load(path + ".pt", map_location="cpu"))
    model.eval()
    sc = np.load(path + ".scaler.npz")
    scaler = {"mu": sc["mu"], "sd": sc["sd"]}
    return TemporalLCB(model, scaler, meta["cqr_offset"], window=window,
                       rtt_window=int(meta.get("rtt_window", 4)),
                       rtt_inflate=float(meta.get("rtt_inflate", 1.0)))


# --------------------------------------------------------------------------- #
# 7. Sequence collection -- mirrors train_precursor_lcb.collect EXACTLY, but also
#    stores the raw window SEQUENCE per decision (so the GRU trains on the same
#    (decision, label) pairs the MLP would, verified by an assert in training).
# --------------------------------------------------------------------------- #

def collect_seq(env, policies, offsets, h_label: int) -> list:
    """Per-decision rows with BOTH the MLP feature vector ('feat', for parity) and
    the raw sequence ('seq'), plus the SAME causal label ('label' = min effective
    channel goodput over the next h_label chunks, Mb/s). Row order is identical to
    train_precursor_lcb.collect."""
    from sim import StateBuilder                     # noqa: E402
    from precursor_lcb import build_features          # noqa: E402
    sb = StateBuilder()
    rows = []
    for pol_name, pol in policies:
        for ti, tr in enumerate(env.traces):
            for off in offsets:
                env.reset(trace_idx=ti, start_ptr=off)
                state = sb.reset()
                if hasattr(pol, "reset"):
                    pol.reset()
                last_quality = 0
                obs = {
                    "delay": 0.0, "sleep": 0.0, "buffer": 0.0, "rebuf": 0.0,
                    "chunk_size": 0.0,
                    "next_chunk_sizes": env.video_sizes[:, 0].copy(),
                    "end_of_video": False, "chunks_remaining": env.total_chunks,
                }
                hist = []
                g_seq = []
                local = []
                for k in range(env.total_chunks):
                    feat = build_features(hist, use_precursor=True)
                    seq = seq_from_hist(hist)
                    quality = int(pol(state, obs, last_quality))
                    obs = env.step(quality)
                    tel = obs["tel"]
                    g_seq.append(tel["g_bps"] / BPS_PER_MBPS)
                    if feat is not None:            # same non-None gate as collect
                        local.append({"feat": feat, "seq": seq, "k": k,
                                      "profile": tr.name, "seed": tr.seed})
                    hist.append(tel)
                    if len(hist) > WINDOW:
                        hist.pop(0)
                    state = sb.update(quality, obs)
                    last_quality = quality
                    if obs["end_of_video"]:
                        break
                for r in local:
                    k = r["k"]
                    if k + h_label <= len(g_seq):
                        r["label"] = float(np.min(g_seq[k:k + h_label]))
                        rows.append(r)
    return rows


def seqs_labels(rows: list):
    """(list of (T,6) sequences, label array) from collect_seq rows."""
    seqs = [r["seq"] for r in rows]
    y = np.array([r["label"] for r in rows], dtype=np.float64)
    return seqs, y
