#!/usr/bin/env python3
"""RP9 gate: the single pre-registered real-player test of R10's candidate r10b (PREREG_RP9.md).

    python pipeline/gate_rp9.py log                 # append the look to TEST_LOOKS.jsonl; commit and push it
    cd abr_v2 && python ../pipeline/gate_rp9.py run [--lanes 8]
    cd abr_v2 && python ../pipeline/gate_rp9.py shard --machine K [--lanes 8]     # Amendment 3: machine K of several
    cd abr_v2 && python ../pipeline/gate_rp9.py look                               # Amendment 3: score the next look

``run`` refuses unless every earlier lock and RP9.lock match, the RP9 look is logged for the candidate
(p10_specs/cand_r10b.json, by sha256) in the COMMITTED TEST_LOOKS.jsonl, and no RP9 final result exists. It builds the
drawn week (draw_rp9.py: PREREG4's trace rule via puffer6, WINDOWS windows in hash order), then plays the windows in
the real player (realplayer9/play.py: Chromium over mahimahi, one session per policy per window, the ML's seed
rotated by window, the comparators with rule A1; rows resumable after a crash, never inspected before a look) up to
each look of claim_rp9.LOOKS in turn. At each look it scores claim_rp9.look with bootstrap seed 9950 (the decision)
and 9951 (reported), appends the look to TEST_LOOKS.jsonl and stops at PASS, FUTILITY or the last look. A look
already in TEST_LOOKS.jsonl (a resumed run) is not scored again.

Amendment 3 (AMENDMENT_RP9_3.md) splits the remaining windows over several identical machines. p9_runs/rp9_shards.json
fixes the plan: every window not in the switch-over rows file is played by machine (index mod machines). ``shard``
makes the same checks as ``run``, plays only its machine's windows (with the same lanes, order and seed rotation, in
segments ending at every multiple of PUSH_EVERY and at each look) and pushes them to sealed_rp9/shards/m{K}.* after
each segment; a new container taking over machine K gets those rows back first. ``look`` (machine 0)
merges every machine's rows, checks each row's window against the week, and when every window of the next look is
there scores it exactly as ``run`` does; otherwise it says how many windows are missing and changes nothing.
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
import zlib
from collections.abc import Iterator
from contextlib import contextmanager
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
SHARDS = PIPE / "p9_runs" / "rp9_shards.json"
SHARD_DIR = OUT / "shards"
PUSH_EVERY = 250                # a machine pushes its rows at every multiple of this window index (and at each look)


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


@contextmanager
def git_lock() -> Iterator[None]:
    """One git operation at a time on this machine (a machine's shard and the look step both commit)."""
    with open(REPO / ".git" / "rp9_git.lock", "w") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh, fcntl.LOCK_UN)


def _branch() -> str:
    return subprocess.run(["git", "-C", str(REPO), "branch", "--show-current"], capture_output=True, text=True,
                          check=True).stdout.strip()


def _pull() -> None:
    """Bring in the other machines' pushes (Amendment 3); call under git_lock()."""
    subprocess.run(["git", "-C", str(REPO), "pull", "-q", "--rebase", "--autostash", "origin", _branch()])


def _commit(msg: str, paths: list[Path] | None = None) -> None:
    """Commit and push a record (by default TEST_LOOKS.jsonl and the run's directory) so it is durable at once.

    Other machines push to the same branch (Amendment 3), so the push rebases this commit onto theirs first."""
    body = (f"{msg}\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
            "Claude-Session: https://claude.ai/code/session_01DahPgEQnBftzWe3ZVzQ8uT")
    with git_lock():
        subprocess.run(["git", "-C", str(REPO), "add", "-f", *map(str, paths or [LOOKS_FILE, OUT])], check=True)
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


def _prepare() -> tuple[str, list[Any], dict[str, Any]]:
    """Every check, then the week and the policy slots: (candidate hash, windows, slots)."""
    sys.path.insert(0, str(PIPE))
    sys.path.insert(0, str(REPO / "abr_v2" / "src"))
    sys.path.insert(0, str(REPO / "realplayer9"))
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
    slots = {"ml": lambda i: f"r10b_s{i % 5}", **{c: c for c in COMPARATORS}}
    OUT.mkdir(parents=True, exist_ok=True)
    return h, wins, slots


def score_look(rows: list[dict[str, Any]], k: int, h: str, paths: list[Path] | None = None) -> bool:
    """Score look k (0-based) on ``rows`` (the first LOOKS[k] windows, in order), record it, commit ``paths`` (default:
    TEST_LOOKS.jsonl and the run's directory); True if final."""
    import claim_rp9
    n = claim_rp9.LOOKS[k]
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
    _commit(f"RP9 look {k + 1} ({n} windows): {main['decision']}, {main['passed']} of {main['of']} tests", paths)
    return final


def cmd_run(lanes: int) -> None:
    h, wins, slots = _prepare()
    import claim_rp9
    from play import play
    done_looks = {e["look"] for e in _local_looks() if e["event"] == "result" and e["kind"] == KIND}
    for k, n in enumerate(claim_rp9.LOOKS):
        rows = play(wins[:n], slots, lanes, OUT / "rows.jsonl", order_seed=ORDER_SEED)
        if k + 1 in done_looks:
            prior = next(e for e in _local_looks() if e["event"] == "result" and e.get("look") == k + 1)
            if prior["decision"] != "CONTINUE":
                return
            continue
        if score_look(rows, k, h):
            return


# ------------------------------------------------------------------------------------------- Amendment 3
def read_rows(p: Path) -> list[dict[str, Any]]:
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()] if p.exists() else []


def plan() -> dict[str, Any]:
    """The machine plan (p9_runs/rp9_shards.json): machines, and the switch-over rows every machine starts from
    (sealed_rp9/rows_switchover.jsonl, by sha256)."""
    return json.loads(SHARDS.read_text())


SPLIT = 2000                    # Amendment 4: windows from here on are shared by more machines


def owner(i: int, machines: int, below: int | None = None, moved: dict[int, int] | None = None) -> int:
    """The machine of window i: i mod machines (Amendment 3). With ``below`` (Amendment 4: machines 0..below-1 since
    Amendment 3, the rest new), windows below SPLIT stay on i mod below, and from SPLIT on q = i mod 5*below gives
    the first ``below`` values of q to the old machines and the other 4/5 to the new ones (the new machines have the
    time: the old ones first finish look 2). A window in ``moved`` (Amendment 5) is played by the machine it names."""
    if moved and i in moved:
        return moved[i]
    if not below:
        return i % machines
    if i < SPLIT:
        return i % below
    q = i % (5 * below)
    return q if q < below else below + q % (machines - below)


def assigned(i: int, machine: int, machines: int, before: set[int], below: int | None = None,
             moved: dict[int, int] | None = None) -> bool:
    """Window i is played by ``machine`` when it was not played before the switch-over and owner(i) = machine."""
    return i not in before and owner(i, machines, below, moved) == machine


def moved_windows(p: dict[str, Any], before: set[int]) -> dict[int, int] | None:
    """Amendment 5: the windows the plan moves, {window: machine}. Machine k's windows from p["moves"]["from"][k] on
    go, in index order, in turn to the machines listed in p["moves"]["to"]. None when the plan moves nothing."""
    m = p.get("moves")
    if not m:
        return None
    start = {int(k): s for k, s in m["from"].items()}
    machines, below = p["machines"], p.get("machines_below_2000")
    pool = [i for i in range(WINDOWS) if i not in before and i >= start.get(owner(i, machines, below), WINDOWS)]
    return {i: m["to"][j % len(m["to"])] for j, i in enumerate(pool)}


def moved_away(i: int, machine: int, machines: int, before: set[int], below: int | None,
               moved: dict[int, int] | None) -> bool:
    """Amendment 5: window i was ``machine``'s until the plan moved it to another machine. Such a row (played by the
    machine's old code before it switched, or by a machine that never switched) is set aside, never merged or
    restored: the window is scored from its new machine's row."""
    return bool(moved) and i in moved and moved[i] != machine and assigned(i, machine, machines, before, below)


def check_switchover(p: dict[str, Any]) -> set[int]:
    """The windows played before the switch-over. A machine without rows starts from the switch-over file; then
    refuses unless both that file and the start of this machine's rows are exactly the plan's bytes."""
    rows, sw = OUT / "rows.jsonl", OUT / "rows_switchover.jsonl"
    if hashlib.sha256(sw.read_bytes()).hexdigest() != p["switchover_sha256"]:
        raise SystemExit("rows_switchover.jsonl differs from rp9_shards.json: refusing")
    if not rows.exists():
        rows.write_bytes(sw.read_bytes())
    if rows.read_bytes()[:sw.stat().st_size] != sw.read_bytes():
        raise SystemExit("rows.jsonl does not start with the switch-over rows: refusing")
    return {r["i"] for r in read_rows(sw)}


def check_identity(rows: list[dict[str, Any]], wins: list[Any]) -> None:
    """Every row is the window the week has at its index (the week is rebuilt on each machine)."""
    bad = [r["i"] for r in rows if r["name"] != wins[r["i"]].name]
    if bad:
        raise SystemExit(f"{len(bad)} rows do not match the week's windows (first {bad[:5]}): refusing")


def _member_starts(data: bytes) -> list[int]:
    """Where the gzip members of a player-log file start: Python's gzip header (1f 8b 08, flags 0 or FNAME, OS byte
    255), which compressed data all but never imitates. Found up front, because a member cut short by a killed run can
    otherwise run on into the next one."""
    starts, p = [], data.find(b"\x1f\x8b\x08")
    while p >= 0:
        if len(data) >= p + 10 and data[p + 3] in (0, 8) and data[p + 9] == 255:
            starts.append(p)
        p = data.find(b"\x1f\x8b\x08", p + 1)
    return starts


def _inflate(member: bytes) -> bytes:
    """What one gzip member holds, also when a killed run left it without its end."""
    d, out, i, step = zlib.decompressobj(16 + zlib.MAX_WBITS), bytearray(), 0, 4096
    while i < len(member) and not d.eof:
        try:
            out += d.decompress(member[i:i + step])
        except zlib.error:                                      # redo the failing piece byte by byte
            d = zlib.decompressobj(16 + zlib.MAX_WBITS)
            out = bytearray(d.decompress(member[:i]))
            for j in range(i, min(len(member), i + step)):
                try:
                    out += d.decompress(member[j:j + 1])
                except zlib.error:
                    break
            break
        i += step
    return bytes(out)


def log_lines(p: Path) -> Iterator[dict[str, Any]]:
    """Every complete player-log line (one JSON object per window) of a log file made of gzip members (play()
    appends one per run, flushing each line)."""
    data = p.read_bytes() if p.exists() else b""
    starts = _member_starts(data)
    for a, b in zip(starts, starts[1:] + [len(data)]):
        for line in _inflate(data[a:b]).decode(errors="replace").split("\n")[:-1]:   # the last piece is not whole
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue


def _write_shard(machine: int, before: set[int], machines: int, below: int | None = None,
                 moved: dict[int, int] | None = None) -> list[Path]:
    """This machine's rows since the switch-over (and their player logs) as sealed_rp9/shards/m{machine}.*."""
    SHARD_DIR.mkdir(parents=True, exist_ok=True)
    mine = [r for r in read_rows(OUT / "rows.jsonl") if assigned(r["i"], machine, machines, before, below, moved)]
    rows_p, logs_p = SHARD_DIR / f"m{machine}.jsonl", SHARD_DIR / f"m{machine}.logs.jsonl.gz"
    rows_p.write_text("".join(json.dumps(r) + "\n" for r in sorted(mine, key=lambda r: r["i"])))
    keep = {r["i"] for r in mine}
    with gzip.open(logs_p, "wt") as fo:
        for entry in log_lines(Path(str(OUT / "rows.jsonl") + ".logs.jsonl.gz")):
            if entry.get("i") in keep:
                fo.write(json.dumps(entry) + "\n")
    return [rows_p, logs_p]


def restore_own(machine: int, machines: int, before: set[int], below: int | None = None,
                moved: dict[int, int] | None = None) -> int:
    """A machine taken over by a new container (Amendment 3) gets back the rows it pushed: the rows (and player logs)
    of shards/m{machine}.* that its rows file lacks are appended to it. Returns how many."""
    rows_p = OUT / "rows.jsonl"
    have = {r["i"] for r in read_rows(rows_p)}
    back = [r for r in read_rows(SHARD_DIR / f"m{machine}.jsonl")
            if r["i"] not in have and not moved_away(r["i"], machine, machines, before, below, moved)]
    for r in back:
        if not assigned(r["i"], machine, machines, before, below, moved):
            raise SystemExit(f"m{machine}.jsonl holds window {r['i']}, which is not machine {machine}'s: refusing")
    if back:
        keep = {r["i"] for r in back}
        with gzip.open(str(rows_p) + ".logs.jsonl.gz", "at") as fo:
            for entry in log_lines(SHARD_DIR / f"m{machine}.logs.jsonl.gz"):
                if entry.get("i") in keep:
                    fo.write(json.dumps(entry) + "\n")
        with rows_p.open("a") as fh:
            fh.write("".join(json.dumps(r) + "\n" for r in back))
    return len(back)


def cmd_shard(machine: int, lanes: int) -> None:
    h, wins, slots = _prepare()
    import claim_rp9
    from play import play
    p = plan()
    machines, below = p["machines"], p.get("machines_below_2000")
    if not 0 <= machine < machines:
        raise SystemExit(f"machine {machine} is not one of the plan's {machines}")
    before = check_switchover(p)
    moved = moved_windows(p, before)
    print(f"machine {machine}: {restore_own(machine, machines, before, below, moved)} pushed rows restored", flush=True)
    check_identity(read_rows(OUT / "rows.jsonl"), wins)
    ops = PIPE / "p9_runs" / "rp9_ops" / f"m{machine}" / "interruptions.log"
    stops = sorted(set(claim_rp9.LOOKS) | set(range(PUSH_EVERY, WINDOWS, PUSH_EVERY)))
    for n in stops:
        if not any(assigned(i, machine, machines, before, below, moved) for i in range(n)):
            continue
        with git_lock():
            _pull()
        check_looks(_committed_looks(), h)                       # stop once a look is final
        play(wins[:n], slots, lanes, OUT / "rows.jsonl", order_seed=ORDER_SEED,
             only=lambda i: assigned(i, machine, machines, before, below, moved))
        check_identity(read_rows(OUT / "rows.jsonl"), wins)
        _commit(f"RP9 machine {machine}: its windows below {n} played (Amendment 3; not inspected)",
                _write_shard(machine, before, machines, below, moved) + ([ops] if ops.exists() else []))


def merged_rows(machines: int, before: set[int], below: int | None = None,
                moved: dict[int, int] | None = None) -> dict[int, dict[str, Any]]:
    """This machine's rows and every machine's pushed rows, by window; refuses a row that is not its machine's."""
    rows = {r["i"]: r for r in read_rows(OUT / "rows.jsonl")}
    for f in sorted(SHARD_DIR.glob("m*.jsonl")):
        machine = int(f.name[1:].split(".")[0])
        aside = 0
        for r in read_rows(f):
            if moved_away(r["i"], machine, machines, before, below, moved):
                aside += 1
                continue
            if not assigned(r["i"], machine, machines, before, below, moved):
                raise SystemExit(f"{f.name} holds window {r['i']}, which is not machine {machine}'s: refusing")
            rows.setdefault(r["i"], r)
        if aside:
            print(f"{f.name}: {aside} rows of windows moved away from machine {machine} set aside (Amendment 5)")
    return rows


def cmd_look() -> None:
    h, wins, _ = _prepare()
    import claim_rp9
    p = plan()
    before = check_switchover(p)
    rows = merged_rows(p["machines"], before, p.get("machines_below_2000"), moved_windows(p, before))
    check_identity(list(rows.values()), wins)
    done = {e["look"]: e for e in _local_looks() if e["event"] == "result" and e["kind"] == KIND}
    if any(e.get("final") for e in done.values()):
        print("RP9 already has a final look")
        return
    k = next(k for k in range(len(claim_rp9.LOOKS)) if k + 1 not in done)
    n = claim_rp9.LOOKS[k]
    missing = [i for i in range(n) if i not in rows]
    if missing:
        print(f"look {k + 1}: {len(missing)} of {n} windows not yet played; nothing scored", flush=True)
        return
    scored = [rows[i] for i in range(n)]
    (OUT / f"rows_look{k + 1}.jsonl").write_text("".join(json.dumps(r) + "\n" for r in scored))
    score_look(scored, k, h, [LOOKS_FILE, OUT / f"look{k + 1}.json", OUT / f"rows_look{k + 1}.jsonl", SHARD_DIR])


def main() -> None:
    lanes = int(sys.argv[sys.argv.index("--lanes") + 1]) if "--lanes" in sys.argv else 8
    if len(sys.argv) == 2 and sys.argv[1] == "log":
        cmd_log()
    elif len(sys.argv) >= 2 and sys.argv[1] == "run":
        cmd_run(lanes)
    elif len(sys.argv) >= 4 and sys.argv[1] == "shard" and "--machine" in sys.argv:
        cmd_shard(int(sys.argv[sys.argv.index("--machine") + 1]), lanes)
    elif len(sys.argv) == 2 and sys.argv[1] == "look":
        cmd_look()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
