#!/usr/bin/env python3
"""R14 gate (DRAFT): the pre-registered simulator looks and the real-browser test of the R14 candidate
(PREREG_R14.md; claim14.py; PIPELINE_R14.md section 2.2). gate_r13.py with the six changes of that section:

  1. ``owner(i)`` is the D10 rule (``from_findings14.owner14``); ``MACHINES``, ``PUSH_EVERY``, ``ORDER_SEED`` and
     ``RP_WINDOWS`` are logged with the look and ``_verify_look`` refuses unless the committed look's ``lock_sha256`` and
     constants equal the current ones or a LATER committed ``amendment`` event names the new values
     (``from_findings14.check_gate_vs_look``; R13 logged ``lock_sha256`` but never compared it);
  2. ``LOCKS`` = the R13 tuple plus ``lock_r14.py``;
  3. ``CANDIDATE``, ``DRAW`` (``p14/draw_r14.json``), ``PREREG = "PREREG_R14"``, ``SIM_WEEKS = {confirm14, test14}``,
     ``RP_KIND = "rp14"``, ``OUT = p14_runs/sealed_rp14``; a session-independent commit trailer;
  4. the harness is ``realplayer14``; the result line keeps the key order ``"prereg", "event", "kind", "final"`` that
     keeper_r14.sh and rp14_final_poller.sh match on (checked by the self-test);
  5. the shard commit also carries ``mK/heartbeat`` (the coordinator can see the keeper's last tick from git);
  6. ``merged_rows`` / ``restore_own`` keep R13's foreign-window refusal, through ``from_findings14.foreign_windows``.
Also new: failed windows (D11) leave every slot and are disclosed (``claim14.final``), the harness's comparator list must
equal the claim's, a look is also closed by a LEDGER ``abandoned`` event, a look is logged at most once, and the protocol
constants are checked for consistency (RP_WINDOWS % PUSH_EVERY == 0, PUSH_EVERY % M == 0, the per-machine segment
PUSH_EVERY // M is a multiple of the 5 ML seeds, equal loads, every machine rotates through the 5 seeds).
The binding layout (owner, 2026-11-03): M = 50 machines, machine 0 played by the coordinator itself, 120 windows per machine
in 2 segments of 60 (PUSH_EVERY = 3000), owner(i) = (i // 5) % 50, so a machine plays 24 windows of each ML seed (12 per
segment). The gate assumes nothing about who plays machine 0: ``shard --machine 0`` is an ordinary machine, and
``final --require-local-shard`` refuses while a shard process of this host is still running.

DRAFT: ``DRAFT = True`` makes every sealed command refuse. The freeze commit sets it False after the TODO(D...) lines
are settled in PREREG_R14.md. ``dry`` and ``protocol`` work in DRAFT.

    python pipeline/gate_r14.py log-sim confirm14|test14                             # log a simulator look
    cd abr_v2 && python ../pipeline/gate_r14.py dry [N]                              # code path on RP9's week, N (40) windows
    cd abr_v2 && python ../pipeline/gate_r14.py dry [N] --compare DEV [--allow-partial] [--allow-new-metrics]
                                                                                     # + zero-difference check vs development
                                                                                     # rows (dry_compare_r14.py): every (window,
                                                                                     # label, metric) present on BOTH sides; e.g.
                                                                                     # DEV = p11_runs/t15_rp9/rp9.jsonl compares the
                                                                                     # 5 ML seeds on the first N rp9 windows (it has
                                                                                     # no comparator rows: --allow-partial; it
                                                                                     # predates the SSIM columns: --allow-new-metrics)
    cd abr_v2 && python ../pipeline/gate_r14.py sim confirm14|test14                 # one simulator look each
    python pipeline/gate_r14.py log-rp                                               # log the browser test
    cd abr_v2 && python ../pipeline/gate_r14.py build-cache                          # coordinator, once, after the draw and log-rp,
                                                                                     # before the LAUNCH line: builds the drawn week
                                                                                     # (~1 h), commits pipeline/p14/week_cache/ with its
                                                                                     # sha256; players only verify it (T4)
    cd abr_v2 && python ../pipeline/gate_r14.py shard --machine K [--lanes 8]        # worker K of MACHINES plays
    cd abr_v2 && python ../pipeline/gate_r14.py final [--require-local-shard]        # coordinator: the one analysis
                                                                                     # (refuses while this host's own shard runs;
                                                                                     # rp14_final_poller.sh runs it in a SEPARATE
                                                                                     # worktree, never in the playing clone)
    python pipeline/gate_r14.py protocol                                             # print the constants and problems
    cd abr_v2 && PYTHONPATH=../pipeline python ../pipeline/gate_r14.py --self-test   # no sealed data, no git push
"""
from __future__ import annotations

import datetime as dt
import fcntl
import gzip
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import zlib
from collections import Counter
from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent


def _find_repo() -> Path:
    env = os.environ.get("FCABR_REPO")
    if env:
        return Path(env).resolve()
    for p in HERE.parents:
        if (p / "pipeline" / "lock_r13.py").is_file():
            return p
    raise SystemExit("cannot find the repository root (no ancestor holds pipeline/lock_r13.py)")


REPO = _find_repo()
PIPE = REPO / "pipeline"
for _p in (str(PIPE), str(HERE)):                    # the pipeline modules, and this directory until the files move
    if _p not in sys.path:
        sys.path.insert(0, _p)

import from_findings14 as ff  # noqa: E402  (PIPELINE_R14 2.2; locked with the gate: lock_r14 NEW)

DRAFT = True                                         # TODO(freeze): False in the freeze commit; sealed commands refuse while True
LOOKS_FILE = PIPE / "TEST_LOOKS.jsonl"
LEDGER_FILE = PIPE / "LEDGER.jsonl"
CAND_NAME = "r11c"                                   # TODO(D1): the frozen candidate (r11c unless stage 0 accepted a successor)
CANDIDATE = (PIPE / "p11_specs" / "cand_r11c.json") if CAND_NAME == "r11c" else \
    (PIPE / "p14_specs" / f"cand_{CAND_NAME}.json")
DRAW = PIPE / "p14" / "draw_r14.json"
LOCK = PIPE / "R14.lock"
PREREG = "PREREG_R14"
SIM_WEEKS = {"confirm14": 1500, "test14": 3000}
RP_KIND = "rp14"
RP_WINDOWS = 6000
MACHINES = 50                                        # TODO(D10): the owner's layout of 2026-11-03: coordinator = machine 0 + 49 workers
PUSH_EVERY = 3000                                    # 2 segments; each machine plays 60 windows per segment (12 per ML seed)
SEGMENT_DEADLINE_H = (18, 30)                        # DRAFT (D11, phase B review H2): hours after the launch line by which segment 1
                                                     # and segment 2 of EVERY machine must be on origin/main; a machine-segment that is
                                                     # not there when its deadline has passed is excluded whole (claim14.exclude_lost)
ORDER_SEED = 14052                                   # TODO(D10) draft
LANES = 8                                            # default lanes per machine (--lanes overrides; the keeper passes its own LANES)
FILL = 0.5
LOCKS = ("lock6.py", "lock7.py", "lock8.py", "lock8d.py", "lock9.py", "lock_rp9.py", "lock_rp10.py", "lock_s11.py",
         "lock_r13.py", "lock_r14.py")
OUT = PIPE / "p14_runs" / "sealed_rp14"
WEEK_CACHE = PIPE / "p14" / "week_cache"             # T4: the drawn week's window cache, built ONCE by `build-cache` and committed
CACHE_FILES = ("windows6_rp14.npz", "windows6_rp14.json")
CACHE_REC = WEEK_CACHE / "windows6_rp14.sha256"      # `sha256sum` format, one line per CACHE_FILES entry (keeper_r14.sh install-cache reads it)
CACHE_META = WEEK_CACHE / "windows6_rp14.meta.json"  # draw hash, week, windows kept / seen, build seconds, sizes
SHARD_DIR = OUT / "shards"
OPS_ROOT = PIPE / "p14_runs" / "rp14_ops"
HARNESS = REPO / "realplayer14"
# Windows per machine per segment. Segment barrier (operations-3): a machine pushes only at the end of a segment, and
# the final analysis needs every machine's last segment, so the slowest machine sets the finish. With 60-window
# segments a machine's 120 windows take 16 rounds of 8 lanes in segment 1 vs 15 rounds when 120 were one block
# (60 = 7.5 rounds -> 8, twice; 120 = 15 rounds): about one extra round (~1 window-time of 8 lanes) per machine. The layout
# is not changed for it; the owner chose 2 segments so that a lost container costs at most half a machine's windows.
SEGMENT = PUSH_EVERY // MACHINES
N_SEEDS = 5
TRAILER = "Co-Authored-By: Claude <noreply@anthropic.com>"     # session-independent (R13 hard-coded one session URL)
PUSH_WAITS = (0, 2, 4, 8, 16)                       # seconds before each push attempt of _commit
SNAPSHOT_FILES = ("interruptions.log", "heartbeat", "lane_failures.log", "chrome.sha256", "environment.json")   # M4: local files the gate copies into a commit


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


# ---- self-binding (leakage-1, phase B review H3a): the process must be the code the pull delivered --------------------
_THREE = (Path(__file__).resolve(), Path(ff.__file__).resolve(), PIPE / "claim14.py")


def locked_paths() -> tuple[Path, ...]:
    """Every file of lock_r14's locked set (``lock_r14.real_cfg().files()``: the R14 modules, the import closure incl.
    abr_v2/src/abr, the harness directory, the ops scripts, RP14_WORKER.md ...), plus this file, from_findings14.py and
    claim14.py (which are in the set once the freeze has moved them). Cheap: about 300 small files."""
    import lock_r14
    cfg = lock_r14.real_cfg()
    try:
        names = cfg.files()
    except FileNotFoundError as e:
        raise SystemExit(f"cannot list the locked set: {e.filename} is missing in {cfg.repo}") from None
    return tuple(dict.fromkeys([*_THREE, *(cfg.repo / f for f in names)]))


try:
    BOUND_PATHS = locked_paths()                     # fixed at import
    BOUND_FULL = True
except SystemExit:                                   # a sparse checkout: dry / protocol / log commands still work, play and score do not
    BOUND_PATHS, BOUND_FULL = _THREE, False


_BOUND_ROOT = REPO.resolve()                         # the checkout the binding keys are relative to (REPO may be swapped by the self-test)


def _key(p: Path) -> str:
    try:
        return p.resolve().relative_to(_BOUND_ROOT).as_posix()
    except ValueError:
        return p.name


def _bound_hashes(paths: tuple[Path, ...] | None = None) -> dict[str, str]:
    return {_key(p): (_sha(p) if p.is_file() else "") for p in (BOUND_PATHS if paths is None else paths)}


BOUND_AT_IMPORT = _bound_hashes()                   # sha256 of every locked file (and the gate, from_findings14, claim14) as imported
EXIT_CHANGED = 4                                    # "gate changed after pull; restart required": the keeper restarts it
EXIT_LOCAL_SHARD = 5                                # final refused: this host's own shard is still running


def _ops_log(name: str, text: str) -> None:
    d = OPS_ROOT / name
    d.mkdir(parents=True, exist_ok=True)
    with (d / "interruptions.log").open("a") as fh:
        fh.write(f"{_now()} {text}\n")


def check_bound(ops: str, bound: dict[str, str] | None = None) -> None:
    """After a pull: if ANY file of the locked set (BOUND_PATHS: the harness, the claim, the specs, the abr package ...)
    differs from what this process imported, log 'gate changed after pull; restart required' to the ops log and exit 4
    (a process holding pre-amendment code or constants must not play or score; the keeper restarts it and its lock check
    then decides). ``bound`` is for the self-test."""
    now = _bound_hashes()
    was = BOUND_AT_IMPORT if bound is None else bound
    changed = sorted(k for k in was if was[k] != now.get(k))
    if changed:
        _ops_log(ops, f"gate changed after pull; restart required ({', '.join(changed)})")
        print(f"gate changed after pull; restart required ({', '.join(changed)})", flush=True)
        raise SystemExit(EXIT_CHANGED)


def local_shard_procs(proc: Path = Path("/proc")) -> list[tuple[int, list[str]]]:
    """Processes of this host that run ``gate_r14.py shard ...``: an interpreter whose argument vector holds a script of that
    basename followed later by 'shard' (a /proc scan on argv, as rp14_m0_restore.sh does; no ps, no pgrep -f). This
    process itself is skipped."""
    out = []
    for d in proc.glob("[0-9]*"):
        if d.name == str(os.getpid()):
            continue
        try:
            argv = [a for a in (d / "cmdline").read_bytes().decode(errors="replace").split("\0") if a]
        except OSError:
            continue
        if len(argv) < 3 or Path(argv[0]).name.rstrip("0123456789.") not in ("python", "sh", "bash", "dash"):
            continue
        k = next((j for j, a in enumerate(argv[1:], 1) if Path(a).name == "gate_r14.py"), None)
        if k is not None and "shard" in argv[k + 1:]:
            out.append((int(d.name), argv))
    return out


def _script(name: str) -> Path:
    """A pipeline script (all of them live next to the pipeline modules since the layout move)."""
    return PIPE / name


def week(kind: str) -> dt.date:
    return dt.date.fromisoformat(json.loads(DRAW.read_text())[kind])


def protocol_problems(machines: int | None = None, push_every: int | None = None, windows: int | None = None
                      ) -> list[str]:
    """Inconsistencies of the browser constants (empty = consistent). Rules: RP_WINDOWS % PUSH_EVERY == 0;
    PUSH_EVERY % MACHINES == 0 (a segment gives every machine the same number of windows); the per-machine segment
    SEGMENT = PUSH_EVERY // MACHINES is a multiple of N_SEEDS (every machine-seed cell is whole within a segment); equal
    loads; every machine plays all N_SEEDS ML seeds (``ff.seed_coverage``)."""
    m = MACHINES if machines is None else machines
    pe = PUSH_EVERY if push_every is None else push_every
    n = RP_WINDOWS if windows is None else windows
    out = []
    if not isinstance(m, int) or m < 1 or not isinstance(pe, int) or pe < 1:
        return ["MACHINES and PUSH_EVERY must be positive integers"]
    if n % pe:
        out.append(f"RP_WINDOWS {n} is not a multiple of PUSH_EVERY {pe}")
    if pe % m:
        out.append(f"PUSH_EVERY {pe} is not a multiple of MACHINES {m}: a segment would give machines unequal windows")
    elif (pe // m) % N_SEEDS:
        out.append(f"the per-machine segment PUSH_EVERY // MACHINES = {pe // m} is not a multiple of {N_SEEDS} seeds: "
                   "a machine-seed cell would be split across segments")
    if n % pe == 0 and len(SEGMENT_DEADLINE_H) != n // pe:
        out.append(f"SEGMENT_DEADLINE_H {SEGMENT_DEADLINE_H} has {len(SEGMENT_DEADLINE_H)} entries but there are {n // pe} segments")
    if list(SEGMENT_DEADLINE_H) != sorted(SEGMENT_DEADLINE_H) or any(h <= 0 for h in SEGMENT_DEADLINE_H):
        out.append(f"SEGMENT_DEADLINE_H {SEGMENT_DEADLINE_H} must be positive and increasing")
    if n % m:
        out.append(f"RP_WINDOWS {n} is not a multiple of MACHINES {m}: unequal loads")
    else:
        loads = Counter(ff.owner14(i, m, N_SEEDS) for i in range(n))
        if len(loads) != m or len(set(loads.values())) != 1:
            out.append(f"loads are not equal across the {m} machines: {sorted(set(loads.values()))}")
    cov = ff.seed_coverage(m, n)
    short = sorted(k for k, sd in cov.items() if len(sd) != N_SEEDS)
    if short:
        out.append(f"machines {short[:5]} do not rotate through all {N_SEEDS} ML seeds (machine/seed confound)")
    return out


def protocol_table(machines: int | None = None, push_every: int | None = None, windows: int | None = None) -> dict[str, Any]:
    """The layout the constants give: loads, segments and the per-machine-seed cells (printed by ``protocol``)."""
    m = MACHINES if machines is None else machines
    pe = PUSH_EVERY if push_every is None else push_every
    n = RP_WINDOWS if windows is None else windows
    loads = Counter(ff.owner14(i, m, N_SEEDS) for i in range(n))
    cell = Counter((ff.owner14(i, m, N_SEEDS), i % N_SEEDS) for i in range(n))
    seg = Counter((ff.owner14(i, m, N_SEEDS), i // pe, i % N_SEEDS) for i in range(n))
    return {"machines": m, "push_every": pe, "windows": n, "windows_per_machine": sorted(set(loads.values())),
            "segments": n // pe, "segment_windows_per_machine": pe // m,
            "windows_per_machine_seed": sorted(set(cell.values())), "windows_per_machine_seed_segment": sorted(set(seg.values()))}


# ------------------------------------------------------------------------------------------------ looks and checks
def _events(text: str) -> list[dict[str, Any]]:
    return [e for e in (json.loads(x) for x in text.splitlines() if x.strip()) if e.get("prereg") == PREREG]


def _committed(path: str) -> str:
    return subprocess.run(["git", "-C", str(REPO), "show", f"HEAD:{path}"], capture_output=True, text=True,
                          check=True).stdout


def _committed_looks() -> list[dict[str, Any]]:
    return _events(_committed("pipeline/TEST_LOOKS.jsonl"))


def _local_looks() -> list[dict[str, Any]]:
    return _events(LOOKS_FILE.read_text()) if LOOKS_FILE.exists() else []


def _ledger_abandoned(kind: str) -> bool:
    """A committed LEDGER ``abandoned`` event for this look closes it (leakage-5). Missing LEDGER = none."""
    try:
        text = _committed("pipeline/LEDGER.jsonl")
    except subprocess.CalledProcessError:
        return False
    for x in text.splitlines():
        try:
            e = json.loads(x)
        except json.JSONDecodeError:
            continue
        if e.get("event") == "abandoned" and e.get("prereg") == PREREG and e.get("kind") in (kind, None):
            return True
    return False


def _consts(kind: str) -> dict[str, Any]:
    if kind == RP_KIND:
        return {"windows": RP_WINDOWS, "machines": MACHINES, "push_every": PUSH_EVERY, "order_seed": ORDER_SEED}
    return {"windows": SIM_WEEKS[kind]}


def _verify_look(kind: str, h: str) -> None:
    """The committed record of the look: logged exactly once for THIS candidate and draw, not closed, bound to the
    current lock and constants (or amended). Cheap enough to run before every segment."""
    looks = _committed_looks()
    ff.check_looks14(looks, kind)
    if _ledger_abandoned(kind):
        raise SystemExit(f"look {kind!r} is abandoned in the LEDGER: refusing")
    idx = next(k for k, e in enumerate(looks) if e["event"] == "logged" and e.get("kind") == kind)
    look = looks[idx]
    if look.get("candidate_file_sha256") != h:
        raise SystemExit(f"no committed {kind} look logged for this candidate: refusing")
    if look.get("draw_sha256") != _sha(DRAW):
        raise SystemExit("the draw file differs from the one logged with the look: refusing")
    ff.check_gate_vs_look(look, looks[idx + 1:], lock_sha256=_sha(LOCK), consts=_consts(kind))


def _checks(kind: str) -> str:
    if DRAFT:
        raise SystemExit("gate_r14.py is a DRAFT (DRAFT = True): it runs no sealed command until the freeze commit settles "
                         "the TODO(D...) lines and sets DRAFT = False")
    if kind == RP_KIND and (bad := protocol_problems()):
        raise SystemExit("protocol constants are inconsistent: " + "; ".join(bad))
    for lock in LOCKS:
        if subprocess.run([sys.executable, str(_script(lock)), "check"]).returncode != 0:
            raise SystemExit(f"{lock} check failed: refusing")
    h = _sha(CANDIDATE)
    _verify_look(kind, h)
    return h


def _week_windows(kind: str, n: int) -> list[Any]:
    """Build (once) and load the drawn week; called only after every check."""
    import puffer6
    from puffer4 import CACHE
    puffer6.FIRST_DAY[kind], puffer6.KEEP6[kind] = week(kind), n
    puffer6.SEALED_OK = True
    if kind == RP_KIND:                                           # T4: a player never builds the browser week, it verifies the committed cache
        verify_week_cache(CACHE)
    elif not (CACHE / f"windows6_{kind}.npz").exists():
        puffer6.build(kind)
    return puffer6.load(kind, list(range(n)))


def _sha_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for blk in iter(lambda: fh.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def cache_record() -> dict[str, str]:
    """{file name: sha256} from the committed record (``sha256sum`` format); refuses if it is missing or incomplete."""
    if not CACHE_REC.is_file():
        raise SystemExit(f"{CACHE_REC.name} (pipeline/p14/week_cache) is missing: the coordinator has not built and committed the week cache "
                         "(`gate_r14.py build-cache`); a player never builds the week: refusing")
    rec = {}
    for x in CACHE_REC.read_text().splitlines():
        parts = x.split()
        if len(parts) == 2:
            rec[parts[1].lstrip("*")] = parts[0]
    if sorted(rec) != sorted(CACHE_FILES):
        raise SystemExit(f"{CACHE_REC.name} names {sorted(rec)}, expected {sorted(CACHE_FILES)}: refusing")
    return rec


def verify_week_cache(live: Path, expect: str = "") -> dict[str, str]:
    """The installed week cache in ``live`` (datasets/puffer) must be byte-identical to the committed one: sha256 of both
    files equal the record, the record's meta was made for THIS draw, and (if given) the npz hash equals ``expect`` (the hash
    the coordinator sent in the LAUNCH message). Never builds anything."""
    rec = cache_record()
    if expect and rec["windows6_rp14.npz"] != expect:
        raise SystemExit(f"committed week cache sha256 {rec['windows6_rp14.npz']} differs from the LAUNCH message's {expect}: refusing")
    meta = json.loads(CACHE_META.read_text()) if CACHE_META.is_file() else {}
    if meta.get("draw_sha256") != _sha(DRAW):
        raise SystemExit("the week cache was not built for this draw file (meta draw_sha256 differs): refusing")
    for name in CACHE_FILES:
        f = live / name
        if not f.is_file():
            raise SystemExit(f"{f} is not installed: run `sh pipeline/keeper_r14.sh install-cache` (a player never builds the week)")
        if _sha_file(f) != rec[name]:
            raise SystemExit(f"{f} differs from the committed cache (sha256 record {rec[name]}): refusing")
    return rec


def cmd_build_cache(commit: bool = True) -> None:
    """Coordinator, once, after draw_r14.py and the logged rp14 look, before the LAUNCH line: build the drawn week with
    puffer6.build (the ~1 h step every worker used to do), keep the first RP_WINDOWS windows, copy the two files to
    ``WEEK_CACHE``, record their sha256 (CACHE_REC) and the draw hash (CACHE_META), and commit them with ``git add -f`` (the
    repository ignores *.npz). Prints the line for the LAUNCH message. Refuses if a record exists or a table is already live."""
    h = _checks(RP_KIND)
    if CACHE_REC.exists():
        raise SystemExit(f"{CACHE_REC.name} exists: the week cache is built once (remove it only by a committed amendment)")
    import numpy as np
    import puffer6
    from puffer4 import CACHE
    live = [CACHE / n for n in CACHE_FILES]
    if any(f.exists() for f in live):
        raise SystemExit(f"{[str(f) for f in live if f.exists()]} already exists: a table that was not built by this command "
                         "cannot be committed; move it away first")
    puffer6.FIRST_DAY[RP_KIND], puffer6.KEEP6[RP_KIND] = week(RP_KIND), RP_WINDOWS
    puffer6.SEALED_OK = True
    t0 = time.time()
    puffer6.build(RP_KIND)
    secs = round(time.time() - t0)
    z = np.load(CACHE / CACHE_FILES[0])
    names = [str(x) for x in z["names"]]
    if len(names) != RP_WINDOWS or len(set(names)) != RP_WINDOWS:
        raise SystemExit(f"the built week holds {len(names)} windows ({len(set(names))} distinct), expected {RP_WINDOWS}: refusing to commit")
    WEEK_CACHE.mkdir(parents=True, exist_ok=True)
    for n in CACHE_FILES:
        shutil.copyfile(CACHE / n, WEEK_CACHE / n)
    rec = {n: _sha_file(WEEK_CACHE / n) for n in CACHE_FILES}
    CACHE_REC.write_text("".join(f"{rec[n]}  {n}\n" for n in CACHE_FILES))
    CACHE_META.write_text(json.dumps({"kind": RP_KIND, "week": week(RP_KIND).isoformat(), "draw_sha256": _sha(DRAW),
                                      "candidate_file_sha256": h, "windows": len(names), "seen": int(z["total_windows"]),
                                      "build_seconds": secs, "bytes": {n: (WEEK_CACHE / n).stat().st_size for n in CACHE_FILES},
                                      "sha256": rec, "utc": _now()}, indent=1) + "\n")
    print(f"built {len(names)} windows ({int(z['total_windows'])} seen) in {secs} s; "
          f"{sum((WEEK_CACHE / n).stat().st_size for n in CACHE_FILES)} bytes", flush=True)
    if commit:
        _commit(f"RP14 week cache ({len(names)} windows, sha256 {rec[CACHE_FILES[0]]}; built by the coordinator, not inspected)",
                [WEEK_CACHE / n for n in (*CACHE_FILES, CACHE_REC.name, CACHE_META.name)])
    print(f"WEEKCACHE {rec[CACHE_FILES[0]]}   (put this sha256 into the LAUNCH message and the LAUNCH file line)", flush=True)


def ml_specs() -> dict[str, Any]:
    import cand13
    return cand13.specs(CAND_NAME)


def pool_specs() -> dict[str, Any]:
    """The comparators' specs: the claim's ten (``from_findings14.comparator_specs14``: R13's six, TTP-MPC and the three
    stall-conservative fixed specs). Their labels must equal ``claim14.comparators()``."""
    import claim14
    out = ff.comparator_specs14()
    if sorted(out) != sorted(claim14.comparators()):
        raise SystemExit(f"the pool {sorted(out)} differs from the claim's comparators {sorted(claim14.comparators())}")
    return out


@contextmanager
def git_lock() -> Iterator[None]:
    """The git lock of this clone (<git dir>/r14_git.lock, the file rp14_final_poller.sh locks around its fetch). The final
    poller's worktree sets $RP14_GIT_LOCK to the playing clone's lock, so a fetch there and a pull here never overlap."""
    env = os.environ.get("RP14_GIT_LOCK")
    if env:
        d = Path(env)
    else:
        gd = subprocess.run(["git", "-C", str(REPO), "rev-parse", "--absolute-git-dir"], capture_output=True, text=True)
        d = (Path(gd.stdout.strip()) if gd.returncode == 0 and gd.stdout.strip() else REPO / ".git") / "r14_git.lock"
    with open(d, "w") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh, fcntl.LOCK_UN)


def _git(*a: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True)


def _branch() -> str:
    """The branch of this clone; in the final poller's detached worktree $RP14_BRANCH (the poller sets it), else 'main'."""
    b = subprocess.run(["git", "-C", str(REPO), "branch", "--show-current"], capture_output=True, text=True,
                       check=True).stdout.strip()
    return b or os.environ.get("RP14_BRANCH") or "main"


EXIT_PUSH = 6                                       # the last push failed after the retries: the record is committed locally only
EXIT_GIT = 7                                        # a pull failed (conflict, ref lock, no network): rebase aborted, nothing played


def _pull(strict: bool = True) -> bool:
    """``git pull --rebase --autostash`` with its exit status checked (phase B review M4). On failure the rebase is aborted
    (a half-done rebase would leave later commits on a detached HEAD) and, if ``strict``, the gate exits 7 (the keeper
    restarts it); with ``strict=False`` (inside the push retries) False is returned."""
    r = _git("pull", "-q", "--rebase", "--autostash", "origin", _branch())
    if r.returncode == 0:
        return True
    _git("rebase", "--abort")
    print(f"git pull failed (exit {r.returncode}): {(r.stderr or r.stdout).strip()[:300]}", flush=True)
    if strict:
        raise SystemExit(EXIT_GIT)
    return False


def _ahead() -> bool:
    """True if HEAD holds commits that origin/<branch> lacks (or origin/<branch> is unknown)."""
    r = _git("rev-list", "--count", f"origin/{_branch()}..HEAD")
    return r.returncode != 0 or int(r.stdout.strip() or 0) > 0


def _commit(msg: str, paths: list[Path], copies: Sequence[tuple[Path, Path]] = ()) -> None:
    """Commit exactly ``paths`` (pathspec commit, L10: anything else staged on the clone stays out) and push, retrying after
    a pull. ``copies`` = (local file, committed copy): under the lock each existing local file is copied onto its
    committed path first (M4: heartbeat, lane_failures.log ... stay untracked on the clone and never meet an autostash).
    A push that still fails exits 6 (M2): the shard is NOT finished, the keeper re-runs it and the commit is pushed then;
    a commit already made locally is pushed too when nothing new is staged."""
    body = f"{msg}\n\n{TRAILER}"
    with git_lock():
        allp = [*paths]
        for src, dst in copies:
            if src.is_file():
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)
                allp.append(dst)
        r = _git("add", "-f", "--", *map(str, allp))
        if r.returncode != 0:
            raise SystemExit(f"git add failed: {r.stderr.strip()[:300]}")
        changed = _git("diff", "--cached", "--quiet", "--", *map(str, allp)).returncode != 0
        if changed:
            r = _git("commit", "-q", "-m", body, "--", *map(str, allp))
            if r.returncode != 0:
                raise SystemExit(f"git commit failed: {(r.stderr or r.stdout).strip()[:300]}")
        elif not _ahead():
            return
        for wait in PUSH_WAITS:
            time.sleep(wait)
            _pull(strict=False)
            if _git("push", "-q", "origin", f"HEAD:refs/heads/{_branch()}").returncode == 0:
                return
    print("push failed after retries; the record is committed locally; exit 6 (the keeper re-runs the shard)", flush=True)
    raise SystemExit(EXIT_PUSH)


def _log(kind: str, extra: dict[str, Any]) -> None:
    if DRAFT:
        raise SystemExit("gate_r14.py is a DRAFT: nothing is logged until the freeze (DRAFT = False)")
    if any(e["event"] == "logged" and e.get("kind") == kind for e in _local_looks()):
        raise SystemExit(f"the {kind} look is already logged: a look is logged once")
    import claim14
    with LOOKS_FILE.open("a") as fh:
        fh.write(json.dumps({"prereg": PREREG, "event": "logged", "kind": kind, "candidate": CANDIDATE.name,
                             "candidate_file_sha256": _sha(CANDIDATE), "lock_sha256": _sha(LOCK),
                             "week": week(kind).isoformat(), "draw_sha256": _sha(DRAW),
                             "gate_file_sha256": _sha(Path(__file__)), "bootstrap_seeds": [claim14.SEED_DECIDE, claim14.SEED_REPORT],
                             **extra, "utc": _now()}) + "\n")
    print(f"logged the {kind} look; commit and push pipeline/TEST_LOOKS.jsonl before running it")


# ------------------------------------------------------------------------------------------------ simulator
def _sim_play(wins: list[Any], specs: dict[str, Any], path: Path) -> list[dict[str, Any]]:
    """Every window under every spec (r13.play_one), resumable; rows {"i", "name", "m": {label: metrics}}."""
    from concurrent.futures import ProcessPoolExecutor
    done: dict[int, dict[str, Any]] = {}
    if path.exists():
        ff.repair_jsonl(path)                                     # L3
        for e in ff.read_jsonl(path):
            done[e["i"]] = e
        bad = [i for i, e in done.items() if i >= len(wins) or e.get("name") != wins[i].name]
        if bad:                                                   # L6: a resumed file must belong to this week
            raise SystemExit(f"{path} holds {len(bad)} rows that do not match this week's windows (first {sorted(bad)[:5]}): refusing")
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
    import claim14
    ml = ml_specs()
    specs = {**ml, **pool_specs()}
    rows = _sim_play(wins, specs, out / "rows.jsonl")
    comps = {c: c for c in claim14.comparators()}
    return (claim14.sim_target(rows, sorted(ml), comps, claim14.SEED_DECIDE),
            claim14.sim_target(rows, sorted(ml), comps, claim14.SEED_REPORT))


def cmd_dry(n: int = 40, compare: str = "", allow_partial: bool = False, allow_new_metrics: bool = False) -> None:
    """The simulator look's code path on RP9's week (development data since R11-start), ``n`` windows (default 40);
    not recorded. Rows go to $GATE_DRY_OUT (default p14_runs/s14_dry). With ``compare`` (a development rows file or
    directory) the rows are then compared value by value (``dry_compare_r14``); any difference exits non-zero. The rows
    file is resumable, so GATE_DRY_OUT must be empty for a real comparison."""
    import r9
    import r11  # noqa: F401  (registers rp9)
    out = Path(os.environ.get("GATE_DRY_OUT") or PIPE / "p14_runs" / "s14_dry")
    split = os.environ.get("GATE_DRY_SPLIT", "rp9")               # development splits only (r9.windows refuses others)
    if split not in ("rp9", "dev6", "devcheck", "trainsel"):
        raise SystemExit(f"GATE_DRY_SPLIT {split!r} is not a development split")
    t1, t2 = sim_score(r9.windows(split, list(range(n))), out)
    summary = {f"dry_{split}_{n}": True, "passed": t1["passed"], "of": t1["of"], "second_seed_passed": t2["passed"],
               "sup_passed": t1.get("sup_passed"), "sup_of": t1.get("sup_of"), "ni_passed": t1.get("ni_passed"), "ni_of": t1.get("ni_of")}
    print(json.dumps(summary))
    (out / "summary.json").write_text(json.dumps({"summary": summary, "decide": t1, "report": t2}, indent=1, default=str))
    if compare:
        import dry_compare_r14
        rc = dry_compare_r14.run(out / "rows.jsonl", Path(compare), allow_partial=allow_partial, allow_new_metrics=allow_new_metrics,
                                 out=str(out / "dry_compare.json"))
        if rc:
            raise SystemExit(rc)


def cmd_sim(kind: str) -> None:
    if kind not in SIM_WEEKS:
        raise SystemExit(f"simulator weeks: {sorted(SIM_WEEKS)}")
    h = _checks(kind)
    if kind == "test14" and not any(e["event"] == "result" and e["kind"] == "confirm14" and e.get("PASS")
                                    for e in _committed_looks()):
        raise SystemExit("test14 runs only after a committed confirm14 PASS: refusing")
    n = SIM_WEEKS[kind]
    wins = _week_windows(kind, n)
    out = PIPE / "p14_runs" / f"sealed_{kind}"
    out.mkdir(parents=True, exist_ok=True)
    t1, t2 = sim_score(wins, out)
    import claim14
    (out / "look.json").write_text(json.dumps({f"seed_{claim14.SEED_DECIDE}": t1, f"seed_{claim14.SEED_REPORT}": t2},
                                              indent=1))
    res = {"prereg": PREREG, "event": "result", "kind": kind, "final": True, "candidate": CANDIDATE.name,
           "candidate_file_sha256": h, "n_windows": n, "PASS": t1["PASS"], "passed": t1["passed"],
           "of": t1["of"], "second_seed_PASS": t2["PASS"], "second_seed_passed": t2["passed"], "utc": _now()}
    with LOOKS_FILE.open("a") as fh:
        fh.write(json.dumps(res) + "\n")
    print(json.dumps(res), flush=True)
    _commit(f"{PREREG} simulator look {kind} ({n} windows): {'PASS' if t1['PASS'] else 'FAIL'}, "
            f"{t1['passed']} of {t1['of']} tests", [LOOKS_FILE, out / "look.json", out / "rows.jsonl"])


# ------------------------------------------------------------------------------------------------ browser
def owner(i: int) -> int:
    return ff.owner14(i, MACHINES, N_SEEDS)


def _owner2(i: int, machines: int) -> int:
    return ff.owner14(i, machines, N_SEEDS)


def read_rows(p: Path) -> list[dict[str, Any]]:
    """The complete rows of a JSON-lines file; a half-written last line (a killed process) is ignored (L3)."""
    return ff.read_jsonl(p)


def check_identity(rows: list[dict[str, Any]], wins: list[Any]) -> None:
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


def _rp_prepare() -> tuple[str, list[Any], dict[str, Any]]:
    h = _checks(RP_KIND)
    if not BOUND_FULL:
        raise SystemExit("the locked set could not be listed at import (a file is missing): the gate cannot bind its code; refusing")
    if not HARNESS.is_dir():
        raise SystemExit(f"{HARNESS} does not exist: realplayer14 is part of the freeze (PIPELINE_R14 6.3)")
    sys.path.insert(0, str(HARNESS))
    os.environ["RP14_ML"] = CAND_NAME
    import claim14
    from control import COMPARATORS
    if tuple(sorted(COMPARATORS)) != tuple(sorted(claim14.comparators())):
        raise SystemExit(f"the harness plays {sorted(COMPARATORS)} but the claim tests {sorted(claim14.comparators())}")
    wins = _week_windows(RP_KIND, RP_WINDOWS)
    slots = {"ml": lambda i: f"ml_s{i % N_SEEDS}", **{c: c for c in COMPARATORS}}
    OUT.mkdir(parents=True, exist_ok=True)
    return h, wins, slots


def _write_shard(machine: int) -> list[Path]:
    SHARD_DIR.mkdir(parents=True, exist_ok=True)
    mine = [r for r in read_rows(OUT / "rows.jsonl") if owner(r["i"]) == machine]
    rows_p, logs_p = SHARD_DIR / f"m{machine}.jsonl", SHARD_DIR / f"m{machine}.logs.jsonl.gz"
    lost = sorted({r["i"] for r in read_rows(rows_p)} - {r["i"] for r in mine})          # M3: never overwrite pushed rows
    if lost:
        raise SystemExit(f"{rows_p.name} on disk holds windows {lost[:5]} that rows.jsonl lacks: refusing to overwrite "
                         "pushed rows (a clone behind origin? pull first)")
    rows_p.write_text("".join(json.dumps(r) + "\n" for r in sorted(mine, key=lambda r: r["i"])))
    keep = {r["i"] for r in mine}
    last: dict[int, dict[str, Any]] = {}
    for entry in log_lines(Path(str(OUT / "rows.jsonl") + ".logs.jsonl.gz")):
        if entry.get("i") in keep:
            last[entry["i"]] = entry                     # L2: the LAST entry of a window is the play its row came from
    with gzip.open(logs_p, "wt") as fo:
        for i in sorted(last):
            fo.write(json.dumps(last[i]) + "\n")
    return [rows_p, logs_p]


def _foreign(rows: list[dict[str, Any]], machine: int, name: str) -> None:
    bad = ff.foreign_windows([r["i"] for r in rows], machine, MACHINES, _owner2)
    if bad:
        raise SystemExit(f"{name} holds window {bad[0]}, which is not machine {machine}'s: refusing")


def restore_own(machine: int) -> int:
    rows_p = OUT / "rows.jsonl"
    ff.repair_jsonl(rows_p)                                       # L3: no append onto a half-written line
    have = {r["i"] for r in read_rows(rows_p)}
    back = [r for r in read_rows(SHARD_DIR / f"m{machine}.jsonl") if r["i"] not in have]
    _foreign(back, machine, f"m{machine}.jsonl")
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


def browser_sha256() -> str:
    """The sha256 of the RAM Chromium that played (realplayer14 harness.chrome_sha256); 'unavailable' if it cannot be hashed."""
    try:
        import harness
        return harness.chrome_sha256()
    except Exception as e:  # noqa: BLE001  (a missing browser is reported, the keeper's quick_check refuses to play without it)
        return f"unavailable ({type(e).__name__})"


def _environment() -> dict[str, Any]:
    """Python version, package versions and the sha256 of `pip freeze` (lock_r14.environment_record): every shard commit
    carries it (PREREG_R14 section 5)."""
    import lock_r14
    return lock_r14.environment_record()


def _sync(machine: int, h: str) -> None:
    """Pull (under the git lock, exit status checked), then refuse if any locked file changed under this process (exit 4)
    or the look no longer binds this gate."""
    with git_lock():
        _pull()
    check_bound(f"m{machine}")
    _verify_look(RP_KIND, h)


def cmd_shard(machine: int, lanes: int) -> None:
    h, wins, slots = _rp_prepare()
    from play import play
    if not 0 <= machine < MACHINES:
        raise SystemExit(f"machine {machine} is not one of the {MACHINES}")
    import harness
    if harness.chrome_override():                                  # L5: the pin comes from the code, never from the environment
        raise SystemExit("RP14_CHROME_SRC / RP14_CHROME_SHA override the pinned Chromium: refusing to play")
    ops = OPS_ROOT / f"m{machine}"
    ops.mkdir(parents=True, exist_ok=True)
    _sync(machine, h)                                              # M3: pull BEFORE restore_own, so pushed rows are restored
    print(f"machine {machine}: {restore_own(machine)} pushed rows restored", flush=True)
    check_identity(read_rows(OUT / "rows.jsonl"), wins)
    segments = [*range(PUSH_EVERY, RP_WINDOWS, PUSH_EVERY), RP_WINDOWS]
    for k, n in enumerate(segments):
        if k:
            _sync(machine, h)
        play(wins[:n], slots, lanes, OUT / "rows.jsonl", order_seed=ORDER_SEED, only=lambda i: owner(i) == machine,
             fail_log=ops / "lane_failures.log")
        check_identity(read_rows(OUT / "rows.jsonl"), wins)
        chrome_sha = browser_sha256()
        (ops / "chrome.sha256").write_text(chrome_sha + "\n")
        (ops / "environment.json").write_text(json.dumps({**_environment(), "chrome_sha256": chrome_sha}, indent=1) + "\n")   # L9
        copies = [(ops / name, ops / "committed" / name) for name in SNAPSHOT_FILES]
        _commit(f"RP14 machine {machine}: its windows below {n} played (not inspected); browser sha256 {chrome_sha}",
                _write_shard(machine), copies)


def merged_rows() -> dict[int, dict[str, Any]]:
    rows: dict[int, dict[str, Any]] = {}
    for f in sorted(SHARD_DIR.glob("m*.jsonl")):
        machine = int(f.name[1:].split(".")[0])
        shard = read_rows(f)
        _foreign(shard, machine, f.name)
        for r in shard:
            rows.setdefault(r["i"], r)
    return rows


def launch_time(ops_root: Path | None = None) -> dt.datetime | None:
    """The launch time the coordinator recorded: the first 'launch <ISO utc>' line of ops/coordinator.log (the poller commits
    the coordinator's local lines there) or, before the poller has synced, of ops/coordinator.local.log (the launch checklist
    writes it there, untracked on the playing clone)."""
    root = OPS_ROOT if ops_root is None else ops_root
    for name in ("coordinator.log", "coordinator.local.log"):
        p = root / name
        if p.is_file():
            for x in p.read_text().splitlines():
                parts = x.split()
                if len(parts) >= 2 and parts[0] == "launch":
                    return dt.datetime.fromisoformat(parts[1].replace("Z", "+00:00"))
    return None


def _claim_matches() -> None:
    """The claim's lost-segment arithmetic must use the gate's layout (claim14.PUSH_EVERY / MACHINES / RP_WINDOWS)."""
    import claim14
    now = (claim14.MACHINES, claim14.PUSH_EVERY, claim14.RP_WINDOWS)
    if now != (MACHINES, PUSH_EVERY, RP_WINDOWS):
        raise SystemExit(f"claim14 (MACHINES, PUSH_EVERY, RP_WINDOWS) = {now} differs from the gate's "
                         f"{(MACHINES, PUSH_EVERY, RP_WINDOWS)}: refusing")


def segment_windows(machine: int, segment: int) -> list[int]:
    """The windows machine ``machine`` plays in segment ``segment`` (segment = i // PUSH_EVERY)."""
    return [i for i in range(segment * PUSH_EVERY, min(RP_WINDOWS, (segment + 1) * PUSH_EVERY)) if owner(i) == machine]


def lost_segments(rows: dict[int, dict[str, Any]], now: dt.datetime | None = None) -> list[tuple[int, int]]:
    """LOST_MACHINE_RULE (claim14, phase B review H2): the (machine, segment) pairs whose windows are not all on origin/main
    when the segment's deadline (SEGMENT_DEADLINE_H[s] hours after the recorded launch time) has passed. They are excluded
    whole. No launch record, or the deadline of a segment not yet passed: that segment is never lost (the final waits).
    A segment that has arrived by the time the final runs is kept, whenever it was pushed."""
    t0 = launch_time()
    now = now or dt.datetime.now(dt.timezone.utc)
    if t0 is None:
        return []
    out = []
    for s_, hours in enumerate(SEGMENT_DEADLINE_H):
        if now < t0 + dt.timedelta(hours=hours):
            continue
        out += [(k, s_) for k in range(MACHINES) if any(i not in rows for i in segment_windows(k, s_))]
    return out


def lost_machines(rows: dict[int, dict[str, Any]], now: dt.datetime | None = None) -> list[int]:
    """The machines that lost every segment (the old whole-machine special case of ``lost_segments``)."""
    pairs = set(lost_segments(rows, now))
    return [k for k in range(MACHINES) if all((k, s_) in pairs for s_ in range(len(SEGMENT_DEADLINE_H)))]


def ff_comparators() -> tuple[str, ...]:
    import claim14
    return claim14.comparators()


def failures_section(rows_l: list[dict[str, Any]]) -> dict[str, Any]:
    """Disclosure of failed windows (D11): their count and indices, and which slot failed in each attempt. ``slot_counts``
    counts the failing slot of every attempt (the row's ``tries`` list: {attempt, slot, class, err}) of the failed windows;
    ``recovered_slot_counts`` the same for the attempts that a later replay recovered. A failed row without a tries list
    counts under 'unknown' (one per row), or under ``failure['slot']`` when the harness names it. The decision logic is
    claim14's."""
    failed = [r for r in rows_l if r.get("failed")]
    slot_counts: Counter[str] = Counter()
    class_counts: Counter[str] = Counter()
    for r in failed:
        tries = r.get("tries") or (r.get("failure") or {}).get("tries") or []
        if not tries:
            slot_counts[str((r.get("failure") or {}).get("slot", "unknown"))] += 1
            class_counts[str((r.get("failure") or {}).get("class", "unknown"))] += 1
        for t in tries:
            slot_counts[str(t.get("slot", "unknown"))] += 1
            class_counts[str(t.get("class", "unknown"))] += 1
    recovered: Counter[str] = Counter(str(t.get("slot", "unknown")) for r in rows_l if not r.get("failed")
                                      for t in (r.get("tries") or []))
    n_slots = len(ff_comparators()) + 1
    ml_tries = sum(c for sl, c in slot_counts.items() if sl.startswith("ml"))
    all_tries = sum(slot_counts.values())
    conc = {"ml_failed_tries": ml_tries, "all_failed_tries": all_tries, "expected_share": 1.0 / n_slots,
            "concentrated": bool(ml_tries >= 3 and all_tries and ml_tries / all_tries > 1.0 / n_slots)}   # PREREG D11, L9
    return {"count": len(failed), "indices": [r["i"] for r in failed], "slot_counts": dict(sorted(slot_counts.items())),
            "ml_concentration": conc,
            "class_counts": dict(sorted(class_counts.items())), "recovered_slot_counts": dict(sorted(recovered.items())),
            "windows_with_recovered_attempts": sum(1 for r in rows_l if not r.get("failed") and r.get("tries"))}


def cmd_final(require_local_shard: bool = False) -> None:
    if require_local_shard and (procs := local_shard_procs()):
        msg = f"final refused: this host's own shard is still running (pid {procs[0][0]}); machine 0 is not done"
        _ops_log("coordinator", msg)
        print(msg, flush=True)
        raise SystemExit(EXIT_LOCAL_SHARD)
    with git_lock():
        _pull()
    check_bound("coordinator")
    h, wins, _ = _rp_prepare()
    import claim14
    _claim_matches()
    rows = merged_rows()
    check_identity(list(rows.values()), wins)
    missing = [i for i in range(RP_WINDOWS) if i not in rows]
    lost = lost_segments(rows) if missing else []
    dead = set(lost)
    missing = [i for i in missing if (owner(i), i // PUSH_EVERY) not in dead]
    if missing:
        print(f"{len(missing)} of {RP_WINDOWS} windows not yet played; nothing scored", flush=True)
        return
    try:
        expected = claim14.exclude_lost(lost, MACHINES, RP_WINDOWS, N_SEEDS, push_every=PUSH_EVERY)["n"] if lost else RP_WINDOWS
    except ValueError as e:                                       # below MIN_ANALYSED, or unbalanced seeds
        print(f"nothing scored: {e}", flush=True)
        raise SystemExit(3) from None
    lost_m = lost_machines(rows) if lost else []
    rows_l = [rows[i] for i in sorted(rows) if (owner(i), i // PUSH_EVERY) not in dead]
    failed_rows = [r for r in rows_l if r.get("failed")]          # D11: failed after the registered retries (with their tries)
    failed = [r["i"] for r in failed_rows]
    good = [r for r in rows_l if not r.get("failed")]
    scored = [r["i"] for r in good]                               # L1: the accounting checks the sets, not only the counts
    real = [{"name": r["name"], "m": r["real"]} for r in good]
    kw = {"lost_segments": lost, "scored": scored}
    try:
        main_ = claim14.final(real, claim14.SEED_DECIDE, expected, failed_rows, **kw)
    except ValueError as e:
        print(f"nothing scored: {e}", flush=True)
        raise SystemExit(3) from None
    second = claim14.final(real, claim14.SEED_REPORT, expected, failed_rows, **kw)
    sim = claim14.final([{"name": r["name"], "m": r["sim"]} for r in good], claim14.SEED_DECIDE, expected, failed_rows, **kw)
    lost_l = [[k, s_] for k, s_ in lost]
    out: dict[str, Any] = {"real": main_, "real_second_seed": second, "sim_not_registered": sim,
                           "failures": failures_section(rows_l), "lost_machines": lost_m, "lost_segments": lost_l}
    if failed:
        out["real_sensitivity_worst_case_ml"] = claim14.final_sensitivity(
            real, [rows[i]["name"] for i in failed], claim14.SEED_DECIDE)
    (OUT / "final.json").write_text(json.dumps(out, indent=1))
    (OUT / "rows_final.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows_l))
    with LOOKS_FILE.open("a") as fh:
        fh.write(json.dumps({"prereg": PREREG, "event": "result", "kind": RP_KIND, "final": True,
                             "candidate": CANDIDATE.name, "candidate_file_sha256": h, "n_windows": expected,
                             "lost_machines": lost_m, "lost_segments": lost_l, "n_excluded": len(failed),
                             "decision": main_["decision"], "PASS": main_["decision"] == "PASS", "passed": main_["passed"],
                             "of": main_["of"], "second_seed_decision": second["decision"], "utc": _now()}) + "\n")
    print(json.dumps({"n": expected, "lost_machines": lost_m, "lost_segments": lost_l, "excluded": len(failed),
                      "decision": main_["decision"], "passed": main_["passed"], "second_seed": second["decision"]}), flush=True)
    _commit(f"RP14 final analysis ({expected} windows, {len(lost)} machine-segments lost, {len(failed)} excluded): "
            f"{main_['decision']}, {main_['passed']} of {main_['of']} tests",
            [LOOKS_FILE, OUT / "final.json", OUT / "rows_final.jsonl", SHARD_DIR])


def cmd_protocol() -> None:
    bad = protocol_problems()
    t = protocol_table()
    print(json.dumps({"DRAFT": DRAFT, "order_seed": ORDER_SEED, **t, "problems": bad}))
    print(f"{t['machines']} machines (machine 0 = the coordinator), {t['windows']} windows: "
          f"{t['windows_per_machine']} per machine in {t['segments']} segments of {t['segment_windows_per_machine']} "
          f"(PUSH_EVERY {t['push_every']}); per machine-seed cell {t['windows_per_machine_seed']}, "
          f"per segment {t['windows_per_machine_seed_segment']}; " + ("CONSISTENT" if not bad else "PROBLEMS: " + "; ".join(bad)))


def main() -> None:
    lanes = int(sys.argv[sys.argv.index("--lanes") + 1]) if "--lanes" in sys.argv else LANES
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "log-sim" and len(sys.argv) == 3 and sys.argv[2] in SIM_WEEKS:
        _log(sys.argv[2], {"windows": SIM_WEEKS[sys.argv[2]]})
    elif cmd == "log-rp":
        if bad := protocol_problems():
            raise SystemExit("protocol constants are inconsistent: " + "; ".join(bad))
        _log(RP_KIND, _consts(RP_KIND))
    elif cmd == "build-cache":
        cmd_build_cache()
    elif cmd == "dry":
        rest = [a for a in sys.argv[2:] if a not in ("--allow-partial", "--allow-new-metrics")]
        cmp_ = ""
        if "--compare" in rest:
            k = rest.index("--compare")
            if k + 1 >= len(rest):
                raise SystemExit("--compare needs a path")
            cmp_ = rest[k + 1]
            del rest[k:k + 2]
        cmd_dry(int(rest[0]) if rest else 40, cmp_, "--allow-partial" in sys.argv, "--allow-new-metrics" in sys.argv)
    elif cmd == "protocol":
        cmd_protocol()
    elif cmd == "sim" and len(sys.argv) == 3:
        cmd_sim(sys.argv[2])
    elif cmd == "shard" and "--machine" in sys.argv:
        cmd_shard(int(sys.argv[sys.argv.index("--machine") + 1]), lanes)
    elif cmd == "final":
        cmd_final("--require-local-shard" in sys.argv)
    elif cmd == "--self-test":
        from gate_r14_selftest import run
        raise SystemExit(run(sys.modules[__name__]))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
