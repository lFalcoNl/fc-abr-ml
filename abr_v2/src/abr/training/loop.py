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

import math
from dataclasses import dataclass, field

import numpy as np
import torch
from torch import Tensor, nn

from abr.config import LadderConfig, ModelConfig, PolicyConfig, TrainConfig
from abr.data.traces import Trace
from abr.model.network import ABRNetwork
from abr.training.dataset import Dataset, build_dataset
from abr.training.select import DEFAULT_VETO_GRID, best_veto


@dataclass
class EpochRecord:
    """Per-epoch training log line."""

    epoch: int
    train_loss: float
    val_rank_acc: float
    val_qoe_mu16: float = float("nan")
    val_rebuffer_ratio: float = float("nan")
    val_veto_threshold: float = float("nan")  # the veto threshold that maximized this epoch's val QoE


@dataclass
class TrainResult:
    """Outcome of training: the selected weights, the chosen veto threshold, and the full history."""

    state_dict: dict[str, Tensor]
    model_cfg: ModelConfig
    n_features: int
    n_rungs: int
    best_epoch: int
    best_val_qoe: float
    best_val_rank_acc: float
    stall_veto_threshold: float = float("nan")  # val-selected decision threshold to serve with
    history: list[EpochRecord] = field(default_factory=list)


def _masked_cross_entropy(logits: Tensor, mask: Tensor, target: Tensor, smoothing: float,
                          weight: Tensor | None = None) -> Tensor:
    """Cross-entropy to ``target`` over the masked (certified-safe) rungs, with optional per-sample weight."""
    neg_inf = torch.finfo(logits.dtype).min
    masked = torch.where(mask > 0, logits, torch.full_like(logits, neg_inf))
    log_probs = torch.log_softmax(masked, dim=1)
    n_safe = mask.sum(dim=1, keepdim=True).clamp(min=1.0)
    smooth = (mask / n_safe) * smoothing
    onehot = torch.zeros_like(logits).scatter(1, target.unsqueeze(1), 1.0)
    soft_target = (1.0 - smoothing) * onehot + smooth
    per_sample = -(soft_target * log_probs).sum(dim=1)
    if weight is not None:
        return (per_sample * weight).sum() / weight.sum().clamp(min=1.0)
    return per_sample.mean()


def _cosine_warmup_scheduler(
    opt: torch.optim.Optimizer, total_steps: int, warmup_frac: float
) -> torch.optim.lr_scheduler.LambdaLR:
    """Linear warmup for ``warmup_frac`` of steps, then cosine decay to ~0."""
    warmup = max(1, int(total_steps * warmup_frac))

    def lr_lambda(step: int) -> float:
        if step < warmup:
            return (step + 1) / warmup
        progress = (step - warmup) / max(1, total_steps - warmup)
        return float(0.5 * (1.0 + math.cos(math.pi * min(1.0, progress))))

    return torch.optim.lr_scheduler.LambdaLR(opt, lr_lambda)


def _anticipation_weight(mask: Tensor, target: Tensor, weight: float) -> Tensor:
    """Per-sample weight: ``weight`` where the teacher stepped below top-of-safe, else 1.0."""
    top_safe = (mask * torch.arange(mask.shape[1], dtype=mask.dtype).unsqueeze(0)).argmax(dim=1)
    is_stepdown = (target < top_safe).to(mask.dtype)
    return 1.0 + (weight - 1.0) * is_stepdown


def _weighted_stall_bce(prob: Tensor, target: Tensor, pos_weight: float) -> Tensor:
    """Class-weighted BCE for the per-rung stall head.

    Fade-precursor labels are a rare positive class, and a missed fade (false negative) costs far more QoE
    at high mu than an over-eager veto (false positive), so the positive class is upweighted to make the
    head sensitive to precursors.
    """
    p = prob.clamp(1e-6, 1.0 - 1e-6)
    loss = -(pos_weight * target * p.log() + (1.0 - target) * (1.0 - p).log())
    mean_loss: Tensor = loss.mean()
    return mean_loss


def _pinball_loss(pred: Tensor, target: Tensor, tau: float) -> Tensor:
    """Quantile (pinball) loss: trains ``pred`` toward the tau-quantile of ``target``."""
    diff = target - pred
    loss: Tensor = torch.maximum(tau * diff, (tau - 1.0) * diff).mean()
    return loss


def _predictor_loss(pred: Tensor, target: Tensor, taus: tuple[float, ...]) -> Tensor:
    """Composite predictor loss.

    MSE on dims 0..3 (tp / buf / rtt / pressure), joint pinball on the quantile dims that follow
    (the multi-quantile throughput bounds the certificate consumes at runtime; multi-task quantile
    regression calibrates each tau better than a lone head), BCE on the drop/recovery dims (last two).

    ``taus`` comes from the model config and therefore from the checkpoint. It used to be a constant
    here and a second constant in the policy, which meant the training grid and the grid the
    certificate believed it was consuming could drift apart silently.
    """
    reg = nn.functional.mse_loss(pred[:, :4], target[:, :4])
    quant = torch.stack([_pinball_loss(pred[:, 4 + i], target[:, 4 + i], tau)
                         for i, tau in enumerate(taus)]).mean()
    prob = nn.functional.binary_cross_entropy(pred[:, -2:].clamp(1e-6, 1 - 1e-6), target[:, -2:])
    return reg + quant + prob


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


def train(
    train_traces: list[Trace],
    val_traces: list[Trace],
    train_cfg: TrainConfig | None = None,
    model_cfg: ModelConfig | None = None,
    ladder: LadderConfig | None = None,
    policy_cfg: PolicyConfig | None = None,
    sim_every: int = 3,
    mu: float = 16.0,
    veto_grid: tuple[float, ...] = DEFAULT_VETO_GRID,
    train_ds: Dataset | None = None,
    val_ds: Dataset | None = None,
    init_state_dict: dict[str, Tensor] | None = None,
) -> TrainResult:
    """Train by imitation; jointly select the best (epoch, veto threshold) by simulated val QoE.

    ``train_ds`` / ``val_ds`` may be prebuilt (e.g. the parallel build-data artifacts); when omitted they
    are built here from the trace lists. ``val_traces`` are always needed for the simulated selection.
    """
    train_cfg = train_cfg or TrainConfig()
    model_cfg = model_cfg or ModelConfig()
    ladder = ladder or LadderConfig()
    policy_cfg = policy_cfg or PolicyConfig()
    torch.manual_seed(train_cfg.seed)
    device = torch.device("cpu")

    if train_ds is None:
        train_ds = build_dataset(train_traces, ladder, policy_cfg, predictor_dims=model_cfg.predictor_dims)
    if val_ds is None:
        val_ds = build_dataset(val_traces, ladder, policy_cfg, predictor_dims=model_cfg.predictor_dims,
                               behaviors=("teacher",))
    model = ABRNetwork(model_cfg, train_ds.x.shape[2], ladder.n_rungs).to(device)
    if init_state_dict is not None:
        # warm start, for DAgger rounds that continue from the previous round's weights
        model.load_state_dict(init_state_dict)
    opt = torch.optim.Adam(model.parameters(), lr=train_cfg.lr, weight_decay=train_cfg.weight_decay)
    steps_per_epoch = max(1, (len(train_ds) + train_cfg.batch_size - 1) // train_cfg.batch_size)
    sched = _cosine_warmup_scheduler(opt, train_cfg.epochs * steps_per_epoch, train_cfg.lr_warmup_frac)

    x = torch.from_numpy(train_ds.x)
    y_rung = torch.from_numpy(train_ds.y_rung)
    y_stall = torch.from_numpy(train_ds.y_stall)
    y_pred = torch.from_numpy(train_ds.y_pred)
    mask = torch.from_numpy(train_ds.safe_mask)
    n = len(train_ds)
    rng = np.random.default_rng(train_cfg.seed)

    history: list[EpochRecord] = []
    best = TrainResult(model.state_dict(), model_cfg, train_ds.x.shape[2], ladder.n_rungs, -1,
                       float("-inf"), 0.0, policy_cfg.stall_veto_threshold)
    for epoch in range(train_cfg.epochs):
        model.train()
        order = rng.permutation(n)
        total = 0.0
        for start in range(0, n, train_cfg.batch_size):
            idx = order[start:start + train_cfg.batch_size]
            bx, brung, bstall, bpred, bmask = x[idx], y_rung[idx], y_stall[idx], y_pred[idx], mask[idx]
            out = model(bx)
            w = _anticipation_weight(bmask, brung, train_cfg.anticipation_weight)
            loss = (
                train_cfg.actor_coef * _masked_cross_entropy(out.actor_logits, bmask, brung,
                                                             train_cfg.label_smoothing, w)
                + train_cfg.stall_risk_coef * _weighted_stall_bce(
                    out.stall_risk, bstall, train_cfg.stall_pos_weight)
                + train_cfg.predictor_coef * _predictor_loss(out.predictor, bpred, model.quantile_taus)
            )
            opt.zero_grad()
            loss.backward()  # type: ignore[no-untyped-call]  # torch stubs mark Tensor.backward untyped
            nn.utils.clip_grad_norm_(model.parameters(), train_cfg.grad_clip)
            opt.step()
            sched.step()
            total += float(loss) * len(idx)

        rank_acc = _rank_accuracy(model, val_ds, device)
        rec = EpochRecord(epoch=epoch, train_loss=total / max(1, n), val_rank_acc=rank_acc)
        run_sim = (epoch % sim_every == 0) or (epoch == train_cfg.epochs - 1)
        if run_sim and rank_acc >= train_cfg.min_rank_acc_gate:
            vp = best_veto(model, val_traces, ladder, policy_cfg, mu, veto_grid)
            rec.val_qoe_mu16, rec.val_rebuffer_ratio, rec.val_veto_threshold = (
                vp.val_qoe, vp.val_rebuffer_ratio, vp.threshold)
            if vp.val_qoe > best.best_val_qoe:
                best = TrainResult({k: v.detach().clone() for k, v in model.state_dict().items()},
                                   model_cfg, train_ds.x.shape[2], ladder.n_rungs, epoch, vp.val_qoe,
                                   rank_acc, vp.threshold)
        # Heartbeat. Without this the loop is completely silent for its whole run,
        # which cannot be told apart from a hang by anything watching it.
        _msg = (f"[train] epoch {epoch + 1}/{train_cfg.epochs} "
                f"loss={rec.train_loss:.4f} rank_acc={rank_acc:.3f}")
        if run_sim and rank_acc >= train_cfg.min_rank_acc_gate:
            _msg += f" val_qoe={rec.val_qoe_mu16:.3f} veto={rec.val_veto_threshold:.2f}"
        elif run_sim:
            _msg += f" (val skipped, rank_acc below gate {train_cfg.min_rank_acc_gate})"
        print(_msg, flush=True)
        history.append(rec)

    if best.best_epoch < 0:  # gate never cleared: fall back to the last epoch's weights + its best veto
        vp = best_veto(model, val_traces, ladder, policy_cfg, mu, veto_grid)
        best = TrainResult({k: v.detach().clone() for k, v in model.state_dict().items()},
                           model_cfg, train_ds.x.shape[2], ladder.n_rungs, train_cfg.epochs - 1,
                           vp.val_qoe, history[-1].val_rank_acc if history else 0.0, vp.threshold)
    best.history = history
    return best
