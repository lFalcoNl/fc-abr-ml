"""Export the candidate's trained networks from their training checkpoints to plain ``.npz`` weight files.

Run once, from a checkout that has the training checkpoints (``LADDER14_BASE``, default ``/home/user/fc-abr-fable``)::

    python3 -I tools/export_models.py
    python3 -I tools/export_models.py --forecaster /path/rc8_lc_s{seed}.pt --tag f100   # a retrained forecaster only

The package never unpickles a checkpoint: it reads the arrays written here (float32, exactly the stored values).
``fcabr/models/PROVENANCE.json`` records the sha256 of every source checkpoint and of every exported file.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "fcabr" / "models"
BASE = Path(os.environ.get("LADDER14_BASE", "/home/user/fc-abr-fable"))
SEEDS = range(5)


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def export_forecaster(src: Path, dst: Path) -> None:
    d = torch.load(src, map_location="cpu", weights_only=False)
    st = {k: v.numpy() for k, v in d["state"].items()}
    np.savez(
        dst,
        taus=np.asarray(d["taus"], np.float64),
        grid_s=np.asarray(d["grid"], np.float64),
        mu=st["mu"],
        sd=st["sd"],
        w0=st["body.0.weight"],
        b0=st["body.0.bias"],
        w1=st["body.2.weight"],
        b1=st["body.2.bias"],
        w2=st["body.4.weight"],
        b2=st["body.4.bias"],
    )


def export_trigger(src: Path, dst: Path) -> None:
    d = torch.load(src, map_location="cpu", weights_only=False)
    st = {k: v.numpy() for k, v in d["state"].items()}
    np.savez(
        dst,
        mu=d["mu"],
        sd=d["sd"],
        w0=st["0.weight"],
        b0=st["0.bias"],
        w1=st["2.weight"],
        b1=st["2.bias"],
        w2=st["4.weight"],
        b2=st["4.bias"],
    )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--forecaster",
        metavar="DIR/PATTERN",
        help="export only a retrained forecaster, e.g. /path/rc8_lc_s{seed}.pt (W3 R15_FC_DIR); needs --tag",
    )
    ap.add_argument("--tag", help="output name forecaster_<tag>_s{seed}.npz")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    pf = OUT / "PROVENANCE.json"
    prov: dict[str, dict[str, str]] = json.loads(pf.read_text()) if pf.exists() else {}
    if a.forecaster:
        if not a.tag:
            raise SystemExit("--forecaster needs --tag")
        jobs = [
            (Path(a.forecaster.format(seed=s)), OUT / f"forecaster_{a.tag}_s{s}.npz", export_forecaster) for s in SEEDS
        ]
    else:
        jobs = [
            (BASE / rel, OUT / f"{kind}_s{s}.npz", fn)
            for s in SEEDS
            for kind, rel, fn in (
                ("forecaster", f"pipeline/p8_models/rc8_g8c_s{s}.pt", export_forecaster),
                ("trigger", f"pipeline/p9_models/abandon9c_s{s}.pt", export_trigger),
            )
        ]
    for src, dst, fn in jobs:
        fn(src, dst)
        rel = str(src.relative_to(BASE)) if src.is_relative_to(BASE) else str(src)
        prov[dst.name] = {"source": rel, "source_sha256": sha(src), "sha256": sha(dst)}
    pf.write_text(json.dumps(prov, indent=1, sort_keys=True) + "\n")
    print(json.dumps({d.name: prov[d.name] for _, d, _ in jobs}, indent=1))


if __name__ == "__main__":
    main()
