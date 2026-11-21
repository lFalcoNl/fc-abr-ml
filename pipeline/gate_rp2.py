#!/usr/bin/env python3
"""RP2 gate: the single sealed real-player look of the frozen PREREG6 candidate h1 against TTP-MPC (PREREG_RP2.md).

    python pipeline/gate_rp2.py log                  # append the look to TEST_LOOKS.jsonl, commit and push it
    cd abr_v2 && python ../pipeline/gate_rp2.py run [--lanes 6]   # resumable: rerun the same command after a break

``run`` refuses unless:
- RP2.lock, PREREG7.lock and PREREG6.lock match (the controllers, comparator settings and harness are frozen);
- the candidate file is h1 unchanged;
- an rp2 look is logged in the COMMITTED TEST_LOOKS.jsonl and no RP2 result exists yet.

It builds the rp2 windows (Puffer 2023-08-01..07, the first N_WINDOWS in hash order, PREREG4's trace rule via
puffer6.build) and plays each one in the real player (realplayer/) with the ML (seed i mod 5 on window i) and
TTP-MPC, in a per-window random order. The rows are appended to pipeline/rp2_runs/rows.jsonl as they finish, so an
interrupted run continues where it stopped (completed windows are never replayed). When every window is played,
it scores claim_rp2 (bootstrap seed 9800, confirm seed 9801) and writes result.json and the TEST_LOOKS result row.
"""
from __future__ import annotations

import argparse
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
KIND = "rp2"
FIRST_DAY = dt.date(2023, 9, 1)
N_WINDOWS = 900
SEEDS = (9800, 9801)
ORDER_SEED = 9802
H1_SHA256 = "d6d5cb102fdf5464f4bee729769e4522f352e0cbbadccaac49c76e694f1867d0"
OUT = PIPE / "rp2_runs"


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _committed_looks() -> list[dict[str, Any]]:
    out = subprocess.run(["git", "-C", str(REPO), "show", "HEAD:pipeline/TEST_LOOKS.jsonl"], capture_output=True,
                         text=True, check=True).stdout
    return [e for e in (json.loads(x) for x in out.splitlines() if x.strip()) if e.get("prereg") == "RP2"]


def check_looks(looks: list[dict[str, Any]], h: str) -> None:
    """Raise SystemExit unless one logged rp2 look exists for the candidate hash ``h`` and no result yet."""
    if h != H1_SHA256:
        raise SystemExit("the candidate file is not PREREG6's frozen h1: refusing")
    if not any(e["event"] == "logged" and e["kind"] == KIND and e["candidate_file_sha256"] == h for e in looks):
        raise SystemExit("no committed rp2 look logged for h1: refusing")
    if any(e["event"] == "result" for e in looks):
        raise SystemExit("an RP2 result already exists: one run only")


def cmd_log() -> None:
    h = _sha(PIPE / "candidates6" / "h1.json")
    with LOOKS.open("a") as fh:
        fh.write(json.dumps({"prereg": "RP2", "event": "logged", "kind": KIND, "candidate": "h1",
                             "candidate_file_sha256": h, "rp2_lock_sha256": _sha(PIPE / "RP2.lock"),
                             "utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}) + "\n")
    print("logged the rp2 look; commit and push pipeline/TEST_LOOKS.jsonl before running it")


def claim_rows(rows: list[dict[str, Any]], source: str) -> list[dict[str, Any]]:
    """claim6 rows from the real (or simulated) metrics: the ML slot as ml_s0, TTP-MPC as ttp_mpc."""
    return [{"name": r["name"], "m": {"ml_s0": r[source]["ml"], "ttp_mpc": r[source]["ttp_mpc"]}} for r in rows]


def cmd_run(lanes: int) -> None:
    sys.path.insert(0, str(PIPE))
    sys.path.insert(0, str(REPO / "abr_v2" / "src"))
    sys.path.insert(0, str(REPO / "realplayer"))
    import puffer6
    from claim_rp2 import claim_rp2
    from gate6 import verify_candidate6
    from play import play
    from puffer4 import CACHE
    for lock in ("lock6.py", "lock7.py", "lock_rp1.py", "lock_rp2.py"):
        if subprocess.run([sys.executable, str(PIPE / lock), "check"]).returncode != 0:
            raise SystemExit(f"{lock} check failed: refusing")
    p = PIPE / "candidates6" / "h1.json"
    cand, h = json.loads(p.read_text()), _sha(p)
    check_looks(_committed_looks(), h)
    verify_candidate6(cand)
    puffer6.FIRST_DAY[KIND], puffer6.KEEP6[KIND] = FIRST_DAY, N_WINDOWS     # register the split at run time
    puffer6.SEALED_OK = True                                                # after every check
    if not (CACHE / f"windows6_{KIND}.npz").exists():
        puffer6.build(KIND)
    wins = puffer6.load(KIND)
    rows = play(wins, {"ml": lambda i: f"ml_s{i % 5}", "ttp_mpc": "ttp_mpc"}, lanes, OUT / "rows.jsonl", ORDER_SEED)
    res = {s: claim_rp2(claim_rows(rows, "real"), seed=s) for s in SEEDS}
    main, conf = res[SEEDS[0]], res[SEEDS[1]]
    sim = claim_rp2(claim_rows(rows, "sim"), seed=SEEDS[0])
    (OUT / "result.json").write_text(json.dumps({"kind": KIND, "candidate": "h1", "n_windows": len(rows), "claim": main,
                                                 "confirm_PASS": conf["PASS"], "same_windows_simulated": sim}, indent=1))
    with LOOKS.open("a") as fh:
        fh.write(json.dumps({"prereg": "RP2", "event": "result", "kind": KIND, "candidate": "h1",
                             "candidate_file_sha256": h, "PASS": bool(main["PASS"]), "confirm_PASS": bool(conf["PASS"]),
                             "secondary_PASS": bool(main["secondary"]["PASS"]), "n_windows": len(rows),
                             "utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}) + "\n")
    print(json.dumps({"PASS": main["PASS"], "confirm_PASS": conf["PASS"], "secondary_PASS": main["secondary"]["PASS"]}))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["log", "run"])
    ap.add_argument("--lanes", type=int, default=6)
    a = ap.parse_args()
    cmd_log() if a.cmd == "log" else cmd_run(a.lanes)


if __name__ == "__main__":
    main()
