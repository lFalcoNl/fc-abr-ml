#!/usr/bin/env python3
"""R13 gate: the pre-registered simulator look and real-browser test of the R13 candidate against R13's pool
(PREREG_R13.md; claim13.py; R13_DESIGN.md).

    python pipeline/gate_r13.py log-sim confirm13|test13                             # log a simulator look
    cd abr_v2 && python ../pipeline/gate_r13.py dry                                  # code path on RP9's week, 40 windows
    cd abr_v2 && python ../pipeline/gate_r13.py sim confirm13|test13                 # one simulator look each
    python pipeline/gate_r13.py log-rp                                               # log the browser test
    cd abr_v2 && python ../pipeline/gate_r13.py shard --machine K [--lanes 8]       # machine K of MACHINES plays
    cd abr_v2 && python ../pipeline/gate_r13.py final                                # machine 0: the one analysis

Every sealed command refuses unless every lock (R13.lock and the earlier ones) matches, its look is logged for the
candidate (by sha256) in the COMMITTED TEST_LOOKS.jsonl, and no final result of it exists. Weeks: draw_r13.py
(``confirm13`` and ``test13`` for the simulator, ``rp13`` for the browser), PREREG4's trace rule via puffer6, windows
in hash order.

``sim <week>``: confirm13 (1500 windows) first; test13 (3000 windows) only once confirm13's committed result is a
PASS (PREREG9's order). Each plays the candidate's five seeds and the pool (r13.play_one: physics v5, fill 0.5, the comparators with rule
A1, Fugu on the trace-estimated TCP_INFO) on the week's windows, scores claim13.sim_target (bootstrap seed
13050 decides, 13051 reported), appends the result to TEST_LOOKS.jsonl and commits it at once. Rows are not inspected
before the score.

``shard`` / ``final``: RP10's machines, without early stopping (owner's requirement). Window i of the browser week is played by machine i mod MACHINES, in segments
ending at every multiple of PUSH_EVERY windows (PUSH_EVERY / MACHINES per machine); after each segment
the machine pushes its rows and player logs (p13_runs/sealed_rp13/shards/m{K}.*). The harness is realplayer13 (Fugu
reads the segment server's TCP_INFO). Every window is played. ``final`` (machine 0) merges the pushed rows and, only
when all RP_WINDOWS windows are there, scores them once with claim13.final (one-sided alpha 0.05; bootstrap seed 13050
decides, 13051 reported); otherwise it says how many are missing and changes nothing.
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
CAND_NAME = "r11c"                                   # frozen in PREREG_R13.md section 1
CANDIDATE = (PIPE / "p11_specs" / "cand_r11c.json") if CAND_NAME == "r11c" else \
    (PIPE / "p13_specs" / f"cand_{CAND_NAME}.json")
DRAW = PIPE / "p13_runs" / "draw_r13.json"
PREREG = "PREREG_R13"
SIM_WEEKS = {"confirm13": 1500, "test13": 3000}
RP_KIND = "rp13"
RP_WINDOWS = 6000
MACHINES = 60                                        # Amendment RP13-1 (was 10; the coordinator does not play)
PUSH_EVERY = 3000                                    # 50 windows per machine per segment (Amendment RP13-1; was 500)
ORDER_SEED = 13052
EXCLUDED_MACHINES = frozenset({7, 8, 51, 52, 53, 54, 55, 56, 57, 58, 59})   # Amendment RP13-2: stopped unplayed
FILL = 0.5
LOCKS = ("lock6.py", "lock7.py", "lock8.py", "lock8d.py", "lock9.py", "lock_rp9.py", "lock_rp10.py", "lock_s11.py",
         "lock_r13.py")
OUT = PIPE / "p13_runs" / "sealed_rp13"
SHARD_DIR = OUT / "shards"
SESSION = "https://claude.ai/code/session_01N7LgNujEPt2h6HbLCt3xfW"


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def week(kind: str) -> dt.date:
    return dt.date.fromisoformat(json.loads(DRAW.read_text())[kind])


def _committed_looks() -> list[dict[str, Any]]:
    out = subprocess.run(["git", "-C", str(REPO), "show", "HEAD:pipeline/TEST_LOOKS.jsonl"], capture_output=True,
                         text=True, check=True).stdout
    return [e for e in (json.loads(x) for x in out.splitlines() if x.strip()) if e.get("prereg") == PREREG]


def _local_looks() -> list[dict[str, Any]]:
    return [e for e in (json.loads(x) for x in LOOKS_FILE.read_text().splitlines() if x.strip())
            if e.get("prereg") == PREREG]


def check_looks(looks: list[dict[str, Any]], h: str, kind: str) -> None:
    if not any(e["event"] == "logged" and e["kind"] == kind and e["candidate_file_sha256"] == h for e in looks):
        raise SystemExit(f"no committed {kind} look logged for this candidate: refusing")
    if any(e["event"] == "result" and e["kind"] == kind and e.get("final") for e in looks):
        raise SystemExit(f"a {kind} final result already exists: one run only")


def _checks(kind: str) -> str:
    for lock in LOCKS:
        if subprocess.run([sys.executable, str(PIPE / lock), "check"]).returncode != 0:
            raise SystemExit(f"{lock} check failed: refusing")
    h = _sha(CANDIDATE)
    looks = _committed_looks()
    check_looks(looks, h, kind)
    if not any(e["event"] == "logged" and e["kind"] == kind and e.get("draw_sha256") == _sha(DRAW) for e in looks):
        raise SystemExit("the draw file differs from the one logged with the look: refusing")
    return h


def _week_windows(kind: str, n: int) -> list[Any]:
    """Build (once) and load the drawn week; called only after every check."""
    import puffer6
    from puffer4 import CACHE
    puffer6.FIRST_DAY[kind], puffer6.KEEP6[kind] = week(kind), n
    puffer6.SEALED_OK = True
    if not (CACHE / f"windows6_{kind}.npz").exists():
        puffer6.build(kind)
    return puffer6.load(kind, list(range(n)))


def ml_specs() -> dict[str, Any]:
    import cand13
    return cand13.specs(CAND_NAME)


@contextmanager
def git_lock() -> Iterator[None]:
    with open(REPO / ".git" / "r13_git.lock", "w") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh, fcntl.LOCK_UN)


def _branch() -> str:
    return subprocess.run(["git", "-C", str(REPO), "branch", "--show-current"], capture_output=True, text=True,
                          check=True).stdout.strip()


def _pull() -> None:
    subprocess.run(["git", "-C", str(REPO), "pull", "-q", "--rebase", "--autostash", "origin", _branch()])


def _commit(msg: str, paths: list[Path]) -> None:
    body = f"{msg}\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: {SESSION}"
    with git_lock():
        subprocess.run(["git", "-C", str(REPO), "add", "-f", *map(str, paths)], check=True)
        if subprocess.run(["git", "-C", str(REPO), "diff", "--cached", "--quiet"]).returncode == 0:
            return
        subprocess.run(["git", "-C", str(REPO), "commit", "-q", "-m", body], check=True)
        for wait in (0, 2, 4, 8, 16):
            time.sleep(wait)
            _pull()
            if subprocess.run(["git", "-C", str(REPO), "push", "-q", "-u", "origin", _branch()]).returncode == 0:
                return
    print("push failed after retries; the record is committed locally", flush=True)


def _log(kind: str, extra: dict[str, Any]) -> None:
    with LOOKS_FILE.open("a") as fh:
        fh.write(json.dumps({"prereg": PREREG, "event": "logged", "kind": kind, "candidate": CANDIDATE.name,
                             "candidate_file_sha256": _sha(CANDIDATE), "lock_sha256": _sha(PIPE / "R13.lock"),
                             "week": week(kind).isoformat(), "draw_sha256": _sha(DRAW), **extra, "utc": _now()}) + "\n")
    print(f"logged the {kind} look; commit and push pipeline/TEST_LOOKS.jsonl before running it")


# ------------------------------------------------------------------------------------------------ simulator
def _sim_play(wins: list[Any], specs: dict[str, Any], path: Path) -> list[dict[str, Any]]:
    """Every window under every spec (r13.play_one), resumable; rows {"i", "name", "m": {label: metrics}}."""
    import os
    from concurrent.futures import ProcessPoolExecutor
    done: dict[int, dict[str, Any]] = {}
    if path.exists():
        for e in (json.loads(x) for x in path.read_text().splitlines() if x.strip()):
            done[e["i"]] = e
    todo = [i for i in range(len(wins)) if i not in done]
    if todo:
        path.parent.mkdir(parents=True, exist_ok=True)
        with ProcessPoolExecutor(int(os.environ.get("WORKERS", "4")), initializer=_sim_init,
                                 initargs=(wins, specs)) as ex, \
                path.open("a") as fh:
            for i, r in zip(todo, ex.map(_sim_one, todo, chunksize=4), strict=True):
                fh.write(json.dumps(r) + "\n")
                fh.flush()
                done[i] = r
    return [done[i] for i in range(len(wins))]


_G: dict[str, Any] = {}


def _sim_init(wins: list[Any], specs: dict[str, Any]) -> None:
    import torch

    import specs13
    torch.set_num_threads(1)
    _G["wins"], _G["specs"] = wins, specs
    _G["pols"] = {k: specs13.build(v) for k, v in _G["specs"].items()}
    _G["tcp"] = specs13.tcp_stats()


def _sim_one(i: int) -> dict[str, Any]:
    import r13
    w = _G["wins"][i]
    return {"i": i, "name": w.name, "m": {k: r13.play_one(p, w, _G["tcp"], FILL) for k, p in _G["pols"].items()}}


def sim_score(wins: list[Any], out: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    import claim13
    import specs13
    ml = ml_specs()
    specs = {**ml, **specs13.pool()}
    rows = _sim_play(wins, specs, out / "rows.jsonl")
    comps = {c: c for c in claim13.COMPARATORS}
    return (claim13.sim_target(rows, sorted(ml), comps, claim13.SEED_DECIDE),
            claim13.sim_target(rows, sorted(ml), comps, claim13.SEED_REPORT))


def cmd_dry() -> None:
    """The simulator look's code path on RP9's week (development data since R11-start), 40 windows; not recorded."""
    import r9
    import r11  # noqa: F401  (registers rp9)
    t1, t2 = sim_score(r9.windows("rp9", list(range(40))), PIPE / "p13_runs" / "s13_dry")
    print(json.dumps({"dry_rp9_40": True, "passed": t1["passed"], "of": t1["of"],
                      "second_seed_passed": t2["passed"]}))


def cmd_sim(kind: str) -> None:
    if kind not in SIM_WEEKS:
        raise SystemExit(f"simulator weeks: {sorted(SIM_WEEKS)}")
    h = _checks(kind)
    if kind == "test13" and not any(e["event"] == "result" and e["kind"] == "confirm13" and e.get("PASS")
                                    for e in _committed_looks()):
        raise SystemExit("test13 runs only after a committed confirm13 PASS: refusing")
    n = SIM_WEEKS[kind]
    wins = _week_windows(kind, n)
    out = PIPE / "p13_runs" / f"sealed_{kind}"
    out.mkdir(parents=True, exist_ok=True)
    t1, t2 = sim_score(wins, out)
    (out / "look.json").write_text(json.dumps({"seed_13050": t1, "seed_13051": t2}, indent=1))
    res = {"prereg": PREREG, "event": "result", "kind": kind, "final": True, "candidate": CANDIDATE.name,
           "candidate_file_sha256": h, "n_windows": n, "PASS": t1["PASS"], "passed": t1["passed"],
           "of": t1["of"], "second_seed_PASS": t2["PASS"], "second_seed_passed": t2["passed"], "utc": _now()}
    with LOOKS_FILE.open("a") as fh:
        fh.write(json.dumps(res) + "\n")
    print(json.dumps(res), flush=True)
    _commit(f"PREREG_R13 simulator look {kind} ({n} windows): {'PASS' if t1['PASS'] else 'FAIL'}, "
            f"{t1['passed']} of {t1['of']} tests", [LOOKS_FILE, out / "look.json", out / "rows.jsonl"])


# ------------------------------------------------------------------------------------------------ browser
def owner(i: int) -> int:
    return i % MACHINES


def read_rows(p: Path) -> list[dict[str, Any]]:
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()] if p.exists() else []


def check_identity(rows: list[dict[str, Any]], wins: list[Any]) -> None:
    bad = [r["i"] for r in rows if r["name"] != wins[r["i"]].name]
    if bad:
        raise SystemExit(f"{len(bad)} rows do not match the week's windows (first {bad[:5]}): refusing")


def log_lines(p: Path) -> Iterator[dict[str, Any]]:
    import gate_rp9
    return gate_rp9.log_lines(p)


def _rp_prepare() -> tuple[str, list[Any], dict[str, Any]]:
    import os
    sys.path.insert(0, str(REPO / "realplayer13"))
    h = _checks(RP_KIND)
    os.environ["RP13_ML"] = CAND_NAME
    from control import COMPARATORS
    wins = _week_windows(RP_KIND, RP_WINDOWS)
    slots = {"ml": lambda i: f"ml_s{i % 5}", **{c: c for c in COMPARATORS}}
    OUT.mkdir(parents=True, exist_ok=True)
    return h, wins, slots


def _write_shard(machine: int) -> list[Path]:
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
    h, wins, slots = _rp_prepare()
    import claim13
    from play import play
    if not 0 <= machine < MACHINES:
        raise SystemExit(f"machine {machine} is not one of the {MACHINES}")
    print(f"machine {machine}: {restore_own(machine)} pushed rows restored", flush=True)
    check_identity(read_rows(OUT / "rows.jsonl"), wins)
    ops = PIPE / "p13_runs" / "rp13_ops" / f"m{machine}" / "interruptions.log"
    for n in [*range(PUSH_EVERY, RP_WINDOWS, PUSH_EVERY), RP_WINDOWS]:
        with git_lock():
            _pull()
        check_looks(_committed_looks(), h, RP_KIND)
        play(wins[:n], slots, lanes, OUT / "rows.jsonl", order_seed=ORDER_SEED, only=lambda i: owner(i) == machine)
        check_identity(read_rows(OUT / "rows.jsonl"), wins)
        _commit(f"RP13 machine {machine}: its windows below {n} played (not inspected)",
                _write_shard(machine) + ([ops] if ops.exists() else []))


def merged_rows() -> dict[int, dict[str, Any]]:
    rows: dict[int, dict[str, Any]] = {}
    for f in sorted(SHARD_DIR.glob("m*.jsonl")):
        machine = int(f.name[1:].split(".")[0])
        for r in read_rows(f):
            if owner(r["i"]) != machine:
                raise SystemExit(f"{f.name} holds window {r['i']}, which is not machine {machine}'s: refusing")
            rows.setdefault(r["i"], r)
    return rows


def cmd_final() -> None:
    h, wins, _ = _rp_prepare()
    import claim13
    rows = merged_rows()
    check_identity(list(rows.values()), wins)
    expected = [i for i in range(RP_WINDOWS) if owner(i) not in EXCLUDED_MACHINES]   # Amendment RP13-2
    extra = sorted(set(rows) - set(expected))
    if extra:
        raise SystemExit(f"{len(extra)} rows from machines excluded by Amendment RP13-2: refusing")
    missing = [i for i in expected if i not in rows]
    if missing:
        print(f"{len(missing)} of {len(expected)} windows not yet played; nothing scored", flush=True)
        return
    rows_l = [rows[i] for i in expected]
    real = [{"name": r["name"], "m": r["real"]} for r in rows_l]
    main_, second = claim13.final(real, claim13.SEED_DECIDE), claim13.final(real, claim13.SEED_REPORT)
    sim = claim13.final([{"name": r["name"], "m": r["sim"]} for r in rows_l], claim13.SEED_DECIDE)
    (OUT / "final.json").write_text(json.dumps({"real": main_, "real_second_seed": second,
                                                "sim_not_registered": sim}, indent=1))
    (OUT / "rows_final.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows_l))
    with LOOKS_FILE.open("a") as fh:
        fh.write(json.dumps({"prereg": PREREG, "event": "result", "kind": RP_KIND, "final": True,
                             "candidate": CANDIDATE.name, "candidate_file_sha256": h, "n_windows": len(expected),
                             "amendment": "RP13-2 (machines 7, 8, 51..59 stopped unplayed; 4900 of 6000 windows)",
                             "decision": main_["decision"], "PASS": main_["decision"] == "PASS",
                             "passed": main_["passed"], "of": main_["of"],
                             "second_seed_decision": second["decision"], "utc": _now()}) + "\n")
    print(json.dumps({"n": len(expected), "decision": main_["decision"], "passed": main_["passed"],
                      "second_seed": second["decision"]}), flush=True)
    _commit(f"RP13 final analysis ({len(expected)} windows, Amendment RP13-2): {main_['decision']}, {main_['passed']} of {main_['of']} tests",
            [LOOKS_FILE, OUT / "final.json", OUT / "rows_final.jsonl", SHARD_DIR])


def main() -> None:
    lanes = int(sys.argv[sys.argv.index("--lanes") + 1]) if "--lanes" in sys.argv else 8
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "log-sim" and len(sys.argv) == 3 and sys.argv[2] in SIM_WEEKS:
        _log(sys.argv[2], {"windows": SIM_WEEKS[sys.argv[2]]})
    elif cmd == "log-rp":
        _log(RP_KIND, {"windows": RP_WINDOWS, "machines": MACHINES})
    elif cmd == "dry":
        cmd_dry()
    elif cmd == "sim" and len(sys.argv) == 3:
        cmd_sim(sys.argv[2])
    elif cmd == "shard" and "--machine" in sys.argv:
        cmd_shard(int(sys.argv[sys.argv.index("--machine") + 1]), lanes)
    elif cmd == "final":
        cmd_final()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
