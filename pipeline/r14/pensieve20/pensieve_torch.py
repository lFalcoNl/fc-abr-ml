"""PyTorch re-implementation of the released Pensieve A3C networks and training rule (hongzimao/pensieve @1120bb17, sim/a3c.py,
sim/multi_agent.py), written so that the released TF1 checkpoint loads into it unchanged.

Faithful to the released graph, including its quirks:
  * tflearn conv_1d on inputs[:, r:r+1, :] sees a sequence of LENGTH 1 with S_LEN (or A_DIM) channels; with 'same' padding and a
    4-tap kernel only tap 1 touches the data, so each "Conv1D" is an affine map of the 8 (6) values.  We keep the 4-tap weight
    tensor (shape [4, 1, in, 128], as in the checkpoint) and use tap 1, which is exactly what TF computes.
  * split_5 reads inputs[:, 4:5, -1] (row 4 = next chunk sizes, last column), not row 5 (chunks left): the released network
    never sees the chunks-left feature.  Kept as released.
  * actor objective = sum_t log pi(a_t|s_t) * (-td_t) + beta * sum_t sum_a pi log(pi + 1e-6) (a SUM over the batch);
    critic loss = tflearn.mean_square = MEAN over the batch of (R - V)^2.
  * optimiser = tf.train.RMSPropOptimizer(lr) defaults: decay 0.9, momentum 0, epsilon 1e-10 inside the sqrt, rms slot
    initialised to ONES (TF1 behaviour); one optimiser step per agent batch (16 per central epoch).
  * initialisation = tflearn defaults: fully_connected W ~ truncated_normal(0, 0.02), conv_1d W ~ uniform_scaling
    (U(+-sqrt(3 / fan_in)), fan_in = 4 * 1 * in), all biases 0.
"""
from __future__ import annotations

import math

import numpy as np
import torch
import torch.nn.functional as F

GAMMA = 0.99
ENTROPY_EPS = 1e-6


def _trunc_normal(shape, std, g):
    t = torch.empty(shape)
    torch.nn.init.trunc_normal_(t, 0.0, std, -2 * std, 2 * std, generator=g)
    return t


def _uniform_scaling(shape, g):
    fan_in = int(np.prod(shape[:-1]))
    lim = math.sqrt(3.0 / fan_in)
    return (torch.rand(shape, generator=g) * 2 - 1) * lim


def init_params(prefix: str, a_dim: int, s_len: int, out_dim: int, seed: int) -> dict[str, torch.Tensor]:
    g = torch.Generator().manual_seed(seed)
    p = {}
    for name in ("FullyConnected", "FullyConnected_1", "FullyConnected_2"):     # split_0, split_1, split_5: 1 -> 128
        p[f"{prefix}/{name}/W"] = _trunc_normal((1, 128), 0.02, g)
        p[f"{prefix}/{name}/b"] = torch.zeros(128)
    for name, cin in (("Conv1D", s_len), ("Conv1D_1", s_len), ("Conv1D_2", a_dim)):   # split_2, split_3, split_4
        p[f"{prefix}/{name}/W"] = _uniform_scaling((4, 1, cin, 128), g)
        p[f"{prefix}/{name}/b"] = torch.zeros(128)
    p[f"{prefix}/FullyConnected_3/W"] = _trunc_normal((6 * 128, 128), 0.02, g)
    p[f"{prefix}/FullyConnected_3/b"] = torch.zeros(128)
    p[f"{prefix}/FullyConnected_4/W"] = _trunc_normal((128, out_dim), 0.02, g)
    p[f"{prefix}/FullyConnected_4/b"] = torch.zeros(out_dim)
    return p


def forward(p: dict[str, torch.Tensor], prefix: str, x: torch.Tensor, a_dim: int, softmax: bool) -> torch.Tensor:
    """x: [B, 6, S_LEN] float32 -> [B, A_DIM] probabilities (actor) or [B, 1] value (critic)."""
    def fc(name, v):
        return v @ p[f"{prefix}/{name}/W"] + p[f"{prefix}/{name}/b"]

    def conv(name, v):          # length-1 sequence, 'same' padding, 4 taps: only tap 1 sees the data
        return v @ p[f"{prefix}/{name}/W"][1, 0] + p[f"{prefix}/{name}/b"]
    s0 = F.relu(fc("FullyConnected", x[:, 0:1, -1]))
    s1 = F.relu(fc("FullyConnected_1", x[:, 1:2, -1]))
    s2 = F.relu(conv("Conv1D", x[:, 2, :]))
    s3 = F.relu(conv("Conv1D_1", x[:, 3, :]))
    s4 = F.relu(conv("Conv1D_2", x[:, 4, :a_dim]))
    s5 = F.relu(fc("FullyConnected_2", x[:, 4:5, -1]))          # released: row 4, last column (see module docstring)
    h = F.relu(fc("FullyConnected_3", torch.cat([s0, s1, s2, s3, s4, s5], dim=1)))
    o = fc("FullyConnected_4", h)
    return F.softmax(o, dim=1) if softmax else o


class TFRMSProp:
    """tf.train.RMSPropOptimizer(lr) with TF1 defaults (decay 0.9, momentum 0, eps 1e-10 inside sqrt, rms init 1)."""

    def __init__(self, params: list[torch.Tensor], lr: float, decay: float = 0.9, eps: float = 1e-10):
        self.params, self.lr, self.decay, self.eps = params, lr, decay, eps
        self.ms = [torch.ones_like(t) for t in params]

    @torch.no_grad()
    def apply(self, grads: list[torch.Tensor]) -> None:
        torch._foreach_mul_(self.ms, self.decay)
        torch._foreach_addcmul_(self.ms, grads, grads, value=1.0 - self.decay)
        den = torch._foreach_add(self.ms, self.eps)
        torch._foreach_sqrt_(den)
        upd = torch._foreach_div(grads, den)
        torch._foreach_add_(self.params, upd, alpha=-self.lr)


class Pensieve:
    """Actor + critic parameter sets with the released names; load_tf() takes the released checkpoint dict."""

    def __init__(self, a_dim: int, s_len: int = 8, seed: int = 0):
        self.a_dim, self.s_len = a_dim, s_len
        self.actor = init_params("actor", a_dim, s_len, a_dim, seed)
        self.critic = init_params("critic", a_dim, s_len, 1, seed + 1)

    def load_tf(self, tensors: dict[str, np.ndarray]) -> None:
        for d in (self.actor, self.critic):
            for k in d:
                v = torch.from_numpy(np.asarray(tensors[k], dtype=np.float32)).clone()
                assert v.shape == d[k].shape, (k, v.shape, d[k].shape)
                d[k] = v

    def state_dict(self) -> dict[str, torch.Tensor]:
        return {**{k: v.detach().clone() for k, v in self.actor.items()}, **{k: v.detach().clone() for k, v in self.critic.items()}}

    def load_state_dict(self, sd: dict[str, torch.Tensor]) -> None:
        for d in (self.actor, self.critic):
            for k in d:
                d[k] = sd[k].clone()

    @torch.no_grad()
    def probs(self, s: np.ndarray) -> np.ndarray:
        x = torch.from_numpy(np.asarray(s, dtype=np.float32).reshape(-1, 6, self.s_len))
        return forward(self.actor, "actor", x, self.a_dim, True).numpy()

    @torch.no_grad()
    def value(self, s: np.ndarray) -> np.ndarray:
        x = torch.from_numpy(np.asarray(s, dtype=np.float32).reshape(-1, 6, self.s_len))
        return forward(self.critic, "critic", x, self.a_dim, False).numpy()


def sample_action(prob: np.ndarray, rng: np.random.RandomState, rand_range: int = 1000) -> int:
    """Released rule (rl_no_training.py / multi_agent.py): (cumsum(p) > randint(1, RAND_RANGE) / RAND_RANGE).argmax()."""
    return int((np.cumsum(prob) > rng.randint(1, rand_range) / float(rand_range)).argmax())
