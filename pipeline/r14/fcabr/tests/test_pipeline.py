"""fcabr.pipeline: run manifests (A7)."""

from __future__ import annotations

import dataclasses
import json

import pytest

from fcabr.pipeline.manifest import close_run, done_keys, identity, manifest_path, open_run, refuse_stray_env

CFG = "srch_abm_rqbins1_never_j2_k76_r150"
OTHER = "srch_abm_rqbins1_never_j2_k76_r150_fs_rdk0.000529"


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
    b = identity("screen", OTHER, [inp], seeds="imod", shard=(0, 4))
    assert a.key() == identity("screen", CFG, [inp], seeds="imod", shard=(0, 4)).key() and a.key() != b.key()
    out = tmp_path / "rows.jsonl"
    m = open_run(out, a)
    out.write_text(
        json.dumps({"i": 0, "seed": 0, "run_key": m["run_key"]}) + "\n" + json.dumps({"i": 1, "seed": 1}) + "\n"
    )
    assert open_run(out, a)["run_key"] == a.key()  # resume of the same run
    assert done_keys(out, a.key()) == {(0, 0)}  # rows without this run key are not done
    with pytest.raises(RuntimeError, match="belongs to run"):
        open_run(out, b)  # a run of another configuration can never append to these rows
    fin = close_run(out)
    assert fin["status"] == "done" and fin["outputs"][str(out)]
    assert json.loads(manifest_path(out).read_text())["env"]["torch_version"]


def test_refuses_rows_without_manifest(tmp_path):
    out = tmp_path / "rows.jsonl"
    out.write_text('{"i": 0}\n')
    with pytest.raises(RuntimeError, match="no manifest"):
        open_run(out, identity("screen", "", [], shard=(0, 1)))


def test_plan_shards():
    from fcabr.pipeline.boot import plan_shards

    # 1200 windows x 2.6 s, 4 min setup, 20 min target -> 4 shards
    assert plan_shards(1200, 2.6, 240.0, 1200.0) == 4
    assert plan_shards(10, 1.0, 10.0, 600.0) == 1
    assert plan_shards(1200, 2.6, 900.0, 600.0, max_shards=8) == 8


def test_boot_preflight_stages_and_resume(tmp_path):
    from fcabr.pipeline.boot import Plan, Stage, preflight, run_stages, stage_done

    (tmp_path / "in.txt").write_text("x")
    from fcabr.pipeline.manifest import sha256_file

    plan = Plan(
        name="t",
        branch="b",
        state_dir="state",
        min_free_gb=0.0,
        imports=("json",),
        files_sha256={"in.txt": sha256_file(tmp_path / "in.txt")},
        stages=(Stage("make", "echo {k}-{n} >> out{k}.txt", ("out{k}.txt",)),),
        push=(),
    )
    assert preflight(plan, tmp_path) == []
    run_stages(plan, tmp_path, 1, 3)
    assert stage_done(plan, tmp_path, plan.stages[0], 1, 3)
    run_stages(plan, tmp_path, 1, 3)  # resume: the stage is skipped, its output is not appended to again
    assert (tmp_path / "out1.txt").read_text() == "1-3\n"
    (tmp_path / "out1.txt").write_text("changed")
    assert not stage_done(plan, tmp_path, plan.stages[0], 1, 3)  # an output that changed means not done
    bad = dataclasses.replace(plan, files_sha256={"in.txt": "0" * 64}, imports=("no_such_module",))
    assert len(preflight(bad, tmp_path)) == 2


def test_row_cache(tmp_path):
    from fcabr.pipeline.cache import RowCache, row_key, trace_sha256

    inp = tmp_path / "list.json"
    inp.write_text("[]")
    a = identity("screen", CFG, [inp], seeds="imod", shard=(0, 4))
    a2 = identity("screen", CFG, [inp], seeds="imod", shard=(3, 4))  # another shard: same rows
    b = identity("screen", CFG, [inp], seeds="imod", shard=(0, 4), params={"srch_traj": 16})
    w = {"set": "rp13", "pos": 217, "name": "x#0.1"}
    ts = trace_sha256([1000.0, 2000.0], [50.0, 50.0])
    k = row_key(a, w, ts, 2, "d300")
    assert k == row_key(a2, w, ts, 2, "d300")
    assert (
        len(
            {
                k,
                row_key(b, w, ts, 2, "d300"),
                row_key(a, w, ts, 3, "d300"),
                row_key(a, w, trace_sha256([1.0, 2.0], [50.0, 50.0]), 2, "d300"),
            }
        )
        == 4
    )
    c = RowCache(tmp_path / "cache")
    assert c.get(k) is None
    c.put(k, {"i": 2, "m": {"vmaf_mean": 80.0}})
    assert c.get(k) == {"i": 2, "m": {"vmaf_mean": 80.0}}
    c.put(k, {"i": 2, "m": {"vmaf_mean": 80.0}})  # same row: fine
    with pytest.raises(RuntimeError, match="different row"):
        c.put(k, {"i": 2, "m": {"vmaf_mean": 81.0}})


def test_collect(tmp_path):
    from fcabr.pipeline.collect import collect

    outs = []
    for k in range(2):
        ident = identity("screen", "", [], seeds="imod", shard=(k, 2))
        out = tmp_path / f"rows.s{k}of2.jsonl"
        m = open_run(out, ident)
        out.write_text("".join(json.dumps({"i": i, "run_key": m["run_key"]}) + "\n" for i in range(k, 6, 2)))
        close_run(out)
        outs.append(out)
    rec = collect(outs, tmp_path / "merged.jsonl", expect=6)
    assert rec["rows"] == 6 and [
        json.loads(x)["i"] for x in (tmp_path / "merged.jsonl").read_text().splitlines()
    ] == list(range(6))
    with pytest.raises(RuntimeError, match="cover"):
        collect(outs[:1], tmp_path / "m2.jsonl")
    other = tmp_path / "other.s1of2.jsonl"
    m = open_run(other, identity("screen", "", [], seeds="0", shard=(1, 2)))
    other.write_text(json.dumps({"i": 1, "run_key": m["run_key"]}) + "\n")
    close_run(other)
    with pytest.raises(RuntimeError, match="different runs"):
        collect([outs[0], other], tmp_path / "m3.jsonl")
