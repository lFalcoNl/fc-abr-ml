"""fcabr.pipeline: run manifests (A7)."""

from __future__ import annotations

import json

import pytest

from fcabr.pipeline.manifest import close_run, done_keys, identity, manifest_path, open_run, refuse_stray_env

CFG = "srch_abm_rqbins1_never_j2_k76_f100"


def test_refuses_stray_env(monkeypatch):
    monkeypatch.setenv("R15_SELNPZ", "/x")
    refuse_stray_env()
    monkeypatch.setenv("R15_PLAN_K", "76")
    with pytest.raises(RuntimeError, match="R15_PLAN_K"):
        refuse_stray_env()


def test_run_key_and_resume(tmp_path):
    inp = tmp_path / "list.json"
    inp.write_text("[1, 2]")
    a = identity("screen", CFG, [inp], seeds="imod", shard=(0, 4))
    b = identity("screen", "srch_abm_rqbins1_never_j2_k76", [inp], seeds="imod", shard=(0, 4))
    assert a.key() == identity("screen", CFG, [inp], seeds="imod", shard=(0, 4)).key() and a.key() != b.key()
    out = tmp_path / "rows.jsonl"
    m = open_run(out, a)
    out.write_text(
        json.dumps({"i": 0, "seed": 0, "run_key": m["run_key"]}) + "\n" + json.dumps({"i": 1, "seed": 1}) + "\n"
    )
    assert open_run(out, a)["run_key"] == a.key()  # resume of the same run
    assert done_keys(out, a.key()) == {(0, 0)}  # rows without this run key are not done
    with pytest.raises(RuntimeError, match="belongs to run"):
        open_run(out, b)  # a g8c run can never append to f100 rows
    fin = close_run(out)
    assert fin["status"] == "done" and fin["outputs"][str(out)]
    assert json.loads(manifest_path(out).read_text())["env"]["torch_version"]


def test_refuses_rows_without_manifest(tmp_path):
    out = tmp_path / "rows.jsonl"
    out.write_text('{"i": 0}\n')
    with pytest.raises(RuntimeError, match="no manifest"):
        open_run(out, identity("screen", "", [], shard=(0, 1)))
