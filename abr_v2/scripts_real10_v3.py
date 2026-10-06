"""RC-ABR v3: the fresh final-test dataset (Irish 4G LTE) and development beyond v2.

Stages (run in CI, real10.yml):

* ``inspect``: open the fresh zip, record its sha256 and structure, and compute bandwidth-only numbers
  per recording. No controller runs. Output: evidence/real10/v3/fresh/inspect.{md,json}.

    PYTHONPATH=src python scripts_real10_v3.py inspect
"""

from __future__ import annotations

import hashlib
import json
import sys
import zipfile
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np

from abr.data.real_traces import _parse_5g_csv

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
ZIP = REPO / "datasets" / "real_traces" / "ireland_4g" / "LTE_Dataset.zip"
OUT = ROOT / "evidence" / "real10" / "v3"
RTT_MS = 45.0   # same LTE value as the Belgium set and the 5G NSA anchor (not tuned)


def sha256(path: Path) -> str:
    """File digest."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def cmd_inspect() -> None:
    """Structure and bandwidth-only numbers of the fresh dataset; nothing else is computed."""
    out = OUT / "fresh"
    out.mkdir(parents=True, exist_ok=True)
    z = zipfile.ZipFile(ZIP)
    names = [n for n in z.namelist() if not n.startswith("__MACOSX") and not n.endswith("/")]
    ext = Counter(Path(n).suffix.lower() for n in names)
    dirs = Counter(str(Path(n).parent) for n in names)
    csvs = sorted(n for n in names if n.lower().endswith(".csv"))
    head = z.read(csvs[0]).decode("utf-8", "ignore").splitlines()[:4] if csvs else []
    recs: list[dict[str, Any]] = []
    for n in csvs:
        pieces = _parse_5g_csv(z.read(n).decode("utf-8", "ignore"), RTT_MS)
        bw = np.asarray([s.bandwidth_kbps for p in pieces for s in p]) if pieces else np.zeros(0)
        recs.append({"file": n, "pieces": len(pieces), "piece_lengths": [len(p) for p in pieces],
                     "seconds": int(bw.size),
                     "median_kbps": float(np.median(bw)) if bw.size else 0.0,
                     "outage_share": float(np.mean(bw < 300.0)) if bw.size else 0.0,
                     "cov": float(np.std(bw) / max(np.mean(bw), 1e-9)) if bw.size else 0.0})
    info = {"zip": str(ZIP.relative_to(REPO)), "sha256": sha256(ZIP), "files": len(names),
            "extensions": dict(ext), "dirs": dict(dirs), "csv_head": head, "recordings": recs}
    (out / "inspect.json").write_text(json.dumps(info, indent=1))
    lines = ["# Fresh dataset inspection (no controller has run on it)\n",
             f"zip: {info['zip']}, sha256 {info['sha256']}, {len(names)} files\n",
             "## Extensions\n", *[f"* {k or '(none)'}: {v}" for k, v in ext.items()],
             "\n## Directories\n", *[f"* {k}: {v}" for k, v in sorted(dirs.items())],
             "\n## First CSV header\n", "```", *head, "```",
             "\n## Recordings (bandwidth only)\n",
             "| file | pieces | seconds | median kbit/s | outage share | CoV |", "|---|---|---|---|---|---|"]
    for r in recs:
        lines.append(f"| {r['file']} | {r['pieces']} | {r['seconds']} | {r['median_kbps']:.0f} | "
                     f"{r['outage_share']:.3f} | {r['cov']:.2f} |")
    (out / "inspect.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:40]), flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "inspect":
        cmd_inspect()
    else:
        sys.exit(f"unknown command {cmd}")
