#!/usr/bin/env python3
"""PREREG5 gates: one look at dev-confirm-5 per candidate (at most 2 candidates), then the single sealed test-5.

    python pipeline/gate5.py log <dev-confirm5|test5> <candidate tag>   # append the look to TEST_LOOKS.jsonl
    (commit and push TEST_LOOKS.jsonl)
    cd abr_v2 && python ../pipeline/gate5.py run <dev-confirm5|test5> <candidate tag>

``run`` refuses unless PREREG5.lock matches; the look is logged in the COMMITTED TEST_LOOKS.jsonl (HEAD) for this
candidate file's hash; at most 2 dev-confirm5 looks are logged; for test5, a dev-confirm5 PASS result for the same
candidate exists, and no PREREG5 test result exists yet. It is the only code that builds dev5/test5 windows
(puffer5.build). Comparators and their settings are the frozen ones of ml5.py tune_comparators. Physics v4 plus the
abandonment rule A1. The claim is claim5 for the candidate's qoe_mode, for the 5-seed mean and each seed alone.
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
MAX_DEV_CONFIRM = 2
SEEDS = {"dev-confirm5": (5000, 5001), "test5": (6000, 6001)}
SPLIT = {"dev-confirm5": "dev5", "test5": "test5"}


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _committed_looks() -> list[dict[str, Any]]:
    out = subprocess.run(["git", "-C", str(REPO), "show", "HEAD:pipeline/TEST_LOOKS.jsonl"], capture_output=True,
                         text=True, check=True).stdout
    return [e for e in (json.loads(x) for x in out.splitlines() if x.strip()) if e.get("prereg") == "PREREG5"]


def _cand(tag: str) -> tuple[dict[str, Any], str]:
    p = PIPE / "candidates5" / f"{tag}.json"
    return json.loads(p.read_text()), _sha(p)


def cmd_log(kind: str, tag: str) -> None:
    _, h = _cand(tag)
    with LOOKS.open("a") as fh:
        fh.write(json.dumps({"prereg": "PREREG5", "event": "logged", "kind": kind, "candidate": tag,
                             "candidate_file_sha256": h, "prereg5_lock_sha256": _sha(PIPE / "PREREG5.lock"),
                             "utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}) + "\n")
    print(f"logged {kind} look for {tag}; commit and push pipeline/TEST_LOOKS.jsonl before running it")


def check_looks(looks: list[dict[str, Any]], kind: str, h: str) -> None:
    """Raise SystemExit unless the committed ledger allows one more run of ``kind`` for the candidate file hash ``h``."""
    logged = [e for e in looks if e["event"] == "logged" and e["kind"] == kind and e["candidate_file_sha256"] == h]
    done = [e for e in looks if e["event"] == "result" and e["kind"] == kind and e["candidate_file_sha256"] == h]
    if not logged or len(done) >= len(logged):
        raise SystemExit(f"no unused committed '{kind}' look logged for this candidate: refusing")
    if kind == "dev-confirm5" and len({e["candidate_file_sha256"] for e in looks if e["event"] == "logged"
                                       and e["kind"] == kind}) > MAX_DEV_CONFIRM:
        raise SystemExit(f"more than {MAX_DEV_CONFIRM} candidates logged for dev-confirm5: refusing")
    if kind == "test5":
        if not any(e["event"] == "result" and e["kind"] == "dev-confirm5" and e["candidate_file_sha256"] == h and e["PASS"]
                   for e in looks):
            raise SystemExit("no dev-confirm5 PASS for this candidate: the test is not unlocked")
        if any(e["event"] == "result" and e["kind"] == "test5" for e in looks):
            raise SystemExit("a PREREG5 test result already exists: one test run only")


def cmd_run(kind: str, tag: str) -> None:
    sys.path.insert(0, str(PIPE))
    sys.path.insert(0, str(REPO / "abr_v2" / "src"))
    import puffer5
    from claim5 import claim5
    from ml5 import COMPARATORS, FROZEN, N_SEEDS, run, seed_spec, verify_candidate5
    from puffer4 import CACHE
    cand, h = _cand(tag)
    if subprocess.run([sys.executable, str(PIPE / "lock5.py"), "check"]).returncode != 0:
        raise SystemExit("PREREG5.lock mismatch: refusing")
    check_looks(_committed_looks(), kind, h)
    verify_candidate5(cand)
    split = SPLIT[kind]
    if not (CACHE / f"windows5_{split}.npz").exists():
        puffer5.build(split)
    wins = puffer5.load(split)
    frozen = json.loads(FROZEN.read_text())
    pols: dict[str, Any] = {b: "baseline" for b in COMPARATORS}
    pols.update({f"ml_s{i}": seed_spec(cand, i) for i in range(N_SEEDS)})
    out = REPO / "pipeline" / "p4_runs" / "p5" / f"{kind}_{tag}"
    rows = run(wins, {"params": frozen["params"], "policies": pols}, out / "rows.jsonl")
    res = {s: claim5(rows, list(COMPARATORS), cand["qoe_mode"], seed=s) for s in SEEDS[kind]}
    main_seed, conf_seed = SEEDS[kind]
    (out / "result.json").write_text(json.dumps({"kind": kind, "candidate": tag, "n_windows": len(rows),
                                                 "claim": res[main_seed], "confirm_PASS": res[conf_seed]["PASS"]}, indent=1))
    with LOOKS.open("a") as fh:
        fh.write(json.dumps({"prereg": "PREREG5", "event": "result", "kind": kind, "candidate": tag, "candidate_file_sha256": h,
                             "PASS": bool(res[main_seed]["PASS"]), "PASS_mean_only": bool(res[main_seed]["PASS_mean_only"]),
                             "confirm_PASS": bool(res[conf_seed]["PASS"]), "n_windows": len(rows),
                             "utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}) + "\n")
    print(json.dumps({"PASS": res[main_seed]["PASS"], "confirm_PASS": res[conf_seed]["PASS"]}))


def main() -> None:
    if len(sys.argv) == 4 and sys.argv[1] in ("log", "run") and sys.argv[2] in SEEDS:
        (cmd_log if sys.argv[1] == "log" else cmd_run)(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
