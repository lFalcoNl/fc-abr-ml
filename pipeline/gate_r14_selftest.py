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

        # -------------------------------------------------------------- 7. the final analysis on synthetic rows
        import claim14
        max_excluded_saved, rpw_saved = claim14.MAX_EXCLUDED, claim14.RP_WINDOWS
        claim14.RP_WINDOWS = 60                                    # the toy sample; restored below
        shutil.rmtree(g.SHARD_DIR)
        comps = claim14.comparators()
        syn = claim14.synthetic(60, comps)
        wins = [SimpleNamespace(name=r["name"]) for r in syn]

        real_failed: dict[int, dict[str, Any]] = {}                 # failed rows made by the harness's own play._play_job (section 7b)

        def write_shards(skip_machine: int | None = None, failed: tuple[int, ...] = ()) -> None:
            if g.SHARD_DIR.exists():
                shutil.rmtree(g.SHARD_DIR)
            g.SHARD_DIR.mkdir(parents=True)
            per: dict[int, list[dict[str, Any]]] = {0: [], 1: [], 2: []}
            for r in syn:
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

        commits: list[str] = []
        g._rp_prepare = lambda: (h, wins, {})                       # no checks, no week: the rows are synthetic
        g._commit = lambda msg, paths: commits.append(msg)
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
              ["failures", "lost_machines", "real", "real_second_seed", "sim_not_registered"])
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
        # lost machines (LOST_MACHINE_RULE): only whole machines with no pushed row, only after the deadline from the launch record
        write_shards(skip_machine=2)
        have = g.merged_rows()
        check("no launch record: no machine is lost", g.lost_machines(have), [])
        (g.OPS_ROOT / "coordinator").mkdir(parents=True, exist_ok=True)
        import datetime as _dt
        t0 = _dt.datetime.now(_dt.timezone.utc) - _dt.timedelta(hours=g.LOST_DEADLINE_H - 1)
        (g.OPS_ROOT / "coordinator.log").write_text(f"launch {t0.isoformat()}\n")
        check("before the deadline: none lost", g.lost_machines(have), [])
        t0 = _dt.datetime.now(_dt.timezone.utc) - _dt.timedelta(hours=g.LOST_DEADLINE_H + 1)
        (g.OPS_ROOT / "coordinator.log").write_text(f"launch {t0.isoformat()}\n")
        check("after the deadline: the machine without any row is lost, whole", g.lost_machines(have), [2])
        buf = io.StringIO()
        with redirect_stdout(buf):
            msg = raises(g.cmd_final)
        check("lost machine on a toy sample (< MIN_ANALYSED): nothing scored, exit 3", (msg, (g.OUT / "final.json").exists()), ("3", False))
        (g.OPS_ROOT / "coordinator.log").unlink()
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
        files = tuple(bound_dir / n for n in ("gate_r14.py", "from_findings14.py", "claim14.py"))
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
        mm = _re.search(r'`echo ("launch [^`]*?") >> pipeline/p14_runs/rp14_ops/coordinator.log`', cl)
        check("the checklist's launch step writes a 'launch <ISO utc>' line", mm is not None, True)
        if mm:
            ld = Path(td) / "launch_ops"
            ld.mkdir()
            line = _sp.run(["sh", "-c", f"echo {mm.group(1).replace('$(git rev-parse --short origin/main)', 'abc1234')}"],
                           capture_output=True, text=True).stdout
            (ld / "coordinator.log").write_text("2026-01-01T00:00:00Z final poller: started\n" + line)
            lt = g.launch_time(ld)
            check("gate.launch_time() reads the checklist's line", (lt is not None, lt and lt.tzinfo is not None), (True, True))

        # cmd_shard hands the lane-failure log to play() and records the browser build (F-operations-5/6)
        files[0].write_text("# version 1\n")
        g.BOUND_AT_IMPORT = g._bound_hashes()
        g._pull = lambda: None
        seen: dict[str, Any] = {}
        sys.modules["play"] = SimpleNamespace(play=lambda *a, **k: seen.update(k) or [])
        sys.modules["harness"] = SimpleNamespace(chrome_sha256=lambda: "ab" * 32)
        g._verify_look = lambda kind, h_: None
        g._write_shard = lambda machine: []
        commits.clear()
        g.cmd_shard(1, 8)
        check("cmd_shard passes fail_log=<ops>/lane_failures.log to play()", seen.get("fail_log"), g.OPS_ROOT / "m1" / "lane_failures.log")
        check("cmd_shard records the browser sha256 (commit message and ops/chrome.sha256)",
              (any("browser sha256 " + "ab" * 32 in c for c in commits), (g.OPS_ROOT / "m1" / "chrome.sha256").read_text().strip()),
              (True, "ab" * 32))
        sys.modules.pop("harness", None)
        g._pull = orig_pull
        sys.modules.pop("play", None)
        g.BOUND_PATHS, g.BOUND_AT_IMPORT = saved_bound
        check("the real files are bound at import (gate, from_findings14, claim14)", sorted(g.BOUND_AT_IMPORT), ["claim14.py", "from_findings14.py", "gate_r14.py"])

    claim14.RP_WINDOWS = rpw_saved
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
