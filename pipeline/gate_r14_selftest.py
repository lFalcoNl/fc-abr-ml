"""Self-test of gate_r14.py (run through ``python gate_r14.py --self-test``). No sealed data is read, no week is built, no
real git remote is touched: every git operation runs in a throw-away repository under the scratch directory with a
local bare repository as ``origin``. Kept out of gate_r14.py so that the gate stays the code the lock covers.

    cd abr_v2 && PYTHONPATH=../pipeline python ../pipeline/gate_r14.py --self-test
"""
from __future__ import annotations

import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from collections import Counter
from collections.abc import Callable
from contextlib import redirect_stdout
from pathlib import Path
from types import ModuleType, SimpleNamespace
from typing import Any

SCRATCH = Path(os.environ.get("GATE_SELFTEST_TMP") or tempfile.gettempdir()) / "gate_r14_selftest"
FINAL_PLAIN = '"prereg": "PREREG_R14", "event": "result", "kind": "rp14", "final": true'
FINAL_SH = FINAL_PLAIN.replace('"', '\\"')


def _git(repo: Path, *a: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, check=True).stdout


def _other_kind(g: ModuleType, h: str) -> None:
    """Look logged at lock L1, lock now L2, and the only amendment is for another kind: refused."""
    g.ff.check_gate_vs_look({"kind": "rp14", "lock_sha256": "L1"}, [{"event": "amendment", "kind": "confirm14", "lock_sha256": "L2"}],
                            lock_sha256="L2", consts={})


def run(g: ModuleType) -> int:
    SCRATCH.mkdir(parents=True, exist_ok=True)
    fails = 0

    def check(name: str, got: object, want: object) -> None:
        nonlocal fails
        ok = got == want
        fails += not ok
        print(("ok   " if ok else "FAIL ") + name + ("" if ok else f": got {got!r} expected {want!r}"))

    def raises(fn: Callable[[], Any]) -> str:
        try:
            fn()
        except SystemExit as e:
            return str(e.code)
        except ValueError as e:
            return str(e)
        return "NO ERROR"

    # ------------------------------------------------------------------ 1. protocol constants
    check("draft constants are consistent", g.protocol_problems(), [])
    check("DRAFT is True in the draft", g.DRAFT, True)
    check("the owner's layout: M, PUSH_EVERY, SEGMENT, RP_WINDOWS", (g.MACHINES, g.PUSH_EVERY, g.SEGMENT, g.RP_WINDOWS),
          (50, 3000, 60, 6000))
    tab = g.protocol_table()
    check("M=50: equal loads of 120, 2 whole segments of 60, 24 windows per machine-seed, 12 per segment",
          (tab["windows_per_machine"], tab["segments"], tab["segment_windows_per_machine"],
           tab["windows_per_machine_seed"], tab["windows_per_machine_seed_segment"]), ([120], 2, 60, [24], [12]))
    for m in (10, 20, 25, 50, 100):
        check(f"M={m} (PUSH_EVERY 3000) allowed", g.protocol_problems(m, 3000, 6000), [])
    for m in (48, 49):
        probs = g.protocol_problems(m, 3000, 6000)
        check(f"M={m} refused (unequal segments or loads)", bool(probs) and any("PUSH_EVERY 3000 is not a multiple" in x or "unequal" in x for x in probs), True)
    check("PUSH_EVERY=2500 refused (6000 is not a multiple)", any("not a multiple of PUSH_EVERY 2500" in x for x in g.protocol_problems(50, 2500, 6000)), True)
    check("a per-machine segment of 4 windows (M=750) splits machine-seed cells: refused", any("not a multiple of 5 seeds" in x for x in g.protocol_problems(750, 3000, 6000)), True)
    check("the old '120 % M' rule is gone (M=50 does not divide 120)", 120 % 50 != 0 and g.protocol_problems(50, 3000, 6000) == [], True)
    out = io.StringIO()
    with redirect_stdout(out):
        g.cmd_protocol()
    check("`protocol` prints the table", "2 segments of 60" in out.getvalue() and "[24]" in out.getvalue() and "CONSISTENT" in out.getvalue(), True)
    # the R13 rule i % M would have confounded machine and seed whenever 5 divides M (PIPELINE_R14 10.5)
    cov13 = g.ff.seed_coverage(50, 6000, owner=lambda i, m: i % m)
    check("R13's owner rule gives one seed per machine at M=50", {len(s) for s in cov13.values()}, {1})
    cov14 = g.ff.seed_coverage(50, 6000)
    check("R14's owner rule gives all 5 seeds to every machine at M=50", {len(s) for s in cov14.values()}, {5})
    # ------------------------------------------------------------------ 2. owner: equal loads, segments of 60
    cnt = Counter(g.owner(i) for i in range(g.RP_WINDOWS))
    check("every machine owns RP_WINDOWS / M = 120 windows", set(cnt.values()), {120})
    seg_ok = all(sum(1 for i in range(n) if g.owner(i) == k) == n // g.MACHINES
                 for n in range(g.PUSH_EVERY, g.RP_WINDOWS + 1, g.PUSH_EVERY) for k in (0, g.MACHINES - 1))
    check("each segment gives a machine exactly PUSH_EVERY / M = 60 new windows", seg_ok, True)
    check("PUSH_EVERY / MACHINES is the segment of 60", g.PUSH_EVERY // g.MACHINES, 60)
    check("machine 0 owns windows 0-4 (the coordinator plays an ordinary machine)", [i for i in range(300) if g.owner(i) == 0][:7], [0, 1, 2, 3, 4, 250, 251])
    # ------------------------------------------------------------------ 3. DRAFT refuses every sealed command
    check("_checks refuses while DRAFT", "DRAFT" in raises(lambda: g._checks("rp14")), True)
    check("_log refuses while DRAFT", "DRAFT" in raises(lambda: g._log("confirm14", {})), True)
    check("the real commands are wired", sorted(g.SIM_WEEKS) == ["confirm14", "test14"] and g.RP_KIND == "rp14", True)
    check("LOCKS = R13's tuple + lock_r14.py", g.LOCKS[-2:] == ("lock_r13.py", "lock_r14.py") and len(g.LOCKS) == 10, True)
    check("lock_r14.py is found", g._script("lock_r14.py").is_file(), True)
    check("L4: _script has no pipeline/r14 fallback; ff.STAGES (D1 results) lives under pipeline/r14",
          (g._script("no_such_script.py").parent == g.PIPE, g.ff.STAGES.parent.name, g.BOUND_FULL), (True, "r14", True))

    # ------------------------------------------------------------------ 4. looks, lock binding, amendments (real git)
    saved = {k: getattr(g, k) for k in ("REPO", "PIPE", "LOOKS_FILE", "LEDGER_FILE", "DRAW", "LOCK", "OUT", "SHARD_DIR",
                                        "OPS_ROOT", "CANDIDATE", "DRAFT", "MACHINES", "PUSH_EVERY", "RP_WINDOWS")}
    with tempfile.TemporaryDirectory(dir=SCRATCH) as td:
        root = Path(td)
        subprocess.run(["git", "init", "-q", "--bare", str(root / "origin.git")], check=True)
        repo = root / "work"
        subprocess.run(["git", "clone", "-q", str(root / "origin.git"), str(repo)], check=True, capture_output=True)
        _git(repo, "checkout", "-q", "-b", "main")
        _git(repo, "config", "user.name", "t")
        _git(repo, "config", "user.email", "t@t")
        pipe = repo / "pipeline"
        (pipe / "p14").mkdir(parents=True)
        (pipe / "p11_specs").mkdir()
        (pipe / "R14.lock").write_text('{"sha256": {"a": "1"}}\n')
        (pipe / "p14" / "draw_r14.json").write_text('{"confirm14": "2023-04-01", "test14": "2022-08-01", "rp14": "2022-05-01"}\n')
        (pipe / "p11_specs" / "cand_r11c.json").write_text('{"fake": true}\n')
        (pipe / "TEST_LOOKS.jsonl").write_text("")
        (pipe / "LEDGER.jsonl").write_text("")
        _git(repo, "add", "-A")
        _git(repo, "commit", "-q", "-m", "init")
        _git(repo, "push", "-q", "-u", "origin", "main")
        g.REPO, g.PIPE = repo, pipe
        g.LOOKS_FILE, g.LEDGER_FILE = pipe / "TEST_LOOKS.jsonl", pipe / "LEDGER.jsonl"
        g.DRAW, g.LOCK, g.CANDIDATE = pipe / "p14" / "draw_r14.json", pipe / "R14.lock", pipe / "p11_specs" / "cand_r11c.json"
        g.OUT, g.SHARD_DIR, g.OPS_ROOT = pipe / "p14_runs" / "sealed_rp14", pipe / "p14_runs" / "sealed_rp14" / "shards", pipe / "p14_runs" / "rp14_ops"

        def commit_looks(*events: dict[str, Any], ledger: tuple[dict[str, Any], ...] = ()) -> None:
            with g.LOOKS_FILE.open("a") as fh:
                fh.write("".join(json.dumps({"prereg": "PREREG_R14", **e}) + "\n" for e in events))
            with g.LEDGER_FILE.open("a") as fh:
                fh.write("".join(json.dumps(e) + "\n" for e in ledger))
            _git(repo, "add", "-A")
            _git(repo, "commit", "-q", "--allow-empty", "-m", "looks")

        h = g._sha(g.CANDIDATE)

        def logged(kind: str = "rp14", **over: Any) -> dict[str, Any]:
            base = {"event": "logged", "kind": kind, "candidate_file_sha256": h, "lock_sha256": g._sha(g.LOCK),
                    "draw_sha256": g._sha(g.DRAW), **g._consts(kind)}
            return {**base, **over}

        check("no logged look: refused", "exactly once" in raises(lambda: g._verify_look("rp14", h)), True)
        commit_looks(logged())
        check("a logged look bound to this lock, draw, candidate and constants passes", raises(lambda: g._verify_look("rp14", h)), "NO ERROR")
        check("a different candidate hash is refused", "no committed rp14 look logged for this candidate" in raises(lambda: g._verify_look("rp14", "0" * 64)), True)
        # an UNCOMMITTED edit of the looks file does not count (the gate reads HEAD)
        with g.LOOKS_FILE.open("a") as fh:
            fh.write(json.dumps({"prereg": "PREREG_R14", **logged()}) + "\n")
        check("an uncommitted second 'logged' line is invisible to the gate (HEAD is read)", raises(lambda: g._verify_look("rp14", h)), "NO ERROR")
        _git(repo, "checkout", "--", "pipeline/TEST_LOOKS.jsonl")
        # the lock changed after the look was logged
        g.LOCK.write_text('{"sha256": {"a": "2"}}\n')
        _git(repo, "commit", "-q", "-am", "lock rewritten")
        check("a lock rewritten after the look is refused (R13 never compared lock_sha256)", "does not match the committed look" in raises(lambda: g._verify_look("rp14", h)), True)
        commit_looks({"event": "amendment", "kind": "rp14", "lock_sha256": g._sha(g.LOCK)})
        check("a later committed amendment naming the new lock hash is accepted", raises(lambda: g._verify_look("rp14", h)), "NO ERROR")
        # a constant changed (M 50 -> 60) after the look was logged
        g.MACHINES, g.PUSH_EVERY = 60, 3000
        check("a changed MACHINES is refused", "constants differ" in raises(lambda: g._verify_look("rp14", h)), True)
        commit_looks({"event": "amendment", "kind": "rp14", "lock_sha256": g._sha(g.LOCK), "machines": 60})
        check("... until an amendment names the new constants", raises(lambda: g._verify_look("rp14", h)), "NO ERROR")
        g.MACHINES, g.PUSH_EVERY = saved["MACHINES"], saved["PUSH_EVERY"]
        # F-leakage-1: a stale OLD-constant process. The amendment replaced machines 50 by 60; a gate process that still
        # holds 50 matches the LOOK but not the effective constants, and must be refused (the old code accepted it).
        check("stale old-constant process: refused although the look still holds its constants",
              "constants differ" in raises(lambda: g._verify_look("rp14", h)), True)
        stale = raises(lambda: g.ff.check_gate_vs_look(
            {"kind": "rp14", "lock_sha256": "L", "machines": 50, "push_every": 3000, "windows": 6000, "order_seed": 14052},
            [{"event": "amendment", "kind": "rp14", "machines": 60}], lock_sha256="L",
            consts={"machines": 50, "push_every": 3000, "windows": 6000, "order_seed": 14052}))
        check("... the same on synthetic events (effective machines 60, process 50)", "constants differ" in stale and "(60, 50)" in stale, True)
        l0 = {"kind": "rp14", "lock_sha256": "L", "machines": 50}
        c50 = {"machines": 50}
        check("the LATEST amendment wins: 50 -> 60 -> 50 accepts a gate at 50",
              raises(lambda: g.ff.check_gate_vs_look(l0, [{"event": "amendment", "kind": "rp14", "machines": 60},
                                                           {"event": "amendment", "kind": "rp14", "machines": 50}],
                                                     lock_sha256="L", consts=c50)), "NO ERROR")
        check("... and 50 -> 60 refuses it", "constants differ" in raises(lambda: g.ff.check_gate_vs_look(
            l0, [{"event": "amendment", "kind": "rp14", "machines": 50}, {"event": "amendment", "kind": "rp14", "machines": 60}],
            lock_sha256="L", consts=c50)), True)
        check("an amendment of the lock hash alone leaves the look's constants in force",
              raises(lambda: g.ff.check_gate_vs_look(l0, [{"event": "amendment", "kind": "rp14", "lock_sha256": "L2"}],
                                                     lock_sha256="L2", consts=c50)), "NO ERROR")
        check("a stale lock hash is refused when a later amendment replaced it",
              "lock_ok=False" in raises(lambda: g.ff.check_gate_vs_look(l0, [{"event": "amendment", "kind": "rp14", "lock_sha256": "L2"}],
                                                                       lock_sha256="L", consts=c50)), True)
        check("a look that lacks a constant key is refused", "lacks ['machines']" in raises(lambda: g.ff.check_gate_vs_look(
            {"kind": "rp14", "lock_sha256": "L"}, [], lock_sha256="L", consts=c50)), True)
        check("a look that lacks lock_sha256 is refused", "lacks ['lock_sha256']" in raises(lambda: g.ff.check_gate_vs_look(
            {"kind": "rp14", "machines": 50}, [], lock_sha256="L", consts=c50)), True)
        commit_looks({"event": "amendment", "kind": "rp14", "lock_sha256": g._sha(g.LOCK), "machines": 50})
        check("back at the logged constants after a second amendment the gate passes", raises(lambda: g._verify_look("rp14", h)), "NO ERROR")
        check("an amendment for another kind is no amendment", "does not match the committed look" in raises(lambda: _other_kind(g, h)), True)
        # the draw differs from the logged one
        g.DRAW.write_text('{"confirm14": "2023-04-02"}\n')
        check("a different draw file is refused", "draw file differs" in raises(lambda: g._verify_look("rp14", h)), True)
        _git(repo, "checkout", "--", "pipeline/p14/draw_r14.json")
        # closed looks
        commit_looks({"event": "result", "kind": "rp14", "final": True})
        check("a look with a result is closed", "is closed" in raises(lambda: g._verify_look("rp14", h)), True)
        commit_looks(logged("confirm14"))
        check("a fresh sim look passes", raises(lambda: g._verify_look("confirm14", h)), "NO ERROR")
        commit_looks({"event": "abandoned", "kind": "confirm14"})
        check("an abandoned look (TEST_LOOKS) is closed", "is closed" in raises(lambda: g._verify_look("confirm14", h)), True)
        commit_looks(logged("test14"))
        check("test14 passes before any ledger event", raises(lambda: g._verify_look("test14", h)), "NO ERROR")
        commit_looks(ledger=({"event": "abandoned", "prereg": "PREREG_R14", "kind": "test14"},))
        check("an abandoned look (LEDGER) is closed", "abandoned in the LEDGER" in raises(lambda: g._verify_look("test14", h)), True)

        # -------------------------------------------------------------- 5. the commit trailer, and a real commit + push
        check("trailer has no session URL", "Claude-Session" not in g.TRAILER and g.TRAILER.startswith("Co-Authored-By: Claude"), True)
        (pipe / "x.txt").write_text("x\n")
        g._commit("RP14 test commit", [pipe / "x.txt"])
        body = _git(repo, "log", "-1", "--format=%B")
        check("_commit wrote the message with the trailer", body.strip().endswith(g.TRAILER) and body.startswith("RP14 test commit"), True)
        check("_commit pushed to origin", _git(repo, "rev-parse", "HEAD") == _git(root / "origin.git", "rev-parse", "main"), True)
        check("the gate's git lock lives in the git directory", (repo / ".git" / "r14_git.lock").is_file(), True)
        # L10: a pathspec commit: something else staged on the clone stays out of the shard commit
        (pipe / "stray.txt").write_text("staged by hand\n")
        _git(repo, "add", "pipeline/stray.txt")
        (pipe / "y.txt").write_text("y\n")
        g._commit("RP14 pathspec commit", [pipe / "y.txt"])
        check("L10: _commit commits only the named paths (a hand-staged file stays staged)",
              (_git(repo, "show", "--name-only", "--format=", "HEAD").split(), _git(repo, "diff", "--cached", "--name-only").split()),
              (["pipeline/y.txt"], ["pipeline/stray.txt"]))
        _git(repo, "reset", "-q", "pipeline/stray.txt")
        (pipe / "stray.txt").unlink()
        # M4: copies: the local (untracked) file is copied onto its committed path under the lock and committed there
        ops_t = pipe / "p14_runs" / "rp14_ops" / "m9"
        ops_t.mkdir(parents=True)
        (ops_t / "heartbeat").write_text("2026-11-04T00:00:00Z rows=3\n")
        (pipe / "z.txt").write_text("z\n")
        g._commit("RP14 copies", [pipe / "z.txt"], [(ops_t / "heartbeat", ops_t / "committed" / "heartbeat"),
                                                     (ops_t / "missing.log", ops_t / "committed" / "missing.log")])
        check("M4: the heartbeat reaches git as committed/heartbeat; the local file itself is never tracked",
              (_git(repo, "ls-files", "pipeline/p14_runs/rp14_ops/m9").split(),),
              (["pipeline/p14_runs/rp14_ops/m9/committed/heartbeat"],))
        # M2: a push that cannot succeed exits 6 (the keeper must not report 'finished'); the commit stays; a later call pushes it
        saved_waits, saved_url = g.PUSH_WAITS, _git(repo, "remote", "get-url", "origin").strip()
        g.PUSH_WAITS = (0, 0)
        _git(repo, "remote", "set-url", "origin", str(root / "nowhere.git"))
        (pipe / "w.txt").write_text("w\n")
        msg = raises(lambda: g._commit("RP14 push fails", [pipe / "w.txt"]))
        check("M2: a failed push exits 6 (EXIT_PUSH), not 0", (msg, g.EXIT_PUSH), ("6", 6))
        check("... the record is committed locally and origin does not have it",
              (_git(repo, "log", "-1", "--format=%s").strip(), _git(repo, "rev-parse", "HEAD") == _git(root / "origin.git", "rev-parse", "main")),
              ("RP14 push fails", False))
        _git(repo, "remote", "set-url", "origin", saved_url)
        msg = raises(lambda: g._commit("RP14 push fails", [pipe / "w.txt"]))
        check("M2: the re-run (nothing new staged, one commit ahead) pushes the pending commit and returns",
              (msg, _git(repo, "rev-parse", "HEAD") == _git(root / "origin.git", "rev-parse", "main")), ("NO ERROR", True))
        g.PUSH_WAITS = saved_waits
        # M4: a pull that conflicts exits 7 and leaves no half-done rebase behind
        other = root / "other"
        subprocess.run(["git", "clone", "-q", "-b", "main", str(root / "origin.git"), str(other)], check=True, capture_output=True)
        _git(other, "config", "user.name", "t")
        _git(other, "config", "user.email", "t@t")
        (other / "pipeline" / "c.txt").write_text("theirs\n")
        _git(other, "add", "-A")
        _git(other, "commit", "-q", "-m", "theirs")
        _git(other, "push", "-q", "origin", "HEAD:main")
        (pipe / "c.txt").write_text("ours\n")
        _git(repo, "add", "pipeline/c.txt")
        _git(repo, "commit", "-q", "-m", "ours")
        buf = io.StringIO()
        with redirect_stdout(buf):
            msg = raises(g._pull)
        check("M4: a conflicting pull exits 7 (EXIT_GIT) with a message", (msg, "git pull failed" in buf.getvalue()), (str(g.EXIT_GIT), True))
        check("... and the rebase was aborted (no rebase-merge/rebase-apply directory, HEAD on a branch)",
              (not (repo / ".git" / "rebase-merge").exists() and not (repo / ".git" / "rebase-apply").exists(), _git(repo, "branch", "--show-current").strip()),
              (True, "main"))
        check("... the non-strict pull used inside the push retries returns False instead of exiting", g._pull(strict=False), False)
        _git(repo, "reset", "-q", "--hard", "origin/main")

        # -------------------------------------------------------------- 6. shards: foreign windows are refused
        g.MACHINES, g.PUSH_EVERY, g.RP_WINDOWS = 3, 150, 60
        g.SHARD_DIR.mkdir(parents=True)
        own = [i for i in range(60) if g.owner(i) == 1][:3]
        (g.SHARD_DIR / "m1.jsonl").write_text("".join(json.dumps({"i": i, "name": f"w{i}"}) + "\n" for i in [*own, 0]))
        check("merged_rows refuses a shard that holds another machine's window", "which is not machine 1's" in raises(g.merged_rows), True)
        check("restore_own refuses the same", "which is not machine 1's" in raises(lambda: g.restore_own(1)), True)
        (g.SHARD_DIR / "m1.jsonl").write_text("".join(json.dumps({"i": i, "name": f"w{i}"}) + "\n" for i in own))
        check("a clean shard is merged", sorted(g.merged_rows()), sorted(own))
        check("restore_own restores only the machine's own rows", g.restore_own(1), 3)
        # L3: a half-written last line of rows.jsonl (a killed process) is ignored, and restore_own cuts it before it appends
        with (g.OUT / "rows.jsonl").open("a") as fh:
            fh.write('{"i": 99, "na')
        check("L3: read_rows ignores a truncated last line", sorted(r["i"] for r in g.read_rows(g.OUT / "rows.jsonl")), sorted(own))
        g.restore_own(1)
        check("L3: restore_own repairs the file (the next append starts on a fresh line)", (g.OUT / "rows.jsonl").read_text().endswith("}\n"), True)
        # L2: the LAST log entry of a window is the play its row came from (play() writes the log before the row)
        import gzip as _gz
        logs_gz = str(g.OUT / "rows.jsonl") + ".logs.jsonl.gz"
        for tag in ("discarded first play", "second play"):
            with _gz.open(logs_gz, "at") as fo:
                fo.write(json.dumps({"i": own[0], "logs": tag}) + "\n")
        g._write_shard(1)
        got_logs = [json.loads(x) for x in _gz.open(g.SHARD_DIR / "m1.logs.jsonl.gz", "rt").read().splitlines()]
        check("L2: the shard keeps the last log entry of a window", [e["logs"] for e in got_logs if e["i"] == own[0]], ["second play"])
        # M3: a pushed shard holding a window that rows.jsonl lacks is never overwritten
        extra_w = [i for i in range(60) if g.owner(i) == 1][3]
        (g.SHARD_DIR / "m1.jsonl").write_text("".join(json.dumps({"i": i, "name": f"w{i}"}) + "\n" for i in [*own, extra_w]))
        check("M3: _write_shard refuses to overwrite pushed rows that rows.jsonl lacks", "refusing to overwrite pushed rows" in raises(lambda: g._write_shard(1)), True)
        check("... and the pushed shard is untouched", len((g.SHARD_DIR / "m1.jsonl").read_text().splitlines()), 4)
        (g.SHARD_DIR / "m1.jsonl").write_text("".join(json.dumps({"i": i, "name": f"w{i}"}) + "\n" for i in own))

        # -------------------------------------------------------------- 7. the final analysis on synthetic rows
        import claim14
        max_excluded_saved, rpw_saved = claim14.MAX_EXCLUDED, claim14.RP_WINDOWS
        claim14.RP_WINDOWS = 60                                    # the toy sample; restored below
        claim_saved = (claim14.MACHINES, claim14.PUSH_EVERY, claim14.MIN_ANALYSED)
        claim14.MACHINES, claim14.PUSH_EVERY = g.MACHINES, g.PUSH_EVERY
        shutil.rmtree(g.SHARD_DIR)
        comps = claim14.comparators()
        syn = claim14.synthetic(60, comps)
        wins = [SimpleNamespace(name=r["name"]) for r in syn]

        real_failed: dict[int, dict[str, Any]] = {}                 # failed rows made by the harness's own play._play_job (section 7b)

        def write_shards(skip_machine: int | None = None, failed: tuple[int, ...] = (),
                         drop: tuple[tuple[int, int], ...] = ()) -> None:
            if g.SHARD_DIR.exists():
                shutil.rmtree(g.SHARD_DIR)
            g.SHARD_DIR.mkdir(parents=True)
            per: dict[int, list[dict[str, Any]]] = {0: [], 1: [], 2: []}
            for r in syn:
                if (g.owner(r["i"]), r["i"] // g.PUSH_EVERY) in drop:
                    continue
                row = ({"i": r["i"], "name": r["name"], "failed": True, "failure": {"class": "init_fetch"},
                        "tries": [{"attempt": 0, "slot": "bba", "class": "init_fetch"}, {"attempt": 1, "slot": "ml_s2", "class": "timeout"},
                                  {"attempt": 2, "slot": "bba", "class": "init_fetch"}]} if r["i"] in failed
                       else {"i": r["i"], "name": r["name"], "real": r["m"], "sim": r["m"]})
                if r["i"] in real_failed:
                    row = real_failed[r["i"]]
                per[g.owner(r["i"])].append(row)
            for k, rows in per.items():
                if k != skip_machine:
                    (g.SHARD_DIR / f"m{k}.jsonl").write_text("".join(json.dumps(x) + "\n" for x in rows))

        real_write_shard = g._write_shard
        commits: list[str] = []
        seen_copies: list[tuple[Path, Path]] = []
        g._rp_prepare = lambda: (h, wins, {})                       # no checks, no week: the rows are synthetic
        g._commit = lambda msg, paths, copies=(): (commits.append(msg), seen_copies.__init__(list(copies)))[0]
        g.OUT.mkdir(parents=True, exist_ok=True)
        looks_before = g.LOOKS_FILE.read_text()
        write_shards(skip_machine=2)
        buf = io.StringIO()
        with redirect_stdout(buf):
            g.cmd_final()
        check("a missing machine: 'not yet played; nothing scored'", "windows not yet played; nothing scored" in buf.getvalue(), True)
        check("... and nothing is written", (g.LOOKS_FILE.read_text(), (g.OUT / "final.json").exists(), commits), (looks_before, False, []))

        write_shards()
        buf = io.StringIO()
        with redirect_stdout(buf):
            g.cmd_final()
        line = g.LOOKS_FILE.read_text().splitlines()[-1]
        res = json.loads(line)
        check("all windows: PASS on a clear synthetic win", (res["decision"], res["passed"], res["of"], res["n_excluded"]),
          ("PASS", len(comps) * len(claim14.test_list()), len(comps) * len(claim14.test_list()), 0))
        check("the result line keeps the key order the keeper and the poller match on", FINAL_PLAIN in line, True)
        for sh in ("keeper_r14.sh", "rp14_final_poller.sh"):
            text = (Path(__file__).resolve().parent / sh).read_text()
            check(f"{sh} matches the gate's result line", FINAL_SH in text, True)
        check("final.json, rows_final.jsonl and one commit", ((g.OUT / "final.json").exists(), (g.OUT / "rows_final.jsonl").exists(), len(commits)), (True, True, 1))
        fj = json.loads((g.OUT / "final.json").read_text())
        check("final.json carries the real, second-seed and simulator analyses and the failures section", sorted(fj),
              ["failures", "lost_machines", "lost_segments", "real", "real_second_seed", "sim_not_registered"])
        check("no failed window: failures section is empty", (fj["failures"]["count"], fj["failures"]["indices"], fj["failures"]["slot_counts"]), (0, [], {}))

        # failed windows (D11): refused while unset, scored and disclosed when registered
        (g.OUT / "final.json").unlink()
        (g.OUT / "rows_final.jsonl").unlink()
        g.LOOKS_FILE.write_text(looks_before)
        commits.clear()
        write_shards(failed=(7,))
        claim14.MAX_EXCLUDED = None                                # D11 unset
        buf = io.StringIO()
        with redirect_stdout(buf):
            msg = raises(g.cmd_final)
        check("a failed window with D11 unset: nothing scored, exit 3", (msg, "D11" in buf.getvalue(), g.LOOKS_FILE.read_text(), commits), ("3", True, looks_before, []))
        claim14.MAX_EXCLUDED = 2
        try:
            buf = io.StringIO()
            with redirect_stdout(buf):
                g.cmd_final()
        finally:
            claim14.MAX_EXCLUDED = max_excluded_saved
        res = json.loads(g.LOOKS_FILE.read_text().splitlines()[-1])
        fj = json.loads((g.OUT / "final.json").read_text())
        check("with MAX_EXCLUDED=2 the window is excluded and disclosed", (res["n_excluded"], fj["real"]["excluded"], fj["real"]["n_windows"]), (1, [7], 59))
        check("the worst-case-ML sensitivity is recorded next to it", "real_sensitivity_worst_case_ml" in fj, True)
        check("failures section: count, indices, per-slot counts of every attempt's failing slot",
              (fj["failures"]["count"], fj["failures"]["indices"], fj["failures"]["slot_counts"], fj["failures"]["class_counts"]),
              (1, [7], {"bba": 2, "ml_s2": 1}, {"init_fetch": 2, "timeout": 1}))
        rows_syn = [{"i": 1, "name": "a", "failed": True}, {"i": 2, "name": "b", "tries": [{"slot": "ml_s0", "class": "timeout"}]},
                    {"i": 3, "name": "c"}]
        fs = g.failures_section(rows_syn)
        check("failures section: a failed row without tries counts as 'unknown'; recovered attempts are listed apart",
              (fs["slot_counts"], fs["recovered_slot_counts"], fs["windows_with_recovered_attempts"]), ({"unknown": 1}, {"ml_s0": 1}, 1))
        fs2 = g.failures_section([{"i": 1, "failed": True, "tries": [{"slot": "ml_s0", "class": "x"}] * 3 + [{"slot": "bba", "class": "x"}]}])
        check("L9: failures concentrated in the ML slot (above 1/11 and at least 3 tries) are stated in the failures section",
              (fs2["ml_concentration"]["concentrated"], fs["ml_concentration"]["concentrated"]), (True, False))
        # L6/L3: a resumed simulator rows file must belong to this week; a truncated last line is ignored
        sim_p = Path(td) / "sim_rows.jsonl"
        wins2 = [SimpleNamespace(name="a#0"), SimpleNamespace(name="b#1")]
        sim_p.write_text(json.dumps({"i": 0, "name": "a#0", "m": {}}) + "\n" + json.dumps({"i": 1, "name": "b#1", "m": {}}) + '\n{"i": 2, "na')
        check("L3: _sim_play resumes over a truncated last line", [r["i"] for r in g._sim_play(wins2, {}, sim_p)], [0, 1])
        sim_p.write_text(json.dumps({"i": 0, "name": "a#0", "m": {}}) + "\n" + json.dumps({"i": 1, "name": "OTHER#1", "m": {}}) + "\n")
        check("L6: _sim_play refuses rows of another week", "do not match this week" in raises(lambda: g._sim_play(wins2, {}, sim_p)), True)

        # -------------------------------------------------------------- 7b. the failed-row shape end to end (harness -> gate -> claim14)
        sys.path.insert(0, str(g.HARNESS))
        import play as rp_play

        def bad_run(decider: Any, sid: str, pol: str, bw: Any, rtt: Any, nseg: int) -> dict[str, Any]:
            raise RuntimeError(f"player error in {sid}: Failed to fetch\n  at fetch_init player.html:118")
        jb = {"i": 7, "name": syn[7]["name"], "n_segments": 49, "bw": [1000.0] * 5, "rtt": [40.0] * 5,
              "order": [("ml_s2", "p"), ("bba", "q")]}
        frow = rp_play._play_job(jb, 3, SimpleNamespace(proc=SimpleNamespace(poll=lambda: None)), bad_run, lambda r, n: {},
                                 lambda *a: {}, retries=2, backoff=(0, 0, 0), sleep=lambda x: None)
        check("the harness's failed row: failure.class, failure.slot, tries", (frow["failed"], sorted(frow["failure"]), len(frow["tries"]),
              frow["failure"]["class"], frow["failure"]["slot"]), (True, ["class", "error", "slot"], 3, "init_fetch", "ml_s2"))
        real_failed[7] = frow
        (g.OUT / "final.json").unlink()
        (g.OUT / "rows_final.jsonl").unlink()
        g.LOOKS_FILE.write_text(looks_before)
        commits.clear()
        write_shards(failed=(7,))
        claim14.MAX_EXCLUDED = 2
        try:
            with redirect_stdout(io.StringIO()):
                g.cmd_final()
        finally:
            claim14.MAX_EXCLUDED = max_excluded_saved
        fj = json.loads((g.OUT / "final.json").read_text())
        ft = fj["real"]["failure_table"]
        fs7 = fj["failures"]
        check("claim14.final and the gate's failures section agree on the harness's failed row",
              ({s: e["tries"] for s, e in ft["slots"].items()}, ft["no_tries_recorded"], fj["real"]["excluded"]),
              (fs7["slot_counts"], 0, fs7["indices"]))
        check("... and both read the attempts' slots and classes", (fs7["slot_counts"], fs7["class_counts"], ft["sunk_by"]),
              ({"ml_s2": 3}, {"init_fetch": 3}, {"ml_s2": 1}))
        del real_failed[7]

        # -------------------------------------------------------------- 8. machine 0 on the coordinator (F-operations-2)
        write_shards()
        (g.OUT / "final.json").unlink()
        (g.OUT / "rows_final.jsonl").unlink()
        g.LOOKS_FILE.write_text(looks_before)
        commits.clear()
        real_procs = g.local_shard_procs
        g.local_shard_procs = lambda: [(4242, ["python3", "gate_r14.py", "shard", "--machine", "0"])]
        buf = io.StringIO()
        with redirect_stdout(buf):
            msg = raises(lambda: g.cmd_final(require_local_shard=True))
        check("final --require-local-shard refuses while this host's own shard runs (exit 5), writes nothing",
              (msg, "own shard is still running" in buf.getvalue(), (g.OUT / "final.json").exists(), g.LOOKS_FILE.read_text(), commits),
              (str(g.EXIT_LOCAL_SHARD), True, False, looks_before, []))
        check("... and logs it to the coordinator's ops log", "own shard is still running" in (g.OPS_ROOT / "coordinator" / "interruptions.log").read_text(), True)
        buf = io.StringIO()
        with redirect_stdout(buf):
            msg = raises(lambda: g.cmd_final(require_local_shard=False))
        check("without the flag final does not look at local processes", (msg, (g.OUT / "final.json").exists()), ("NO ERROR", True))
        (g.OUT / "final.json").unlink()
        (g.OUT / "rows_final.jsonl").unlink()
        g.LOOKS_FILE.write_text(looks_before)
        g.local_shard_procs = lambda: []
        with redirect_stdout(io.StringIO()):
            msg = raises(lambda: g.cmd_final(require_local_shard=True))
        check("shard done: final --require-local-shard scores", (msg, (g.OUT / "final.json").exists()), ("NO ERROR", True))
        write_shards(skip_machine=0)
        (g.OUT / "final.json").unlink()
        buf = io.StringIO()
        with redirect_stdout(buf):
            g.cmd_final(require_local_shard=True)
        check("machine 0's shard missing: 'not yet played', not scored", ("windows not yet played" in buf.getvalue(), (g.OUT / "final.json").exists()), (True, False))
        g.local_shard_procs = real_procs
        # lost segments (H2, phase B review): a (machine, segment) not on origin when its deadline has passed is excluded whole
        import datetime as _dt
        g.PUSH_EVERY = claim14.PUSH_EVERY = 30                      # toy: 2 segments of 10 windows per machine (3 machines, 60 windows)
        claim14.MIN_ANALYSED = 30
        check("SEGMENT_DEADLINE_H = (18, 30): one entry per segment", (g.SEGMENT_DEADLINE_H, g.protocol_problems(3, 30, 60)), ((18, 30), []))

        def launched(hours_ago: float | None) -> None:
            (g.OPS_ROOT).mkdir(parents=True, exist_ok=True)
            for n_ in ("coordinator.log", "coordinator.local.log"):
                (g.OPS_ROOT / n_).unlink(missing_ok=True)
            if hours_ago is not None:
                t_ = _dt.datetime.now(_dt.timezone.utc) - _dt.timedelta(hours=hours_ago)
                (g.OPS_ROOT / "coordinator.local.log").write_text(f"launch {t_.isoformat()}\n")

        def run_final() -> tuple[str, str]:
            for f_ in ("final.json", "rows_final.jsonl"):
                (g.OUT / f_).unlink(missing_ok=True)
            g.LOOKS_FILE.write_text(looks_before)
            commits.clear()
            b_ = io.StringIO()
            with redirect_stdout(b_):
                m_ = raises(g.cmd_final)
            return m_, b_.getvalue()
        write_shards(drop=((2, 1),))                                # machine 2 pushed segment 1 and nothing more
        check("a half-pushed machine, no launch record: the final waits", run_final()[1].count("windows not yet played; nothing scored"), 1)
        launched(20)
        have = g.merged_rows()
        check("20 h after launch: segment 1 (18 h) is due and present; segment 2 (30 h) is not due: nothing lost",
              (g.lost_segments(have), (g.OUT / "final.json").exists()), ([], False))
        check("... the final still waits for machine 2's segment 2", "windows not yet played" in run_final()[1], True)
        launched(31)
        check("31 h after launch: (machine 2, segment 2) is lost, segment 1 of machine 2 is kept", (g.lost_segments(have), g.lost_machines(have)), ([(2, 1)], []))
        m_, out_ = run_final()
        fj = json.loads((g.OUT / "final.json").read_text())
        res = json.loads(g.LOOKS_FILE.read_text().splitlines()[-1])
        check("the final runs: n = 60 - 10, lost_segments [[2, 1]] in final.json, the look line and the claim",
              (m_, res["n_windows"], fj["lost_segments"], fj["lost_machines"], fj["real"]["lost_segments"], len(commits)),
              ("NO ERROR", 50, [[2, 1]], [], [[2, 1]], 1))
        rows_f = [json.loads(x) for x in (g.OUT / "rows_final.jsonl").read_text().splitlines()]
        sc = Counter(r["i"] % 5 for r in rows_f)
        check("... the 50 windows keep the seeds balanced (10 per ML seed) and machine 2's lost segment is not in them",
              (sorted(sc.values()), any(g.owner(r["i"]) == 2 and r["i"] >= 30 for r in rows_f), any(g.owner(r["i"]) == 2 and r["i"] < 30 for r in rows_f)),
              ([10] * 5, False, True))
        write_shards(skip_machine=2)
        launched(20)
        check("machine 2 with no row at 20 h: only its segment 1 is due", (g.lost_segments(g.merged_rows()), "windows not yet played" in run_final()[1]), ([(2, 0)], True))
        launched(31)
        have = g.merged_rows()
        m_, out_ = run_final()
        fj = json.loads((g.OUT / "final.json").read_text())
        check("machine 2 with no row at 31 h is a lost machine (the old whole-machine rule is the special case)",
              (g.lost_machines(have), fj["lost_machines"], fj["lost_segments"], json.loads(g.LOOKS_FILE.read_text().splitlines()[-1])["n_windows"]),
              ([2], [2], [[2, 0], [2, 1]], 40))
        claim14.MIN_ANALYSED = 4800
        m_, out_ = run_final()
        check("MIN_ANALYSED stays 4800: a toy sample after a loss is no analysis (exit 3, nothing written)",
              (m_, "fewer than MIN_ANALYSED" in out_, (g.OUT / "final.json").exists(), commits), ("3", True, False, []))
        claim14.MIN_ANALYSED = 30
        write_shards(drop=((1, 1), (2, 1)))
        m_, out_ = run_final()
        check("two lost segments of different machines keep the seeds balanced and score (n = 40)",
              (m_, json.loads(g.LOOKS_FILE.read_text().splitlines()[-1])["n_windows"], json.loads((g.OUT / "final.json").read_text())["lost_segments"]),
              ("NO ERROR", 40, [[1, 1], [2, 1]]))
        # MAX_EXCLUDED counts failed windows only: 3 failed windows + a lost segment, MAX_EXCLUDED = 3 passes, 2 refuses
        write_shards(drop=((2, 1),), failed=(0, 1, 2))
        claim14.MAX_EXCLUDED = 3
        m_, out_ = run_final()
        check("MAX_EXCLUDED applies to failed windows only (3 failed + a lost segment of 10 pass at MAX_EXCLUDED = 3)",
              (m_, json.loads(g.LOOKS_FILE.read_text().splitlines()[-1])["n_excluded"]), ("NO ERROR", 3))
        claim14.MAX_EXCLUDED = 2
        m_, out_ = run_final()
        check("... and MAX_EXCLUDED = 2 refuses it (exit 3)", (m_, "exceed the registered maximum" in out_), ("3", True))
        claim14.MAX_EXCLUDED = max_excluded_saved
        launched(None)
        g.PUSH_EVERY, claim14.PUSH_EVERY, claim14.MIN_ANALYSED = 150, 150, claim_saved[2]
        # L1: a claim whose rows and failed list do not form the analysed sample is refused (counts alone passed it)
        check("L1: a scored index that is also failed is refused", "both scored and excluded" in raises(
            lambda: claim14._check_accounting(59, [1], 60, (), (), list(range(59)))), True)
        check("L1: a failed index outside the registered windows is refused", "outside the analysed sample" in raises(
            lambda: claim14._check_accounting(59, [99999], 60, (), (), list(range(59)))), True)
        # the /proc scan itself: a fake proc tree, then a real child process
        fake = Path(td) / "proc"
        for pid, argv in ((4001, ["python3", "/x/pipeline/gate_r14.py", "shard", "--machine", "0"]),
                          (4002, ["python3", "/x/pipeline/gate_r14.py", "final"]),
                          (4003, ["bash", "-c", "echo gate_r14.py shard"]),
                          (4004, ["sh", "/x/pipeline/keeper_r14.sh", "7"])):
            (fake / str(pid)).mkdir(parents=True)
            (fake / str(pid) / "cmdline").write_bytes(b"\0".join(a.encode() for a in argv) + b"\0")
        check("local_shard_procs: only the 'gate_r14.py ... shard' process counts", [x[0] for x in g.local_shard_procs(fake)], [4001])
        child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)", "pipeline/gate_r14.py", "shard", "--machine", "0"])
        try:
            time.sleep(0.5)
            check("local_shard_procs finds a real running shard process", child.pid in [x[0] for x in g.local_shard_procs()], True)
        finally:
            child.terminate()
            child.wait()
        check("... and not after it exited", child.pid in [x[0] for x in g.local_shard_procs()], False)

        # -------------------------------------------------------------- 9. self-binding: the pull must not change the running code
        bound_dir = Path(td) / "bound"
        bound_dir.mkdir()
        files = tuple(bound_dir / n for n in ("gate_r14.py", "from_findings14.py", "claim14.py", "harness.py"))
        for f in files:
            f.write_text("# version 1\n")
        saved_bound = (g.BOUND_PATHS, g.BOUND_AT_IMPORT)
        g.BOUND_PATHS = files
        g.BOUND_AT_IMPORT = g._bound_hashes()
        check("unchanged code: check_bound passes", raises(lambda: g.check_bound("m5")), "NO ERROR")
        orig_pull = g._pull
        g._pull = lambda: files[2].write_text("# version 2: the amended claim\n")      # the pull delivers new code
        g._rp_prepare = lambda: (h, wins, {})
        sys.modules["play"] = SimpleNamespace(play=lambda *a, **k: (_ for _ in ()).throw(AssertionError("played after a changed pull")))
        g.MACHINES = 3
        for stale_rows in (g.OUT / "rows.jsonl", Path(str(g.OUT / "rows.jsonl") + ".logs.jsonl.gz")):
            stale_rows.unlink(missing_ok=True)                 # section 6's restored toy rows
        write_shards()
        msg = raises(lambda: g.cmd_shard(1, 8))
        log5 = (g.OPS_ROOT / "m1" / "interruptions.log").read_text()
        check("cmd_shard: a pull that changes claim14.py -> 'gate changed after pull; restart required', exit 4, nothing played",
              (msg, "gate changed after pull; restart required" in log5, "claim14.py" in log5), (str(g.EXIT_CHANGED), True, True))
        files[2].write_text("# version 1\n")
        # H3a: ANY file of the locked set binds the process, not only the gate, from_findings14 and claim14
        g._pull = lambda: files[3].write_text("# version 2: the harness (a changed constant)\n")
        sys.modules["play"] = SimpleNamespace(play=lambda *a, **k: (_ for _ in ()).throw(AssertionError("played after a changed pull")))
        (g.OPS_ROOT / "m1" / "interruptions.log").unlink()
        msg = raises(lambda: g.cmd_shard(1, 8))
        log5 = (g.OPS_ROOT / "m1" / "interruptions.log").read_text()
        check("H3a: a pull that changes only the harness -> 'gate changed after pull; restart required', exit 4, nothing played",
              (msg, "gate changed after pull; restart required" in log5, "harness.py" in log5), (str(g.EXIT_CHANGED), True, True))
        files[3].write_text("# version 1\n")
        buf = io.StringIO()
        g._pull = lambda: files[0].write_text("# version 3: the gate itself\n")
        with redirect_stdout(buf):
            msg = raises(lambda: g.cmd_final())
        check("cmd_final: a pull that changes the gate -> exit 4 and the ops log",
              (msg, "gate changed after pull; restart required" in (g.OPS_ROOT / "coordinator" / "interruptions.log").read_text()),
              (str(g.EXIT_CHANGED), True))
        # the launch checklist's launch line is what launch_time() parses
        import re as _re
        import subprocess as _sp
        cl = (Path(g.__file__).resolve().parent / "launch_checklist_r14.md").read_text()
        wk = (Path(g.__file__).resolve().parent / "RP14_WORKER.md").read_text()
        check("H1: the checklist commits rp14_ops/LAUNCH once and the worker doc tests 'contains', not 'equals'",
              ('git commit -m "RP14 LAUNCH $L" -- pipeline/p14_runs/rp14_ops/LAUNCH' in cl, "merge-base --is-ancestor LAUNCH HEAD" in wk,
               "must equal `LAUNCH`" in wk), (True, True, False))
        mm = _re.search(r'`echo ("launch [^`]*?") >> pipeline/p14_runs/rp14_ops/coordinator.local.log`', cl)
        check("the checklist's launch step writes a 'launch <ISO utc>' line", mm is not None, True)
        if mm:
            ld = Path(td) / "launch_ops"
            ld.mkdir()
            line = _sp.run(["sh", "-c", f"echo {mm.group(1).replace('$(git rev-parse --short origin/main)', 'abc1234')}"],
                           capture_output=True, text=True).stdout
            (ld / "coordinator.local.log").write_text("2026-01-01T00:00:00Z final poller: started\n" + line)
            lt = g.launch_time(ld)
            check("gate.launch_time() reads the checklist's line", (lt is not None, lt and lt.tzinfo is not None), (True, True))

        # cmd_shard hands the lane-failure log to play() and records the browser build (F-operations-5/6)
        files[0].write_text("# version 1\n")
        g.BOUND_AT_IMPORT = g._bound_hashes()
        g._pull = lambda: None
        seen: dict[str, Any] = {}
        sys.modules["play"] = SimpleNamespace(play=lambda *a, **k: seen.update(k) or [])
        sys.modules["harness"] = SimpleNamespace(chrome_sha256=lambda: "ab" * 32, chrome_override=lambda: False)
        g._verify_look = lambda kind, h_: None
        g._write_shard = lambda machine: []
        commits.clear()
        # M3: the pull comes BEFORE restore_own: a clone behind origin gets the pushed shard first and restores it
        for f_ in (g.OUT / "rows.jsonl", Path(str(g.OUT / "rows.jsonl") + ".logs.jsonl.gz")):
            f_.unlink(missing_ok=True)
        shutil.rmtree(g.SHARD_DIR, ignore_errors=True)
        own1 = [i for i in range(60) if g.owner(i) == 1][:4]

        def pull_delivers_shard() -> None:
            g.SHARD_DIR.mkdir(parents=True, exist_ok=True)
            (g.SHARD_DIR / "m1.jsonl").write_text("".join(json.dumps({"i": i, "name": wins[i].name, "real": {}, "sim": {}}) + "\n" for i in own1))
        g._pull = pull_delivers_shard
        g._write_shard = real_write_shard
        buf = io.StringIO()
        with redirect_stdout(buf):
            g.cmd_shard(1, 8)
        check("M3: a clone behind origin restores the shard its pull delivers (4 rows) instead of replaying them",
              ("machine 1: 4 pushed rows restored" in buf.getvalue(), len(g.read_rows(g.OUT / "rows.jsonl"))), (True, 4))
        sys.modules["harness"] = SimpleNamespace(chrome_sha256=lambda: "ab" * 32, chrome_override=lambda: True)
        check("L5: an environment override of the pinned Chromium is refused", "override the pinned Chromium" in raises(lambda: g.cmd_shard(1, 8)), True)
        sys.modules["harness"] = SimpleNamespace(chrome_sha256=lambda: "ab" * 32, chrome_override=lambda: False)
        g._pull = lambda: None
        g._write_shard = lambda machine: []
        commits.clear()
        g.cmd_shard(1, 8)
        check("cmd_shard passes fail_log=<ops>/lane_failures.log to play()", seen.get("fail_log"), g.OPS_ROOT / "m1" / "lane_failures.log")
        env_j = json.loads((g.OPS_ROOT / "m1" / "environment.json").read_text())
        check("L9: every shard commit carries the environment record (python, packages, freeze hash, Chromium hash)",
              (sorted(env_j)[:3], env_j["chrome_sha256"]), (["chrome_sha256", "freeze_sha256", "freeze_source"], "ab" * 32))
        check("M4: the committed copies come from the local ops files (heartbeat, lane_failures.log ... are copied under the lock)",
              [d_.name for _, d_ in seen_copies], list(g.SNAPSHOT_FILES))
        check("cmd_shard records the browser sha256 (commit message and ops/chrome.sha256)",
              (any("browser sha256 " + "ab" * 32 in c for c in commits), (g.OPS_ROOT / "m1" / "chrome.sha256").read_text().strip()),
              (True, "ab" * 32))
        sys.modules.pop("harness", None)
        g._pull = orig_pull
        sys.modules.pop("play", None)
        g.BOUND_PATHS, g.BOUND_AT_IMPORT = saved_bound
        bound_keys = set(g.BOUND_AT_IMPORT)
        check("H3a: the whole locked set is bound at import (gate, from_findings14, claim14 AND harness, play, abr ...)",
              (len(bound_keys) > 250, {"realplayer14/harness.py", "realplayer14/play.py", "realplayer14/session.py"} <= bound_keys,
               {"pipeline/claim14.py", "pipeline/from_findings14.py", "pipeline/gate_r14.py"} <= bound_keys,
               any(k.startswith("abr_v2/src/abr/") for k in bound_keys)), (True, True, True, True))

    claim14.RP_WINDOWS = rpw_saved
    claim14.MACHINES, claim14.PUSH_EVERY, claim14.MIN_ANALYSED = claim_saved
    for k, v in saved.items():
        setattr(g, k, v)
    # ------------------------------------------------------------------ 8. the harness and the claim list the same comparators
    ctrl = Path(g.HARNESS) / "control.py"
    if ctrl.is_file():
        import importlib
        import claim14 as c14
        sys.path.insert(0, str(ctrl.parent))
        try:
            control = importlib.import_module("control")
            check("realplayer14/control.py COMPARATORS == claim14.comparators()", sorted(control.COMPARATORS), sorted(c14.comparators()))
            check("... and its fallback roster (used if claim14 cannot be imported) names the same comparators",
                  sorted(getattr(control, "FALLBACK_COMPARATORS", control.COMPARATORS)), sorted(c14.comparators()))
        except ImportError as e:
            print(f"skip harness comparator comparison (control.py not importable here: {e})")
        finally:
            sys.path.remove(str(ctrl.parent))
    else:
        print("skip harness comparator comparison (no realplayer14/control.py in this checkout)")
    print("gate_r14 self-test OK" if not fails else f"gate_r14 self-test FAILED: {fails}")
    return 1 if fails else 0
