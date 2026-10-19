#!/usr/bin/env python3
"""PREREG7 gate: the single sealed replication look of the frozen PREREG6 candidate h1.

    python pipeline/gate7.py log test7 h1                # append the look to TEST_LOOKS.jsonl, commit and push it
    cd abr_v2 && python ../pipeline/gate7.py run test7 h1

``run`` refuses unless:
- PREREG7.lock and PREREG6.lock match;
- the candidate file is h1 unchanged (its sha256 is the one PREREG6's looks used);
- a test7 look is logged in the COMMITTED TEST_LOOKS.jsonl and no PREREG7 result exists yet.

It builds the test7 windows (2023-03-01..07, the first 3000 in hash order, PREREG4's trace rule via puffer6.build)
and scores h1 and the four comparators at their frozen settings with the PREREG6 code path (ml6.play). The claim
is claim7 (PREREG7.md section 3): bootstrap seed 9500, confirm seed 9501.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

PIPE = Path(__file__).resolve().parent
REPO = PIPE.parent
LOOKS = PIPE / "TEST_LOOKS.jsonl"
KIND = "test7"
FIRST_DAY = dt.date(2023, 3, 1)
N_WINDOWS = 3000
SEEDS = (9500, 9501)
H1_SHA256 = "d6d5cb102fdf5464f4bee729769e4522f352e0cbbadccaac49c76e694f1867d0"


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _committed_looks() -> list[dict[str, Any]]:
    out = subprocess.run(["git", "-C", str(REPO), "show", "HEAD:pipeline/TEST_LOOKS.jsonl"], capture_output=True,
                         text=True, check=True).stdout
    return [e for e in (json.loads(x) for x in out.splitlines() if x.strip()) if e.get("prereg") == "PREREG7"]


def check_looks(looks: list[dict[str, Any]], h: str) -> None:
    """Raise SystemExit unless one logged, unused test7 look exists for the candidate hash ``h``."""
    if h != H1_SHA256:
        raise SystemExit("the candidate file is not PREREG6's frozen h1: refusing")
    if not any(e["event"] == "logged" and e["kind"] == KIND and e["candidate_file_sha256"] == h for e in looks):
        raise SystemExit("no committed test7 look logged for h1: refusing")
    if any(e["event"] == "result" for e in looks):
        raise SystemExit("a PREREG7 result already exists: one run only")


def cmd_log(tag: str) -> None:
    h = _sha(PIPE / "candidates6" / f"{tag}.json")
    with LOOKS.open("a") as fh:
        fh.write(json.dumps({"prereg": "PREREG7", "event": "logged", "kind": KIND, "candidate": tag,
                             "candidate_file_sha256": h, "prereg7_lock_sha256": _sha(PIPE / "PREREG7.lock"),
                             "utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}) + "\n")
    print("logged test7 look; commit and push pipeline/TEST_LOOKS.jsonl before running it")


def cmd_run(tag: str) -> None:
    sys.path.insert(0, str(PIPE))
    sys.path.insert(0, str(REPO / "abr_v2" / "src"))
    import ml6
    import puffer6
    from claim7 import claim7
    from gate6 import verify_candidate6
    from puffer4 import CACHE
    for lock in ("lock6.py", "lock7.py"):
        if subprocess.run([sys.executable, str(PIPE / lock), "check"]).returncode != 0:
            raise SystemExit(f"{lock} check failed: refusing")
    p = PIPE / "candidates6" / f"{tag}.json"
    cand, h = json.loads(p.read_text()), _sha(p)
    check_looks(_committed_looks(), h)
    verify_candidate6(cand)
    puffer6.FIRST_DAY[KIND], puffer6.KEEP6[KIND] = FIRST_DAY, N_WINDOWS     # register the split at run time
    puffer6.SEALED_OK = True                                                # after every check
    if not (CACHE / f"windows6_{KIND}.npz").exists():
        puffer6.build(KIND)
    n = len(puffer6.load(KIND))
    pols: dict[str, Any] = {c: "comparator" for c in cand["comparators"]}
    pols.update({f"ml_s{i}": {"net_path": s["net"], **cand["settings"], "ttp_net": s["ttp_net"]}
                 for i, s in enumerate(cand["seeds"])})
    out = PIPE / "p7_runs" / f"{KIND}_{tag}"
    rows = ml6.play(KIND, list(range(n)), pols, out / "rows.jsonl")
    res = {s: claim7(rows, seed=s) for s in SEEDS}
    main, conf = res[SEEDS[0]], res[SEEDS[1]]
    (out / "result.json").write_text(json.dumps({"kind": KIND, "candidate": tag, "n_windows": len(rows), "claim": main,
                                                 "confirm_PASS": conf["PASS"]}, indent=1))
    with LOOKS.open("a") as fh:
        fh.write(json.dumps({"prereg": "PREREG7", "event": "result", "kind": KIND, "candidate": tag,
                             "candidate_file_sha256": h, "PASS": bool(main["PASS"]),
                             "PASS_mean_only": bool(main["PASS_mean_only"]), "confirm_PASS": bool(conf["PASS"]),
                             "secondary_PASS": bool(main["secondary"]["PASS"]), "n_windows": len(rows),
                             "utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}) + "\n")
    print(json.dumps({"PASS": main["PASS"], "confirm_PASS": conf["PASS"], "secondary_PASS": main["secondary"]["PASS"]}))


def main() -> None:
    if len(sys.argv) == 4 and sys.argv[1] in ("log", "run") and sys.argv[2] == KIND:
        (cmd_log if sys.argv[1] == "log" else cmd_run)(sys.argv[3])
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
