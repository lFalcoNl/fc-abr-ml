"""Export trained networks and calibration maps into the package, tagged with the forecaster they belong to.

    python3 -I tools/export_models.py --base                       # g8c forecaster + abandonment triggers + g8c maps
    python3 -I tools/export_models.py --forecaster DIR/rc8_lc_s{seed}.pt --tag f100
    python3 -I tools/export_models.py --calibration PATH/rq_map.json --tag f100 --name bins

Forecasters are written as ``fcabr/models/forecaster_<tag>_s<seed>.npz`` with a ``tag`` entry. Calibration maps are
written as ``fcabr/data/calibration_<tag>_<name>.json`` with ``forecaster_tag`` added. A configuration that pairs a
forecaster with another forecaster's map is refused (``fcabr.config.load_config``). The package never unpickles a
checkpoint: it reads the arrays written here (float32, exactly the stored values). ``fcabr/models/PROVENANCE.json``
records the sha256 of every source and of every exported file.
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
MODELS = ROOT / "fcabr" / "models"
DATA = ROOT / "fcabr" / "data"
BASE = Path(os.environ.get("LADDER14_BASE", "/home/user/fc-abr-fable"))
W3 = Path(os.environ.get("FCABR_W3", "/home/user/w3")) / "pipeline" / "r14" / "w3"
SEEDS = range(5)


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def export_forecaster(src: Path, dst: Path, tag: str) -> None:
    d = torch.load(src, map_location="cpu", weights_only=False)
    st = {k: v.numpy() for k, v in d["state"].items()}
    np.savez(
        dst,
        tag=np.asarray(tag),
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


def export_trigger(src: Path, dst: Path, tag: str) -> None:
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


def export_calibration(src: Path, dst: Path, tag: str) -> None:
    d = json.loads(src.read_text())
    if d.get("forecaster_tag", tag) != tag:
        raise SystemExit(f"{src} is tagged {d['forecaster_tag']!r}, not {tag!r}")
    d["forecaster_tag"] = tag
    d["source_sha256"] = sha(src)
    dst.write_text(json.dumps(d, indent=1, sort_keys=True) + "\n")


def _rel(p: Path) -> str:
    for root in (BASE, W3):
        if p.is_relative_to(root):
            return str(p.relative_to(root))
    return str(p)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", action="store_true", help="the g8c forecaster, the abandonment triggers and the g8c maps")
    ap.add_argument(
        "--forecaster", metavar="PATTERN", help="a forecaster checkpoint per seed, e.g. /x/rc8_lc_s{seed}.pt"
    )
    ap.add_argument("--calibration", metavar="PATH", help="a calibration map (W3 recal15 / progF format)")
    ap.add_argument("--tag", help="the forecaster the files belong to (e.g. f100)")
    ap.add_argument("--name", default="bins", help="calibration file name part: calibration_<tag>_<name>.json")
    a = ap.parse_args()
    jobs: list[tuple[Path, Path, object, str]] = []
    if a.base:
        for s in SEEDS:
            jobs.append(
                (
                    BASE / f"pipeline/p8_models/rc8_g8c_s{s}.pt",
                    MODELS / f"forecaster_g8c_s{s}.npz",
                    export_forecaster,
                    "g8c",
                )
            )
            jobs.append(
                (BASE / f"pipeline/p9_models/abandon9c_s{s}.pt", MODELS / f"trigger_s{s}.npz", export_trigger, "")
            )
        jobs.append((W3 / "recal15/rq_map.json", DATA / "calibration_g8c_cond.json", export_calibration, "g8c"))
        jobs.append((W3 / "recal15/rq_map_bins_x1.json", DATA / "calibration_g8c_bins.json", export_calibration, "g8c"))
    if a.forecaster or a.calibration:
        if not a.tag:
            raise SystemExit("--forecaster / --calibration need --tag")
        if a.forecaster:
            jobs += [
                (Path(a.forecaster.format(seed=s)), MODELS / f"forecaster_{a.tag}_s{s}.npz", export_forecaster, a.tag)
                for s in SEEDS
            ]
        if a.calibration:
            jobs.append((Path(a.calibration), DATA / f"calibration_{a.tag}_{a.name}.json", export_calibration, a.tag))
    if not jobs:
        raise SystemExit("nothing to export (--base, --forecaster or --calibration)")
    MODELS.mkdir(parents=True, exist_ok=True)
    pf = MODELS / "PROVENANCE.json"
    prov: dict[str, dict[str, str]] = json.loads(pf.read_text()) if pf.exists() else {}
    for src, dst, fn, tag in jobs:
        fn(src, dst, tag)  # type: ignore[operator]
        key = str(dst.relative_to(ROOT / "fcabr"))
        prov[key] = {"source": _rel(src), "source_sha256": sha(src), "sha256": sha(dst), "forecaster_tag": tag}
    pf.write_text(json.dumps(prov, indent=1, sort_keys=True) + "\n")
    print(
        json.dumps(
            {str(d.relative_to(ROOT / "fcabr")): prov[str(d.relative_to(ROOT / "fcabr"))] for _, d, _, _ in jobs},
            indent=1,
        )
    )


if __name__ == "__main__":
    main()
