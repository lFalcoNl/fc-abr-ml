#!/usr/bin/env python3
"""Write or check R14.lock: the lock of PREREG_R14 (stage 1, "freeze", of PIPELINE_R14.md), built like lock_r13.py
(sha256 of every file the registered test can run or reads as a table/model) with one addition: the import-graph test.

    python lock_r14.py write <reason>   # refuses unless the gate's import graph is covered by the files being locked
    python lock_r14.py check            # exit 1 if a locked file differs OR the locked set no longer covers the graph
    python lock_r14.py status [--gate G]  # read-only: open TODO markers, missing files, graph coverage of G (default
                                        # the R14 gate); writes nothing
    python lock_r14.py --self-test      # synthetic repository, no real file is touched

What it locks: lock_r13's set (which holds S11's, RP10's, RP9's ... chain) plus NEW / CANDIDATE_FILES / the candidate
spec directory / the harness directory below, plus the media digest (as lock_r13). Everything that is specific to
the frozen R14 candidate is a TODO marker at the top of this file: ``write`` refuses while any marker is left, so
the lock can only be written after the candidate is frozen and the lists are filled in by the coordinator.

The import-graph test (import_graph.py, same directory) walks the gate's static import graph (module bodies and
function bodies, sys.path tricks, script references) and refuses to write when any repository .py file the gate can
reach is not among the files being locked. ``check`` repeats the test against the keys of the lock file itself, so a
committed lock that does not cover the graph fails too. A declared PRUNE entry (an import in a file that the gate
does not execute) is printed on every run and goes into the LEDGER event with its justification.

lock_r13's files()/digest() are called read-only; locked files are never edited by this script.
"""
from __future__ import annotations

import contextlib
import datetime as dt
import hashlib
import io
import json
import sys
import tempfile
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import import_graph  # noqa: E402

REPO = import_graph.find_repo(HERE)
sys.path.insert(0, str(REPO / "pipeline"))


def sibling(name: str) -> str:
    """Repo-relative path of a file that lives next to this script (so the lists work wherever the file is put)."""
    try:
        return (HERE / name).relative_to(REPO).as_posix()
    except ValueError:                      # run from the worktree against another checkout ($FCABR_REPO): same layout
        return f"pipeline/r14/{name}"


# ------------------------------------------------------------------------------------- R14 parameters (coordinator)
PREREG = "PREREG_R14"
LOCK_NAME = "pipeline/R14.lock"
GATE = sibling("gate_r14.py")             # the gate whose import graph must be covered (written at freeze)
GATE_CWD = "abr_v2"                       # gates are run as `cd abr_v2 && python ../pipeline/gate_r14.py ...`
NEW = [                                    # protocol, scripts, tables of R14 that exist before the freeze
    "pipeline/PREREG_R14.md",
    "pipeline/R13.lock",
    sibling("lock_r14.py"), sibling("import_graph.py"), sibling("gate_r14.py"), sibling("draw_r14.py"),
    sibling("claim14.py"),
    # the lock scripts the gate runs `check` on are executed code too (lock6 imports lock5, lock5 imports lock4)
    *[f"pipeline/{n}.py" for n in ("lock4", "lock5", "lock6", "lock7", "lock8", "lock8d", "lock9", "lock_rp9",
                                   "lock_rp10", "lock_s11", "lock_r13")],
    "pipeline/gate6.py",                    # named in puffer6.py's sealed-split messages; the walk follows script names
]
DRAW_OUTPUT = "pipeline/p14/draw_r14.json"   # locked once it exists (R13 left its draw output out of its lock)
CANDIDATE_FILES = [
    # TODO(frozen candidate): the candidate spec, e.g. "pipeline/p14_specs/cand_<name>.json"
    "TODO: candidate spec file(s)",
    # TODO(frozen candidate): every model file the spec loads (trigger, planner, stall classifier, TTP ...)
    "TODO: model files of the frozen candidate",
    # TODO(frozen candidate): new policy / rule modules of R14 and their parity tests
    "TODO: new policy, rule and test modules of the frozen candidate",
]
CAND_SPECS_DIR = "pipeline/p14_specs"       # every *.json in it is locked (as lock_r13's p13_specs)
HARNESS = "TODO:realplayer14"              # TODO(harness): the real-player harness directory of R14 (rglob, minus runs/)
# Imports that appear in the gate's static graph but are not executed on its code path. Each needs a reason; the
# reasons are printed and written to the LEDGER event. Evidence: the audit-hook run (leakage_dyn_imports.py).
PRUNE: dict[str, str] = {
    "pipeline/common.py::scripts_real10_v4":
        "TODO(confirm): common.ml_roster (function-level import) is not called by gate_r13 / gate_rp10 "
        "(audit_leakage.md 4.2: scripts_real10_v4 is not among the modules loaded by the dynamic run); re-check for gate_r14",
}
EXTRA_ROOTS: list[str] = []                 # additional search roots for the walk (relative to the repo), if any


# ---------------------------------------------------------------------------------------------------------- core
@dataclass
class Cfg:
    repo: Path
    lock: Path
    ledger: Path
    gate: str
    gate_cwd: str
    base_files: Callable[[], list[str]]
    base_extra_digest: Callable[[], dict[str, str]]
    new: list[str]
    candidate_files: list[str]
    cand_specs_dir: str | None
    harness: str | None
    draw_output: str | None
    prune: dict[str, str] = field(default_factory=dict)
    extra_roots: list[str] = field(default_factory=list)
    prereg: str = PREREG

    def todo_markers(self) -> list[str]:
        items = [*self.new, *self.candidate_files, *([self.harness] if self.harness else []), *self.prune.values(),
                 self.gate]
        return [x for x in items if "TODO" in x]

    def files(self) -> list[str]:
        base = self.base_files()
        extra = [f for f in [*self.new, *self.candidate_files] if "TODO" not in f]
        if self.cand_specs_dir and (self.repo / self.cand_specs_dir).is_dir():
            extra += sorted(p.relative_to(self.repo).as_posix() for p in (self.repo / self.cand_specs_dir).glob("*.json"))
        if self.harness and "TODO" not in self.harness and (self.repo / self.harness).is_dir():
            extra += sorted(p.relative_to(self.repo).as_posix() for p in (self.repo / self.harness).rglob("*")
                            if p.is_file() and "__pycache__" not in p.parts and "runs" not in p.parts)
        if self.draw_output and (self.repo / self.draw_output).is_file():
            extra.append(self.draw_output)
        return base + [f for f in dict.fromkeys(extra) if f not in base]

    def missing(self) -> list[str]:
        return [f for f in self.files() if not (self.repo / f).is_file()]

    def digest(self) -> dict[str, str]:
        return {**{f: hashlib.sha256((self.repo / f).read_bytes()).hexdigest() for f in self.files()},
                **self.base_extra_digest()}


def graph_test(cfg: Cfg, covered: set[str], *, quiet: bool = False) -> tuple[bool, list[str], import_graph.Report | None]:
    """The import-graph test of the gate against ``covered``. Returns (ok, problems, report)."""
    gate = cfg.repo / cfg.gate
    if "TODO" in cfg.gate or not gate.is_file():
        return False, [f"gate {cfg.gate} does not exist yet: the graph cannot be walked"], None
    rc, rep = import_graph.check_graph(gate, cfg.repo, {"R14": covered}, strict_dynamic=True, prune=list(cfg.prune),
                                       extra_roots=[cfg.repo / r for r in cfg.extra_roots],
                                       cwd=cfg.repo / cfg.gate_cwd)
    if not quiet:
        print("\n".join(rep.lines))
    problems = [f"not covered: {f}" for f in rep.uncovered] + [f"unresolved dynamic import: {d}" for d in rep.graph.dynamic]
    return rc == 0, problems, rep


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def cmd_write(cfg: Cfg, reason: str) -> int:
    todo = cfg.todo_markers()
    if todo:
        print("R14.lock NOT written: open TODO markers in lock_r14.py (fill them when the candidate is frozen):")
        print("\n".join(f"  {t[:150]}" for t in todo))
        return 2
    miss = cfg.missing()
    if miss:
        print(f"R14.lock NOT written: {len(miss)} listed files do not exist: {miss[:10]}")
        return 2
    files = cfg.files()
    ok, problems, rep = graph_test(cfg, set(files))
    if not ok:
        print(f"R14.lock NOT written: the lock would not cover the gate's import graph ({len(problems)} problems).")
        print("Add the modules to NEW / CANDIDATE_FILES (or declare a justified PRUNE entry), then retry.")
        return 1
    if cfg.draw_output and not (cfg.repo / cfg.draw_output).is_file():
        print(f"NOTE: {cfg.draw_output} does not exist yet; rewrite the lock after the draw and before any data is read.")
    old = json.loads(cfg.lock.read_text()) if cfg.lock.exists() else None
    new = {"utc": now(), "sha256": cfg.digest()}
    cfg.lock.write_text(json.dumps(new, indent=1) + "\n")
    h = hashlib.sha256(cfg.lock.read_bytes()).hexdigest()
    changed = sorted(k for k in new["sha256"] if not old or old["sha256"].get(k) != new["sha256"][k])
    with cfg.ledger.open("a") as fh:
        fh.write(json.dumps({"event": "lock", "prereg": cfg.prereg, "utc": new["utc"], "reason": reason,
                             "lock_sha256": h, "changed": changed,
                             "import_graph": {"gate": cfg.gate, "reachable": len(rep.graph.files()),
                                              "uncovered": 0, "pruned": cfg.prune,
                                              "data_refs_unlocked": rep.data_unlocked}}) + "\n")
    print(f"{cfg.lock.name} written ({h[:12]}); {len(new['sha256'])} files; changed: {len(changed)}; "
          f"import graph covered ({len(rep.graph.files())} reachable files)")
    return 0


def cmd_check(cfg: Cfg) -> int:
    if not cfg.lock.exists():
        print(f"{cfg.lock.name} missing")
        return 1
    locked = json.loads(cfg.lock.read_text())["sha256"]
    try:
        now_ = cfg.digest()
    except FileNotFoundError as e:
        print(f"{cfg.lock.name} MISMATCH: a locked file is missing: {e.filename}")
        return 1
    bad = sorted(k for k in set(locked) | set(now_) if locked.get(k) != now_.get(k))
    if bad:
        print(f"{cfg.lock.name} MISMATCH: {bad}")
        return 1
    ok, problems, _ = graph_test(cfg, set(locked), quiet=True)
    if not ok:
        print(f"{cfg.lock.name} does not cover the gate's import graph: {problems[:20]}")
        return 1
    print(f"{cfg.lock.name} OK")
    return 0


def cmd_status(cfg: Cfg) -> int:
    try:
        cfg.files()
    except FileNotFoundError as e:
        print(f"status impossible: {e.filename} is missing in {cfg.repo} (sparse checkout? set FCABR_REPO to a full one)")
        return 1
    todo, miss = cfg.todo_markers(), cfg.missing()
    print(f"gate: {cfg.gate} ({'present' if (cfg.repo / cfg.gate).is_file() else 'MISSING'})")
    print(f"open TODO markers: {len(todo)}")
    print("\n".join(f"  {t[:150]}" for t in todo))
    print(f"files to lock: {len(cfg.files())}; listed but missing: {len(miss)} {miss[:10]}")
    ok, problems, _ = graph_test(cfg, set(cfg.files()), quiet=True)
    print(f"import-graph test on the files to lock: {'OK' if ok else f'FAIL ({len(problems)} problems)'}")
    print("\n".join(f"  {p}" for p in problems[:40]))
    return 0 if (ok and not todo and not miss) else 1


def real_cfg() -> Cfg:
    import lock_r13
    return Cfg(repo=REPO, lock=REPO / LOCK_NAME, ledger=REPO / "pipeline" / "LEDGER.jsonl", gate=GATE, gate_cwd=GATE_CWD,
               base_files=lock_r13.files,
               base_extra_digest=lambda: {"realplayer/media/*": lock_r13.lock_s11.lock_rp10.lock_rp9.media_digest()},
               new=NEW, candidate_files=CANDIDATE_FILES, cand_specs_dir=CAND_SPECS_DIR, harness=HARNESS,
               draw_output=DRAW_OUTPUT, prune=PRUNE, extra_roots=EXTRA_ROOTS)


# ------------------------------------------------------------------------------------------------------ self-test
def self_test() -> None:
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            _self_test()
    except AssertionError:
        sys.stdout.write(buf.getvalue())
        raise
    print("lock_r14 self-test: 9 scenarios passed (TODO block, uncovered refusal, prune+ledger, full write/check, "
          "edit caught, new spec file caught, stale lock vs new import caught, draw output joins, missing file/gate)")
    print("lock_r14 self-test OK")


def _self_test() -> None:
    with tempfile.TemporaryDirectory(prefix="lock_r14_selftest_") as td:
        repo = Path(td).resolve()

        def w(p: str, s: str = "") -> None:
            (repo / p).parent.mkdir(parents=True, exist_ok=True)
            (repo / p).write_text(s)

        w("pipeline/gate_r14.py", "import sys\nfrom pathlib import Path\nimport cand14\n"
                                  "def f():\n    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'lib'))\n"
                                  "    import helper\n    import tail\n")
        w("pipeline/cand14.py", "x = 1\n")
        w("lib/helper.py", "y = 1\n")
        w("lib/tail.py", "z = 1\n")
        w("pipeline/base.py", "")
        w("pipeline/p14_specs/cand.json", "{}")
        w("pipeline/LEDGER.jsonl", "")
        base = ["pipeline/base.py"]
        mk = lambda **kw: Cfg(repo=repo, lock=repo / "pipeline/R14.lock", ledger=repo / "pipeline/LEDGER.jsonl",   # noqa: E731
                              gate="pipeline/gate_r14.py", gate_cwd="abr_v2", base_files=lambda: list(base),
                              base_extra_digest=lambda: {"media": "m"}, cand_specs_dir="pipeline/p14_specs",
                              harness=None, draw_output="pipeline/p14/draw_r14.json",
                              **{"new": ["pipeline/gate_r14.py"], "candidate_files": [], **kw})
        (repo / "abr_v2").mkdir()
        # 1. TODO markers block the write
        cfg = mk(candidate_files=["TODO: candidate"])
        assert cmd_write(cfg, "t") == 2 and not cfg.lock.exists()
        # 2. uncovered graph: refused, nothing written, nothing in the ledger
        cfg = mk()
        assert cmd_write(cfg, "t") == 1 and not cfg.lock.exists() and (repo / "pipeline/LEDGER.jsonl").read_text() == ""
        # 3. a pruned import is declared with a reason; the rest still has to be covered
        cfg = mk(new=["pipeline/gate_r14.py", "pipeline/cand14.py", "lib/helper.py"], prune={"pipeline/gate_r14.py::tail": "r"})
        assert cmd_write(cfg, "pruned") == 0
        led = json.loads((repo / "pipeline/LEDGER.jsonl").read_text().splitlines()[-1])
        assert led["import_graph"]["pruned"] == {"pipeline/gate_r14.py::tail": "r"} and led["event"] == "lock"
        # 4. covered fully
        cfg = mk(new=["pipeline/gate_r14.py", "pipeline/cand14.py", "lib/helper.py", "lib/tail.py"])
        assert cmd_write(cfg, "full") == 0 and cmd_check(cfg) == 0
        # 5. an edit to a locked file is caught
        w("lib/helper.py", "y = 2\n")
        assert cmd_check(cfg) == 1
        w("lib/helper.py", "y = 1\n")
        assert cmd_check(cfg) == 0
        # 6. a file added to the locked directory (candidate spec dir) is caught as a mismatch
        w("pipeline/p14_specs/cand2.json", "{}")
        assert cmd_check(cfg) == 1
        (repo / "pipeline/p14_specs/cand2.json").unlink()
        assert cmd_check(cfg) == 0
        # 7. a lock that predates a new import in the gate fails the graph test even if every hash matches
        w("lib/newmod.py", "")
        w("pipeline/gate_r14.py", (repo / "pipeline/gate_r14.py").read_text() + "    import newmod\n")
        locked = json.loads(cfg.lock.read_text())
        locked["sha256"]["pipeline/gate_r14.py"] = hashlib.sha256((repo / "pipeline/gate_r14.py").read_bytes()).hexdigest()
        cfg.lock.write_text(json.dumps(locked))
        assert cmd_check(cfg) == 1
        # 8. the draw output joins the lock once it exists (the lock must then be rewritten)
        w("pipeline/gate_r14.py", "import sys\nfrom pathlib import Path\nimport cand14\n"
                                  "def f():\n    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'lib'))\n"
                                  "    import helper\n    import tail\n")
        assert cmd_write(cfg, "re") == 0 and cmd_check(cfg) == 0
        assert "pipeline/p14/draw_r14.json" not in cfg.files()
        w("pipeline/p14/draw_r14.json", "{}")
        assert "pipeline/p14/draw_r14.json" in cfg.files() and cmd_check(cfg) == 1
        assert cmd_write(cfg, "after draw") == 0 and cmd_check(cfg) == 0
        # 9. a listed file that does not exist, and a missing gate, both refuse
        assert cmd_write(mk(new=["pipeline/nope.py"]), "x") == 2
        (repo / "pipeline/gate_r14.py").unlink()
        assert cmd_write(mk(new=[]), "x") == 1


def main(argv: list[str]) -> int:
    if argv[:1] == ["--self-test"]:
        self_test()
        return 0
    if argv[:1] == ["write"] and len(argv) >= 2:
        return cmd_write(real_cfg(), " ".join(argv[1:]))
    if argv[:1] == ["check"]:
        return cmd_check(real_cfg())
    if argv[:1] == ["status"]:
        cfg = real_cfg()
        if argv[1:2] == ["--gate"] and len(argv) == 3:       # dry run of the graph test on another gate (e.g. gate_r13)
            cfg.gate = argv[2]
        return cmd_status(cfg)
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
