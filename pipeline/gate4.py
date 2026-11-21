#!/usr/bin/env python3
"""PREREG4 section 7 dev gate and section 8 sealed test.

    python pipeline/gate4.py log <dev-confirm|test> <candidate tag>   # append the look to TEST_LOOKS.jsonl
    (commit and push TEST_LOOKS.jsonl)
    cd abr_v2 && python ../pipeline/gate4.py run <dev-confirm|test> <candidate tag>

``run`` refuses unless: PREREG4.lock matches; the look is logged in the COMMITTED TEST_LOOKS.jsonl (HEAD) for
this candidate file hash; at most 3 dev-confirm looks exist; for the test, a dev-confirm PASS result for the
same candidate exists and no PREREG4 test result exists yet. The comparator set and the baseline parameters are
the frozen ones of the confirmatory dev-select run (p4_runs/p0ab). Physics v4 with abandonment rule A1.
dev-confirm = PREREG4 dev positions 1500..2999; test = the first 3000 test windows (built here, only here).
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
MAX_DEV_CONFIRM = 3
SEEDS = {"dev-confirm": (3000, 3001), "test": (4000, 4001)}


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _entries(text: str) -> list[dict[str, Any]]:
    return [json.loads(x) for x in text.splitlines() if x.strip()]


def _committed_looks() -> list[dict[str, Any]]:
    out = subprocess.run(["git", "-C", str(REPO), "show", "HEAD:pipeline/TEST_LOOKS.jsonl"], capture_output=True,
                         text=True, check=True).stdout
    return [e for e in _entries(out) if e.get("prereg") == "PREREG4"]


def _cand(tag: str) -> tuple[dict[str, Any], str]:
    p = PIPE / "candidates4" / f"{tag}.json"
    return json.loads(p.read_text()), _sha(p)


def cmd_log(kind: str, tag: str) -> None:
    _, h = _cand(tag)
    lock = _sha(PIPE / "PREREG4.lock")
    with LOOKS.open("a") as fh:
        fh.write(json.dumps({"prereg": "PREREG4", "event": "logged", "kind": kind, "candidate": tag,
                             "candidate_file_sha256": h, "prereg4_lock_sha256": lock,
                             "utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}) + "\n")
    print(f"logged {kind} look for {tag}; commit and push pipeline/TEST_LOOKS.jsonl before running it")


def _check(kind: str, tag: str, h: str) -> None:
    if subprocess.run([sys.executable, str(PIPE / "lock4.py"), "check"]).returncode != 0:
        raise SystemExit("PREREG4.lock mismatch: refusing")
    looks = _committed_looks()
    logged = [e for e in looks if e["event"] == "logged" and e["kind"] == kind and e["candidate_file_sha256"] == h]
    done = [e for e in looks if e["event"] == "result" and e["kind"] == kind and e["candidate_file_sha256"] == h]
    if not logged or len(done) >= len(logged):
        raise SystemExit(f"no unused committed '{kind}' look logged for this candidate: refusing")
    if kind == "dev-confirm" and len([e for e in looks if e["event"] == "logged" and e["kind"] == kind]) > MAX_DEV_CONFIRM:
        raise SystemExit("more than 3 dev-confirm looks logged: refusing")
    if kind == "test":
        if not any(e["event"] == "result" and e["kind"] == "dev-confirm" and e["candidate_file_sha256"] == h
                   and e["PASS"] for e in looks):
            raise SystemExit("no dev-confirm PASS for this candidate: the test is not unlocked")
        if any(e["event"] == "result" and e["kind"] == "test" for e in looks):
            raise SystemExit("a PREREG4 test result already exists: one test run only")


def cmd_run(kind: str, tag: str) -> None:
    sys.path.insert(0, str(PIPE))
    sys.path.insert(0, str(REPO / "abr_v2" / "src"))
    import puffer4
    from ml4 import verify_candidate4
    from p4 import OUT, claim, load_rows, primary_comparator, run, summary
    cand, h = _cand(tag)
    _check(kind, tag, h)
    verify_candidate4(cand)
    frozen = json.loads((OUT / "p0ab" / "baselines.json").read_text())
    comp = primary_comparator(frozen["comparator"]["pooled_qoe_lin"])        # Amendment P4-1
    near, params = comp["near_best"], frozen["params"]
    scored = sorted(set(comp["primary"]) | set(comp["added_back"]))
    if kind == "dev-confirm":
        wins = puffer4.load("dev", puffer4.DEV_CONFIRM)
    else:
        if not (puffer4.CACHE / "windows4_test.npz").exists():
            puffer4.build("test")
        wins = puffer4.load("test")
    out = OUT / f"{kind}_{tag}"
    run(wins, {"kind": "roster", "params": params, "names": scored}, out / "baselines.jsonl", True)
    run(wins, {"kind": "ml", "candidate": cand}, out / "ml.jsonl", True)
    rows = load_rows([out / "baselines.jsonl", out / "ml.jsonl"])
    res = {s: claim(rows, near, seed=s) for s in SEEDS[kind]}
    main_seed = SEEDS[kind][0]
    ml_keys = [f"ml_s{i}" for i in range(5)]
    result = {"kind": kind, "candidate": tag, "n_windows": len(rows), "frozen_comparator": comp,
              "claim": res[main_seed], "confirm_bootstrap_seed": {"seed": SEEDS[kind][1], "PASS": res[SEEDS[kind][1]]["PASS"]},
              "summary": summary(rows, [*scored, *ml_keys])}
    (out / "result.json").write_text(json.dumps(result, indent=1))
    with LOOKS.open("a") as fh:
        fh.write(json.dumps({"prereg": "PREREG4", "event": "result", "kind": kind, "candidate": tag,
                             "candidate_file_sha256": h, "PASS": bool(res[main_seed]["PASS"]),
                             "confirm_PASS": bool(res[SEEDS[kind][1]]["PASS"]), "n_windows": len(rows),
                             "utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}) + "\n")
    print(json.dumps({"PASS": res[main_seed]["PASS"], "confirm_PASS": res[SEEDS[kind][1]]["PASS"]}))


def main() -> None:
    if len(sys.argv) == 4 and sys.argv[1] in ("log", "run") and sys.argv[2] in ("dev-confirm", "test"):
        (cmd_log if sys.argv[1] == "log" else cmd_run)(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
