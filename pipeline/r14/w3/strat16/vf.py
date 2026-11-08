"""strat16 value function V(state): feature construction for a ROLLOUT LEAF, the numpy MLP, and the return target.  Development only.

A rollout leaf is a sim_b state (buffer, playing, last rung, segments delivered, ABANDON_LOAD remaining) H segments after the decision; no real State object exists
there.  V therefore uses a SUBSET of imit15/feat.py's feature vector (same column semantics, same float16 precision):
  STATE columns (recomputed at the leaf from the sim_b state and the real size/VMAF tables): buf, playing, k, in_ab, ab_rem, last one-hot(8), size{0,1,2}_r*, vmaf{0,1,2}_r*
  CTX columns (taken from the ROOT decision, i.e. what the decider observed when it decided, H+1 segments before the leaf): n_hist, rtt, slow, lvl, tput0-7, dl0-7, fc (30)
  dropped (not defined at a leaf): since_sw, ecov_*, cov_rel, trig*, nrep*, dlest*.
Training pairs the state columns of decision k with the context columns of decision k - lag, lag in [1, MAXLAG]: the same covariate shift as at serving time.

TARGET (per decision k >= 1 of a recorded session, objective of the screen):  y_k = discounted AVERAGE per-segment reward from k to the end,
    r_j = VMAF[final rung of j][j] - lam * (stall charged to j),   y_k = sum_{j>=k} g^(j-k) r_j / sum_{j>=k} g^(j-k)
and the terminal value added to a rollout J (VMAF points) is  w * y_hat * rem_eff(k_end),  rem_eff(k) = sum_{j=k}^{K-1} g^(j-k):  an estimate of the discounted
return of segments k_end..K-1 under the BEHAVIOUR policy (V^pi, not V*).  Served at the end of the rollout, k_end = nmax + 1; 0 once the rollout reaches the video end.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
for p in (W3 / "imit15", W3 / "cand15", W3 / "sim15", W3 / "sim14"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))
import feat as FT  # noqa: E402

N = FT.N
NAMES = FT.FEAT_NAMES
_ix = {n: i for i, n in enumerate(NAMES)}
SCAL_STATE = ("buf", "playing", "k", "in_ab", "ab_rem")
STATE_IDX = np.array([_ix[n] for n in SCAL_STATE] + [_ix[f"last{r}"] for r in range(N)]
                     + [_ix[f"size{j}_r{r}"] for j in range(3) for r in range(N)] + [_ix[f"vmaf{j}_r{r}"] for j in range(3) for r in range(N)])
CTX_IDX = np.array([_ix[n] for n in ("n_hist", "rtt", "slow", "lvl")] + [_ix[f"tput{j}"] for j in range(8)] + [_ix[f"dl{j}"] for j in range(8)]
                   + [i for i, n in enumerate(NAMES) if n.startswith("fc_t")])
USE_IDX = np.concatenate([STATE_IDX, CTX_IDX])            # column order of the VF input
NS, NC = len(STATE_IDX), len(CTX_IDX)
MAXLAG = 12
GAMMA = 0.97
K_SEG = 50


def rem_eff(k_end: np.ndarray | int, K: int = K_SEG, gamma: float = GAMMA) -> np.ndarray:
    n = np.maximum(K - np.asarray(k_end, float), 0.0)
    return (1.0 - gamma ** n) / (1.0 - gamma)


def targets(r: np.ndarray, gamma: float = GAMMA) -> np.ndarray:
    """r (K,) per-segment reward of a session -> y (K,) discounted average reward-to-go from every index (see the module docstring)."""
    K = len(r)
    y = np.zeros(K)
    num = den = 0.0
    for j in range(K - 1, -1, -1):
        num = r[j] + gamma * num
        den = 1.0 + gamma * den
        y[j] = num / den
    return y


class Tables:
    """size / VMAF blocks of the feature vector for any segment index k (feat.build: size = row of sizes_ahead / 1000, j = 0..2; vmaf = VMAF[r][(k+j) % len] / 100)."""

    def __init__(self, K: int = K_SEG + 4) -> None:
        import ladder14 as L
        self.vmaf = np.asarray(L.VMAF, float)
        self.sizes = [np.asarray(s, float) for s in L.SIZES_KBIT]
        self.K = K
        blk = np.zeros((K, 6 * N), np.float32)
        for k in range(K):
            for j in range(3):
                blk[k, j * N:(j + 1) * N] = [self.sizes[r][(k + j) % len(self.sizes[r])] / 1000.0 for r in range(N)]
                blk[k, (3 + j) * N:(4 + j) * N] = [self.vmaf[r][(k + j) % self.vmaf.shape[1]] / 100.0 for r in range(N)]
        self.blk = blk.astype(np.float16).astype(np.float32)


def leaf_matrix(x_root: np.ndarray, buf: np.ndarray, playing: np.ndarray, last: np.ndarray, k_end: np.ndarray, ab_rem: np.ndarray, tab: Tables) -> np.ndarray:
    """(n, len(USE_IDX)) float32 VF inputs for n leaves sharing the root context x_root (the root decision's imit15 feature vector, (D,))."""
    n = len(buf)
    M = np.empty((n, len(USE_IDX)), np.float32)
    M[:, NS:] = x_root[CTX_IDX][None, :]
    M[:, 0] = np.asarray(buf, float) / 30.0
    M[:, 1] = np.asarray(playing, float)
    M[:, 2] = np.asarray(k_end, float) / 50.0
    M[:, 3] = (np.asarray(ab_rem) > 1e-9).astype(float)
    M[:, 4] = np.asarray(ab_rem, float) / 10.0
    M[:, 5:5 + N] = 0.0
    M[np.arange(n), 5 + np.asarray(last, int)] = 1.0
    M[:, 5 + N:NS] = tab.blk[np.minimum(np.asarray(k_end, int), tab.K - 1)]
    return M


def pair_matrix(X: np.ndarray, idx_state: np.ndarray, idx_ctx: np.ndarray) -> np.ndarray:
    """Training inputs: state columns of rows idx_state, context columns of rows idx_ctx (same session, idx_ctx = idx_state - lag)."""
    return np.concatenate([X[idx_state][:, STATE_IDX], X[idx_ctx][:, CTX_IDX]], axis=1).astype(np.float32)


class VFNet:
    """numpy MLP from an npz (mean, std, W0 b0 ..., D_in, lam, gamma, K): scalar y_hat per row."""

    def __init__(self, path: str | Path) -> None:
        z = np.load(path)
        self.mean, self.std = z["mean"].astype(np.float32), z["std"].astype(np.float32)
        self.L = []
        j = 0
        while f"W{j}" in z.files:
            self.L.append((z[f"W{j}"].astype(np.float32), z[f"b{j}"].astype(np.float32)))
            j += 1
        assert int(z["D_in"]) == len(USE_IDX), "model input differs from vf.py"
        self.lam, self.gamma = float(z["lam"]), float(z["gamma"])
        assert abs(self.gamma - GAMMA) < 1e-9, "gamma of the model differs from vf.GAMMA"

    def __call__(self, M: np.ndarray) -> np.ndarray:
        h = (M.astype(np.float32) - self.mean) / self.std
        for j, (W, b) in enumerate(self.L):
            h = h @ W + b
            if j < len(self.L) - 1:
                h = np.maximum(h, 0.0)
        return h[:, 0].astype(np.float64)
