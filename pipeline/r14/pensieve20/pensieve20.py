"""Pensieve (Mao et al., SIGCOMM 2017) as a comparator arm on the R19 ladder: the released actor network and the released
decision rule (hongzimao/pensieve @1120bb17, rl_server/rl_server_no_training.py, test/rl_no_training.py), with weights
retrained on this ladder by the released A3C procedure (r20_work/pensieve, PENSIEVE_PORT.md).  Numpy only (no torch / TF).

State (released, S_INFO 6 x S_LEN 8, rolled by one column per decision):
  [0,-1] last rung's nominal bitrate / top bitrate      [1,-1] buffer (s) / 10
  [2,-1] last chunk bytes / download ms / 1000          [3,-1] download s / 10
  [4,:A] next chunk size per rung (MB)                  [5,-1] min(chunks left, 50) / 50
Action: (cumsum(pi) > randint(1, 1000) / 1000).argmax() with a per-session RandomState(42) (the released server seeds 42 at start).
Interface: reset() per session; decide(state) at every new segment k >= 1 (the harness plays segment 0 at its fixed start rung).
``state`` needs last_rung, buffer_s, size_history_kbit, download_history_s (physics v4 State of abr.eval.simulator, or the browser
decider's MeasuredSession state, which builds the same State).  Segment k's sizes come from the media table (k % n_segments).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
WEIGHTS = HERE / "pensieve_r19_actor.npz"
META = HERE / "pensieve_r19_meta.json"
S_INFO, S_LEN = 6, 8
BUFFER_NORM_FACTOR, M_IN_K, RAND_RANGE, RANDOM_SEED = 10.0, 1000.0, 1000, 42


def _relu(x):
    return np.maximum(x, 0.0, dtype=np.float32)


class PensievePolicy:
    name = "pensieve"

    def __init__(self, sizes_kbit, n_video_chunks: int = 50, weights: Path = WEIGHTS, seed: int = RANDOM_SEED):
        weights = Path(weights)                                  # <stem>_actor.npz comes with <stem>_meta.json (sensitivity weights: _norepl_)
        meta = json.loads((META if weights == WEIGHTS else weights.with_name(weights.name.replace("_actor.npz", "_meta.json"))).read_text())
        raw = Path(weights).read_bytes()
        if hashlib.sha256(raw).hexdigest() != meta["actor_npz_sha256"]:
            raise RuntimeError("pensieve weights differ from pensieve_r19_meta.json")
        z = np.load(weights)
        self.W = {k: z[k].astype(np.float32) for k in z.files}
        self.bitrates = [float(b) for b in meta["video_bit_rate_kbps"]]
        self.a_dim = len(self.bitrates)
        self.cap = float(meta["chunk_til_video_end_cap"])
        self.sizes_bytes = [[float(x) * 125.0 for x in row] for row in sizes_kbit]          # kbit -> bytes
        assert len(self.sizes_bytes) == self.a_dim, (len(self.sizes_bytes), self.a_dim)
        for r, row in enumerate(meta["sizes_kbit_first"]):                                    # media check: same encode as training
            assert abs(sizes_kbit[r][0] - row) < 1e-6, ("ladder sizes differ from the training ladder", r)
        self.n_video = int(n_video_chunks)
        self.seed = seed
        self.reset()

    def reset(self) -> None:
        self.s = np.zeros((S_INFO, S_LEN), dtype=np.float64)
        self.k = 0
        self.rng = np.random.RandomState(self.seed)
        self.last_probs = None

    def probs(self, s: np.ndarray) -> np.ndarray:
        W, x = self.W, s.astype(np.float32)
        def fc(n, v):
            return v @ W[f"actor/{n}/W"] + W[f"actor/{n}/b"]
        def conv(n, v):                                   # tflearn conv_1d on a length-1 sequence: tap 1 only (see pensieve_torch.py)
            return v @ W[f"actor/{n}/W"][1, 0] + W[f"actor/{n}/b"]
        h = np.concatenate([_relu(fc("FullyConnected", x[0:1, -1])), _relu(fc("FullyConnected_1", x[1:2, -1])),
                            _relu(conv("Conv1D", x[2, :])), _relu(conv("Conv1D_1", x[3, :])),
                            _relu(conv("Conv1D_2", x[4, :self.a_dim])), _relu(fc("FullyConnected_2", x[4:5, -1]))])
        o = fc("FullyConnected_4", _relu(fc("FullyConnected_3", h)))
        e = np.exp(o - o.max())
        return (e / e.sum()).astype(np.float32)

    def observe(self, last_rung: int, buffer_s: float, chunk_kbit: float, download_s: float) -> None:
        """Roll the state with the chunk just downloaded (released rl_server: one column per decision)."""
        self.k += 1
        s = np.roll(self.s, -1, axis=1)
        delay_ms = max(float(download_s), 1e-6) * 1000.0
        s[0, -1] = self.bitrates[last_rung] / max(self.bitrates)
        s[1, -1] = buffer_s / BUFFER_NORM_FACTOR
        s[2, -1] = chunk_kbit * 125.0 / delay_ms / M_IN_K
        s[3, -1] = delay_ms / M_IN_K / BUFFER_NORM_FACTOR
        nxt = [row[self.k % len(row)] for row in self.sizes_bytes]
        s[4, :self.a_dim] = np.array(nxt) / M_IN_K / M_IN_K
        s[5, -1] = min(self.n_video - self.k, self.cap) / self.cap
        self.s = s

    def act(self) -> int:
        p = self.probs(self.s)
        self.last_probs = p
        return int((np.cumsum(p) > self.rng.randint(1, RAND_RANGE) / float(RAND_RANGE)).argmax())

    def decide(self, state) -> int:
        self.observe(int(state.last_rung), float(state.buffer_s), float(state.size_history_kbit[-1]), float(state.download_history_s[-1]))
        return self.act()

    def warmup(self) -> None:
        """One throw-away forward pass (loads pages / caches) without touching the session state or its RNG."""
        self.probs(np.zeros((S_INFO, S_LEN)))
