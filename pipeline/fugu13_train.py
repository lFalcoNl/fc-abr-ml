#!/usr/bin/env python3
"""R13: train Fugu's five TTP networks on Puffer TRAIN (``puffer13.py build``), as Puffer's ``ttp.py`` does.

    python pipeline/fugu13_train.py step <h>        # one network (h = 0..4), resumable (checkpoint every 25 epochs)
    python pipeline/fugu13_train.py export          # -> pipeline/p13/fugu_ttp.json (all five) + fugu_ttp.meta.json

ttp.py's model and settings, unchanged: 62 -> 64 -> 64 -> 21 (ReLU), float64, cross-entropy over the 21 bins of
0.5 s, Adam (learning rate 1e-4, weight decay 1e-4), batch 32, 500 epochs, inputs normalised by the training mean
and standard deviation. Data: TRAIN's 14 days, about 1M rows a step (Puffer's CL_MAX_DATA_SIZE). One difference:
a seeded 5% of the rows is held out to report the fit (validation cross-entropy and accuracy); ttp.py trains on all.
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
EPOCHS, BATCH, LR, WD = 500, 32, 1e-4, 1e-4
HOLD = 0.05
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


def step(h: int) -> None:
    import torch

    from abr.policy.fugu13 import time_bin
    torch.set_num_threads(1)
    torch.manual_seed(SEED + h)
    x, y = data(h)
    rng = np.random.default_rng(SEED + h)
    perm = rng.permutation(len(x))
    n_hold = int(HOLD * len(x))
    hold, tr = perm[:n_hold], perm[n_hold:]
    mean, std = x[tr].mean(axis=0), x[tr].std(axis=0)
    sd = np.where(std != 0, std, 1.0)
    xn = torch.from_numpy((x - mean) / sd)
    yb = torch.from_numpy(time_bin(y)).long()
    model = torch.nn.Sequential(torch.nn.Linear(62, 64), torch.nn.ReLU(), torch.nn.Linear(64, 64), torch.nn.ReLU(),
                                torch.nn.Linear(64, 21)).double()
    opt = torch.optim.Adam(model.parameters(), lr=LR, weight_decay=WD)
    loss_fn = torch.nn.CrossEntropyLoss()
    CK.mkdir(parents=True, exist_ok=True)
    ck = CK / f"step{h}.pt"
    log = CK / f"step{h}.log.jsonl"
    epoch0 = 0
    if ck.exists():
        st = torch.load(ck, weights_only=False)
        model.load_state_dict(st["model"])
        opt.load_state_dict(st["opt"])
        epoch0 = st["epoch"]
        torch.set_rng_state(st["torch_rng"])
        rng = st["np_rng"]
    tr_t = torch.from_numpy(tr)
    xh, yh = xn[hold], yb[hold]
    for epoch in range(epoch0 + 1, EPOCHS + 1):
        t0 = time.time()
        model.train()
        order = tr_t[torch.from_numpy(rng.permutation(len(tr)))]
        run = 0.0
        nb = 0
        for b in range(0, len(order), BATCH):
            idx = order[b:b + BATCH]
            loss = loss_fn(model(xn[idx]), yb[idx])
            opt.zero_grad()
            loss.backward()
            opt.step()
            run += loss.item()
            nb += 1
        if epoch % 25 == 0 or epoch == EPOCHS:
            model.eval()
            with torch.no_grad():
                out = model(xh)
                vl = float(loss_fn(out, yh))
                acc = float((out.argmax(1) == yh).double().mean())
            with log.open("a") as f:
                f.write(json.dumps({"epoch": epoch, "train_loss": run / nb, "hold_loss": vl, "hold_acc": acc,
                                    "epoch_s": time.time() - t0}) + "\n")
            torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "epoch": epoch,
                        "torch_rng": torch.get_rng_state(), "np_rng": rng, "mean": mean, "std": std,
                        "n_train": len(tr), "n_hold": n_hold}, ck)
            print(f"[fugu13 step{h}] epoch {epoch}: train {run / nb:.4f} hold {vl:.4f} acc {acc:.3f}", flush=True)


def export() -> None:
    import torch
    nets, meta = [], {}
    for h in range(5):
        st = torch.load(CK / f"step{h}.pt", weights_only=False)
        if st["epoch"] != EPOCHS:
            raise SystemExit(f"step {h}: {st['epoch']} of {EPOCHS} epochs")
        m = st["model"]
        layers = [[m[f"{i}.weight"].numpy().T.tolist(), m[f"{i}.bias"].numpy().tolist()] for i in (0, 2, 4)]
        nets.append({"layers": layers, "obs_mean": st["mean"].tolist(), "obs_std": st["std"].tolist()})
        last = json.loads((CK / f"step{h}.log.jsonl").read_text().splitlines()[-1])
        meta[f"step{h}"] = {"n_train": st["n_train"], "n_hold": st["n_hold"], **last}
    OUT.mkdir(exist_ok=True)
    (OUT / "fugu_ttp.json").write_text(json.dumps({"nets": nets}))
    (OUT / "fugu_ttp.meta.json").write_text(json.dumps({"recipe": "Puffer ttp.py", "epochs": EPOCHS, "batch": BATCH,
                                                        "lr": LR, "weight_decay": WD, **meta}, indent=1))
    print(json.dumps(meta, indent=1))


def main() -> None:
    if sys.argv[1] == "step":
        step(int(sys.argv[2]))
    elif sys.argv[1] == "export":
        export()


if __name__ == "__main__":
    main()
