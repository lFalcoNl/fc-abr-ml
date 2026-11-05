#!/usr/bin/env python3
"""R14 dash.js launch gate: plays ONE segment (60 windows) of ONE machine, scores it, commits and pushes it. Idempotent.

    python3 pipeline/realdash14/launch/gate14.py run --list WINDOWS.json --freeze FREEZE.json --machine K --segment S
                  [--machine-file mKK.json] [--lanes L] [--outdir realdash14/runs/r14] [--dry-run]
    python3 pipeline/realdash14/launch/gate14.py stamp          # called by runner_setup.sh after a passing selfcheck

WINDOWS.json : {"week": "rp13", "windows": [window index at list position 0, 1, 2, ...]}   (the drawn list has the same shape)
FREEZE.json  : {"commit": "<full sha every machine runs>", ...}   (the freeze's launch commit)
mKK.json     : optional, draw14's per-machine file {"machine", "segments": [[{"i": <list position>, "arm_order": [...]}]]}; its arm
               orders replace play14's seeded shuffle (checked against the owner rule: the positions must be this machine's).

Owner rule: list position i belongs to machine (i // 5) % 50. A machine plays 120 windows = its positions in list order, segment s =
positions [60 s, 60 s + 60) of its own list. Env RD14_SEG_LEN (TEST ONLY) shortens the segment, RD14_MACHINES likewise is NOT honoured.

Exit codes: 0 segment complete, scored and pushed (or dry run); 2 refused by a hard gate (fatal, nothing played); 4 play failed
(retryable: the keeper re-runs, finished windows are kept); 5 scoring problem (fatal); 6 push failed (retryable); 7 another play holds the lock.
"""
from __future__ import annotations

import argparse
import fcntl
import gzip
import json
import os
import re
import select
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
MACHINES, BLOCK, SEG_LEN_DEFAULT, PLAY_S = 50, 5, 60, 100
STAMP = Path(os.environ.get("RD14_STAMP", "/tmp/rd14_setup_ok"))
LOCKFILE = Path("/tmp/rd14_play.lock")
PLAYPID = Path("/tmp/rd14_play.pid")
STALL_S = 45 * 60                                   # no output line from play14 for this long: the play is killed (retryable)
RUNS_REL = "realdash14/runs/r14"
ARMS = ("dashjs_throughput", "dashjs_bola", "robustmpc", "fugu", "ml")


class Refuse(Exception):
    """A hard gate failed: exit 2."""


def say(msg: str) -> None:
    print(f"GATE {time.strftime('%H:%M:%S', time.gmtime())}Z {msg}", flush=True)


def sh(*cmd: str, cwd: Path = REPO, check: bool = False, env: dict | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=check, env=env)


def seg_len() -> int:
    return int(os.environ.get("RD14_SEG_LEN", SEG_LEN_DEFAULT))


# ------------------------------------------------------------------------------------------------------------- plan
def owner(i: int) -> int:
    return (i // BLOCK) % MACHINES


EXTRA_ARMS: tuple = ()                  # OWNER decision (DECISIONS 19:20Z): dashjs_dynamic dropped; the final look is the 5 registered arms (main and replicate)


def five(order: list) -> list:
    """The 5 registered arms of an order (dashjs_dynamic, if a 6-arm order is given, is removed; the others keep their relative order)."""
    return [x for x in order if x != "dashjs_dynamic"]


def n_segments(lst: dict) -> int:
    """Numbered segments per machine: positions owned / segment length (test mode: 2)."""
    if "RD14_SEG_LEN" in os.environ:
        return 2
    return -(-(len(lst["windows"]) // MACHINES) // SEG_LEN_DEFAULT)      # ceil: the last segment of a machine may be shorter than 60 (N is a multiple of 500)


def segment_ids(lst: dict) -> list:
    """Segments of one machine in play order: 0..n-1, then "r" (the fastSwitch-off replicate) when the list carries one."""
    return list(range(n_segments(lst))) + (["r"] if lst.get("replicate") else [])


def plan(lst: dict, machine: int, segment, machine_file: dict | None) -> dict:
    """Window indices and arm orders of (machine, segment). Pure function of the list. segment "r": this machine's share of lst["replicate"]["windows"]
    (250 slow + 250 normal, descriptive, outside the Holm family), played with fastSwitchEnabled=false and the extra arm."""
    if not (0 <= machine < MACHINES):
        raise Refuse(f"machine {machine} out of range")
    if not lst.get("week"):
        raise Refuse("window list has no week")
    if segment == "r":
        rep = lst.get("replicate")
        if not rep:
            raise Refuse("window list has no replicate block")
        rw = rep["windows"]
        pos = [i for i in range(len(rw)) if owner(i) == machine]
        if not pos:
            raise Refuse(f"machine {machine} owns no replicate window")
        orders_r: dict[str, list[str]] = {}
        if machine_file is not None:
            if machine_file.get("machine") != machine:
                raise Refuse(f"machine file is for machine {machine_file.get('machine')}, not {machine}")
            mr = {w["window"]: five(w.get("arm_order") or w["arm_order6"]) for w in machine_file.get("replicate", [])}
            for p in pos:
                if rw[p] not in mr or sorted(mr[rw[p]]) != sorted(ARMS):
                    raise Refuse(f"machine file has no valid 5-arm order for replicate window {rw[p]}")
                orders_r[str(rw[p])] = mr[rw[p]]
        return {"positions": pos, "indices": [rw[p] for p in pos], "arm_orders": orders_r, "n_machine_windows": len(pos), "replicate": True}
    if segment not in range(n_segments(lst)):
        raise Refuse(f"machine {machine} / segment {segment} out of range")
    wl = lst["windows"]
    mine = [i for i in range(len(wl)) if owner(i) == machine]          # list positions, list order
    test = "RD14_SEG_LEN" in os.environ
    if not test and (len(wl) % 500 or len(mine) != len(wl) // MACHINES):
        raise Refuse(f"machine {machine} owns {len(mine)} positions of {len(wl)}, expected {len(wl) // MACHINES} (N a multiple of 500)")
    sl = seg_len()
    pos = mine[sl * segment: sl * segment + sl]
    if not pos:
        raise Refuse(f"machine {machine} segment {segment} is empty")
    orders: dict[str, list[str]] = {}
    if machine_file is not None:
        if machine_file.get("machine") != machine:
            raise Refuse(f"machine file is for machine {machine_file.get('machine')}, not {machine}")
        mf = {w["i"]: five(w.get("arm_order") or w["arm_order6"]) for seg in machine_file["segments"] for w in seg}      # the 5 registered arms (a 6-arm order loses dashjs_dynamic, relative order kept)
        if set(mf) != set(mine) and not test:
            raise Refuse("machine file positions differ from the owner rule's positions")
        for p in pos:
            if p not in mf:
                raise Refuse(f"machine file has no arm_order for list position {p}")
            if sorted(mf[p]) != sorted(ARMS):
                raise Refuse(f"arm_order of position {p} is not a permutation of the 5 arms: {mf[p]}")
            orders[str(wl[p])] = mf[p]
    return {"positions": pos, "indices": [wl[p] for p in pos], "arm_orders": orders, "n_machine_windows": len(mine)}


# ----------------------------------------------------------------------------------------------------------- git/files
def head() -> str:
    return sh("git", "rev-parse", "HEAD").stdout.strip()


def tag(machine: int, segment) -> str:
    return f"m{machine:02d}_s{segment}"


def rows_done(path: Path) -> set[int]:
    if not path.exists():
        return set()
    out = set()
    for ln in path.read_text().splitlines():
        if ln.strip():
            try:
                out.add(json.loads(ln)["i"])
            except (ValueError, KeyError):
                pass                                   # a torn last line from a crash: that window replays
    return out


def restore(branch: str, machine: int, outdir: Path) -> None:
    """Rows/logs/scored/status this machine already pushed (container restart: fresh clone)."""
    if sh("git", "fetch", "-q", "origin", branch).returncode != 0:
        return
    rel = outdir.resolve().relative_to(REPO)
    ls = sh("git", "ls-tree", "-r", "--name-only", "FETCH_HEAD", f"{rel}/").stdout.split()
    for f in ls:
        if Path(f).name.startswith(f"m{machine:02d}_s") and not (REPO / f).exists():
            (REPO / f).parent.mkdir(parents=True, exist_ok=True)
            (REPO / f).write_bytes(subprocess.run(["git", "show", f"FETCH_HEAD:{f}"], cwd=REPO, capture_output=True, check=True).stdout)
            say(f"restored {f} from origin/{branch}")


def _salvage_gz(raw: bytes) -> bytes:
    """Decompressed bytes of the readable prefix of a possibly multi-member / torn gzip file (a SIGKILL mid-write tears the last member)."""
    import zlib
    out: list[bytes] = []
    while raw:
        d, pos = zlib.decompressobj(31), 0
        try:
            while pos < len(raw) and not d.eof:
                out.append(d.decompress(raw[pos:pos + 65536]))
                pos += 65536
        except zlib.error:
            break
        if not d.eof:
            break
        raw = d.unused_data + raw[pos:]
    return b"".join(out)


def repair(rows: Path, logs: Path) -> None:
    """After a crash the row file may hold a window whose log is lost (torn gzip member) and the log file may end in torn bytes. Keep only
    windows that have BOTH a complete row and a complete log (a log without a row is dropped too); the rest replays. Atomic rewrites."""
    if not rows.exists() and not logs.exists():
        return
    good_logs: dict[int, str] = {}
    damaged = False
    if logs.exists():
        for ln in _salvage_gz(logs.read_bytes()).decode("utf-8", "replace").split("\n"):
            if not ln.strip():
                continue
            try:
                good_logs[json.loads(ln)["i"]] = ln
            except (ValueError, KeyError):
                damaged = True                              # torn last line
    good_rows: dict[int, str] = {}
    if rows.exists():
        for ln in rows.read_text().split("\n"):
            if not ln.strip():
                continue
            try:
                i = json.loads(ln)["i"]
            except (ValueError, KeyError):
                damaged = True
                continue
            if i in good_logs:
                good_rows[i] = ln
            else:
                damaged = True
                say(f"repair: window {i} has a row but no readable log: it replays")
    n_logs_raw = -1
    try:
        if logs.exists():
            n_logs_raw = sum(1 for _ in gzip.open(logs, "rt"))      # strict read: a torn member raises
    except (OSError, EOFError, UnicodeDecodeError, __import__("zlib").error):
        damaged = True
    if not damaged and n_logs_raw == len(good_logs) == len(good_rows):
        return
    say(f"repair: keeping {len(good_rows)} complete windows (rows file and gzip log rewritten)")
    tmp_l, tmp_r = logs.with_name(logs.name + ".tmp"), rows.with_name(rows.name + ".tmp")
    with gzip.open(tmp_l, "wt") as fh:
        for i in good_rows:
            fh.write(good_logs[i] + "\n")
    tmp_r.write_text("".join(ln + "\n" for ln in good_rows.values()))
    os.replace(tmp_l, logs)
    os.replace(tmp_r, rows)


def commit_push(branch: str, files: list[Path], msg: str) -> bool:
    rels = [str(f.resolve().relative_to(REPO)) for f in files if f.exists()]
    sh("git", "checkout", "-q", "-B", branch)
    sh("git", "add", "-f", *rels)
    ident = ["-c", "user.name=rd14", "-c", "user.email=rd14@localhost"]
    c = sh("git", *ident, "commit", "-q", "-m", msg)
    if c.returncode != 0 and "nothing to commit" not in c.stdout + c.stderr:
        say(f"commit failed: {c.stdout[-200:]}{c.stderr[-200:]}")
        return False
    for attempt in range(6):
        if sh("git", "push", "-q", "-f", "origin", f"HEAD:refs/heads/{branch}").returncode == 0:
            remote = sh("git", "ls-remote", "origin", f"refs/heads/{branch}").stdout.split()
            if remote and remote[0] == head():
                return True
        wait = 2 ** (attempt + 1)
        say(f"push failed (attempt {attempt + 1}/6), retry in {wait}s")
        time.sleep(wait)
    return False


# ------------------------------------------------------------------------------------------------------ hard gates
def check_freeze(freeze_path: Path) -> str:
    fz = json.loads(freeze_path.read_text())
    want = str(fz.get("commit") or fz.get("launch_commit") or "")
    if len(want) < 12:
        raise Refuse(f"freeze file {freeze_path} names no commit")
    full = sh("git", "rev-parse", "--verify", f"{want}^{{commit}}").stdout.strip()
    if not full:
        raise Refuse(f"frozen commit {want} is not in this clone (fetch first)")
    h = head()
    if h != full:
        # RowSync/this gate commit rows onto the machine branch: HEAD may be a descendant that differs ONLY in row files
        if sh("git", "merge-base", "--is-ancestor", full, h).returncode != 0:
            raise Refuse(f"HEAD {h[:10]} is not the frozen commit {full[:10]} nor a descendant of it")
        changed = sh("git", "diff", "--name-only", full, h).stdout.split()
        bad = [c for c in changed if not c.startswith(RUNS_REL + "/")]
        if bad:
            raise Refuse(f"HEAD differs from the frozen commit outside {RUNS_REL}/: {bad[:5]}")
    dirty = [ln for ln in sh("git", "status", "--porcelain", "--untracked-files=no").stdout.splitlines() if not ln[3:].startswith(RUNS_REL + "/")]
    if dirty:
        raise Refuse(f"tracked files modified: {dirty[:5]}")
    return full


def check_stamp(frozen: str) -> None:
    if not STAMP.exists():
        raise Refuse(f"no runner_setup selfcheck stamp {STAMP}: run `sh pipeline/realdash14/runner_setup.sh` (with selfcheck)")
    st = json.loads(STAMP.read_text())
    if not st.get("selfcheck_ok"):
        raise Refuse(f"stamp {STAMP} does not record a passing selfcheck")
    if st.get("head") != frozen:
        raise Refuse(f"stamp is for commit {str(st.get('head'))[:10]}, frozen is {frozen[:10]}: rerun runner_setup.sh")


def check_host() -> None:
    if Path("/proc/sys/net/ipv4/ip_forward").read_text().strip() != "1":
        sh("sysctl", "-w", "net.ipv4.ip_forward=1")
        if Path("/proc/sys/net/ipv4/ip_forward").read_text().strip() != "1":
            raise Refuse("ip_forward is 0 and could not be set")
    if not shutil.which("mm-link"):
        raise Refuse("mm-link (mahimahi) missing")
    free = shutil.disk_usage("/").free / 1e9
    if free < float(os.environ.get("RD14_MIN_FREE_GB", 3)):
        raise Refuse(f"only {free:.1f} GB free on /")
    for line in sh("ss", "-ltnp").stdout.splitlines():
        if ":8800 " in line:
            m = re.search(r"pid=(\d+)", line)
            cmd = ""
            if m:
                try:
                    cmd = Path(f"/proc/{m.group(1)}/cmdline").read_bytes().replace(b"\0", b" ").decode()
                except OSError:
                    pass
            if "server14.py" not in cmd and "realplayer13/server.py" not in cmd:
                raise Refuse(f"foreign process on :8800: {line.strip()[:160]}")


def media_env() -> dict:
    env = dict(os.environ)
    media = env.get("RD14_MEDIA") or ("/home/user/r14media" if Path("/home/user/r14media").exists() else "")
    if not media or not (Path(media) / "vmaf_table.json").exists():
        raise Refuse(f"RD14_MEDIA unset or without vmaf_table.json ({media!r})")
    if not (Path(media) / "media_spec.json").exists():
        shutil.copy(REPO / "realdash14/media14/media_spec.json", Path(media) / "media_spec.json")
    env["RD14_MEDIA"] = media
    env["PYTHONPATH"] = ":".join([str(REPO / "abr_v2/src"), str(REPO / "pipeline"), str(REPO / "pipeline/r14")])
    return env


def check_fcabr() -> None:
    """The ML arm is fcabr at an explicit config whose tree equals the frozen manifest (audit R3 D5)."""
    if os.environ.get("RD14_ML") != "fcabr" or not os.environ.get("RD14_FCABR_CONFIG"):
        raise Refuse("RD14_ML=fcabr and RD14_FCABR_CONFIG must be set (source pipeline/realdash14/ml_env.sh)")
    if os.environ.get("RD14_FCABR_ALLOW_UNFROZEN") == "1":
        say("WARNING: RD14_FCABR_ALLOW_UNFROZEN=1 (dev/e2e only)")
        return
    sys.path.insert(0, str(REPO / "pipeline/r14/fcabr"))
    from fcabr.frozen import verify
    bad = verify(Path(os.environ["RD14_FCABR_CONFIG"]).stem)
    if bad:
        raise Refuse(f"fcabr tree differs from the frozen manifest: {bad[:5]}")


def check_rows_tree(rows: Path) -> None:
    """Every ML arm row must carry the frozen tree hash, one and the same value."""
    seen = set()
    for ln in rows.read_text().splitlines():
        a = json.loads(ln)["arms"].get("ml")
        if a is None or "error" in a:
            continue
        if not a.get("tree_sha256"):
            raise Refuse(f"ML row of window {json.loads(ln)['i']} has no tree_sha256")
        seen.add(a["tree_sha256"])
    if len(seen) > 1:
        raise Refuse(f"ML rows carry {len(seen)} different tree hashes")


def check_windows(prefix: str, lst: dict) -> None:
    """The selected-window file of the drawn week: manifest ok, npz sha256 as in the manifest, N as in the list, every id of the list present."""
    import hashlib
    from pathlib import Path as _P
    man = json.loads(_P(prefix + ".json").read_text())
    h = hashlib.sha256(_P(prefix + ".npz").read_bytes()).hexdigest()
    if man.get("status") != "ok" or man.get("fallback"):
        raise Refuse(f"selected-window manifest: status {man.get('status')!r}, fallback {man.get('fallback')!r}")
    if h != man["npz_sha256"]:
        raise Refuse("selected-window npz differs from its manifest sha256")
    if "N" in lst and man["N"] != lst["N"]:
        raise Refuse(f"selected-window file is for N={man['N']}, the list has N={lst['N']}")
    import numpy as np
    ids = set(int(i) for i in np.load(prefix + ".npz")["ids"])
    need = set(lst["windows"]) | set((lst.get("replicate") or {}).get("windows", []))
    if not need <= ids:
        raise Refuse(f"selected-window file lacks {len(need - ids)} list ids (e.g. {sorted(need - ids)[:5]})")


def check_media(env: dict) -> None:
    """The harness stage() verifies every staged file against the official vmaf_table.json sha256 and the spec sizes (SystemExit if not)."""
    r = subprocess.run([sys.executable, "-c", f"import sys; sys.path.insert(0,{str(REPO / 'realdash14')!r}); import harness14; harness14.stage()"],
                       cwd=REPO / "abr_v2", env=env, capture_output=True, text=True)
    if r.returncode != 0:
        raise Refuse(f"media staging/sha256 verification failed: {" / ".join((r.stdout + r.stderr).strip().splitlines()[-3:])[-400:]}")


def selfcheck_log() -> list[dict]:
    """A synthetic but complete event log on the official media: 30 segments of rung 3."""
    t = json.loads((REPO / "pipeline/r14/media/vmaf_table.json").read_text())
    sd = float(t.get("segment_s", 2.0))
    ev = [{"t": 0, "type": "play_request"}, {"t": 800, "type": "first_frame"}, {"t": 800, "type": "playing"}]
    for k in range(30):
        ev.append({"t": 900 + k * 1000, "type": "segment_loaded", "index": k, "rung": 3, "bytes": t["sizes_bytes"]["3"][k],
                   "media_duration_s": sd, "t_request_ms": 800 + k * 1000})
    ev.append({"t": 900 + 30 * 1000, "type": "session_end", "media_time_s": 30 * sd})
    return ev


def check_scoring() -> None:
    sys.path.insert(0, str(REPO / "pipeline/r14/metrics"))
    sys.path.insert(0, str(REPO / "third_party/itu_p1203"))
    import score_session as S
    t = json.loads((REPO / "pipeline/r14/media/vmaf_table.json").read_text())
    m = S.score(selfcheck_log(), t)
    if m.get("p1203_o46") is None:
        raise Refuse("scoring self-check: P.1203 O46 is None on the synthetic log (P.1203 not importable/working on this worker)")
    for k in S.PRIMARY:
        if m["primary"][k] is None:
            raise Refuse(f"scoring self-check: primary {k} is None")


def lock() -> int:
    fd = os.open(LOCKFILE, os.O_CREAT | os.O_RDWR, 0o666)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        raise SystemExit(f"GATE another play holds {LOCKFILE} (one play at a time per box)") from None
    os.ftruncate(fd, 0)
    os.write(fd, f"{os.getpid()}\n".encode())
    return fd


# ---------------------------------------------------------------------------------------------------------------- play
def kill_group(pid: int) -> None:
    for sig in (signal.SIGTERM, signal.SIGKILL):
        try:
            os.killpg(pid, sig)
        except (ProcessLookupError, PermissionError):
            return
        time.sleep(3)


def play(cmd: list[str], env: dict, plog: Path, expected: int) -> int:
    """Runs play14 in its own process group; relays one STATUS line per window; kills the whole group on a stall or failure."""
    t0 = time.time()
    with plog.open("a") as lf:
        p = subprocess.Popen(cmd, cwd=REPO / "abr_v2", env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, start_new_session=True)
        PLAYPID.write_text(f"{p.pid}\n")
        say(f"play14 pid {p.pid}")
        last, n = time.time(), 0
        assert p.stdout is not None
        while True:
            r, _, _ = select.select([p.stdout], [], [], 30)
            if r:
                line = p.stdout.readline()
                if not line:
                    break
                lf.write(line)
                lf.flush()
                last = time.time()
                m = re.match(r"window (\d+) lane (\d+): (.*)", line)
                if m:
                    n += 1
                    fails = len(re.findall(r"FAILED", line))
                    say(f"STATUS window {m.group(1)} done {n}/{expected} elapsed {time.time() - t0:.0f}s failed_arms {fails}")
            elif p.poll() is not None:
                break
            elif time.time() - last > STALL_S:
                say(f"play14 produced no output for {STALL_S // 60} min: killing the process group")
                kill_group(p.pid)
                break
        rc = p.wait()
        kill_group(p.pid)                                # leftovers of a crashed play (lanes, deciders, chrome) are in this group
    PLAYPID.unlink(missing_ok=True)
    return rc


def window_session_s(logs: Path) -> dict[int, float]:
    out = {}
    if logs.exists():
        with gzip.open(logs, "rt") as fh:
            for ln in fh:
                w = json.loads(ln)
                out[w["i"]] = round(sum(max((e["t"] for e in L["events"]), default=0) for L in w["logs"].values()) / 1000, 1)
    return out


def score(rows: Path, scored: Path, env: dict) -> int:
    r = subprocess.run([sys.executable, str(REPO / "realdash14/score_rows.py"), str(rows), "--out", str(scored)], cwd=REPO, env=env, capture_output=True, text=True)
    print(r.stdout + r.stderr, end="", flush=True)
    if r.returncode != 0:
        raise Refuse(f"score_rows failed: {r.stderr[-300:]}")
    return sum(1 for x in scored.read_text().splitlines() if x.strip())


def assert_o46(scored: Path) -> list[str]:
    bad = []
    for ln in scored.read_text().splitlines():
        w = json.loads(ln)
        for slot, s in w["arms"].items():
            if s.get("p1203_o46") is None:
                bad.append(f"{w['i']}:{slot}")
    return bad


# ----------------------------------------------------------------------------------------------------------------- run
def run(a: argparse.Namespace) -> int:
    lst = json.loads(Path(a.list).read_text())
    mfile = json.loads(Path(a.machine_file).read_text()) if a.machine_file else None
    outdir = Path(a.outdir) if Path(a.outdir).is_absolute() else REPO / a.outdir
    K, S = a.machine, a.segment
    week = lst["week"]
    pl = plan(lst, K, S, mfile)
    tg, branch = tag(K, S), f"claude/r14-m{K}"
    rows, logs = outdir / f"{tg}.jsonl", outdir / f"{tg}.jsonl.logs.jsonl.gz"
    scored, status, winf, orderf, plog = outdir / f"{tg}.scored.jsonl", outdir / f"{tg}.status.json", outdir / f"{tg}.windows.json", outdir / f"{tg}.arm_order.json", outdir / f"{tg}.play.log"
    cmd = [sys.executable, str(REPO / "realdash14/play14.py"), "--week", week, "--windows", str(winf), "--play-s", str(PLAY_S), "--lanes", str(a.lanes),
           "--tag", tg, "--push-branch", branch, "--outdir", str(outdir)] + (["--arm-order-file", str(orderf)] if pl["arm_orders"] else []) \
        + ["--arms", ",".join(ARMS + EXTRA_ARMS)] + (["--no-fast-switch"] if pl.get("replicate") else []) \
        + (["--windows-npz", str(a.windows_npz)] if getattr(a, "windows_npz", "") else [])      # dashjs_dynamic on every window (descriptive); replicate: fastSwitch off
    say(f"machine {K} segment {S}: {len(pl['indices'])} windows (list positions {pl['positions'][0]}..{pl['positions'][-1]}), week {week}")
    say("command: " + " ".join(cmd))
    checks = [("freeze/HEAD", lambda: check_freeze(Path(a.freeze))), ("host", check_host), ("scoring", check_scoring), ("fcabr", check_fcabr)]
    if getattr(a, "windows_npz", ""):
        checks.append(("windows", lambda: check_windows(a.windows_npz, lst)))
    fails, frozen = [], None
    for name, fn in checks:
        try:
            r = fn()
            frozen = r or frozen
            say(f"gate {name}: PASS")
        except Refuse as e:
            fails.append(f"{name}: {e}")
            say(f"gate {name}: FAIL {e}")
    try:
        if frozen:
            check_stamp(frozen)
            say("gate stamp: PASS")
        elif not a.dry_run:
            raise Refuse("stamp not checked (no frozen commit)")
    except Refuse as e:
        fails.append(f"stamp: {e}")
        say(f"gate stamp: FAIL {e}")
    try:
        env = media_env()
        if not a.dry_run:
            check_media(env)
        say("gate media: PASS" if not a.dry_run else "gate media: env ok (staging not run in a dry run)")
    except Refuse as e:
        fails.append(f"media: {e}")
        say(f"gate media: FAIL {e}")
        env = dict(os.environ)
    if a.dry_run:
        say(f"dry run: {len(fails)} gate(s) would refuse: {fails}")
        return 0
    if fails:
        say("REFUSED: " + " | ".join(fails))
        return 2
    outdir.mkdir(parents=True, exist_ok=True)
    fd = lock()
    try:
        restore(branch, K, outdir)
        repair(rows, logs)
        want = set(pl["indices"])
        done = rows_done(rows)
        winf.write_text(json.dumps(pl["indices"]))
        if pl["arm_orders"]:
            orderf.write_text(json.dumps(pl["arm_orders"]))
        t0 = time.time()
        if want <= done:
            say(f"STATUS segment {S} already has all {len(want)} windows: not played again")
        else:
            say(f"STATUS segment {S}: {len(want - done)} of {len(want)} windows to play")
            rc = play(cmd, env, plog, len(want - done))
            repair(rows, logs)
            done = rows_done(rows)
            check_rows_tree(rows)
            if rc != 0 or not want <= done:
                say(f"play14 ended rc={rc} with {len(want & done)}/{len(want)} windows: retryable")
                return 4
        check_rows_tree(rows)                             # also for rows restored from the branch / an already complete segment
        BLIND = os.environ.get("RD14_BLIND") == "1"      # final run: no scoring on the worker, nothing outcome-bearing is pushed (merge_score --from-logs scores centrally)
        if BLIND:
            sc_idx, no_o46, n_scored = set(), [], 0
        else:
            n_scored = 0
            if not scored.exists() or sum(1 for x in scored.read_text().splitlines() if x.strip()) < len(want):
                n_scored = score(rows, scored, env)
            else:
                n_scored = sum(1 for x in scored.read_text().splitlines() if x.strip())
            sc_idx = {json.loads(x)["i"] for x in scored.read_text().splitlines() if x.strip()}
            no_o46 = assert_o46(scored)
        failed_arms: dict[str, int] = {}
        for ln in rows.read_text().splitlines():
            for slot, v in json.loads(ln)["arms"].items():
                if "error" in v:
                    failed_arms[slot] = failed_arms.get(slot, 0) + 1
        st = {"machine": K, "segment": S, "week": week, "branch": branch, "head": head(), "frozen": frozen, "utc": time.strftime("%FT%TZ", time.gmtime()),
              "windows_expected": len(want), "windows_played": len(want & rows_done(rows)), "windows_scored": len(want & sc_idx),
              "failed_arms": failed_arms, "scored_without_o46": no_o46, "play_wall_s_this_run": round(time.time() - t0),
              "window_session_s": window_session_s(logs), "positions": pl["positions"], "indices": pl["indices"]}
        status.write_text(json.dumps(st, indent=1) + "\n")
        push_files = [rows, logs, status, winf, orderf, plog] + ([] if BLIND else [scored])
        if not commit_push(branch, push_files, f"RD14 machine {K} segment {S}: {st['windows_played']}/{len(want)} windows played" + ("" if BLIND else f", {st['windows_scored']} scored")):
            say("PUSH FAILED: rows stay local, retryable")
            return 6
        say(f"STATUS segment {S} pushed to origin/{branch}: played {st['windows_played']}, scored {st['windows_scored']}, failed arms {failed_arms}")
        if not BLIND and (st["windows_scored"] != len(want) or no_o46):
            say(f"SCORING PROBLEM: scored {st['windows_scored']}/{len(want)}, without O46: {no_o46[:5]} (rows are pushed; merge_score reports it)")
            return 5
        return 0
    finally:
        os.close(fd)


def stamp() -> int:
    """Called by runner_setup.sh after a passing selfcheck (and by the e2e test after its own selfcheck)."""
    STAMP.write_text(json.dumps({"selfcheck_ok": True, "head": head(), "utc": time.strftime("%FT%TZ", time.gmtime())}) + "\n")
    print(f"wrote {STAMP}")
    return 0


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("stamp")
    sg = sub.add_parser("segments")
    sg.add_argument("--list", required=True)
    r = sub.add_parser("run")
    r.add_argument("--list", required=True)
    r.add_argument("--freeze", required=True)
    r.add_argument("--machine", type=int, required=True)
    r.add_argument("--segment", type=lambda s: s if s == "r" else int(s), required=True)
    r.add_argument("--machine-file", default="")
    r.add_argument("--windows-npz", default=os.environ.get("RD14_WINDOWS_NPZ", ""), help="prefix of the hashed sel14_<week>.npz/.json (selected windows by list id)")
    r.add_argument("--lanes", type=int, default=min(4, os.cpu_count() or 4))
    r.add_argument("--outdir", default=RUNS_REL)
    r.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(sys.argv[1:] if sys.argv[1:2] and sys.argv[1] in ("run", "stamp", "segments") else ["run"] + sys.argv[1:])
    if a.cmd == "stamp":
        sys.exit(stamp())
    if a.cmd == "segments":
        print(" ".join(str(s) for s in segment_ids(json.loads(Path(a.list).read_text()))))
        sys.exit(0)
    try:
        sys.exit(run(a))
    except Refuse as e:
        say(f"REFUSED: {e}")
        sys.exit(2)


if __name__ == "__main__":
    main()
