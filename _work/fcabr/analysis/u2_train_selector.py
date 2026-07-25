"""
u2_train_selector.py -- train the constrained in-set selector by supervised imitation
of the safe-set-projected clairvoyant-DP target (u2_train_data.npz, TRAINING seeds only).

Loss: MASKED cross-entropy. Non-safe rung logits are driven to -1e9 before the softmax,
so the selector is trained under the SAME hard mask it uses at inference -- there is no
train/serve mismatch and the target (always a safe rung by construction) is well defined.

The optional --weight_divergent up-weights the rare rows where the DP target sits BELOW
the safe-top (the "bank buffer / avoid the switch" signal, ~7% of rows); this addresses
class imbalance in the imitation target, NOT the held-out metric. Two configs max
(pre-registration): config A = unweighted, config B = weighted.

Held-out discipline: this script only ever reads u2_train_data.npz, which was built from
seeds {7,42,123}. Seed 999 and the eight eval seeds are never touched here.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

import numpy as np
import torch
import torch.nn.functional as F

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from u2_selector import SelectorMLP, save_selector, feature_dim  # noqa: E402

NEG = -1e9


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=os.path.join(_HERE, "u2_train_data.npz"))
    ap.add_argument("--config", default="A", help="config label (A unweighted / B weighted)")
    ap.add_argument("--weight_divergent", action="store_true",
                    help="up-weight rows where target < top_safe (config B)")
    ap.add_argument("--hidden", default="64,64")
    ap.add_argument("--epochs", type=int, default=300)
    ap.add_argument("--lr", type=float, default=3e-3)
    ap.add_argument("--weight_decay", type=float, default=1e-4)
    ap.add_argument("--batch", type=int, default=256)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", default=os.path.join(_HERE, "models_u2", "selector"))
    args = ap.parse_args()

    torch.manual_seed(args.seed)
    np.random.seed(args.seed)

    d = np.load(args.data, allow_pickle=True)
    X = d["X"].astype(np.float64)
    y = d["y"].astype(np.int64)
    safe = d["safe_mask"].astype(bool)
    top_safe = d["top_safe"].astype(np.int64)
    n, in_dim = X.shape
    assert in_dim == feature_dim(), f"feature dim drift {in_dim} vs {feature_dim()}"

    # scaler (fit on training features only)
    mu = X.mean(0)
    sd = X.std(0)
    sd[sd < 1e-8] = 1.0
    Xs = (X - mu) / sd

    # per-row weights
    divergent = (y < top_safe)  # target strictly below safe-top = the useful signal
    w = np.ones(n, dtype=np.float64)
    w_div = 1.0
    if args.weight_divergent:
        p = max(1e-6, divergent.mean())
        w_div = float(min(6.0, (1.0 - p) / p))  # capped inverse frequency
        w[divergent] = w_div

    Xt = torch.tensor(Xs, dtype=torch.float32)
    yt = torch.tensor(y, dtype=torch.long)
    st = torch.tensor(safe, dtype=torch.bool)
    wt = torch.tensor(w, dtype=torch.float32)

    hidden = tuple(int(h) for h in args.hidden.split(","))
    model = SelectorMLP(in_dim, hidden)
    opt = torch.optim.Adam(model.parameters(), lr=args.lr, weight_decay=args.weight_decay)

    idx = np.arange(n)
    for ep in range(args.epochs):
        np.random.shuffle(idx)
        model.train()
        tot = 0.0
        for s in range(0, n, args.batch):
            b = idx[s:s + args.batch]
            opt.zero_grad()
            logits = model(Xt[b])
            masked = torch.where(st[b], logits, torch.full_like(logits, NEG))
            ce = F.cross_entropy(masked, yt[b], reduction="none")
            loss = (ce * wt[b]).sum() / wt[b].sum()
            loss.backward()
            opt.step()
            tot += float(loss) * len(b)
        if ep % 100 == 0 or ep == args.epochs - 1:
            print(f"  epoch {ep:4d}  weighted-CE={tot / n:.4f}")

    # imitation diagnostics on the training set (context, not the gate)
    model.eval()
    with torch.no_grad():
        logits = model(Xt)
        masked = torch.where(st, logits, torch.full_like(logits, NEG))
        pred = masked.argmax(1).numpy()
    acc_all = float((pred == y).mean())
    acc_div = float((pred[divergent] == y[divergent]).mean()) if divergent.any() else float("nan")
    acc_maj = float((pred[~divergent] == y[~divergent]).mean())
    behaves_greedy = float((pred == top_safe).mean())  # 1.0 => collapsed to greedy-top
    pred_below_top = float((pred < top_safe).mean())    # how often it selects strictly lower

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    cfg = {"config": args.config, "in_dim": in_dim, "hidden": list(hidden),
           "epochs": args.epochs, "lr": args.lr, "weight_decay": args.weight_decay,
           "batch": args.batch, "seed": args.seed,
           "weight_divergent": bool(args.weight_divergent), "w_div": w_div,
           "n_rows": int(n), "divergent_frac": float(divergent.mean()),
           "train_imitation": {"acc_all": acc_all, "acc_divergent": acc_div,
                               "acc_majority": acc_maj,
                               "pred_eq_top_safe_frac": behaves_greedy,
                               "pred_below_top_frac": pred_below_top}}
    save_selector(args.out, model, {"mu": mu, "sd": sd}, cfg)
    json.dump(cfg, open(args.out + ".trainlog.json", "w"), indent=2, default=float)

    print(f"\nconfig {args.config}  (weight_divergent={args.weight_divergent}, w_div={w_div:.2f})")
    print(f"  train imitation acc: all={acc_all:.3f}  divergent(target<top)={acc_div:.3f}"
          f"  majority={acc_maj:.3f}")
    print(f"  selector picks top_safe (==greedy) on {100*behaves_greedy:.1f}% of train rows; "
          f"strictly below top on {100*pred_below_top:.1f}%")
    print(f"  saved selector to {args.out}.*")


if __name__ == "__main__":
    main()
