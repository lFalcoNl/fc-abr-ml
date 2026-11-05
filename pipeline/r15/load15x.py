#!/usr/bin/env python3
"""Load train15x (pipeline/r15/DATA_R15.md) and/or append it to a train6 npz as one train6-compatible bank.

    python3 -I load15x.py fetch DIR                        # git fetch the 7 r15-data-<yyyy-mm> branches, write their chunks to DIR
    python3 -I load15x.py verify DIR                       # sha256 of every chunk in DIR against MANIFEST15x.json
    python3 -I load15x.py extend TRAIN6.npz DIR OUT.npz    # OUT = train6 positions 0..N6-1 unchanged, then train15x

DIR holds the chunk files train15x_<yyyy-mm>_c<k>.npz (from the branches r15-data-<yyyy-mm>, see DATA_R15.md).
OUT has windows6_*.npz keys (names, cap, rtt, rtt_filled_s, total_windows) plus "src" (0 = train6, 1 = train15x) and
"month" ("" for train6); train15x positions are N6.. in MANIFEST month order, hash order within a month. A name or
train15x window whose recording is also in train6 is dropped and counted (cross-fit by recording stays valid).
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MANIFEST = HERE / "MANIFEST15x.json"


def chunk_files(d: Path) -> list[Path]:
    man = json.loads(MANIFEST.read_text())
    return [d / c["file"] for m in man["months"] for c in m["chunks"]]


def fetch(d: Path) -> None:
    import subprocess
    man = json.loads(MANIFEST.read_text())
    d.mkdir(parents=True, exist_ok=True)
    for m in man["months"]:
        subprocess.run(["git", "fetch", "-q", "origin", m["branch"]], check=True, cwd=HERE)
        for c in m["chunks"]:
            blob = subprocess.run(["git", "show", f"origin/{m['branch']}:pipeline/r15/data/{c['file']}"], check=True,
                                  capture_output=True, cwd=HERE).stdout
            (d / c["file"]).write_bytes(blob)
    verify(d)


def verify(d: Path) -> None:
    man = json.loads(MANIFEST.read_text())
    for m in man["months"]:
        for c in m["chunks"]:
            h = hashlib.sha256((d / c["file"]).read_bytes()).hexdigest()
            if h != c["sha256"]:
                raise SystemExit(f"{c['file']}: sha256 {h} != manifest {c['sha256']}")
    print("all", sum(len(m["chunks"]) for m in man["months"]), "chunks verified")


def load(d: Path) -> dict:
    """train15x as arrays (names, cap, rtt, rtt_filled_s, month), MANIFEST month order, hash order within a month."""
    verify(d)
    parts = {k: [] for k in ("names", "cap", "rtt", "rtt_filled_s", "month")}
    for f in chunk_files(d):
        z = np.load(f)
        for k in ("names", "cap", "rtt", "rtt_filled_s"):
            parts[k].append(z[k])
        parts["month"].append(np.array([f.name.split("_")[1]] * len(z["names"])))
    return {k: np.concatenate(v) for k, v in parts.items()}


def extend(train6: Path, d: Path, out: Path) -> None:
    z6 = dict(np.load(train6))
    x = load(d)
    n6 = [str(n) for n in z6["names"]]
    rec6 = {n.split("#")[0] for n in n6}
    keep = np.array([str(n).split("#")[0] not in rec6 for n in x["names"]])
    print(f"dropped {int((~keep).sum())} train15x windows whose recording is also in train6")
    x = {k: v[keep] for k, v in x.items()}
    res = {"names": np.concatenate([z6["names"], x["names"]]),
           "cap": np.concatenate([z6["cap"], x["cap"]]), "rtt": np.concatenate([z6["rtt"], x["rtt"]]),
           "rtt_filled_s": np.concatenate([z6["rtt_filled_s"], x["rtt_filled_s"]]),
           "total_windows": z6["total_windows"],
           "src": np.concatenate([np.zeros(len(n6), np.int8), np.ones(len(x["names"]), np.int8)]),
           "month": np.concatenate([np.array([""] * len(n6)), x["month"]])}
    np.savez_compressed(out, **res)
    print(f"wrote {out}: train6 0..{len(n6) - 1}, train15x {len(n6)}..{len(res['names']) - 1}; sha256",
          hashlib.sha256(out.read_bytes()).hexdigest())


if __name__ == "__main__":
    if sys.argv[1:2] == ["fetch"] and len(sys.argv) == 3:
        fetch(Path(sys.argv[2]))
    elif sys.argv[1:2] == ["verify"] and len(sys.argv) == 3:
        verify(Path(sys.argv[2]))
    elif sys.argv[1:2] == ["extend"] and len(sys.argv) == 5:
        extend(Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]))
    else:
        raise SystemExit(__doc__)
