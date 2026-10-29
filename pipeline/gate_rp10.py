#!/usr/bin/env python3
"""RP10 gate: the single pre-registered real-player test of R11's candidate r11c (PREREG_RP10.md).

    python pipeline/gate_rp10.py log                                                  # log the look; commit and push it
    cd abr_v2 && python ../pipeline/gate_rp10.py shard --machine K [--lanes 8]       # machine K of MACHINES plays
    cd abr_v2 && python ../pipeline/gate_rp10.py look                                 # machine 0 scores the next look

RP9's gate (``gate_rp9.py``, after its Amendments 3-5) with the machines fixed before the start: window i of the drawn
week is played by machine ``i mod MACHINES``. ``shard`` refuses unless every lock (RP10.lock and the earlier ones)
matches, the RP10 look is logged for the candidate (p11_specs/cand_r11c.json, by sha256) in the COMMITTED
TEST_LOOKS.jsonl, and no RP10 final result exists. It builds the drawn week (draw_rp10.py: PREREG4's trace rule via
puffer6, WINDOWS windows in hash order), first gets back the rows its machine has already pushed (a new container
taking over machine K), then plays its windows in the real player (``realplayer11``: RP9's harness with R11's rule
port; one session per policy per window, the ML's seed rotated by window, the comparators with rule A1), in segments
ending at every multiple of PUSH_EVERY and at each look, and pushes its rows and player logs to
p11_runs/sealed_rp10/shards/m{K}.* after each segment. Rows are never inspected before a look.

``look`` (machine 0) merges every machine's pushed rows, refuses a row that is not its machine's or whose window does
not match the week, and when every window of the next look is there scores it with claim_rp10 (RP9's 48 tests and
nominal levels, looks after 2000, 4000 and 6000 windows; bootstrap seed 10050 decides, 10051 is reported); otherwise it says how many windows are
missing and changes nothing. A look is never scored twice.
"""
from __future__ import annotations

import datetime as dt
import fcntl
import gzip
import hashlib
import json
import subprocess
import sys
import time
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

PIPE = Path(__file__).resolve().parent
REPO = PIPE.parent
LOOKS_FILE = PIPE / "TEST_LOOKS.jsonl"
CANDIDATE = PIPE / "p11_specs" / "cand_r11c.json"
DRAW = PIPE / "p11_runs" / "draw_rp10.json"
KIND = "rp10"
PREREG = "RP10"
WINDOWS = 6000
MACHINES = 10
SEEDS = (10050, 10051)
ORDER_SEED = 10052
PUSH_EVERY = 250
LOCKS = ("lock6.py", "lock7.py", "lock8.py", "lock8d.py", "lock9.py", "lock_rp9.py", "lock_rp10.py")
OUT = PIPE / "p11_runs" / "sealed_rp10"
SHARD_DIR = OUT / "shards"
SESSION = "https://claude.ai/code/session_01N7LgNujEPt2h6HbLCt3xfW"


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def first_day() -> dt.date:
    return dt.date.fromisoformat(json.loads(DRAW.read_text())["rp10"])


def _committed_looks() -> list[dict[str, Any]]:
    out = subprocess.run(["git", "-C", str(REPO), "show", "HEAD:pipeline/TEST_LOOKS.jsonl"], capture_output=True,
                         text=True, check=True).stdout
    return [e for e in (json.loads(x) for x in out.splitlines() if x.strip()) if e.get("prereg") == PREREG]


def _local_looks() -> list[dict[str, Any]]:
    return [e for e in (json.loads(x) for x in LOOKS_FILE.read_text().splitlines() if x.strip())
            if e.get("prereg") == PREREG]


@contextmanager
def git_lock() -> Iterator[None]:
    """One git operation at a time on this machine (a machine's shard and the look step both commit)."""
    with open(REPO / ".git" / "rp10_git.lock", "w") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh, fcntl.LOCK_UN)


def _branch() -> str:
    return subprocess.run(["git", "-C", str(REPO), "branch", "--show-current"], capture_output=True, text=True,
                          check=True).stdout.strip()


def _pull() -> None:
    """Bring in the other machines' pushes; call under git_lock()."""
    subprocess.run(["git", "-C", str(REPO), "pull", "-q", "--rebase", "--autostash", "origin", _branch()])


def _commit(msg: str, paths: list[Path]) -> None:
    """Commit and push a record at once; the push rebases onto the other machines' pushes first."""
    body = f"{msg}\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: {SESSION}"
    with git_lock():
        subprocess.run(["git", "-C", str(REPO), "add", "-f", *map(str, paths)], check=True)
        if subprocess.run(["git", "-C", str(REPO), "diff", "--cached", "--quiet"]).returncode == 0:
            return                                              # nothing new (a finished machine started again)
        subprocess.run(["git", "-C", str(REPO), "commit", "-q", "-m", body], check=True)
        for wait in (0, 2, 4, 8, 16):
            time.sleep(wait)
            _pull()
            if subprocess.run(["git", "-C", str(REPO), "push", "-q", "-u", "origin", _branch()]).returncode == 0:
                return
    print("push failed after retries; the record is committed locally", flush=True)


def check_looks(looks: list[dict[str, Any]], h: str) -> None:
    """Raise SystemExit unless the RP10 look is logged for the candidate hash ``h`` and has no final result."""
    if not any(e["event"] == "logged" and e["kind"] == KIND and e["candidate_file_sha256"] == h for e in looks):
        raise SystemExit("no committed RP10 look logged for this candidate: refusing")
    if any(e["event"] == "result" and e["kind"] == KIND and e.get("final") for e in looks):
        raise SystemExit("an RP10 final result already exists: one run only")


def cmd_log() -> None:
    with LOOKS_FILE.open("a") as fh:
        fh.write(json.dumps({"prereg": PREREG, "event": "logged", "kind": KIND, "candidate": CANDIDATE.name,
                             "candidate_file_sha256": _sha(CANDIDATE), "lock_sha256": _sha(PIPE / "RP10.lock"),
                             "week": first_day().isoformat(), "machines": MACHINES, "utc": _now()}) + "\n")
    print("logged the RP10 look; commit and push pipeline/TEST_LOOKS.jsonl before running it")


def _prepare() -> tuple[str, list[Any], dict[str, Any]]:
    """Every check, then the week and the policy slots: (candidate hash, windows, slots)."""
    sys.path.insert(0, str(PIPE))
    sys.path.insert(0, str(REPO / "abr_v2" / "src"))
    sys.path.insert(0, str(REPO / "realplayer11"))
    for lock in LOCKS:
        if subprocess.run([sys.executable, str(PIPE / lock), "check"]).returncode != 0:
            raise SystemExit(f"{lock} check failed: refusing")
    h = _sha(CANDIDATE)
    check_looks(_committed_looks(), h)
    import puffer6
    from control import COMPARATORS
    from puffer4 import CACHE
    puffer6.FIRST_DAY[KIND], puffer6.KEEP6[KIND] = first_day(), WINDOWS     # after every check
    puffer6.SEALED_OK = True
    if not (CACHE / f"windows6_{KIND}.npz").exists():
        puffer6.build(KIND)
    wins = puffer6.load(KIND, list(range(WINDOWS)))
    slots = {"ml": lambda i: f"r11c_s{i % 5}", **{c: c for c in COMPARATORS}}
    OUT.mkdir(parents=True, exist_ok=True)
    return h, wins, slots


def owner(i: int) -> int:
    """The machine of window i (fixed before the start)."""
    return i % MACHINES


def read_rows(p: Path) -> list[dict[str, Any]]:
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()] if p.exists() else []


def check_identity(rows: list[dict[str, Any]], wins: list[Any]) -> None:
    """Every row is the window the week has at its index (the week is rebuilt on each machine)."""
    bad = [r["i"] for r in rows if r["name"] != wins[r["i"]].name]
    if bad:
        raise SystemExit(f"{len(bad)} rows do not match the week's windows (first {bad[:5]}): refusing")


def log_lines(p: Path) -> Iterator[dict[str, Any]]:
    """Every complete player-log line of a file of gzip members, also those killed runs left unfinished (RP9's)."""
    import gate_rp9
    return gate_rp9.log_lines(p)


def _write_shard(machine: int) -> list[Path]:
    """This machine's rows (and their player logs) as shards/m{machine}.*."""
    SHARD_DIR.mkdir(parents=True, exist_ok=True)
    mine = [r for r in read_rows(OUT / "rows.jsonl") if owner(r["i"]) == machine]
    rows_p, logs_p = SHARD_DIR / f"m{machine}.jsonl", SHARD_DIR / f"m{machine}.logs.jsonl.gz"
    rows_p.write_text("".join(json.dumps(r) + "\n" for r in sorted(mine, key=lambda r: r["i"])))
    keep = {r["i"] for r in mine}
    with gzip.open(logs_p, "wt") as fo:
        for entry in log_lines(Path(str(OUT / "rows.jsonl") + ".logs.jsonl.gz")):
            if entry.get("i") in keep:
                fo.write(json.dumps(entry) + "\n")
                keep.discard(entry["i"])
    return [rows_p, logs_p]


def restore_own(machine: int) -> int:
    """A new container taking over a machine gets back the rows it pushed. Returns how many."""
    rows_p = OUT / "rows.jsonl"
    have = {r["i"] for r in read_rows(rows_p)}
    back = [r for r in read_rows(SHARD_DIR / f"m{machine}.jsonl") if r["i"] not in have]
    for r in back:
        if owner(r["i"]) != machine:
            raise SystemExit(f"m{machine}.jsonl holds window {r['i']}, which is not machine {machine}'s: refusing")
    if back:
        keep = {r["i"] for r in back}
        rows_p.parent.mkdir(parents=True, exist_ok=True)
        with gzip.open(str(rows_p) + ".logs.jsonl.gz", "at") as fo:
            for entry in log_lines(SHARD_DIR / f"m{machine}.logs.jsonl.gz"):
                if entry.get("i") in keep:
                    fo.write(json.dumps(entry) + "\n")
        with rows_p.open("a") as fh:
            fh.write("".join(json.dumps(r) + "\n" for r in back))
    return len(back)


def cmd_shard(machine: int, lanes: int) -> None:
    h, wins, slots = _prepare()
    import claim_rp10 as claim
    from play import play
    if not 0 <= machine < MACHINES:
        raise SystemExit(f"machine {machine} is not one of the {MACHINES}")
    print(f"machine {machine}: {restore_own(machine)} pushed rows restored", flush=True)
    check_identity(read_rows(OUT / "rows.jsonl"), wins)
    ops = PIPE / "p11_runs" / "rp10_ops" / f"m{machine}" / "interruptions.log"
    for n in sorted(set(claim.LOOKS) | set(range(PUSH_EVERY, WINDOWS, PUSH_EVERY))):
        with git_lock():
            _pull()
        check_looks(_committed_looks(), h)                       # stop once a look is final
        play(wins[:n], slots, lanes, OUT / "rows.jsonl", order_seed=ORDER_SEED, only=lambda i: owner(i) == machine)
        check_identity(read_rows(OUT / "rows.jsonl"), wins)
        _commit(f"RP10 machine {machine}: its windows below {n} played (not inspected)",
                _write_shard(machine) + ([ops] if ops.exists() else []))


def merged_rows() -> dict[int, dict[str, Any]]:
    """Every machine's pushed rows, by window; refuses a row that is not its machine's."""
    rows: dict[int, dict[str, Any]] = {}
    for f in sorted(SHARD_DIR.glob("m*.jsonl")):
        machine = int(f.name[1:].split(".")[0])
        for r in read_rows(f):
            if owner(r["i"]) != machine:
                raise SystemExit(f"{f.name} holds window {r['i']}, which is not machine {machine}'s: refusing")
            rows.setdefault(r["i"], r)
    return rows


def score_look(rows: list[dict[str, Any]], k: int, h: str) -> bool:
    """Score look k (0-based) on ``rows`` (the first LOOKS[k] windows, in order), record and commit it; True if
    final."""
    import claim_rp10 as claim
    n = claim.LOOKS[k]
    real = [{"name": r["name"], "m": r["real"]} for r in rows]
    res = {s: claim.look(real, k, s) for s in SEEDS}
    main, second = res[SEEDS[0]], res[SEEDS[1]]
    sim = claim.look([{"name": r["name"], "m": r["sim"]} for r in rows], k, SEEDS[0])
    (OUT / f"look{k + 1}.json").write_text(json.dumps({"real": main, "real_second_seed": second,
                                                       "sim_not_registered": sim}, indent=1))
    (OUT / f"rows_look{k + 1}.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    final = main["decision"] != "CONTINUE"
    with LOOKS_FILE.open("a") as fh:
        fh.write(json.dumps({"prereg": PREREG, "event": "result", "kind": KIND, "look": k + 1, "final": final,
                             "candidate": CANDIDATE.name, "candidate_file_sha256": h, "n_windows": n,
                             "decision": main["decision"], "PASS": main["decision"] == "PASS",
                             "passed": main["passed"], "of": main["of"], "wrong_side": main["wrong_side"],
                             "second_seed_decision": second["decision"], "utc": _now()}) + "\n")
    print(json.dumps({"look": k + 1, "n": n, "decision": main["decision"], "passed": main["passed"],
                      "second_seed": second["decision"]}), flush=True)
    _commit(f"RP10 look {k + 1} ({n} windows): {main['decision']}, {main['passed']} of {main['of']} tests",
            [LOOKS_FILE, OUT / f"look{k + 1}.json", OUT / f"rows_look{k + 1}.jsonl", SHARD_DIR])
    return final


def cmd_look() -> None:
    h, wins, _ = _prepare()
    import claim_rp10 as claim
    rows = merged_rows()
    check_identity(list(rows.values()), wins)
    done = {e["look"]: e for e in _local_looks() if e["event"] == "result" and e["kind"] == KIND}
    if any(e.get("final") for e in done.values()):
        print("RP10 already has a final look")
        return
    k = next(k for k in range(len(claim.LOOKS)) if k + 1 not in done)
    n = claim.LOOKS[k]
    missing = [i for i in range(n) if i not in rows]
    if missing:
        print(f"look {k + 1}: {len(missing)} of {n} windows not yet played; nothing scored", flush=True)
        return
    score_look([rows[i] for i in range(n)], k, h)


def main() -> None:
    lanes = int(sys.argv[sys.argv.index("--lanes") + 1]) if "--lanes" in sys.argv else 8
    if len(sys.argv) == 2 and sys.argv[1] == "log":
        cmd_log()
    elif len(sys.argv) >= 4 and sys.argv[1] == "shard" and "--machine" in sys.argv:
        cmd_shard(int(sys.argv[sys.argv.index("--machine") + 1]), lanes)
    elif len(sys.argv) == 2 and sys.argv[1] == "look":
        cmd_look()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
