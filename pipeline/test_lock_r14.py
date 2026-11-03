"""Tests of lock_r14 / import_graph on throw-away repositories (nothing real is written). Run: pytest pipeline/test_lock_r14.py"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import import_graph  # noqa: E402
import lock_r14 as L  # noqa: E402

ENV = {"python": "3.13.0", "packages": {"torch": "1"}, "freeze_sha256": "a"}


def make(tmp_path: Path, gate: str, files: dict[str, str] | None = None, **kw):
    repo = tmp_path.resolve()
    for p, s in {"pipeline/gate_r14.py": gate, "pipeline/LEDGER.jsonl": "", "pipeline/base.py": "",
                 **(files or {})}.items():
        (repo / p).parent.mkdir(parents=True, exist_ok=True)
        (repo / p).write_text(s)
    (repo / "abr_v2").mkdir(exist_ok=True)
    args = dict(repo=repo, lock=repo / "pipeline/R14.lock", ledger=repo / "pipeline/LEDGER.jsonl",
                gate="pipeline/gate_r14.py", gate_cwd="abr_v2", base_files=lambda: ["pipeline/base.py"],
                base_extra_digest=lambda: {"media/*": "m"}, new=["pipeline/gate_r14.py"], candidate_files=[],
                cand_specs_dir=None, harness=None, draw_output=None, env=lambda: ENV)
    args.update(kw)
    return L.Cfg(**args)


def ledger(cfg) -> list[dict]:
    return [json.loads(x) for x in cfg.ledger.read_text().splitlines()]


def test_write_refused_on_uncovered_import(tmp_path):
    cfg = make(tmp_path, "import helper\n", {"pipeline/helper.py": ""})
    assert L.cmd_write(cfg, "t") == 1 and not cfg.lock.exists() and ledger(cfg) == []
    cfg = make(tmp_path, "import helper\n", new=["pipeline/gate_r14.py", "pipeline/helper.py"])
    assert L.cmd_write(cfg, "t") == 0


def test_write_refused_on_unlisted_data_ref(tmp_path):
    gate = "from pathlib import Path\nT = Path(__file__).resolve().parent.parent / 'data' / 'table.json'\n"
    cfg = make(tmp_path, gate, {"data/table.json": "{}"})
    assert L.cmd_write(cfg, "t") == 1 and not cfg.lock.exists()
    ok, problems, _ = L.graph_test(cfg, cfg.covered(), quiet=True)
    assert not ok and any("data/table.json" in p for p in problems)
    # listed in the lock: fine; declared in DATA_OK with a reason: fine
    assert L.cmd_write(make(tmp_path, gate, new=["pipeline/gate_r14.py", "data/table.json"]), "t") == 0
    cfg = make(tmp_path, gate, data_ok={"data/table.json": "not read"})
    assert L.cmd_write(cfg, "t") == 0


def test_dynamic_import_needs_declared_exemption(tmp_path):
    gate = "import importlib\nname = 'x'\nimportlib.import_module(name)\n"
    cfg = make(tmp_path, gate)
    assert L.cmd_write(cfg, "t") == 1                                   # unresolved dynamic import, not in DYNAMIC_OK
    cfg = make(tmp_path, gate, dynamic_ok=[("pipeline/gate_r14.py", 3, "walker-like import of constants")])
    assert L.cmd_write(cfg, "t") == 0
    assert ledger(cfg)[-1]["import_graph"]["dynamic_exempt"]
    cfg = make(tmp_path, gate, dynamic_ok=[("pipeline/gate_r14.py", 4, "wrong line")])      # stale entry is a problem
    assert L.cmd_write(cfg, "t") == 1


def test_ambiguous_module_fails(tmp_path):
    gate = ("import sys\nfrom pathlib import Path\nR = Path(__file__).resolve().parent.parent\n"
            "sys.path.insert(0, str(R / 'old'))\nsys.path.insert(0, str(R / 'new'))\nimport play\n")
    files = {"old/play.py": "", "new/play.py": ""}
    cfg = make(tmp_path, gate, files, new=["pipeline/gate_r14.py", "old/play.py", "new/play.py"])
    ok, problems, rep = L.graph_test(cfg, cfg.covered(), quiet=True)
    assert not ok and rep.graph.ambiguous and any("ambiguous module play" in p for p in problems)
    assert L.cmd_write(cfg, "t") == 1


def test_harness_is_a_search_root_and_rglobbed(tmp_path):
    gate = "import play\n"
    cfg = make(tmp_path, gate, {"hx/play.py": "import ctl\n", "hx/ctl.py": "", "hx/tests/t.py": "", "hx/runs/r.json": "{}"},
               harness="hx", new=["pipeline/gate_r14.py"])
    assert {"hx/play.py", "hx/ctl.py", "hx/tests/t.py"} <= set(cfg.files()) and "hx/runs/r.json" not in cfg.files()
    assert L.cmd_write(cfg, "t") == 0


def test_globs_cover_whole_package(tmp_path):
    cfg = make(tmp_path, "", {"abr_v2/src/abr/a/b.py": "", "abr_v2/src/abr/__init__.py": ""},
               globs=["abr_v2/src/abr/**/*.py"])
    assert {"abr_v2/src/abr/a/b.py", "abr_v2/src/abr/__init__.py"} <= set(cfg.files())


def test_environment_record_in_lock_and_ledger_and_warning(tmp_path, capsys):
    rec = L.environment_record()
    assert rec["python"] and set(rec["packages"]) >= {"torch", "numpy", "scipy", "itu_p1203"} and len(rec["freeze_sha256"]) == 64
    cfg = make(tmp_path, "")
    assert L.cmd_write(cfg, "t") == 0
    assert json.loads(cfg.lock.read_text())["environment"] == ENV and ledger(cfg)[-1]["environment"] == ENV
    capsys.readouterr()
    assert L.cmd_check(cfg) == 0 and "WARNING" not in capsys.readouterr().out
    cfg.env = lambda: {**ENV, "freeze_sha256": "b"}
    assert L.cmd_check(cfg) == 0                                        # warning, not a failure
    assert "WARNING" in capsys.readouterr().out


def test_rp13_look_without_result_blocks_write(tmp_path):
    looks = '{"prereg": "R13", "event": "logged", "kind": "rp13", "candidate": "c"}\n'
    cfg = make(tmp_path, "", {"pipeline/TEST_LOOKS.jsonl": looks}, test_looks="pipeline/TEST_LOOKS.jsonl")
    assert L.cmd_write(cfg, "t") == 2 and not cfg.lock.exists()
    (tmp_path / "pipeline/TEST_LOOKS.jsonl").write_text(looks + looks.replace("logged", "result"))
    assert L.cmd_write(cfg, "t") == 0


def test_base_lock_sha_enforced(tmp_path):
    cfg = make(tmp_path, "", {"pipeline/R13.lock": "x"}, base_lock="pipeline/R13.lock", base_lock_sha256="0" * 64)
    assert L.cmd_write(cfg, "t") == 2
    import hashlib
    cfg.base_lock_sha256 = hashlib.sha256(b"x").hexdigest()
    assert L.cmd_write(cfg, "t") == 0


def test_abandoned_gate_info(tmp_path):
    cfg = make(tmp_path, "", abandoned_gates=["gate_s11.py"])
    assert "no gate of an abandoned look" in L.abandoned_gate_info(cfg)[0]
    cfg = make(tmp_path, "", {"pipeline/gate_s11.py": ""}, new=["pipeline/gate_r14.py", "pipeline/gate_s11.py"],
               abandoned_gates=["gate_s11.py"])
    assert "abandoned gate in LOCKS" in L.abandoned_gate_info(cfg)[0]


def test_real_config_lists_ops_scripts_and_harness():
    assert L.HARNESS == "realplayer14" and "TODO" not in L.HARNESS
    for n in ("keeper_r14.sh", "rp14_machine_setup.sh", "rp14_final_poller.sh", "rp14_status.sh", "rp14_m0_restore.sh",
              "rp14_kill.py", "RP14_WORKER.md", "launch_checklist_r14.md", "from_findings14.py", "dry_compare_r14.py",
              "gate_r14_selftest.py"):
        assert L.sibling(n) in L.NEW, n
    assert "_work/scopus/pensieve/video_sizes.json" in L.NEW and "abr_v2/src/abr/**/*.py" in L.GLOBS
    # the declared dynamic-import exemption points at a real line of the walker
    f, ln, why = L.DYNAMIC_OK[0]
    assert f == "pipeline/import_graph.py" and "import_module(name)" in (L.REPO / f).read_text().splitlines()[ln - 1] and why


def test_real_status_has_no_problems():
    cfg = L.real_cfg()
    ok, problems, rep = L.graph_test(cfg, cfg.covered(), quiet=True)
    assert ok and not problems and not rep.graph.ambiguous and not cfg.missing()
    assert cfg.todo_markers() == cfg.draft_markers()                    # only the documented DRAFT placeholders remain
