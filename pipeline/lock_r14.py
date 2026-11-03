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
import subprocess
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
    except ValueError:                      # run against another checkout ($FCABR_REPO): same layout
        return f"pipeline/{name}"


# ------------------------------------------------------------------------------------- R14 parameters (coordinator)
PREREG = "PREREG_R14"
LOCK_NAME = "pipeline/R14.lock"
GATE = sibling("gate_r14.py")             # the gate whose import graph must be covered (written at freeze)
GATE_CWD = "abr_v2"                       # gates are run as `cd abr_v2 && python ../pipeline/gate_r14.py ...`
NEW = [                                    # protocol, scripts, tables of R14 that exist before the freeze
    "pipeline/PREREG_R14.md",
    "pipeline/R13.lock",
    sibling("lock_r14.py"), sibling("import_graph.py"), sibling("gate_r14.py"), sibling("draw_r14.py"),
    sibling("claim14.py"), sibling("from_findings14.py"), sibling("dry_compare_r14.py"), sibling("gate_r14_selftest.py"),
    sibling("prereg14_check.py"),
    # operational scripts and worker documents the owner / the workers run or read (leakage-2)
    *[sibling(n) for n in ("keeper_r14.sh", "rp14_machine_setup.sh", "rp14_final_poller.sh", "rp14_status.sh",
                           "rp14_m0_restore.sh", "rp14_kill.py", "RP14_WORKER.md", "launch_checklist_r14.md")],
    # data reference of abr/data/chunk_sizes.py (read by the harness and the simulators)
    "_work/scopus/pensieve/video_sizes.json",
    # lock files that lock4..lock7 read when the gate runs their `check`
    "pipeline/PREREG4.lock", "pipeline/PREREG5.lock", "pipeline/PREREG6.lock", "pipeline/PREREG7.lock",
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
HARNESS = "realplayer14"                   # the real-player harness directory of R14, at the repository root (rglob, minus runs/)
GLOBS = ["abr_v2/src/abr/**/*.py"]          # the whole abr package: every module the gate's closure can load (leakage-2)
BASE_LOCK = "pipeline/R13.lock"             # the base R14 builds on, as rewritten by RP13-2
BASE_LOCK_SHA256 = "5906ef80217aad1ccab19c852d9de428f0f066a3480a227c9d10c34b868316c4"
TEST_LOOKS = "pipeline/TEST_LOOKS.jsonl"
ABANDONED_GATES = ["gate_s11.py"]           # the abandoned look's gate must not be among the gates the R14 gate runs (leakage-5)
# Declared, justified dynamic-import exemptions (F-leakage-3): (repo-relative file, line, reason). A line that moves makes
# the entry stale and the status fail, so the list cannot silently go out of date.
DYNAMIC_OK: list[tuple[str, int, str]] = [
    ("pipeline/import_graph.py", 408, "importlib.import_module in the walker itself: imports the lock scripts named in "
                                      "LOCK_CHAIN (constants) to call their files(); not gate code"),
]
# Unlocked data files the walk finds by string constant but the gate does not read on its path. Anything not listed here
# and not locked counts as a problem. Static evidence only (the dynamic audit remains the cross-check).
DATA_OK: dict[str, str] = {
    "analysis_nistall/fugu/ttp_s0.npz": "written by analysis_nistall/fugu_train.py (training), not read by the gate",
    "analysis_nistall/fugu/ttp_s0_meta.json": "written by analysis_nistall/fugu_train.py (training), not read by the gate",
    "datasets/puffer/windows4_train.json": "puffer6.py message/legacy path; the gate reads windows6_* tables via specs",
    "datasets/puffer/windows6_rp9.npz": "development table named by gate_rp9.py; R14 reads its own tables (not a look table)",
    "pipeline/candidates4/c2.json": "legacy candidate file named in ml5.py (R5), not loaded by gate_r14",
    "pipeline/candidates5/c2r.json": "legacy candidate file named in ml6.py (R6), not loaded by gate_r14",
    "pipeline/candidates6/h1.json": "legacy candidate file named in lock7.py (R7), not loaded by gate_r14",
    "pipeline/fetch_test.sh": "network fetch script named in common.py's messages, never run by the gate",
    "pipeline/p4_models/pensieve_puffer.json": "R4 training output named in p4.py, not loaded by gate_r14",
    "pipeline/p4_models/ttp4_s0_meta.json": "R4 training output named in ttp4_train.py, not loaded by gate_r14",
    "pipeline/p6_models/ml_ttp.json": "R6 training output named in ml6_ttp.py, not loaded by gate_r14",
    "pipeline/p8_specs/comparators8_final.json": "R8 spec named in specs8.py (locked history), not loaded by gate_r14",
}
# Imports that appear in the gate's static graph but are not executed on its code path. Each needs a reason; the
# reasons are printed and written to the LEDGER event. Evidence: the audit-hook run (leakage_dyn_imports.py).
PRUNE: dict[str, str] = {
    "pipeline/common.py::scripts_real10_v4":
        "common.ml_roster (function-level import of scripts_real10_v4, a retired module) is not called by gate_r14, "
        "gate_r13 or gate_rp10 (audit_leakage.md 4.2: scripts_real10_v4 is not among the modules the dynamic run loaded)",
    "pipeline/gate_rp9.py::syspath:realplayer9":
        "gate_rp9._prepare() puts realplayer9 on sys.path inside a function; gate_r14 imports gate_rp9 only for "
        "log_lines() and never calls _prepare(), so realplayer9 is not a search root of the R14 gate (the harness is "
        "realplayer14, F-leakage-4)",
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
    globs: list[str] = field(default_factory=list)
    dynamic_ok: list[tuple[str, int, str]] = field(default_factory=list)
    data_ok: dict[str, str] = field(default_factory=dict)
    base_lock: str | None = None
    base_lock_sha256: str | None = None
    test_looks: str | None = None
    abandoned_gates: list[str] = field(default_factory=list)
    env: Callable[[], dict] = field(default=lambda: environment_record())

    def todo_markers(self) -> list[str]:
        items = [*self.new, *self.candidate_files, *([self.harness] if self.harness else []), *self.prune.values(),
                 self.gate]
        return [x for x in items if "TODO" in x]

    def draft_markers(self) -> list[str]:
        """The documented DRAFT markers: the frozen-candidate placeholders, which only the freeze can fill."""
        return [x for x in self.candidate_files if "TODO" in x]

    def files(self) -> list[str]:
        base = self.base_files()
        extra = [f for f in [*self.new, *self.candidate_files] if "TODO" not in f]
        if self.cand_specs_dir and (self.repo / self.cand_specs_dir).is_dir():
            extra += sorted(p.relative_to(self.repo).as_posix() for p in (self.repo / self.cand_specs_dir).glob("*.json"))
        if self.harness and "TODO" not in self.harness and (self.repo / self.harness).is_dir():
            extra += sorted(p.relative_to(self.repo).as_posix() for p in (self.repo / self.harness).rglob("*")
                            if p.is_file() and "__pycache__" not in p.parts and "runs" not in p.parts)
        for pat in self.globs:
            extra += sorted(p.relative_to(self.repo).as_posix() for p in self.repo.glob(pat)
                            if p.is_file() and "__pycache__" not in p.parts)
        if self.draw_output and (self.repo / self.draw_output).is_file():
            extra.append(self.draw_output)
        return base + [f for f in dict.fromkeys(extra) if f not in base]

    def covered(self) -> set[str]:
        """Files to lock plus the wildcard digest keys (``realplayer/media/*``) that cover whole directories."""
        return set(self.files()) | {k for k in self.base_extra_digest() if "*" in k}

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
    roots = [cfg.repo / r for r in cfg.extra_roots] + ([cfg.repo / cfg.harness] if cfg.harness else [])
    rc, rep = import_graph.check_graph(gate, cfg.repo, {"R14": covered}, strict_dynamic=True, prune=list(cfg.prune),
                                       extra_roots=roots, cwd=cfg.repo / cfg.gate_cwd, data=True,
                                       dynamic_ok=cfg.dynamic_ok, data_ok=cfg.data_ok, strict_ambiguous=True)
    if not quiet:
        print("\n".join(rep.lines))
    problems = ([f"not covered: {f}" for f in rep.uncovered] + [f"unresolved dynamic import: {d}" for d in rep.dynamic_open]
                + [f"data file read by the gate's code, in no lock: {d}" for d in rep.data_unlocked]
                + [f"ambiguous module {m} ({w}): {', '.join(c)}" for w, m, c in rep.graph.ambiguous])
    return rc == 0 and not problems, problems, rep


def environment_record() -> dict:
    """Python / package versions and a sha256 of `pip freeze` (F-leakage-6). Recorded by `write`, compared by `check`
    (a mismatch is a WARNING: the numbers may differ in the last digits across versions, which the owner must know).
    The gate's shard commit can carry the same record."""
    from importlib import metadata as md
    vers: dict[str, str | None] = {}
    for pkg in ("torch", "numpy", "scipy", "itu_p1203", "pandas"):
        for name in dict.fromkeys((pkg, pkg.replace("_", "-"))):
            try:
                vers[pkg] = md.version(name)
                break
            except md.PackageNotFoundError:
                vers[pkg] = None
    source = "pip freeze"
    try:
        out = subprocess.run([sys.executable, "-m", "pip", "freeze"], capture_output=True, text=True, timeout=120,
                             check=True).stdout
    except (OSError, subprocess.SubprocessError):
        source = "importlib.metadata (pip unavailable)"
        out = "".join(sorted(f"{d.metadata['Name']}=={d.version}\n" for d in md.distributions() if d.metadata["Name"]))
    return {"python": sys.version.split()[0], "packages": vers, "freeze_source": source,
            "freeze_sha256": hashlib.sha256(out.encode()).hexdigest()}


def env_warning(recorded: dict | None, current: dict) -> list[str]:
    if not recorded:
        return ["WARNING: the lock records no environment (written before the environment record existed)"]
    diff = [f"{k}: locked {recorded.get(k)!r}, now {current.get(k)!r}"
            for k in ("python", "packages", "freeze_sha256") if recorded.get(k) != current.get(k)]
    return [f"WARNING: the current environment differs from the one recorded at the lock ({d})" for d in diff]


def lock_preconditions(cfg: Cfg) -> list[str]:
    """Refusals independent of the graph: the base lock is the rewritten R13.lock; no rp13 look is logged without a result."""
    bad: list[str] = []
    if cfg.base_lock:
        bl = cfg.repo / cfg.base_lock
        if not bl.is_file():
            bad.append(f"base lock {cfg.base_lock} is missing")
        elif cfg.base_lock_sha256 and hashlib.sha256(bl.read_bytes()).hexdigest() != cfg.base_lock_sha256:
            bad.append(f"base lock {cfg.base_lock} is not the one RP13-2 rewrote (sha256 {cfg.base_lock_sha256[:8]}...)")
    if cfg.test_looks and (cfg.repo / cfg.test_looks).is_file():
        logged, resulted = set(), set()
        for ln in (cfg.repo / cfg.test_looks).read_text().splitlines():
            try:
                e = json.loads(ln)
            except ValueError:
                bad.append(f"{cfg.test_looks} holds an unparseable line")
                continue
            key = (e.get("prereg"), e.get("kind"), e.get("candidate"))
            if e.get("kind") != "rp13":
                continue
            (logged if e.get("event") == "logged" else resulted if e.get("event") == "result" else set()).add(key)
        for key in sorted(logged - resulted, key=str):
            bad.append(f"{cfg.test_looks} holds an rp13 look without a result: {key}")
    return bad


def abandoned_gate_info(cfg: Cfg) -> list[str]:
    """leakage-5, informational: no gate of an abandoned look among the locks the gate runs or the files locked."""
    gate = cfg.repo / cfg.gate
    in_locks = [x for x in import_graph.gate_locks(gate) if f"{x}.py" in cfg.abandoned_gates] if gate.is_file() else []
    in_files = [f for f in (cfg.files() if not cfg.missing() else []) if Path(f).name in cfg.abandoned_gates]
    return [f"INFO: abandoned gate in LOCKS / locked files: {in_locks + in_files}" if in_locks or in_files
            else f"INFO: no gate of an abandoned look ({', '.join(cfg.abandoned_gates)}) is among LOCKS or the locked files"
            ] if cfg.abandoned_gates else []


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def cmd_write(cfg: Cfg, reason: str) -> int:
    todo = cfg.todo_markers()
    if todo:
        print("R14.lock NOT written: open TODO markers in lock_r14.py (fill them when the candidate is frozen):")
        print("\n".join(f"  {t[:150]}" for t in todo))
        return 2
    pre = lock_preconditions(cfg)
    if pre:
        print("R14.lock NOT written: " + "; ".join(pre))
        return 2
    miss = cfg.missing()
    if miss:
        print(f"R14.lock NOT written: {len(miss)} listed files do not exist: {miss[:10]}")
        return 2
    files = cfg.files()
    ok, problems, rep = graph_test(cfg, cfg.covered())
    if not ok:
        print(f"R14.lock NOT written: the lock would not cover the gate's import graph ({len(problems)} problems).")
        print("Add the modules to NEW / CANDIDATE_FILES (or declare a justified PRUNE entry), then retry.")
        return 1
    if cfg.draw_output and not (cfg.repo / cfg.draw_output).is_file():
        print(f"NOTE: {cfg.draw_output} does not exist yet; rewrite the lock after the draw and before any data is read.")
    old = json.loads(cfg.lock.read_text()) if cfg.lock.exists() else None
    env = cfg.env()
    new = {"utc": now(), "environment": env, "sha256": cfg.digest()}
    cfg.lock.write_text(json.dumps(new, indent=1) + "\n")
    h = hashlib.sha256(cfg.lock.read_bytes()).hexdigest()
    changed = sorted(k for k in new["sha256"] if not old or old["sha256"].get(k) != new["sha256"][k])
    with cfg.ledger.open("a") as fh:
        fh.write(json.dumps({"event": "lock", "prereg": cfg.prereg, "utc": new["utc"], "reason": reason,
                             "lock_sha256": h, "changed": changed,
                             "import_graph": {"gate": cfg.gate, "reachable": len(rep.graph.files()),
                                              "uncovered": 0, "pruned": cfg.prune,
                                              "data_refs_unlocked": rep.data_unlocked,
                                              "dynamic_exempt": rep.dynamic_exempt, "data_exempt": rep.data_exempt},
                             "environment": env}) + "\n")
    print(f"{cfg.lock.name} written ({h[:12]}); {len(new['sha256'])} files; changed: {len(changed)}; "
          f"import graph covered ({len(rep.graph.files())} reachable files)")
    return 0


def cmd_check(cfg: Cfg) -> int:
    if not cfg.lock.exists():
        print(f"{cfg.lock.name} missing")
        return 1
    lock_doc = json.loads(cfg.lock.read_text())
    locked = lock_doc["sha256"]
    pre = lock_preconditions(cfg)
    if any("base lock" in x for x in pre):
        print(f"{cfg.lock.name} MISMATCH: {pre}")
        return 1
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
    print("\n".join([*env_warning(lock_doc.get("environment"), cfg.env()), *abandoned_gate_info(cfg)]))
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
    draft = cfg.draft_markers()
    other = [t for t in todo if t not in draft]
    print(f"open TODO markers: {len(todo)} ({len(draft)} documented DRAFT placeholders of the frozen candidate, "
          f"{len(other)} other)")
    print("\n".join(f"  {'DRAFT ' if t in draft else 'OTHER '}{t[:150]}" for t in todo))
    print(f"files to lock: {len(cfg.files())}; listed but missing: {len(miss)} {miss[:10]}")
    ok, problems, _ = graph_test(cfg, cfg.covered(), quiet=True)
    print(f"import-graph test on the files to lock: {'OK' if ok else f'FAIL ({len(problems)} problems)'}")
    print("\n".join(f"  {p}" for p in problems[:40]))
    pre = lock_preconditions(cfg)
    print(f"preconditions (base lock sha256, rp13 look without result): {'OK' if not pre else pre}")
    print("\n".join(abandoned_gate_info(cfg)))
    n_prob = len(problems) + len(pre) + len(miss) + len(other)
    print(f"problems: {n_prob}; write still refuses while the {len(draft)} DRAFT placeholders are open (freeze step)")
    return 0 if (ok and not n_prob) else 1


def real_cfg() -> Cfg:
    import lock_r13
    return Cfg(repo=REPO, lock=REPO / LOCK_NAME, ledger=REPO / "pipeline" / "LEDGER.jsonl", gate=GATE, gate_cwd=GATE_CWD,
               base_files=lock_r13.files,
               base_extra_digest=lambda: {"realplayer/media/*": lock_r13.lock_s11.lock_rp10.lock_rp9.media_digest()},
               new=NEW, candidate_files=CANDIDATE_FILES, cand_specs_dir=CAND_SPECS_DIR, harness=HARNESS,
               draw_output=DRAW_OUTPUT, prune=PRUNE, extra_roots=EXTRA_ROOTS, globs=GLOBS, dynamic_ok=DYNAMIC_OK,
               data_ok=DATA_OK, base_lock=BASE_LOCK, base_lock_sha256=BASE_LOCK_SHA256, test_looks=TEST_LOOKS,
               abandoned_gates=ABANDONED_GATES)


# ------------------------------------------------------------------------------------------------------ self-test
def self_test() -> None:
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            _self_test()
    except AssertionError:
        sys.stdout.write(buf.getvalue())
        raise
    print("lock_r14 self-test: 11 scenarios passed (TODO block, uncovered refusal, prune+ledger, full write/check, "
          "edit caught, new spec file caught, stale lock vs new import caught, draw output joins, missing file/gate, "
          "environment record + warning, rp13 look without result refuses; more in test_lock_r14.py)")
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
                              **{"new": ["pipeline/gate_r14.py"], "candidate_files": [], "env": lambda: {"python": "x"}, **kw})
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
        # 10. the environment is recorded in the lock and the LEDGER event; a different one is a WARNING, not a failure
        w("pipeline/gate_r14.py", "import cand14\n")
        envs = [{"python": "3.13.0", "packages": {"torch": "1"}, "freeze_sha256": "a"}]
        cfg = mk(new=["pipeline/gate_r14.py", "pipeline/cand14.py"], env=lambda: envs[0])
        assert cmd_write(cfg, "env") == 0
        assert json.loads(cfg.lock.read_text())["environment"] == envs[0]
        assert json.loads((repo / "pipeline/LEDGER.jsonl").read_text().splitlines()[-1])["environment"] == envs[0]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert cmd_check(cfg) == 0 and "WARNING" not in buf.getvalue()
        envs[0] = {"python": "3.13.1", "packages": {"torch": "2"}, "freeze_sha256": "b"}
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert cmd_check(cfg) == 0 and "WARNING" in buf.getvalue()
        envs[0] = {"python": "3.13.0", "packages": {"torch": "1"}, "freeze_sha256": "a"}
        # 11. an rp13 look logged without a result blocks the write (the rule is kept although it is moot now)
        w("pipeline/TEST_LOOKS.jsonl", json.dumps({"prereg": "P", "event": "logged", "kind": "rp13", "candidate": "c"}) + "\n")
        cfg = mk(new=["pipeline/gate_r14.py", "pipeline/cand14.py"], test_looks="pipeline/TEST_LOOKS.jsonl")
        assert cmd_write(cfg, "x") == 2
        w("pipeline/TEST_LOOKS.jsonl", (repo / "pipeline/TEST_LOOKS.jsonl").read_text()
          + json.dumps({"prereg": "P", "event": "result", "kind": "rp13", "candidate": "c"}) + "\n")
        assert cmd_write(cfg, "x") == 0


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
