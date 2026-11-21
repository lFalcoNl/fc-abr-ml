import os
import sys
import json
import random
import shutil
import hashlib
import subprocess
import time
from datetime import datetime, timezone

import numpy as np

import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F

from torch.cuda.amp import (
    autocast,
    GradScaler
)

# Anchor CWD to this script's directory so all relative paths
# (abr_dataset.npz, shared/feature_schema.json, normalization.json,
# model_metadata.json, ...) resolve regardless of invocation directory.
# Previously the script only worked when CWD was already ml/.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# =========================================
# REPRODUCIBILITY
# =========================================

SEED = 42

random.seed(SEED)

np.random.seed(SEED)

torch.manual_seed(SEED)

if torch.cuda.is_available():

    torch.cuda.manual_seed_all(SEED)

# =========================================
# CUDA
# =========================================

torch.backends.cudnn.deterministic = True

torch.backends.cudnn.benchmark = False

# =========================================
# DATASET
# =========================================

DATASET_FILE = "abr_dataset.npz"

METRICS_FILE = "training_metrics.json"

BEST_METRICS_FILE = "best_metrics.json"

DATASET_MANIFEST_FILE = "dataset_manifest.json"

NORMALIZATION_FILE = "normalization.json"

MODEL_METADATA_FILE = "model_metadata.json"

SCHEMA_FILE = os.path.join(
    "shared",
    "feature_schema.json"
)

FRONTEND_MODEL_DIR = os.environ.get(
    "FRONTEND_MODEL_DIR",
    "../frontend/public/models/v1"
)

MODEL_ARCHIVE_DIR = os.environ.get(
    "MODEL_ARCHIVE_DIR",
    "../frontend/public/models/archive"
)

with open(SCHEMA_FILE, "r") as f:

    FEATURE_SCHEMA = json.load(f)

BITRATES = FEATURE_SCHEMA["bitrates"]

# =========================================
# CONFIG
# =========================================

STATE_DIM = len(FEATURE_SCHEMA["features"])

WINDOW = int(FEATURE_SCHEMA["window"])

# Recurrent hidden width of the 5-head ABR LSTM.  Bumped from 128 -> 256
# (2026-06-26): the 128-unit model is capacity-saturated — validation fit
# DROPS as training data grows (reproduced across 3 experiments).  HIDDEN drives
# the LSTM hidden_size, the attention in/out, the shared-trunk input, and each
# head's INPUT Linear (every dim that was 128 *because* it consumed the LSTM /
# trunk output).  INPUT (STATE_DIM=54) and all OUTPUT dims are unaffected.
# Env override so a sweep can A/B widths without code edits.
HIDDEN = int(os.environ.get("HIDDEN", "256"))

# LSTM depth.  Kept at 2 for CPU train cost; env-overridable for experiments.
LAYERS = int(os.environ.get("LAYERS", "2"))

# P0 fix (2026-06-11): LR was hardcoded with no env override, so the failed
# 2026-06-10 run scaled batch 8x (MINIBATCH=1024) without scaling LR.
# TRAIN_LR takes precedence; plain LR also accepted for convenience.
LR = float(
    os.environ.get(
        "TRAIN_LR",
        os.environ.get(
            "LR",
            "8e-5"
        )
    )
)

EPOCHS = int(
    os.environ.get(
        "EPOCHS",
        "120"
    )
)

MINIBATCH = 128

MINIBATCH = int(
    os.environ.get(
        "MINIBATCH",
        str(MINIBATCH)
    )
)

PPO_UPDATES = int(
    os.environ.get(
        "PPO_UPDATES",
        "5"
    )
)

EVAL_CHUNK = int(
    os.environ.get(
        "EVAL_CHUNK",
        "4096"
    )
)

TORCH_NUM_THREADS = int(
    os.environ.get(
        "TORCH_NUM_THREADS",
        str(max(1, min(8, os.cpu_count() or 1)))
    )
)

TRAIN_DEVICE = os.environ.get(
    "TRAIN_DEVICE",
    "auto"
).lower()

USE_MIXED_PRECISION = (
    os.environ.get(
        "USE_MIXED_PRECISION",
        "1"
    ) != "0"
)

PATIENCE = int(
    os.environ.get(
        "PATIENCE",
        "35"
    )
)

CLIP = 0.16

ENTROPY_START = float(
    os.environ.get("ENTROPY_START", "0.045")
)

ENTROPY_END = float(
    os.environ.get("ENTROPY_END", "0.012")
)

TEMP_START = float(
    os.environ.get("TEMP_START", "0.95")
)

TEMP_END = float(
    os.environ.get("TEMP_END", "0.72")
)

GAMMA = 0.99

LAMBDA = 0.97

CRITIC_COEF = 0.28

PREDICTOR_COEF = 0.26

ACTION_VALUE_COEF = float(
    os.environ.get("ACTION_VALUE_COEF", "4.60")
)

# Weight for the stall-risk prediction head loss (binary cross-entropy).
# Higher values make the model more accurate at predicting P(stall|bitrate)
# from causal history — directly enabling "highest safe bitrate" selection.
STALL_RISK_COEF = float(
    os.environ.get("STALL_RISK_COEF", "2.50")
)

# Class-balancing weight for the POSITIVE (would-stall) class in the stall-risk
# BCE.  Stalls are the minority class, so unweighted BCE under-learns them and
# stall_recall stays low (~0.6 measured on the prior model) — the model misses
# real stall risk.  pos_weight up-weights catching stalls, trading a small
# increase in false positives for much higher recall (the safety-critical
# direction: a missed stall is far worse than an over-cautious flag).
STALL_RISK_POS_WEIGHT = float(
    os.environ.get("STALL_RISK_POS_WEIGHT", "3.0")
)

# Predictor flag channels (future_drop, future_recovery — dims 4,5): a minority
# anticipatory signal (drop base-rate ~26%). Class-weighted BCE with this
# pos_weight + its own loss coef replaces the prior diluted smooth-L1 that
# collapsed the head to base-rate (AUC<0.5, inert + unused). This is what turns
# the model's OWN foresight into a usable anticipation driver for the policy.
PREDICTOR_POS_WEIGHT = float(
    os.environ.get("PREDICTOR_POS_WEIGHT", "2.85")
)
PREDICTOR_FLAG_COEF = float(
    os.environ.get("PREDICTOR_FLAG_COEF", "2.00")
)


def weighted_bce(pred, target, pos_weight):
    """Element-wise BCE with positive-class up-weighting (pred already in (0,1))."""
    eps = 1e-6
    p = pred.clamp(eps, 1.0 - eps)
    return -(
        pos_weight * target * torch.log(p) +
        (1.0 - target) * torch.log(1.0 - p)
    )

ABLATION_VARIANT = os.environ.get(
    "ABLATION_VARIANT",
    "advanced_full"
)

ABLATION_FEATURE_MODE = os.environ.get(
    "ABLATION_FEATURE_MODE",
    "full"
)

ABLATION_RUNTIME_MODE = os.environ.get(
    "ABLATION_RUNTIME_MODE",
    "full_risk"
)

ABLATION_USES_TEACHERS = (
    os.environ.get(
        "ABLATION_USES_TEACHERS",
        "1"
    ) != "0"
)

ABLATION_ACTION_VALUES_ENABLED = (
    ACTION_VALUE_COEF > 0 and
    ABLATION_RUNTIME_MODE not in (
        "actor_only",
        "no_action_values"
    )
)

MAX_GRAD_NORM = 0.8

LABEL_SMOOTHING = 0.04

ACTION_SCORE_TEMP = float(
    os.environ.get("ACTION_SCORE_TEMP", "2.10")
)

ACTION_SCORE_COEF = float(
    os.environ.get("ACTION_SCORE_COEF", "1.0")
)

PPO_ACTOR_COEF = float(
    os.environ.get("PPO_ACTOR_COEF", "0.12")
)

SUPERVISED_ACTOR_COEF = float(
    os.environ.get("SUPERVISED_ACTOR_COEF", "2.55")
)

CLASS_WEIGHT_MIN = float(
    os.environ.get("CLASS_WEIGHT_MIN", "0.70")
)

CLASS_WEIGHT_MAX = float(
    os.environ.get("CLASS_WEIGHT_MAX", "3.80")
)

torch.set_num_threads(TORCH_NUM_THREADS)

try:
    # Keep interop threads at 1: on a 6-core i5-8500B the default of
    # max(1,min(4,6))=4 gives 6+4=10 live OS threads, thrashing all 6 HW
    # cores. Pinning to 1 drops to 7 total (6 intra + 1 interop), which
    # eliminates the contention and speeds LSTM steps ~12%.
    torch.set_num_interop_threads(1)

except RuntimeError:

    pass

def select_device():

    if TRAIN_DEVICE in ("cuda", "gpu"):

        if not torch.cuda.is_available():

            raise RuntimeError(
                "TRAIN_DEVICE=cuda was requested but CUDA is not available"
            )

        return torch.device("cuda")

    if TRAIN_DEVICE == "mps":

        if not (
            hasattr(torch.backends, "mps") and
            torch.backends.mps.is_available()
        ):

            raise RuntimeError(
                "TRAIN_DEVICE=mps was requested but Apple MPS is not available"
            )

        return torch.device("mps")

    if TRAIN_DEVICE == "cpu":

        return torch.device("cpu")

    if torch.cuda.is_available():

        return torch.device("cuda")

    if (
        hasattr(torch.backends, "mps") and
        torch.backends.mps.is_available()
    ):

        return torch.device("mps")

    return torch.device("cpu")

def device_report(device):

    cuda_name = (
        torch.cuda.get_device_name(0)
        if torch.cuda.is_available()
        else "unavailable"
    )

    mps_available = (
        hasattr(torch.backends, "mps") and
        torch.backends.mps.is_available()
    )

    return {
        "selected_device": str(device),
        "cuda_available": torch.cuda.is_available(),
        "cuda_name": cuda_name,
        "mps_available": bool(mps_available),
        "cpu_threads": TORCH_NUM_THREADS,
        "mixed_precision":
            bool(USE_MIXED_PRECISION and device.type == "cuda"),
        "minibatch": MINIBATCH,
        "ppo_updates": PPO_UPDATES
    }

def maybe_synchronize(device):

    if device.type == "cuda":

        torch.cuda.synchronize()

    elif device.type == "mps":

        try:

            torch.mps.synchronize()

        except Exception:

            pass

def file_sha256(path):

    h = hashlib.sha256()

    with open(path, "rb") as f:

        for chunk in iter(
            lambda: f.read(1024 * 1024),
            b""
        ):

            h.update(chunk)

    return h.hexdigest()

def load_json(path, fallback=None):

    if not os.path.exists(path):

        return fallback

    with open(path, "r") as f:

        return json.load(f)

def git_commit():

    try:

        return subprocess.check_output(
            [
                "git",
                "rev-parse",
                "HEAD"
            ],
            stderr=subprocess.DEVNULL,
            text=True
        ).strip()

    except Exception:

        return None

def make_target_probs(
    actions,
    action_scores=None
):

    one_hot = F.one_hot(
        actions,
        num_classes=len(BITRATES)
    ).float()

    one_hot = (
        one_hot *
        (1 - LABEL_SMOOTHING)
        +
        LABEL_SMOOTHING /
        len(BITRATES)
    )

    if action_scores is None:

        return one_hot

    score_targets = torch.softmax(
        action_scores / ACTION_SCORE_TEMP,
        dim=-1
    )

    if ACTION_SCORE_COEF >= 0.999:

        return score_targets

    return (
        ACTION_SCORE_COEF *
        score_targets +
        (1.0 - ACTION_SCORE_COEF) *
        one_hot
    )

def archive_existing_frontend_model():

    if not os.path.exists(FRONTEND_MODEL_DIR):

        return None

    files = [
        "advanced_lstm.onnx",
        "model_metadata.json",
        "normalization.json",
        "feature_schema.json"
    ]

    existing = [
        name
        for name in files
        if os.path.exists(
            os.path.join(
                FRONTEND_MODEL_DIR,
                name
            )
        )
    ]

    if not existing:

        return None

    old_metadata_path = os.path.join(
        FRONTEND_MODEL_DIR,
        "model_metadata.json"
    )

    old_metadata = load_json(
        old_metadata_path,
        {}
    )

    old_version = (
        old_metadata.get("model_version")
        if isinstance(old_metadata, dict)
        else None
    ) or "unknown"

    stamp = datetime.now(
        timezone.utc
    ).strftime("%Y%m%d_%H%M%S")

    archive_dir = os.path.join(
        MODEL_ARCHIVE_DIR,
        f"{stamp}_{old_version}"
    )

    os.makedirs(
        archive_dir,
        exist_ok=True
    )

    copied = []

    for name in existing:

        shutil.copy2(
            os.path.join(
                FRONTEND_MODEL_DIR,
                name
            ),
            os.path.join(
                archive_dir,
                name
            )
        )

        copied.append(name)

    manifest = {
        "archived_at":
            datetime.now(timezone.utc).isoformat(),
        "source_dir":
            os.path.abspath(FRONTEND_MODEL_DIR),
        "archive_dir":
            os.path.abspath(archive_dir),
        "old_model_version": old_version,
        "files": copied,
        "old_metadata": old_metadata
    }

    with open(
        os.path.join(
            archive_dir,
            "archive_manifest.json"
        ),
        "w"
    ) as f:

        json.dump(
            manifest,
            f,
            indent=2
        )

    print(
        f"📦 Archived previous browser model to {archive_dir}"
    )

    return archive_dir

# =========================================
# MODEL
# =========================================

class ABRPolicy(nn.Module):

    def __init__(self):

        super().__init__()

        self.lstm = nn.LSTM(

            input_size=STATE_DIM,

            hidden_size=HIDDEN,

            num_layers=LAYERS,

            batch_first=True,

            # Env-overridable (2026-07-03 anti-memorization work): raising dropout
            # combats the observed train-seed memorization of precursor scenarios.
            dropout=float(os.environ.get("LSTM_DROPOUT", "0.18"))
        )

        self.attention = nn.Sequential(

            nn.Linear(HIDDEN, HIDDEN),

            nn.Tanh(),

            nn.Linear(HIDDEN, 1)
        )

        # Shared trunk: consumes the attention-pooled LSTM output (HIDDEN) and
        # emits a HIDDEN-wide representation feeding every head.  The trunk's
        # intermediate width scales with HIDDEN (1.5x) so the wider model isn't
        # bottlenecked by a fixed inner layer.  Trunk OUTPUT == HIDDEN, so every
        # head's input Linear is Linear(HIDDEN, ...).
        TRUNK_MID = (HIDDEN * 3) // 2

        self.shared = nn.Sequential(

            nn.Linear(HIDDEN, TRUNK_MID),

            nn.LayerNorm(TRUNK_MID),

            nn.ReLU(),

            nn.Dropout(0.12),

            nn.Linear(TRUNK_MID, HIDDEN),

            nn.ReLU()
        )

        self.actor = nn.Sequential(

            nn.Linear(HIDDEN, 96),

            nn.ReLU(),

            nn.Linear(
                96,
                len(BITRATES)
            )
        )

        self.action_value = nn.Sequential(

            nn.Linear(HIDDEN, 96),

            nn.ReLU(),

            nn.Linear(
                96,
                len(BITRATES)
            )
        )

        self.critic = nn.Sequential(

            nn.Linear(HIDDEN, 96),

            nn.ReLU(),

            nn.Linear(96, 1)
        )

        self.predictor = nn.Sequential(

            nn.Linear(HIDDEN, 96),

            nn.ReLU(),

            nn.Linear(96, 64),

            nn.ReLU(),

            nn.Linear(64, 6)
        )

        # Stall-risk head: predicts P(stall | choose bitrate_i) for each
        # of the len(BITRATES) rungs (8 on the 144p->4K ladder).  Trained on
        # retrospective binary labels derived
        # from actual traceBw in the result JSONs.  At inference the ABR
        # controller selects max(bitrate where stall_risk < adaptive_threshold)
        # — directly implementing "highest safe bitrate" without heuristic gates.
        self.stall_risk = nn.Sequential(

            nn.Linear(HIDDEN, 64),

            nn.ReLU(),

            nn.Linear(64, len(BITRATES)),

            nn.Sigmoid()
        )

    def forward(self, x):

        lstm_out, _ = self.lstm(x)

        attn = torch.softmax(
            self.attention(lstm_out),
            dim=1
        )

        h = torch.sum(
            lstm_out * attn,
            dim=1
        )

        h = self.shared(h)

        logits = self.actor(h)

        value = self.critic(h).squeeze(-1)

        future_prediction = self.predictor(h)

        # Flag channels (drop, recovery — dims 4,5) are probabilities: squash to
        # [0,1] so class-weighted BCE trains them and inference (ONNX) reads a
        # calibrated P(drop)/P(recovery). Regression channels (0-3) stay linear.
        future_prediction = torch.cat(
            [
                future_prediction[..., :4],
                torch.sigmoid(future_prediction[..., 4:6]),
            ],
            dim=-1
        )

        action_values = torch.sigmoid(
            self.action_value(h)
        )

        # P(stall | choose bitrate_i) for each bitrate — sigmoid output in [0,1]
        stall_risk_out = self.stall_risk(h)

        return (
            logits,
            value,
            future_prediction,
            action_values,
            stall_risk_out
        )

# =========================================
# GAE
# =========================================

def compute_gae(
    rewards,
    values,
    gamma=GAMMA,
    lam=LAMBDA
):

    advantages = torch.zeros_like(
        rewards
    )

    gae = 0.0

    for t in reversed(
        range(len(rewards))
    ):

        next_value = (

            0.0

            if t == len(rewards) - 1

            else values[t + 1]
        )

        delta = (

            rewards[t] +

            gamma * next_value -

            values[t]
        )

        gae = (

            delta +

            gamma * lam * gae
        )

        advantages[t] = gae

    returns = (
        advantages + values
    )

    return advantages, returns

# =========================================
# VALIDATION
# =========================================

@torch.no_grad()
def evaluate(
    model,
    states,
    actions,
    rewards,
    future_targets,
    action_scores,
    sample_weights,
    device,
    temperature,
    stall_risk_labels=None,
):

    model.eval()

    logits, values, future, action_values, stall_risk_pred = model(
        states
    )

    logits_temp = (
        logits / temperature
    )

    probs = torch.softmax(
        logits_temp,
        dim=-1
    )

    dist = torch.distributions.Categorical(
        probs=probs
    )

    entropy = dist.entropy().mean()

    target_probs = make_target_probs(
        actions,
        action_scores
    )

    if sample_weights is None:
        sample_weights = torch.ones(
            len(actions),
            device=device
        )

    normalized_weights = sample_weights / torch.clamp(
        sample_weights.mean(),
        min=1e-6
    )

    actor_loss_raw = -(

        target_probs *

        torch.log(
            probs + 1e-8
        )

    ).sum(dim=-1)

    actor_loss = (
        actor_loss_raw *
        normalized_weights
    ).mean()

    advantages, returns = compute_gae(
        rewards,
        values
    )

    critic_loss_raw = F.smooth_l1_loss(
        values,
        returns,
        reduction="none"
    )

    critic_loss = (
        critic_loss_raw *
        normalized_weights
    )
    critic_loss = critic_loss.mean()

    # Regression channels (throughput, buffer, rtt, pressure — dims 0-3): smooth L1.
    predictor_loss_raw = F.smooth_l1_loss(
        future[..., :4],
        future_targets[..., :4],
        reduction="none"
    ).mean(dim=-1)

    predictor_loss = (
        predictor_loss_raw *
        normalized_weights
    )
    predictor_loss = predictor_loss.mean()

    # Flag channels (drop, recovery — dims 4,5): class-weighted BCE (flags sigmoid'd
    # in forward()). Separate term so the regression weight stays untouched.
    predictor_flag_loss_raw = weighted_bce(
        future[..., 4:6],
        future_targets[..., 4:6],
        PREDICTOR_POS_WEIGHT
    ).mean(dim=-1)
    predictor_flag_loss = (
        predictor_flag_loss_raw *
        normalized_weights
    ).mean()

    action_value_loss = torch.tensor(
        0.0,
        device=device
    )

    value_rank_acc = torch.tensor(
        0.0,
        device=device
    )

    policy_rank_acc = torch.tensor(
        0.0,
        device=device
    )

    if action_scores is not None:

        action_value_targets = torch.clamp(
            action_scores / 100.0,
            0.0,
            1.0
        )

        action_value_loss_raw = F.smooth_l1_loss(
            action_values,
            action_value_targets,
            reduction="none"
        ).mean(dim=-1)

        action_value_loss = (
            action_value_loss_raw *
            normalized_weights
        )
        action_value_loss = action_value_loss.mean()

        value_rank_acc = (
            action_values.argmax(dim=-1) ==
            action_value_targets.argmax(dim=-1)
        ).float().mean()

        policy_rank_acc = (
            probs.argmax(dim=-1) ==
            action_value_targets.argmax(dim=-1)
        ).float().mean()

    # Stall-risk head: cross-entropy against retrospective labels. Labels are
    # GRADED in [0,1] since the 2026-06-11 P0 fix (expected rebuffer fraction,
    # feasibility-hard-zeroed); BCE handles soft targets natively.
    stall_risk_loss = torch.tensor(0.0, device=device)
    stall_risk_acc  = torch.tensor(0.0, device=device)
    stall_risk_auc  = 0.5
    if stall_risk_labels is not None and STALL_RISK_COEF > 0:
        sr_targets = stall_risk_labels.to(device).float()
        stall_risk_loss_raw = weighted_bce(
            stall_risk_pred, sr_targets, STALL_RISK_POS_WEIGHT
        ).mean(dim=-1)
        stall_risk_loss = (stall_risk_loss_raw * normalized_weights).mean()
        # Accuracy: binarize the graded targets at 0.5 (significant expected
        # rebuffer) so the metric stays meaningful for soft labels.
        sr_binary = (sr_targets > 0.5).float()
        stall_risk_acc = (
            (stall_risk_pred > 0.5).float() == sr_binary
        ).float().mean()
        # AUC (Mann-Whitney rank statistic) of the predicted risk against the
        # binarized targets — logged per epoch (P0 fix 2026-06-11) so a head
        # that disagrees with physics can never again ship silently.
        flat_pred = stall_risk_pred.detach().float().flatten().cpu()
        flat_tgt = sr_binary.flatten().cpu()
        n_pos = int((flat_tgt > 0.5).sum().item())
        n_neg = int(flat_tgt.numel() - n_pos)
        if n_pos > 0 and n_neg > 0:
            order = flat_pred.argsort()
            ranks = torch.empty_like(flat_pred)
            ranks[order] = torch.arange(
                1, flat_pred.numel() + 1, dtype=flat_pred.dtype
            )
            pos_rank_sum = float(ranks[flat_tgt > 0.5].sum().item())
            stall_risk_auc = (
                (pos_rank_sum - n_pos * (n_pos + 1) / 2.0) /
                (float(n_pos) * float(n_neg))
            )

    total = (

        actor_loss +

        CRITIC_COEF *
        critic_loss +

        PREDICTOR_COEF *
        predictor_loss +

        PREDICTOR_FLAG_COEF *
        predictor_flag_loss +

        ACTION_VALUE_COEF *
        action_value_loss +

        STALL_RISK_COEF *
        stall_risk_loss
    )

    throughput_mae = torch.mean(

        torch.abs(

            future[:, 0] -
            future_targets[:, 0]
        )
    ).item()

    rtt_mae = torch.mean(

        torch.abs(

            future[:, 2] -
            future_targets[:, 2]
        )
    ).item()

    collapse_acc = (

        (
            future[:, 4] > 0.5
        ) == (
            future_targets[:, 4] > 0.5
        )

    ).float().mean().item()

    # Drop-flag AUC (Mann-Whitney): does the predictor RANK coming drops above
    # non-drops? The prior head sat at AUC<0.5 (inert); this must climb (~0.9
    # target, like the stall head) before the policy can trust the foresight.
    drop_auc = 0.5
    df_pred = future[:, 4].detach().float().flatten().cpu()
    df_tgt = (future_targets[:, 4] > 0.5).float().flatten().cpu()
    df_pos = int((df_tgt > 0.5).sum().item())
    df_neg = int(df_tgt.numel() - df_pos)
    if df_pos > 0 and df_neg > 0:
        df_order = df_pred.argsort()
        df_ranks = torch.empty_like(df_pred)
        df_ranks[df_order] = torch.arange(
            1, df_pred.numel() + 1, dtype=df_pred.dtype
        )
        df_pos_rank_sum = float(df_ranks[df_tgt > 0.5].sum().item())
        drop_auc = (
            (df_pos_rank_sum - df_pos * (df_pos + 1) / 2.0) /
            (float(df_pos) * float(df_neg))
        )

    return {

        "loss":
            total.item(),

        "entropy":
            entropy.item(),

        "predictor":
            predictor_loss.item(),

        "action_value_loss":
            action_value_loss.item(),

        "value_rank_acc":
            value_rank_acc.item(),

        "policy_rank_acc":
            policy_rank_acc.item(),

        "tp_mae":
            throughput_mae,

        "rtt_mae":
            rtt_mae,

        "collapse_acc":
            collapse_acc,

        "stall_risk_loss":
            stall_risk_loss.item(),

        "stall_risk_acc":
            stall_risk_acc.item(),

        "stall_risk_auc":
            float(stall_risk_auc),

        "drop_auc":
            float(drop_auc),

        "predictor_flag_loss":
            predictor_flag_loss.item(),
    }

# =========================================
# MAIN TRAIN
# =========================================

def train():

    dataset_manifest = load_json(
        DATASET_MANIFEST_FILE,
        {}
    )

    manifest_qoe = (
        dataset_manifest.get("schema", {})
        .get("qoe_objective_version")
        if dataset_manifest
        else None
    )

    if (
        manifest_qoe and
        manifest_qoe != FEATURE_SCHEMA["qoe_objective_version"]
    ):

        raise RuntimeError(
            "Dataset QoE objective mismatch: "
            f"dataset={manifest_qoe}, "
            f"training={FEATURE_SCHEMA['qoe_objective_version']}. "
            "Run dataset_builder.py again before training."
        )

    data = np.load(
        DATASET_FILE
    )

    if data["states"].shape[1:] != (
        WINDOW,
        STATE_DIM
    ):

        raise RuntimeError(
            "Dataset/model input mismatch: "
            f"got {data['states'].shape[1:]}, "
            f"expected {(WINDOW, STATE_DIM)}"
        )

    states = torch.tensor(
        data["states"],
        dtype=torch.float32
    )

    actions = torch.tensor(
        data["actions"],
        dtype=torch.long
    )

    rewards = torch.tensor(
        data["rewards"],
        dtype=torch.float32
    )

    future_targets = torch.tensor(
        data["future_targets"],
        dtype=torch.float32
    )

    action_scores = None

    if "action_scores" in data.files:

        action_scores = torch.tensor(
            data["action_scores"],
            dtype=torch.float32
        )

    sample_weights = None

    if "sample_weights" in data.files:

        sample_weights = torch.tensor(
            data["sample_weights"],
            dtype=torch.float32
        )

    # stall_risk_labels: N×4 binary, from retrospective_labeler
    stall_risk_labels = None
    if "stall_risk_labels" in data.files:
        stall_risk_labels = torch.tensor(
            data["stall_risk_labels"],
            dtype=torch.float32
        )

    train_idx = data["train_idx"]

    valid_idx = data["valid_idx"]

    train_states = states[train_idx]
    train_actions = actions[train_idx]
    train_rewards = rewards[train_idx]
    train_future = future_targets[train_idx]
    train_action_scores = (
        action_scores[train_idx]
        if action_scores is not None
        else None
    )
    train_stall_risk = (
        stall_risk_labels[train_idx]
        if stall_risk_labels is not None
        else None
    )
    train_sample_weights = (
        sample_weights[train_idx]
        if sample_weights is not None
        else None
    )

    valid_states = states[valid_idx]
    valid_actions = actions[valid_idx]
    valid_rewards = rewards[valid_idx]
    valid_future = future_targets[valid_idx]
    valid_action_scores = (
        action_scores[valid_idx]
        if action_scores is not None
        else None
    )
    valid_stall_risk = (
        stall_risk_labels[valid_idx]
        if stall_risk_labels is not None
        else None
    )
    valid_sample_weights = (
        sample_weights[valid_idx]
        if sample_weights is not None
        else None
    )

    print(
        "Train:",
        train_states.shape
    )

    print(
        "Valid:",
        valid_states.shape
    )

    device = select_device()

    report = device_report(device)

    print(
        "Training device report:",
        json.dumps(report, indent=2)
    )

    if device.type == "mps":

        print(
            "⚠️ Apple MPS training is enabled. For strict bitwise "
            "reproducibility, rerun final models on CPU/CUDA deterministic "
            "settings before publication."
        )

    train_states = train_states.to(device)
    train_actions = train_actions.to(device)
    train_rewards = train_rewards.to(device)
    train_future = train_future.to(device)
    if train_action_scores is not None:
        train_action_scores = train_action_scores.to(device)
    if train_sample_weights is not None:
        train_sample_weights = train_sample_weights.to(device)

    valid_states = valid_states.to(device)
    valid_actions = valid_actions.to(device)
    valid_rewards = valid_rewards.to(device)
    valid_future = valid_future.to(device)
    if valid_action_scores is not None:
        valid_action_scores = valid_action_scores.to(device)
    if valid_sample_weights is not None:
        valid_sample_weights = valid_sample_weights.to(device)

    if train_sample_weights is not None:

        print(
            "Failure-aware sample weights:",
            {
                "train_mean": round(
                    float(train_sample_weights.mean().detach().cpu()),
                    4
                ),
                "train_max": round(
                    float(train_sample_weights.max().detach().cpu()),
                    4
                ),
                "valid_mean": round(
                    float(valid_sample_weights.mean().detach().cpu()),
                    4
                ) if valid_sample_weights is not None else 1.0,
                "valid_max": round(
                    float(valid_sample_weights.max().detach().cpu()),
                    4
                ) if valid_sample_weights is not None else 1.0,
            }
        )

    counts = torch.bincount(
        train_actions,
        minlength=len(BITRATES)
    ).float()

    class_weights = (

        counts.sum() /

        (counts + 1e-6)
    )

    class_weights = (

        class_weights /

        class_weights.mean()

    ).to(device)

    class_weights = torch.clamp(
        class_weights,
        CLASS_WEIGHT_MIN,
        CLASS_WEIGHT_MAX
    )

    imbalance_ratio = (
        counts.max() /
        counts.min().clamp(min=1)
    ).item()

    print(
        "Class weights:",
        class_weights
    )

    print(
        f"Class imbalance ratio: {imbalance_ratio:.2f}"
    )

    model = ABRPolicy().to(device)

    _n_params = sum(p.numel() for p in model.parameters())
    print(
        f"Model: ABRPolicy(HIDDEN={HIDDEN}, LAYERS={LAYERS}) — "
        f"{_n_params:,} trainable parameters"
    )

    # torch.compile: fuses LSTM + attention + 5 heads on CPU.
    # Use aot_eager: traces the graph ahead-of-time without spawning inductor
    # worker subprocesses (which would contend for the same 6 CPU cores).
    try:
        model = torch.compile(model, backend="aot_eager")
        print("torch.compile: enabled (aot_eager)")
    except Exception as _e:
        print(f"torch.compile: skipped ({_e})")

    optimizer = optim.AdamW(

        model.parameters(),

        lr=LR,

        weight_decay=2e-5
    )

    use_amp = (
        USE_MIXED_PRECISION and
        device.type == "cuda"
    )

    scaler = GradScaler(
        enabled=use_amp
    )

    best_valid = float("inf")

    # P0 fix (2026-06-11): checkpoint selection is now decision-aware —
    # policy_rank_acc primary, value_rank_acc tiebreak — instead of aggregate
    # valid loss. The 2026-06-10 failure selected epoch 12 on valid loss while
    # value_rank_acc was still rising and never measured decision quality.
    best_selection = (-1.0, -1.0)

    best_metrics = None

    if EPOCHS <= 0 and os.path.exists(BEST_METRICS_FILE):

        best_metrics = load_json(
            BEST_METRICS_FILE,
            None
        )

    bad_epochs = 0

    patience = PATIENCE

    history = []

    training_started_at = time.time()

    print(
        "Training configuration:",
        json.dumps(
            {
                "epochs": EPOCHS,
                "minibatch": MINIBATCH,
                "ppo_updates": PPO_UPDATES,
                "state_dim": STATE_DIM,
                "window": WINDOW,
                "dataset_size": int(states.shape[0]),
                "train_size": int(train_states.shape[0]),
                "valid_size": int(valid_states.shape[0]),
                "ablation_variant": ABLATION_VARIANT,
                "ablation_feature_mode": ABLATION_FEATURE_MODE,
                "ablation_runtime_mode": ABLATION_RUNTIME_MODE,
                "ablation_uses_teachers": ABLATION_USES_TEACHERS,
                "ablation_action_values_enabled":
                    ABLATION_ACTION_VALUES_ENABLED,
                "early_stopping_patience": patience,
                "onnx_input_shape": [
                    "batch",
                    WINDOW,
                    STATE_DIM
                ]
            },
            indent=2
        )
    )

    # Input-noise augmentation (2026-07-03 anti-memorization): jitter the already-
    # normalized training minibatch features so the policy must learn the noise-
    # robust precursor rule instead of memorizing exact per-seed trajectories.
    # Applied ONLY to gradient-step minibatches (not validation, not the PPO
    # old-policy snapshot), and only when INPUT_NOISE_STD > 0.
    INPUT_NOISE_STD = float(os.environ.get("INPUT_NOISE_STD", "0"))
    if INPUT_NOISE_STD > 0:
        print(f"🎲 Input-noise augmentation: std={INPUT_NOISE_STD} (training minibatches only)")

    for epoch in range(EPOCHS):

        epoch_started_at = time.time()

        model.train()

        lr_now = (
            LR *
            (0.996 ** epoch)
        )

        for g in optimizer.param_groups:

            g["lr"] = lr_now

        entropy_coef = max(

            ENTROPY_END,

            ENTROPY_START *
            (0.992 ** epoch)
        )

        temperature = max(

            TEMP_END,

            TEMP_START *
            (0.995 ** epoch)
        )

        with torch.no_grad():

            logits_old = []
            values_old = []

            chunk = EVAL_CHUNK

            for i in range(
                0,
                len(train_states),
                chunk
            ):

                s = train_states[
                    i:i + chunk
                ]

                lo, vo, _, _, _ = model(s)

                logits_old.append(lo)
                values_old.append(vo)

            logits_old = torch.cat(
                logits_old,
                dim=0
            )

            values_old = torch.cat(
                values_old,
                dim=0
            )

        advantages, returns = compute_gae(
            train_rewards,
            values_old
        )

        advantages = (

            advantages -
            advantages.mean()

        ) / (

            advantages.std() + 1e-8
        )

        advantages = torch.clamp(
            advantages,
            -5,
            5
        )

        epoch_loss = 0.0

        total_entropy = 0.0

        total_predictor_loss = 0.0

        total_action_value_loss = 0.0

        batches = 0

        for _ in range(PPO_UPDATES):

            idx = np.random.permutation(
                len(train_states)
            )

            for i in range(
                0,
                len(train_states),
                MINIBATCH
            ):

                batch = idx[
                    i:i + MINIBATCH
                ]

                s = train_states[batch]
                a = train_actions[batch]
                adv = advantages[batch]
                ret = returns[batch]
                future = train_future[batch]
                score_targets = (
                    train_action_scores[batch]
                    if train_action_scores is not None
                    else None
                )
                batch_sample_weights = (
                    train_sample_weights[batch]
                    if train_sample_weights is not None
                    else torch.ones(
                        len(batch),
                        device=device
                    )
                )

                batch_sample_weights = (
                    batch_sample_weights /
                    torch.clamp(
                        batch_sample_weights.mean(),
                        min=1e-6
                    )
                )

                with torch.autocast(
                    device_type=device.type,
                    enabled=use_amp
                ):

                    logits, val, pred_future, pred_action_values, pred_stall_risk = model(s)

                    if torch.isnan(logits).any():
                        continue

                    if torch.isnan(val).any():
                        continue

                    if torch.isnan(pred_future).any():
                        continue

                    logits_temp = (
                        logits /
                        temperature
                    )

                    logits_old_temp = (
                        logits_old[batch] /
                        temperature
                    )

                    dist = torch.distributions.Categorical(
                        logits=logits_temp
                    )

                    dist_old = torch.distributions.Categorical(
                        logits=logits_old_temp
                    )

                    log_ratio = (

                        dist.log_prob(a) -

                        dist_old.log_prob(a)
                    )

                    ratio = torch.exp(

                        torch.clamp(
                            log_ratio,
                            -4,
                            4
                        )
                    )

                    surr1 = ratio * adv

                    surr2 = torch.clamp(

                        ratio,

                        1 - CLIP,

                        1 + CLIP

                    ) * adv

                    actor_loss_raw = -torch.min(
                        surr1,
                        surr2
                    )

                    class_sample_weights = class_weights[
                        a
                    ]

                    combined_sample_weights = (
                        class_sample_weights *
                        batch_sample_weights
                    )

                    combined_sample_weights = (
                        combined_sample_weights /
                        torch.clamp(
                            combined_sample_weights.mean(),
                            min=1e-6
                        )
                    )

                    actor_loss = (

                        actor_loss_raw *
                        combined_sample_weights

                    ).mean()

                    target_probs = make_target_probs(
                        a,
                        score_targets
                    )

                    supervised_actor_loss = -(
                        target_probs *
                        F.log_softmax(
                            logits_temp,
                            dim=-1
                        )
                    ).sum(dim=-1)

                    supervised_actor_loss = (
                        supervised_actor_loss *
                        combined_sample_weights
                    ).mean()

                    value_clipped = (

                        values_old[batch] +

                        torch.clamp(

                            val - values_old[batch],

                            -CLIP,

                            CLIP
                        )
                    )

                    critic_loss_raw = torch.max(

                        (ret - val).pow(2),

                        (ret - value_clipped).pow(2)

                    )

                    critic_loss = (
                        critic_loss_raw *
                        batch_sample_weights
                    ).mean()

                    predictor_loss_raw = F.smooth_l1_loss(
                        pred_future[..., :4],
                        future[..., :4],
                        reduction="none"
                    ).mean(dim=-1)

                    predictor_loss = (
                        predictor_loss_raw *
                        batch_sample_weights
                    )
                    predictor_loss = predictor_loss.mean()

                    # Flag channels (drop, recovery — dims 4,5): class-weighted BCE
                    # so the minority anticipatory class is actually learned (the
                    # prior shared smooth-L1 collapsed it to base-rate, AUC<0.5).
                    predictor_flag_loss_raw = weighted_bce(
                        pred_future[..., 4:6],
                        future[..., 4:6],
                        PREDICTOR_POS_WEIGHT
                    ).mean(dim=-1)
                    predictor_flag_loss = (
                        predictor_flag_loss_raw *
                        batch_sample_weights
                    ).mean()

                    action_value_loss = torch.tensor(
                        0.0,
                        device=device
                    )

                    if score_targets is not None:

                        action_value_targets = torch.clamp(
                            score_targets / 100.0,
                            0.0,
                            1.0
                        )

                        action_value_loss_raw = F.smooth_l1_loss(
                            pred_action_values,
                            action_value_targets,
                            reduction="none"
                        ).mean(dim=-1)

                        action_value_loss = (
                            action_value_loss_raw *
                            combined_sample_weights
                        )
                        action_value_loss = action_value_loss.mean()

                    entropy = dist.entropy().mean()

                    # Stall-risk head loss
                    stall_risk_loss_batch = torch.tensor(0.0, device=device)
                    if train_stall_risk is not None and STALL_RISK_COEF > 0:
                        sr_targets = train_stall_risk[batch].to(device).float()
                        sr_loss_raw = weighted_bce(
                            pred_stall_risk, sr_targets, STALL_RISK_POS_WEIGHT
                        ).mean(dim=-1)
                        stall_risk_loss_batch = (
                            sr_loss_raw * batch_sample_weights
                        ).mean()

                    loss = (

                        PPO_ACTOR_COEF *
                        actor_loss +

                        SUPERVISED_ACTOR_COEF *
                        supervised_actor_loss +

                        CRITIC_COEF *
                        critic_loss +

                        PREDICTOR_COEF *
                        predictor_loss +

                        PREDICTOR_FLAG_COEF *
                        predictor_flag_loss +

                        ACTION_VALUE_COEF *
                        action_value_loss +

                        STALL_RISK_COEF *
                        stall_risk_loss_batch -

                        entropy_coef *
                        entropy
                    )

                if torch.isnan(loss):
                    continue

                optimizer.zero_grad(
                    set_to_none=True
                )

                scaler.scale(
                    loss
                ).backward()

                scaler.unscale_(
                    optimizer
                )

                torch.nn.utils.clip_grad_norm_(
                    model.parameters(),
                    MAX_GRAD_NORM
                )

                scaler.step(
                    optimizer
                )

                scaler.update()

                epoch_loss += loss.item()

                total_entropy += entropy.item()

                total_predictor_loss += predictor_loss.item()

                total_action_value_loss += action_value_loss.item()

                batches += 1

        maybe_synchronize(device)

        metrics = evaluate(

            model,

            valid_states,

            valid_actions,

            valid_rewards,

            valid_future,

            valid_action_scores,

            valid_sample_weights,

            device,

            temperature,

            stall_risk_labels=valid_stall_risk,
        )

        avg_loss = (
            epoch_loss /
            max(1, batches)
        )

        avg_entropy = (
            total_entropy /
            max(1, batches)
        )

        avg_predictor_loss = (
            total_predictor_loss /
            max(1, batches)
        )

        avg_action_value_loss = (
            total_action_value_loss /
            max(1, batches)
        )

        epoch_metrics = {

            "epoch": epoch,

            "train_loss": avg_loss,

            "valid_loss": metrics["loss"],

            "entropy": avg_entropy,

            "predictor_loss": avg_predictor_loss,

            "action_value_loss":
                avg_action_value_loss,

            "value_rank_acc":
                metrics["value_rank_acc"],

            "policy_rank_acc":
                metrics["policy_rank_acc"],

            "tp_mae": metrics["tp_mae"],

            "rtt_mae": metrics["rtt_mae"],

            "collapse_acc": metrics["collapse_acc"],

            "stall_risk_loss":
                metrics["stall_risk_loss"],

            "stall_risk_acc":
                metrics["stall_risk_acc"],

            "stall_risk_auc":
                metrics["stall_risk_auc"],

            "drop_auc":
                metrics["drop_auc"],

            "epoch_time_sec":
                time.time() - epoch_started_at
        }

        history.append(epoch_metrics)

        elapsed = time.time() - training_started_at

        mean_epoch_time = (
            elapsed /
            max(1, epoch + 1)
        )

        remaining = max(
            0,
            EPOCHS - epoch - 1
        ) * mean_epoch_time

        print(

            f"Epoch {epoch} | "

            f"TrainLoss {avg_loss:.4f} | "

            f"ValidLoss {metrics['loss']:.4f} | "

            f"Entropy {metrics['entropy']:.4f} | "

            f"Predictor {metrics['predictor']:.4f} | "

            f"ActionValue {metrics['action_value_loss']:.4f} | "

            f"ValueRank {metrics['value_rank_acc']:.4f} | "

            f"PolicyRank {metrics['policy_rank_acc']:.4f} | "

            f"TP_MAE {metrics['tp_mae']:.4f} | "

            f"RTT_MAE {metrics['rtt_mae']:.4f} | "

            f"CollapseAcc {metrics['collapse_acc']:.4f} | "

            f"StallAUC {metrics['stall_risk_auc']:.4f} | "

            f"DropAUC {metrics['drop_auc']:.4f} | "

            f"EpochTime {epoch_metrics['epoch_time_sec']:.1f}s | "

            f"ETA {remaining / 60:.1f}m"
        )

        with open(METRICS_FILE, "w") as f:

            json.dump(history, f, indent=2)

        selection_score = (
            float(metrics["policy_rank_acc"]),
            float(metrics["value_rank_acc"])
        )

        if selection_score > best_selection:

            best_selection = selection_score

            best_valid = min(
                best_valid,
                metrics["loss"]
            )

            best_metrics = epoch_metrics

            bad_epochs = 0

            torch.save(
                model.state_dict(),
                "best_model.pt"
            )

            with open(BEST_METRICS_FILE, "w") as f:

                json.dump(
                    best_metrics,
                    f,
                    indent=2
                )

            print(
                "🔥 Saved best checkpoint "
                f"(policy_rank_acc={selection_score[0]:.4f}, "
                f"value_rank_acc={selection_score[1]:.4f})"
            )

        else:

            bad_epochs += 1

        if bad_epochs >= patience:

            print(
                "🛑 Early stopping"
            )

            break

    model.load_state_dict(

        torch.load(
            "best_model.pt",
            map_location=device
        )
    )

    model.eval()

    # Unwrap torch.compile (aot_eager) before any jit.trace / ONNX export:
    # torch.onnx.export -> torch.jit.trace cannot trace a dynamo-optimized
    # function ("Detected that you are using FX to torch.jit.trace a
    # dynamo-optimized function"). The compiled wrapper SHARES parameter
    # tensors with _orig_mod, so best_model.pt (just loaded) is already in the
    # eager module; the deployed ONNX must come from the eager graph anyway.
    model = getattr(model, "_orig_mod", model)
    model.eval()

    # ---- Release gate (P0 fix, 2026-06-11) ----
    # The 2026-06-10 regression (policy_rank_acc 0.578 vs the archived model's
    # 0.967) was fully visible in best_metrics BEFORE deployment, but nothing
    # checked it. Compare against the archived known-good model and refuse
    # ONNX export/deploy when the new best checkpoint is weak.
    # Bypass (disclosed runs only): ALLOW_WEAK_DEPLOY=1.
    RELEASE_GATE_MIN_POLICY_RANK_ACC = float(
        os.environ.get(
            "RELEASE_GATE_MIN_POLICY_RANK_ACC",
            "0.85"
        )
    )

    reference_metadata_path = os.path.join(
        MODEL_ARCHIVE_DIR,
        "20260610_175531_741d4a7f2a4ae63b",
        "model_metadata.json"
    )

    reference_best = (
        load_json(
            reference_metadata_path,
            {}
        ) or {}
    ).get("best_metrics", {}) or {}

    new_policy_rank = float(
        (best_metrics or {}).get("policy_rank_acc", 0.0)
    )

    new_value_rank = float(
        (best_metrics or {}).get("value_rank_acc", 0.0)
    )

    print(
        "Release gate: new best policy_rank_acc="
        f"{new_policy_rank:.4f}, value_rank_acc={new_value_rank:.4f} | "
        "archived reference policy_rank_acc="
        f"{float(reference_best.get('policy_rank_acc', 0.0)):.4f}, "
        "value_rank_acc="
        f"{float(reference_best.get('value_rank_acc', 0.0)):.4f} "
        f"({reference_metadata_path})"
    )

    if new_policy_rank < RELEASE_GATE_MIN_POLICY_RANK_ACC:

        if os.environ.get("ALLOW_WEAK_DEPLOY", "0") == "1":

            print(
                "⚠️ ALLOW_WEAK_DEPLOY=1 — deploying DESPITE "
                f"policy_rank_acc {new_policy_rank:.4f} < "
                f"{RELEASE_GATE_MIN_POLICY_RANK_ACC:.2f}. "
                "This must be disclosed."
            )

        else:

            sys.exit(
                "❌ RELEASE GATE FAILED: best policy_rank_acc "
                f"{new_policy_rank:.4f} < required "
                f"{RELEASE_GATE_MIN_POLICY_RANK_ACC:.2f} "
                f"(archived reference: "
                f"{float(reference_best.get('policy_rank_acc', 0.0)):.4f}). "
                "Refusing ONNX export/deploy. Set ALLOW_WEAK_DEPLOY=1 to "
                "bypass for an explicitly disclosed experiment."
            )

    class ExportWrapper(nn.Module):

        def __init__(self, model):

            super().__init__()

            self.model = model

        def forward(self, x):

            logits, value, future, action_values, stall_risk = self.model(x)

            probs = torch.softmax(
                logits,
                dim=-1
            )

            return (
                probs,
                value,
                future,
                action_values,
                stall_risk
            )

    # Export from CPU for maximum ONNX compatibility. Training may use
    # CUDA or MPS, but browser deployment should not depend on accelerator
    # kernels being available during export.
    model = model.to("cpu")

    export_model = ExportWrapper(
        model
    ).to("cpu")

    export_model.eval()

    sample = train_states[:1].to("cpu")

    with torch.no_grad():

        probs, value, future, action_values, stall_risk = export_model(
            sample
        )

    print(
        "Sample probs:",
        probs
    )

    print(
        "Sample future:",
        future
    )

    print(
        "Sample action values:",
        action_values
    )

    dummy = torch.randn(
        1,
        WINDOW,
        STATE_DIM
    )

    torch.onnx.export(

        export_model,

        dummy,

        "advanced_lstm.onnx",

        export_params=True,

        opset_version=14,

        do_constant_folding=True,

        input_names=["input"],

        output_names=[
            "actor_probs",
            "value",
            "future_prediction",
            "action_values",
            "stall_risk"
        ],

        dynamic_axes={

            "input": {
                0: "batch"
            },

            "actor_probs": {
                0: "batch"
            },

            "value": {
                0: "batch"
            },

            "future_prediction": {
                0: "batch"
            },

            "action_values": {
                0: "batch"
            }
        }
    )

    print(
        "✅ Exported ONNX model"
    )

    dataset_manifest = load_json(
        DATASET_MANIFEST_FILE,
        {}
    )

    normalization = load_json(
        NORMALIZATION_FILE,
        {}
    )

    onnx_hash = file_sha256(
        "advanced_lstm.onnx"
    )

    dataset_hash = (
        dataset_manifest.get("dataset_sha256")
        if dataset_manifest
        else file_sha256(DATASET_FILE)
    )

    metadata = {
        "model_name": "advanced_lstm",
        "model_version": onnx_hash[:16],
        "training_timestamp":
            datetime.now(timezone.utc).isoformat(),
        "git_commit": git_commit(),
        "onnx_sha256": onnx_hash,
        "dataset_file": DATASET_FILE,
        "dataset_sha256": dataset_hash,
        "training_data_source":
            dataset_manifest.get("results_dir"),
        "training_runs":
            dataset_manifest.get("runs", []),
        "teacher_policies":
            dataset_manifest.get("teacher_policies", []),
        "training_only_runs":
            dataset_manifest.get("training_only_runs", 0),
        "oracle_training_runs":
            dataset_manifest.get("oracle_training_runs", 0),
        "training_protocol": {
            "uses_historical_action_imitation": False,
            "uses_counterfactual_action_scores": True,
            "allows_training_only_oracle_labels": True,
            "oracle_used_at_browser_inference": False,
            "scenario_name_feature": False,
            "trace_name_feature": False,
            "seed_feature": False
        },
        "ablation": {
            "variant": ABLATION_VARIANT,
            "feature_mode": ABLATION_FEATURE_MODE,
            "runtime_mode": ABLATION_RUNTIME_MODE,
            "uses_teacher_trajectories": ABLATION_USES_TEACHERS,
            "action_value_supervision_enabled":
                ACTION_VALUE_COEF > 0,
            "runtime_uses_action_values":
                ABLATION_ACTION_VALUES_ENABLED,
            "input_contract_preserved": True,
            "dataset_ablation":
                dataset_manifest.get("ablation", {})
        },
        "trace_set": sorted(
            {
                run.get("profile")
                for run in dataset_manifest.get(
                    "runs",
                    []
                )
                if run.get("profile")
            }
        ),
        "seeds": sorted(
            {
                run.get("seed")
                for run in dataset_manifest.get(
                    "runs",
                    []
                )
                if run.get("seed") is not None
            }
        ),
        "feature_schema": FEATURE_SCHEMA,
        "feature_list": [
            item["name"]
            for item in FEATURE_SCHEMA["features"]
        ],
        "feature_order": [
            item["name"]
            for item in FEATURE_SCHEMA["features"]
        ],
        "label_definition":
            dataset_manifest.get(
                "label_definition",
                "QoE-derived counterfactual bitrate labels plus PPO-style QoE reward"
            ),
        "qoe_objective_version":
            FEATURE_SCHEMA["qoe_objective_version"],
        "normalization": normalization,
        "training_config": {
            "seed": SEED,
            "state_dim": STATE_DIM,
            "window": WINDOW,
            "hidden": HIDDEN,
            "layers": LAYERS,
            "lr": LR,
            "epochs": EPOCHS,
            "minibatch": MINIBATCH,
            "ppo_updates": PPO_UPDATES,
            "clip": CLIP,
            "gamma": GAMMA,
            "lambda": LAMBDA,
            "action_score_temp": ACTION_SCORE_TEMP,
            "action_score_coef": ACTION_SCORE_COEF,
            "action_value_coef": ACTION_VALUE_COEF,
            "ablation_variant": ABLATION_VARIANT,
            "ablation_feature_mode": ABLATION_FEATURE_MODE,
            "ablation_runtime_mode": ABLATION_RUNTIME_MODE,
            "ablation_uses_teachers": ABLATION_USES_TEACHERS,
            "ablation_action_values_enabled":
                ABLATION_ACTION_VALUES_ENABLED,
            "ppo_actor_coef": PPO_ACTOR_COEF,
            "supervised_actor_coef": SUPERVISED_ACTOR_COEF,
            "training_target":
                "counterfactual_action_scores_not_historical_actions",
            "output_contract":
                "actor_probs,value,future_prediction,action_values",
            "device_report":
                report
        },
        "best_metrics": best_metrics
    }

    with open(MODEL_METADATA_FILE, "w") as f:

        json.dump(
            metadata,
            f,
            indent=2
        )

    print(
        f"✅ Saved model metadata: {MODEL_METADATA_FILE}"
    )

    archived_previous_model = archive_existing_frontend_model()

    if archived_previous_model:

        metadata["previous_model_archive"] = os.path.abspath(
            archived_previous_model
        )

        with open(MODEL_METADATA_FILE, "w") as f:

            json.dump(
                metadata,
                f,
                indent=2
            )

    os.makedirs(
        FRONTEND_MODEL_DIR,
        exist_ok=True
    )

    for src, dst in [
        (
            "advanced_lstm.onnx",
            "advanced_lstm.onnx"
        ),
        (
            MODEL_METADATA_FILE,
            "model_metadata.json"
        ),
        (
            NORMALIZATION_FILE,
            "normalization.json"
        ),
        (
            SCHEMA_FILE,
            "feature_schema.json"
        )
    ]:

        shutil.copy2(
            src,
            os.path.join(
                FRONTEND_MODEL_DIR,
                dst
            )
        )

    print(
        f"✅ Deployed fresh model artifacts to {FRONTEND_MODEL_DIR}"
    )

# =========================================
# MAIN
# =========================================

if __name__ == "__main__":

    train()
