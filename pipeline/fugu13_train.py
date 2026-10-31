#!/usr/bin/env python3
"""R13: train Fugu's five TTP networks on Puffer TRAIN (``puffer13.py build``), as Puffer's ``ttp.py`` does.

    python pipeline/fugu13_train.py train           # -> pipeline/p13/fugu_ttp.json (all five) + fugu_ttp.meta.json

ttp.py's model and settings, unchanged: 62 -> 64 -> 64 -> 21 (ReLU), float64, cross-entropy over the 21 bins of
0.5 s, Adam (learning rate 1e-4, weight decay 1e-4), batch 32, 500 epochs, inputs normalised by the training mean
and standard deviation. Data: TRAIN's 14 days, about 1M rows a step (Puffer's CL_MAX_DATA_SIZE). Two differences,
for this machine's 4 CPUs (500 epochs of batch-32 steps would take 4-8 hours a network): a seeded 5% of the rows is
held out, and each network keeps its best held-out epoch, stopping after PATIENCE epochs without improvement or
after 120 epochs (resumable from a per-epoch checkpoint).
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(PIPE.parent / "abr_v2" / "src"))

from puffer13 import OUT as DATA  # noqa: E402

OUT = PIPE / "p13"
CK = PIPE / "p13" / "ttp_ckpt"
EPOCHS, BATCH, LR, WD = 120, 32, 1e-4, 1e-4
HOLD = 0.05
PATIENCE = 10
SEED = 1313


def data(h: int) -> tuple[np.ndarray, np.ndarray]:
    files = sorted(DATA.glob("2022-*.npz"))
    if len(files) != 14:
        raise SystemExit(f"{len(files)} TRAIN days built, expected 14")
    xs, ys = [], []
    for f in files:
        z = np.load(f)
        xs.append(z[f"x{h}"].astype(np.float64))
        ys.append(z[f"y{h}"].astype(np.float64))
    return np.concatenate(xs), np.concatenate(ys)


def train_all() -> None:
    """The five networks in one process: stacked weights, each network on its own data, batches and Adam state.

    Adam and its L2 weight decay act per element and the summed loss's gradient for a network's weights is its own
    loss's, so this is five independent ttp.py trainings run in lockstep. Each network keeps the weights of its best
    held-out loss; training stops when no network has improved for PATIENCE epochs, or after EPOCHS."""
    import torch

    from abr.policy.fugu13 import time_bin
    torch.set_num_threads(1)
    torch.manual_seed(SEED)
    H = 5
    X, Y, HOLD_IDX, TR_IDX, MEAN, SD = [], [], [], [], [], []
    for h in range(H):
        x, y = data(h)
        perm = np.random.default_rng(SEED + h).permutation(len(x))
        n_hold = int(HOLD * len(x))
        hold, tr = perm[:n_hold], perm[n_hold:]
        mean, std = x[tr].mean(axis=0), x[tr].std(axis=0)
        sd = np.where(std != 0, std, 1.0)
        X.append(torch.from_numpy((x - mean) / sd))
        Y.append(torch.from_numpy(time_bin(y)).long())
        HOLD_IDX.append(hold), TR_IDX.append(tr), MEAN.append(mean), SD.append(std)
    n_tr = min(len(t) for t in TR_IDX)
    Xs, Ys = torch.stack(X), torch.stack(Y)                          # (H, N, 62), (H, N)
    dims = [(62, 64), (64, 64), (64, 21)]
    params = []
    for din, dout in dims:
        bound = 1.0 / np.sqrt(din)                                   # torch.nn.Linear's default initialisation
        params.append(torch.empty(H, din, dout, dtype=torch.float64).uniform_(-bound, bound).requires_grad_())
        params.append(torch.empty(H, 1, dout, dtype=torch.float64).uniform_(-bound, bound).requires_grad_())
    opt = torch.optim.Adam(params, lr=LR, weight_decay=WD)
    ar = torch.arange(H)[:, None]

    def fwd(xb: torch.Tensor) -> torch.Tensor:
        h1 = torch.relu(torch.bmm(xb, params[0]) + params[1])
        h2 = torch.relu(torch.bmm(h1, params[2]) + params[3])
        return torch.bmm(h2, params[4]) + params[5]
    hold_x = torch.stack([X[h][HOLD_IDX[h]] for h in range(H)])
    hold_y = torch.stack([Y[h][HOLD_IDX[h]] for h in range(H)])
    rngs = [np.random.default_rng(SEED + 100 + h) for h in range(H)]
    best = [float("inf")] * H
    best_w: list[list[np.ndarray]] = [[] for _ in range(H)]
    best_ep = [0] * H
    CK.mkdir(parents=True, exist_ok=True)
    log = CK / "train.log.jsonl"
    ck = CK / "state.pt"
    epoch0 = 0
    if ck.exists():                                                  # resume (a container restart loses the process)
        st = torch.load(ck, weights_only=False)
        with torch.no_grad():
            for p_, v in zip(params, st["params"], strict=True):
                p_.copy_(v)
        opt.load_state_dict(st["opt"])
        rngs, best, best_w, best_ep, epoch0 = st["rngs"], st["best"], st["best_w"], st["best_ep"], st["epoch"]
        torch.set_rng_state(st["torch_rng"])
    else:
        log.unlink(missing_ok=True)
    tr_t = [torch.from_numpy(t) for t in TR_IDX]
    epoch = epoch0
    for epoch in range(epoch0 + 1, EPOCHS + 1):
        t0 = time.time()
        order = torch.stack([tr_t[h][torch.from_numpy(rngs[h].permutation(len(TR_IDX[h]))[:n_tr])]
                             for h in range(H)])                     # (H, n_tr)
        run = torch.zeros(H, dtype=torch.float64)
        nb = 0
        for b in range(0, n_tr, BATCH):
            idx = order[:, b:b + BATCH]
            out = fwd(Xs[ar, idx])                                   # (H, B, 21)
            losses = torch.stack([torch.nn.functional.cross_entropy(out[h], Ys[h][idx[h]]) for h in range(H)])
            opt.zero_grad()
            losses.sum().backward()
            opt.step()
            run += losses.detach()
            nb += 1
        with torch.no_grad():
            out = fwd(hold_x)
            vl = [float(torch.nn.functional.cross_entropy(out[h], hold_y[h])) for h in range(H)]
            acc = [float((out[h].argmax(1) == hold_y[h]).double().mean()) for h in range(H)]
        for h in range(H):
            if vl[h] < best[h] - 1e-5:
                best[h], best_ep[h] = vl[h], epoch
                best_w[h] = [p[h].detach().numpy().copy() for p in params]
        rec = {"epoch": epoch, "train": (run / nb).tolist(), "hold": vl, "acc": acc, "best_epoch": best_ep,
               "epoch_s": time.time() - t0}
        with log.open("a") as f:
            f.write(json.dumps(rec) + "\n")
        print(f"[fugu13] epoch {epoch} hold {[round(v, 4) for v in vl]} acc {[round(a, 3) for a in acc]} "
              f"({rec['epoch_s']:.0f} s)", flush=True)
        torch.save({"params": [p_.detach().clone() for p_ in params], "opt": opt.state_dict(), "rngs": rngs,
                    "best": best, "best_w": best_w, "best_ep": best_ep, "epoch": epoch,
                    "torch_rng": torch.get_rng_state()}, str(ck) + ".tmp")
        Path(str(ck) + ".tmp").replace(ck)
        if epoch - max(best_ep) >= PATIENCE:
            break
    nets = []
    for h in range(H):
        w = best_w[h]
        nets.append({"layers": [[w[0].tolist(), w[1][0].tolist()], [w[2].tolist(), w[3][0].tolist()],
                                [w[4].tolist(), w[5][0].tolist()]],
                     "obs_mean": MEAN[h].tolist(), "obs_std": SD[h].tolist()})
    OUT.mkdir(exist_ok=True)
    (OUT / "fugu_ttp.json").write_text(json.dumps({"nets": nets}))
    (OUT / "fugu_ttp.meta.json").write_text(json.dumps({
        "recipe": "Puffer ttp.py: 62-64-64-21 ReLU, float64, cross-entropy, Adam lr 1e-4 wd 1e-4, batch 32",
        "stopping": f"best held-out epoch per network; stop after {PATIENCE} epochs without improvement (max {EPOCHS})",
        "epochs_run": epoch, "best_epoch": best_ep, "hold_loss": best, "n_train": n_tr,
        "n_hold": [len(x) for x in HOLD_IDX], "data": "Puffer TRAIN 2022-01-01..14 (puffer13.py)"}, indent=1))
    print(f"[fugu13] done: best epochs {best_ep}, hold {best}", flush=True)


def main() -> None:
    if sys.argv[1] == "train":
        train_all()


if __name__ == "__main__":
    main()
