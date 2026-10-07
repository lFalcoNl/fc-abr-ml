"""RC-ABR v4: a new unseen test dataset and a session-level stall limit.

The v3 test (evidence/real10/v3/VERDICTS.md) used the last unseen dataset we had. v4 develops on every
recording scored so far and is tested once on a public dataset that no version has touched.

Stages (run in CI, real10.yml):

* ``probe``: record the public metadata (title, licence, file list) of candidate datasets. Downloads no
  measurement data. Output: evidence/real10/v4/probe/<name>.json.

    PYTHONPATH=src python scripts_real10_v4.py probe
"""

from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "evidence" / "real10" / "v4"

# candidate datasets never used by v1 to v3 (Mendeley Data records of the Sunway, Malaysia measurements)
CANDIDATES = {
    "mendeley_8vvn3k3hmz": "8vvn3k3hmz",   # Multi-Operator Dataset for Throughput Prediction Across Diverse Mobility Modes
    "mendeley_dx5xyyfz2y": "dx5xyyfz2y",   # An Urban Multi-Operator QoE-Aware Dataset for Cellular Networks
}


def _get(url: str) -> Any:
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "fc-abr-research"})
    with urllib.request.urlopen(req, timeout=60) as r:
        body = r.read().decode("utf-8", "replace")
    try:
        return json.loads(body)
    except json.JSONDecodeError:
        return {"non_json": body[:4000]}


def cmd_probe() -> None:
    """Metadata only: what each candidate holds and under which licence."""
    out = OUT / "probe"
    out.mkdir(parents=True, exist_ok=True)
    for name, ds in CANDIDATES.items():
        rec: dict[str, Any] = {}
        for key, url in (("dataset", f"https://data.mendeley.com/public-api/datasets/{ds}"),
                         ("files", f"https://data.mendeley.com/public-api/datasets/{ds}/files?folder_id=root"),
                         ("folders", f"https://data.mendeley.com/public-api/datasets/{ds}/folders")):
            try:
                rec[key] = _get(url)
            except Exception as e:  # noqa: BLE001 - record any failure as data
                rec[key] = {"error": repr(e)}
        (out / f"{name}.json").write_text(json.dumps(rec, indent=1))
        print(name, json.dumps(rec)[:3000], flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "probe":
        cmd_probe()
    else:
        sys.exit(f"unknown command {cmd}")
