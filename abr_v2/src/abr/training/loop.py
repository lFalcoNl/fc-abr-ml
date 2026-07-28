"""Supervised training loop: distill the offline teacher into the causal network.

Three losses on the shared representation: a safe-set-masked cross-entropy to the teacher's rung (the model
is only ever asked to rank within the certified-safe set, which is exactly its runtime domain), a per-rung
BCE to the teacher's stall indicators (the calibrated veto signal), and an auxiliary predictor loss
(regression on near-future throughput/buffer/rtt/pressure plus BCE on drop/recovery). Selection is on the
END TASK, not the proxy: the val model is chosen by simulated QoE on the disjoint val seeds among epochs
that clear a rank-accuracy gate, so we never ship a model that imitates well yet stalls. Nothing here ever
touches the eval seeds.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import torch
from torch import Tensor, nn

from abr.config import LadderConfig, ModelConfig, PolicyConfig, TrainConfig
from abr.data.traces import Trace
from abr.eval.metrics import aggregate_qoe, rebuffer_ratio
from abr.eval.simulator import SimConfig, simulate
from abr.model.network import ABRNetwork
from abr.policy.neural import NeuralPolicy
from abr.training.dataset import Dataset, build_dataset


@dataclass
class EpochRecord:
    """Per-epoch training log line."""

    epoch: int
    train_loss: float
    val_rank_acc: float
    val_qoe_mu16: float = float("nan")
    val_rebuffer_ratio: float = float("nan")


@dataclass
class TrainResult:
    """Outcome of training: the selected weights and the full history."""

    state_dict: dict[str, Tensor]
    model_cfg: ModelConfig
    n_features: int
    n_rungs: int
    best_epoch: int
    best_val_qoe: float
    best_val_rank_acc: float
    history: list[EpochRecord] = field(default_factory=list)


def _masked_cross_entropy(logits: Tensor, mask: Tensor, target: Tensor, smoothing: float) -> Tensor:
    """Cross-entropy to ``target`` over the masked (certified-safe) rungs only."""
    neg_inf = torch.finfo(logits.dtype).min
    masked = torch.where(mask > 0, logits, torch.full_like(logits, neg_inf))
    log_probs = torch.log_softmax(masked, dim=1)
    n_safe = mask.sum(dim=1, keepdim=True).clamp(min=1.0)
    smooth = (mask / n_safe) * smoothing
    onehot = torch.zeros_like(logits).scatter(1, target.unsqueeze(1), 1.0)
    soft_target = (1.0 - smoothing) * onehot + smooth
    return -(soft_target * log_probs).sum(dim=1).mean()


def _predictor_loss(pred: Tensor, target: Tensor) -> Tensor:
    """MSE on the regression dims (all but the last two) + BCE on the drop/recovery dims (last two)."""
    reg = nn.functional.mse_loss(pred[:, :-2], target[:, :-2])
    prob = nn.functional.binary_cross_entropy(pred[:, -2:].clamp(1e-6, 1 - 1e-6), target[:, -2:])
    return reg + prob


def _rank_accuracy(model: ABRNetwork, ds: Dataset, device: torch.device) -> float:
    """Fraction of val states where the masked argmax equals the teacher rung."""
    if len(ds) == 0:
        return 0.0
    model.eval()
    with torch.no_grad():
        x = torch.from_numpy(ds.x).to(device)
        mask = torch.from_numpy(ds.safe_mask).to(device)
        logits = model(x).actor_logits
        neg_inf = torch.finfo(logits.dtype).min
        masked = torch.where(mask > 0, logits, torch.full_like(logits, neg_inf))
        pred = masked.argmax(dim=1).cpu().numpy()
    return float(np.mean(pred == ds.y_rung))


def _val_simulation(model: ABRNetwork, val_traces: list[Trace], ladder: LadderConfig,
                    policy_cfg: PolicyConfig, mu: float) -> tuple[float, float]:
    """End-task val metric: mean QoE and mean rebuffer ratio of the NeuralPolicy over the val traces."""
    pol = NeuralPolicy(model, ladder, policy_cfg, name="neural")
    sessions = [simulate(pol, tr, ladder, SimConfig(policy=policy_cfg)) for tr in val_traces]
    return aggregate_qoe(sessions, mu), float(np.mean([rebuffer_ratio(s) for s in sessions]))


def train(
    train_traces: list[Trace],
    val_traces: list[Trace],
    train_cfg: TrainConfig | None = None,
    model_cfg: ModelConfig | None = None,
    ladder: LadderConfig | None = None,
    policy_cfg: PolicyConfig | None = None,
    sim_every: int = 3,
    mu: float = 16.0,
) -> TrainResult:
    """Train the network by imitation and select the best epoch by simulated val QoE."""
    train_cfg = train_cfg or TrainConfig()
    model_cfg = model_cfg or ModelConfig()
    ladder = ladder or LadderConfig()
    policy_cfg = policy_cfg or PolicyConfig()
    torch.manual_seed(train_cfg.seed)
    device = torch.device("cpu")

    train_ds = build_dataset(train_traces, ladder, policy_cfg, predictor_dims=model_cfg.predictor_dims)
    val_ds = build_dataset(val_traces, ladder, policy_cfg, predictor_dims=model_cfg.predictor_dims,
                           behaviors=("teacher",))
    model = ABRNetwork(model_cfg, train_ds.x.shape[2], ladder.n_rungs).to(device)
    opt = torch.optim.Adam(model.parameters(), lr=train_cfg.lr, weight_decay=train_cfg.weight_decay)

    x = torch.from_numpy(train_ds.x)
    y_rung = torch.from_numpy(train_ds.y_rung)
    y_stall = torch.from_numpy(train_ds.y_stall)
    y_pred = torch.from_numpy(train_ds.y_pred)
    mask = torch.from_numpy(train_ds.safe_mask)
    n = len(train_ds)
    rng = np.random.default_rng(train_cfg.seed)

    best = TrainResult(model.state_dict(), model_cfg, train_ds.x.shape[2], ladder.n_rungs, -1,
                       float("-inf"), 0.0)
    for epoch in range(train_cfg.epochs):
        model.train()
        order = rng.permutation(n)
        total = 0.0
        for start in range(0, n, train_cfg.batch_size):
            idx = order[start:start + train_cfg.batch_size]
            bx, brung, bstall, bpred, bmask = x[idx], y_rung[idx], y_stall[idx], y_pred[idx], mask[idx]
            out = model(bx)
            loss = (
                train_cfg.actor_coef * _masked_cross_entropy(out.actor_logits, bmask, brung,
                                                             train_cfg.label_smoothing)
                + train_cfg.stall_risk_coef * nn.functional.binary_cross_entropy(
                    out.stall_risk.clamp(1e-6, 1 - 1e-6), bstall)
                + train_cfg.predictor_coef * _predictor_loss(out.predictor, bpred)
            )
            opt.zero_grad()
            loss.backward()  # type: ignore[no-untyped-call]  # torch stubs mark Tensor.backward untyped
            nn.utils.clip_grad_norm_(model.parameters(), train_cfg.grad_clip)
            opt.step()
            total += float(loss) * len(idx)

        rank_acc = _rank_accuracy(model, val_ds, device)
        rec = EpochRecord(epoch=epoch, train_loss=total / max(1, n), val_rank_acc=rank_acc)
        run_sim = (epoch % sim_every == 0) or (epoch == train_cfg.epochs - 1)
        if run_sim and rank_acc >= train_cfg.min_rank_acc_gate:
            qoe, rr = _val_simulation(model, val_traces, ladder, policy_cfg, mu)
            rec.val_qoe_mu16, rec.val_rebuffer_ratio = qoe, rr
            if qoe > best.best_val_qoe:
                best = TrainResult({k: v.detach().clone() for k, v in model.state_dict().items()},
                                   model_cfg, train_ds.x.shape[2], ladder.n_rungs, epoch, qoe, rank_acc)
        best.history.append(rec)

    if best.best_epoch < 0:  # gate never cleared: fall back to the last epoch's weights
        qoe, _ = _val_simulation(model, val_traces, ladder, policy_cfg, mu)
        best = TrainResult({k: v.detach().clone() for k, v in model.state_dict().items()},
                           model_cfg, train_ds.x.shape[2], ladder.n_rungs, train_cfg.epochs - 1, qoe,
                           best.history[-1].val_rank_acc if best.history else 0.0, best.history)
    return best
