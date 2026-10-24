#!/usr/bin/env python3
"""RP9 gate: the single pre-registered real-player test of R10's candidate r10b (PREREG_RP9.md).

    python pipeline/gate_rp9.py log                 # append the look to TEST_LOOKS.jsonl; commit and push it
    cd abr_v2 && python ../pipeline/gate_rp9.py run [--lanes 8]

``run`` refuses unless every earlier lock and RP9.lock match, the RP9 look is logged for the candidate
(p10_specs/cand_r10b.json, by sha256) in the COMMITTED TEST_LOOKS.jsonl, and no RP9 final result exists. It builds the
drawn week (draw_rp9.py: PREREG4's trace rule via puffer6, WINDOWS windows in hash order), then plays the windows in
the real player (realplayer9/play.py: Chromium over mahimahi, one session per policy per window, the ML's seed
rotated by window, the comparators with rule A1; rows resumable after a crash, never inspected before a look) up to
each look of claim_rp9.LOOKS in turn. At each look it scores claim_rp9.look with bootstrap seed 9950 (the decision)
and 9951 (reported), appends the look to TEST_LOOKS.jsonl and stops at PASS, FUTILITY or the last look. A look
already in TEST_LOOKS.jsonl (a resumed run) is not scored again.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

PIPE = Path(__file__).resolve().parent
REPO = PIPE.parent
LOOKS_FILE = PIPE / "TEST_LOOKS.jsonl"
CANDIDATE = PIPE / "p10_specs" / "cand_r10b.json"
DRAW = PIPE / "p9_runs" / "draw_rp9.json"
KIND = "rp9"
WINDOWS = 3000
SEEDS = (9950, 9951)
ORDER_SEED = 9952
PREREG = "RP9"
LOCKS = ("lock6.py", "lock7.py", "lock8.py", "lock8d.py", "lock9.py", "lock_rp9.py")
OUT = PIPE / "p9_runs" / "sealed_rp9"


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def first_day() -> dt.date:
    return dt.date.fromisoformat(json.loads(DRAW.read_text())["rp9"])


def _committed_looks() -> list[dict[str, Any]]:
    out = subprocess.run(["git", "-C", str(REPO), "show", "HEAD:pipeline/TEST_LOOKS.jsonl"], capture_output=True,
                         text=True, check=True).stdout
    return [e for e in (json.loads(x) for x in out.splitlines() if x.strip()) if e.get("prereg") == PREREG]


def _local_looks() -> list[dict[str, Any]]:
    return [e for e in (json.loads(x) for x in LOOKS_FILE.read_text().splitlines() if x.strip())
            if e.get("prereg") == PREREG]


def _commit(msg: str) -> None:
    """Commit and push the look's record (TEST_LOOKS.jsonl, the look file, the rows) so a look is durable at once."""
    body = (f"{msg}\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
            "Claude-Session: https://claude.ai/code/session_01DahPgEQnBftzWe3ZVzQ8uT")
    subprocess.run(["git", "-C", str(REPO), "add", "-f", str(LOOKS_FILE), str(OUT)], check=True)
    subprocess.run(["git", "-C", str(REPO), "commit", "-q", "-m", body], check=True)
    branch = subprocess.run(["git", "-C", str(REPO), "branch", "--show-current"], capture_output=True, text=True,
                            check=True).stdout.strip()
    for wait in (0, 2, 4, 8, 16):
        time.sleep(wait)
        if subprocess.run(["git", "-C", str(REPO), "push", "-q", "-u", "origin", branch]).returncode == 0:
            return
    print("push failed after retries; the look is committed locally", flush=True)


def check_looks(looks: list[dict[str, Any]], h: str) -> None:
    """Raise SystemExit unless the RP9 look is logged for the candidate hash ``h`` and has no final result."""
    if not any(e["event"] == "logged" and e["kind"] == KIND and e["candidate_file_sha256"] == h for e in looks):
        raise SystemExit("no committed RP9 look logged for this candidate: refusing")
    if any(e["event"] == "result" and e["kind"] == KIND and e.get("final") for e in looks):
        raise SystemExit("an RP9 final result already exists: one run only")


def cmd_log() -> None:
    with LOOKS_FILE.open("a") as fh:
        fh.write(json.dumps({"prereg": PREREG, "event": "logged", "kind": KIND, "candidate": CANDIDATE.name,
                             "candidate_file_sha256": _sha(CANDIDATE), "lock_sha256": _sha(PIPE / "RP9.lock"),
                             "week": first_day().isoformat(), "utc": _now()}) + "\n")
    print("logged the RP9 look; commit and push pipeline/TEST_LOOKS.jsonl before running it")


def cmd_run(lanes: int) -> None:
    sys.path.insert(0, str(PIPE))
    sys.path.insert(0, str(REPO / "abr_v2" / "src"))
    sys.path.insert(0, str(REPO / "realplayer9"))
    for lock in LOCKS:
        if subprocess.run([sys.executable, str(PIPE / lock), "check"]).returncode != 0:
            raise SystemExit(f"{lock} check failed: refusing")
    h = _sha(CANDIDATE)
    check_looks(_committed_looks(), h)
    import claim_rp9
    import puffer6
    from control import COMPARATORS
    from play import play
    from puffer4 import CACHE
    puffer6.FIRST_DAY[KIND], puffer6.KEEP6[KIND] = first_day(), WINDOWS     # after every check
    puffer6.SEALED_OK = True
    if not (CACHE / f"windows6_{KIND}.npz").exists():
        puffer6.build(KIND)
    wins = puffer6.load(KIND, list(range(WINDOWS)))
    slots = {"ml": lambda i: f"r10b_s{i % 5}", **{c: c for c in COMPARATORS}}
    OUT.mkdir(parents=True, exist_ok=True)
    done_looks = {e["look"] for e in _local_looks() if e["event"] == "result" and e["kind"] == KIND}
    for k, n in enumerate(claim_rp9.LOOKS):
        rows = play(wins[:n], slots, lanes, OUT / "rows.jsonl", order_seed=ORDER_SEED)
        if k + 1 in done_looks:
            prior = next(e for e in _local_looks() if e["event"] == "result" and e.get("look") == k + 1)
            if prior["decision"] != "CONTINUE":
                return
            continue
        real = [{"name": r["name"], "m": r["real"]} for r in rows]
        res = {s: claim_rp9.look(real, k, s) for s in SEEDS}
        main, second = res[SEEDS[0]], res[SEEDS[1]]
        sim = claim_rp9.look([{"name": r["name"], "m": r["sim"]} for r in rows], k, SEEDS[0])
        (OUT / f"look{k + 1}.json").write_text(json.dumps({"real": main, "real_second_seed": second,
                                                           "sim_not_registered": sim}, indent=1))
        final = main["decision"] != "CONTINUE"
        with LOOKS_FILE.open("a") as fh:
            fh.write(json.dumps({"prereg": PREREG, "event": "result", "kind": KIND, "look": k + 1, "final": final,
                                 "candidate": CANDIDATE.name, "candidate_file_sha256": h, "n_windows": n,
                                 "decision": main["decision"], "PASS": main["decision"] == "PASS",
                                 "passed": main["passed"], "of": main["of"], "wrong_side": main["wrong_side"],
                                 "second_seed_decision": second["decision"], "utc": _now()}) + "\n")
        print(json.dumps({"look": k + 1, "n": n, "decision": main["decision"], "passed": main["passed"],
                          "second_seed": second["decision"]}), flush=True)
        _commit(f"RP9 look {k + 1} ({n} windows): {main['decision']}, {main['passed']} of {main['of']} tests")
        if final:
            return


def main() -> None:
    if len(sys.argv) == 2 and sys.argv[1] == "log":
        cmd_log()
    elif len(sys.argv) >= 2 and sys.argv[1] == "run":
        lanes = int(sys.argv[sys.argv.index("--lanes") + 1]) if "--lanes" in sys.argv else 8
        cmd_run(lanes)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
