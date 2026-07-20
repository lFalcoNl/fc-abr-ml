"""
Pensieve's published actor-critic architecture (Mao et al., SIGCOMM 2017, Fig. 4).

Actor and critic are SEPARATE networks with the same trunk shape, exactly as in
the released implementation (sim/a3c.py) -- no shared trunk.

Trunk, on the S_INFO x S_LEN = 6 x 8 state tensor:

    row 0  last chunk bitrate      -> FC(128), relu          (scalar, last slot)
    row 1  current buffer level    -> FC(128), relu          (scalar, last slot)
    row 2  past-8 throughputs      -> Conv1d(1 -> 128, k=4), relu, flatten
    row 3  past-8 download times   -> Conv1d(1 -> 128, k=4), relu, flatten
    row 4  next-chunk sizes/rung   -> Conv1d(1 -> 128, k=4), relu, flatten
    row 5  chunks remaining        -> FC(128), relu          (scalar, last slot)

    concat -> FC(128), relu -> head

Head: actor = FC(A_DIM) + softmax; critic = FC(1) linear.

With S_LEN = 8 and A_DIM = 8 every conv produces 8 - 4 + 1 = 5 positions, so each
conv branch flattens to 5 * 128 = 640 and the merge is 128+128+640+640+640+128 = 2304.
"""

from __future__ import annotations

import torch
import torch.nn as nn
import torch.nn.functional as F

S_INFO = 6
S_LEN = 8
A_DIM = 8
FEATURE_NUM = 128
CONV_KERNEL = 4


class _Trunk(nn.Module):
    def __init__(self, a_dim: int = A_DIM):
        super().__init__()
        self.a_dim = a_dim
        self.fc_bitrate = nn.Linear(1, FEATURE_NUM)
        self.fc_buffer = nn.Linear(1, FEATURE_NUM)
        self.conv_tput = nn.Conv1d(1, FEATURE_NUM, CONV_KERNEL)
        self.conv_dtime = nn.Conv1d(1, FEATURE_NUM, CONV_KERNEL)
        self.conv_sizes = nn.Conv1d(1, FEATURE_NUM, CONV_KERNEL)
        self.fc_remain = nn.Linear(1, FEATURE_NUM)

        conv_out = (S_LEN - CONV_KERNEL + 1) * FEATURE_NUM
        conv_out_sizes = (a_dim - CONV_KERNEL + 1) * FEATURE_NUM
        merged = FEATURE_NUM * 3 + conv_out * 2 + conv_out_sizes
        self.fc_merge = nn.Linear(merged, FEATURE_NUM)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (B, S_INFO, S_LEN)
        b0 = F.relu(self.fc_bitrate(x[:, 0:1, -1]))
        b1 = F.relu(self.fc_buffer(x[:, 1:2, -1]))
        b2 = F.relu(self.conv_tput(x[:, 2:3, :])).flatten(1)
        b3 = F.relu(self.conv_dtime(x[:, 3:4, :])).flatten(1)
        b4 = F.relu(self.conv_sizes(x[:, 4:5, : self.a_dim])).flatten(1)
        b5 = F.relu(self.fc_remain(x[:, 5:6, -1]))
        merged = torch.cat([b0, b1, b2, b3, b4, b5], dim=1)
        return F.relu(self.fc_merge(merged))


class ActorNetwork(nn.Module):
    """Outputs action probabilities over the ladder rungs."""

    def __init__(self, a_dim: int = A_DIM):
        super().__init__()
        self.trunk = _Trunk(a_dim)
        self.head = nn.Linear(FEATURE_NUM, a_dim)

    def logits(self, x: torch.Tensor) -> torch.Tensor:
        return self.head(self.trunk(x))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # softmax on the graph so the exported ONNX emits probabilities directly,
        # matching how the project's own model exports `actor_probs`.
        return F.softmax(self.head(self.trunk(x)), dim=-1)


class CriticNetwork(nn.Module):
    """Outputs the state value estimate."""

    def __init__(self, a_dim: int = A_DIM):
        super().__init__()
        self.trunk = _Trunk(a_dim)
        self.head = nn.Linear(FEATURE_NUM, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.head(self.trunk(x)).squeeze(-1)


def count_params(module: nn.Module) -> int:
    return sum(p.numel() for p in module.parameters())
