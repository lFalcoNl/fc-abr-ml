#!/usr/bin/env python3
"""PREREG6 gates: one dev-confirm-6 look per candidate (at most 2 candidates), then the single sealed test-6.

    python pipeline/gate6.py log <confirm6|test6> <candidate tag>     # append the look to TEST_LOOKS.jsonl
    (commit and push TEST_LOOKS.jsonl)
    cd abr_v2 && python ../pipeline/gate6.py run <confirm6|test6> <candidate tag>

``run`` refuses unless:
- PREREG6.lock matches;
- the look is logged in the COMMITTED TEST_LOOKS.jsonl (HEAD) for this candidate file's hash;
- at most 2 candidates are logged for confirm6;
- for test6, a confirm6 PASS of the same candidate exists and no PREREG6 test6 result exists yet.

This is the only code that builds the confirm6 and test6 windows (puffer6.build). Comparators run at the settings
frozen on dev-select-6 (p6_runs/comparators6.json). The claim is claim6.PREREG6_SPEC (PREREG6.md section 3), for
the 5-seed mean and each seed alone.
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
MAX_CONFIRM = 2
SEEDS = {"confirm6": (8000, 8001), "test6": (9000, 9001)}
N_SEEDS = 5


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _committed_looks() -> list[dict[str, Any]]:
    out = subprocess.run(["git", "-C", str(REPO), "show", "HEAD:pipeline/TEST_LOOKS.jsonl"], capture_output=True,
                         text=True, check=True).stdout
    return [e for e in (json.loads(x) for x in out.splitlines() if x.strip()) if e.get("prereg") == "PREREG6"]


def _cand(tag: str) -> tuple[dict[str, Any], str]:
    p = PIPE / "candidates6" / f"{tag}.json"
    return json.loads(p.read_text()), _sha(p)


def verify_candidate6(cand: dict[str, Any]) -> None:
    """Five seeds, each checkpoint matching its declared sha256."""
    if len(cand["seeds"]) != N_SEEDS:
        raise SystemExit(f"candidate has {len(cand['seeds'])} seeds, expected {N_SEEDS}")
    for s in cand["seeds"]:
        for key, sha in (("net", "sha256"), ("ttp_net", "ttp_sha256")):
            if key in s and _sha(REPO / s[key]) != s[sha]:
                raise SystemExit(f"checkpoint {s[key]} does not match its declared sha256")


def cmd_log(kind: str, tag: str) -> None:
    _, h = _cand(tag)
    with LOOKS.open("a") as fh:
        fh.write(json.dumps({"prereg": "PREREG6", "event": "logged", "kind": kind, "candidate": tag,
                             "candidate_file_sha256": h, "prereg6_lock_sha256": _sha(PIPE / "PREREG6.lock"),
                             "utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}) + "\n")
    print(f"logged {kind} look for {tag}; commit and push pipeline/TEST_LOOKS.jsonl before running it")


def check_looks(looks: list[dict[str, Any]], kind: str, h: str) -> None:
    """Raise SystemExit unless the committed ledger allows one more run of ``kind`` for the candidate hash ``h``."""
    logged = [e for e in looks if e["event"] == "logged" and e["kind"] == kind and e["candidate_file_sha256"] == h]
    done = [e for e in looks if e["event"] == "result" and e["kind"] == kind and e["candidate_file_sha256"] == h]
    if not logged or len(done) >= len(logged):
        raise SystemExit(f"no unused committed '{kind}' look logged for this candidate: refusing")
    if kind == "confirm6" and len({e["candidate_file_sha256"] for e in looks if e["event"] == "logged"
                                   and e["kind"] == kind}) > MAX_CONFIRM:
        raise SystemExit(f"more than {MAX_CONFIRM} candidates logged for confirm6: refusing")
    if kind == "test6":
        if not any(e["event"] == "result" and e["kind"] == "confirm6" and e["candidate_file_sha256"] == h and e["PASS"]
                   for e in looks):
            raise SystemExit("no confirm6 PASS for this candidate: the test is not unlocked")
        if any(e["event"] == "result" and e["kind"] == "test6" for e in looks):
            raise SystemExit("a PREREG6 test result already exists: one test run only")


def cmd_run(kind: str, tag: str) -> None:
    sys.path.insert(0, str(PIPE))
    sys.path.insert(0, str(REPO / "abr_v2" / "src"))
    import ml6
    import puffer6
    from claim6 import PREREG6_SPEC, claim6
    from puffer4 import CACHE
    cand, h = _cand(tag)
    if subprocess.run([sys.executable, str(PIPE / "lock6.py"), "check"]).returncode != 0:
        raise SystemExit("PREREG6.lock mismatch: refusing")
    check_looks(_committed_looks(), kind, h)
    verify_candidate6(cand)
    puffer6.SEALED_OK = True                     # after every check; forked scoring workers inherit it
    if not (CACHE / f"windows6_{kind}.npz").exists():
        puffer6.build(kind)
    n = len(puffer6.load(kind))
    comps = list(cand["comparators"])
    if comps != list(PREREG6_SPEC):
        raise SystemExit(f"candidate comparators {comps} differ from the registered {list(PREREG6_SPEC)}")
    pols: dict[str, Any] = {c: "comparator" for c in comps}
    pols.update({f"ml_s{i}": {"net_path": s["net"], **cand["settings"], **({"ttp_net": s["ttp_net"]} if "ttp_net" in s else {})}
                 for i, s in enumerate(cand["seeds"])})
    out = PIPE / "p6_runs" / f"{kind}_{tag}"
    rows = ml6.play(kind, list(range(n)), pols, out / "rows.jsonl")
    res = {s: claim6(rows, PREREG6_SPEC, seed=s) for s in SEEDS[kind]}
    main_seed, conf_seed = SEEDS[kind]
    (out / "result.json").write_text(json.dumps({"kind": kind, "candidate": tag, "n_windows": len(rows),
                                                 "claim": res[main_seed], "confirm_PASS": res[conf_seed]["PASS"]}, indent=1))
    with LOOKS.open("a") as fh:
        fh.write(json.dumps({"prereg": "PREREG6", "event": "result", "kind": kind, "candidate": tag, "candidate_file_sha256": h,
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
