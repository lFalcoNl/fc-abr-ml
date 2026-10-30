#!/usr/bin/env python3
"""PREREG_S11 gate: the pre-registered simulator test of r11c, the candidate RP10 passed in the real browser.

    python pipeline/gate_s11.py log                          # log the look; commit and push TEST_LOOKS.jsonl
    cd abr_v2 && python ../pipeline/gate_s11.py dry          # the same code on RP9's week (development), 40 windows
    cd abr_v2 && python ../pipeline/gate_s11.py run          # the one sealed look

``run`` refuses unless every lock (S11.lock and the earlier ones) matches, the look is logged for the candidate
(p11_specs/cand_r11c.json, by sha256) in the COMMITTED TEST_LOOKS.jsonl, and no S11 result exists. It builds the drawn
week (draw_s11.py: PREREG4's trace rule via puffer6, the first WINDOWS windows in hash order), plays r11c's five
seeds and the six comparators in the simulator under physics v5 (fill 0.5; the comparators with rule A1), exactly as
r11.py and r10.py do on development data, and scores Part B's full target (ml8.target: 288 tests, one-sided
recording-clustered paired bootstrap, 10,000 resamples, alpha 0.05; bootstrap seed 11050 decides, 11051 is reported).
Rows are not inspected before the score; the score is recorded and committed at once.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path
from typing import Any

PIPE = Path(__file__).resolve().parent
REPO = PIPE.parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(REPO / "abr_v2" / "src"))
LOOKS_FILE = PIPE / "TEST_LOOKS.jsonl"
CANDIDATE = PIPE / "p11_specs" / "cand_r11c.json"
DRAW = PIPE / "p11_runs" / "draw_s11.json"
OUT = PIPE / "p11_runs" / "sealed_s11"
KIND, PREREG = "s11", "PREREG_S11"
WINDOWS = 3000
SEEDS = (11050, 11051)
FILL = 0.5
LOCKS = ("lock6.py", "lock7.py", "lock8.py", "lock8d.py", "lock9.py", "lock_rp9.py", "lock_rp10.py", "lock_s11.py")
SESSION = "https://claude.ai/code/session_01N7LgNujEPt2h6HbLCt3xfW"


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def ml_specs() -> dict[str, Any]:
    """r11c's five seeds, from the candidate file (r10b's planner, nets and prices; the rule learned11)."""
    import r11
    a = json.loads(CANDIDATE.read_text())["abandon11"]
    guard = math.inf if a["guard_s"] == "inf" else float(a["guard_s"])
    if a["margin_s"] != 0.0:
        raise SystemExit("r11.ml_specs fixes margin_s at 0")
    return r11.ml_specs(guard, float(a["min_k"]), float(a["thr_scale"]), float(a["fill"]), float(a["steady_min_k"]),
                        int(a["persist"]))


def _committed_looks() -> list[dict[str, Any]]:
    out = subprocess.run(["git", "-C", str(REPO), "show", "HEAD:pipeline/TEST_LOOKS.jsonl"], capture_output=True,
                         text=True, check=True).stdout
    return [e for e in (json.loads(x) for x in out.splitlines() if x.strip()) if e.get("prereg") == PREREG]


def check_looks(looks: list[dict[str, Any]], h: str) -> None:
    if not any(e["event"] == "logged" and e["candidate_file_sha256"] == h for e in looks):
        raise SystemExit("no committed S11 look logged for this candidate: refusing")
    if any(e["event"] == "result" for e in looks):
        raise SystemExit("an S11 result already exists: one look only")


def score(split: str, n: int, out: Path) -> tuple[dict[str, Any], dict[str, Any], int, int]:
    """Play r11c and the comparators on ``split``'s first n windows and score the target (both bootstrap seeds)."""
    import ml8
    import r9
    import r10
    import r11
    import specs8
    r9.N_WIN[split] = n
    cand = r11.play(split, ml_specs(), out / "ml.jsonl", FILL)                  # r11's builder (rule learned11)
    comps = r10.play(split, list(range(n)), specs8.comparators(), out / "comps.jsonl", FILL)
    rows = [{"name": b["name"], "m": {**b["m"], **c["m"]}} for b, c in zip(comps, cand, strict=True)]
    if any(b["name"] != c["name"] for b, c in zip(comps, cand, strict=True)):
        raise SystemExit("the candidate's and the comparators' windows differ: refusing")
    t1, t2 = ml8.target(rows, SEEDS[0]), ml8.target(rows, SEEDS[1])
    p1, of = r9.count(t1)
    p2, _ = r9.count(t2)
    return t1, t2, p1, p2


def cmd_log() -> None:
    with LOOKS_FILE.open("a") as fh:
        fh.write(json.dumps({"prereg": PREREG, "event": "logged", "kind": KIND, "candidate": CANDIDATE.name,
                             "candidate_file_sha256": _sha(CANDIDATE), "lock_sha256": _sha(PIPE / "S11.lock"),
                             "week": json.loads(DRAW.read_text())[KIND], "windows": WINDOWS, "utc": _now()}) + "\n")
    print("logged the S11 look; commit and push pipeline/TEST_LOOKS.jsonl before running it")


def cmd_dry() -> None:
    """The run's code path on RP9's week (development data since R11-start), first 40 windows; nothing is recorded."""
    import r9  # noqa: F401  (r11 registers the rp9 split on import)
    import r11  # noqa: F401
    t1, _, p1, p2 = score("rp9", 40, PIPE / "p11_runs" / "s11_dry")
    import r9 as _r9
    print(json.dumps({"dry_rp9_40": True, "passed": p1, "of": _r9.count(t1)[1], "second_seed_passed": p2}))


def cmd_run() -> None:
    for lock in LOCKS:
        if subprocess.run([sys.executable, str(PIPE / lock), "check"]).returncode != 0:
            raise SystemExit(f"{lock} check failed: refusing")
    h = _sha(CANDIDATE)
    check_looks(_committed_looks(), h)
    import puffer6
    import r9
    import r11  # noqa: F401
    first = dt.date.fromisoformat(json.loads(DRAW.read_text())[KIND])
    puffer6.FIRST_DAY[KIND], puffer6.KEEP6[KIND] = first, WINDOWS            # after every check
    puffer6.SEALED_OK = True
    from puffer4 import CACHE
    if not (CACHE / f"windows6_{KIND}.npz").exists():
        puffer6.build(KIND)
    r9.SEALED[KIND], r9.N_WIN[KIND] = (first, WINDOWS), WINDOWS
    OUT.mkdir(parents=True, exist_ok=True)
    t1, t2, p1, p2 = score(KIND, WINDOWS, OUT)
    of = r9.count(t1)[1]
    (OUT / "look.json").write_text(json.dumps({"seed_11050": t1, "seed_11051": t2}, indent=1))
    res = {"prereg": PREREG, "event": "result", "kind": KIND, "final": True, "candidate": CANDIDATE.name,
           "candidate_file_sha256": h, "n_windows": WINDOWS, "PASS": p1 == of, "passed": p1, "of": of,
           "second_seed_PASS": p2 == of, "second_seed_passed": p2, "utc": _now()}
    with LOOKS_FILE.open("a") as fh:
        fh.write(json.dumps(res) + "\n")
    print(json.dumps(res), flush=True)
    body = (f"PREREG_S11 look ({WINDOWS} windows): {'PASS' if p1 == of else 'FAIL'}, {p1} of {of} tests\n\n"
            f"Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: {SESSION}")
    subprocess.run(["git", "-C", str(REPO), "add", "-f", str(LOOKS_FILE), str(OUT)], check=True)
    subprocess.run(["git", "-C", str(REPO), "commit", "-q", "-m", body], check=True)
    for _ in range(4):
        subprocess.run(["git", "-C", str(REPO), "pull", "-q", "--rebase", "origin", "main"])
        if subprocess.run(["git", "-C", str(REPO), "push", "-q", "origin", "HEAD:main"]).returncode == 0:
            return
    print("push failed; the result is committed locally", flush=True)


def main() -> None:
    cmd = sys.argv[1] if len(sys.argv) == 2 else ""
    {"log": cmd_log, "dry": cmd_dry, "run": cmd_run}.get(cmd, lambda: (_ for _ in ()).throw(SystemExit(__doc__)))()


if __name__ == "__main__":
    main()
