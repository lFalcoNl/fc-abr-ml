"""Tests of the RP10 gate's machine handling (no sealed data is read).

    cd abr_v2 && python -m pytest ../pipeline/test_gate_rp10.py -q
"""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

import pytest

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))

import gate_rp10  # noqa: E402


def _row(i: int) -> dict:
    return {"i": i, "name": f"w{i}", "lane": 0, "order": [], "real": {}, "sim": {}, "hiccups": {}, "cpu_busy": {}}


def _lines(rows: list[dict]) -> str:
    return "".join(json.dumps(r) + "\n" for r in rows)


@pytest.fixture
def out(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setattr(gate_rp10, "OUT", tmp_path)
    monkeypatch.setattr(gate_rp10, "SHARD_DIR", tmp_path / "shards")
    return tmp_path


def test_every_window_has_exactly_one_machine_and_the_shares_are_even() -> None:
    share = {m: 0 for m in range(gate_rp10.MACHINES)}
    for i in range(gate_rp10.WINDOWS):
        owners = [m for m in range(gate_rp10.MACHINES) if gate_rp10.owner(i) == m]
        assert len(owners) == 1
        share[owners[0]] += 1
    assert set(share.values()) == {gate_rp10.WINDOWS // gate_rp10.MACHINES}


def test_shard_file_holds_only_its_machines_windows_with_their_logs(out: Path) -> None:
    rows = [_row(i) for i in (0, 10, 3, 20, 13, 1)]
    (out / "rows.jsonl").write_text(_lines(rows))
    with gzip.open(out / "rows.jsonl.logs.jsonl.gz", "wt") as fh:
        for r in rows:
            fh.write(json.dumps({"i": r["i"], "logs": {"x": r["i"]}}) + "\n")
    rows_p, logs_p = gate_rp10._write_shard(0)
    assert [r["i"] for r in gate_rp10.read_rows(rows_p)] == [0, 10, 20]
    with gzip.open(logs_p, "rt") as fh:
        assert sorted(json.loads(x)["i"] for x in fh if x.strip()) == [0, 10, 20]


def test_merge_takes_every_machine_and_refuses_a_foreign_window(out: Path) -> None:
    (out / "shards").mkdir()
    (out / "shards" / "m0.jsonl").write_text(_lines([_row(0), _row(10)]))
    (out / "shards" / "m3.jsonl").write_text(_lines([_row(3), _row(13)]))
    assert sorted(gate_rp10.merged_rows()) == [0, 3, 10, 13]
    (out / "shards" / "m3.jsonl").write_text(_lines([_row(3), _row(14)]))        # 14 is machine 4's
    with pytest.raises(SystemExit):
        gate_rp10.merged_rows()


def test_a_new_container_gets_back_the_rows_its_machine_pushed(out: Path) -> None:
    (out / "shards").mkdir()
    pushed = [_row(7), _row(17)]
    (out / "shards" / "m7.jsonl").write_text(_lines(pushed))
    with gzip.open(out / "shards" / "m7.logs.jsonl.gz", "wt") as fh:
        for r in pushed:
            fh.write(json.dumps({"i": r["i"], "logs": {}}) + "\n")
    assert gate_rp10.restore_own(7) == 2
    assert [r["i"] for r in gate_rp10.read_rows(out / "rows.jsonl")] == [7, 17]
    assert gate_rp10.restore_own(7) == 0                                      # idempotent
    (out / "shards" / "m2.jsonl").write_text(_lines([_row(5)]))               # 5 is machine 5's
    with pytest.raises(SystemExit):
        gate_rp10.restore_own(2)


def test_the_look_refuses_without_a_logged_look_and_after_a_final_one() -> None:
    with pytest.raises(SystemExit):
        gate_rp10.check_looks([], "h")
    logged = {"event": "logged", "kind": "rp10", "candidate_file_sha256": "h"}
    gate_rp10.check_looks([logged], "h")
    with pytest.raises(SystemExit):
        gate_rp10.check_looks([logged], "other")
    with pytest.raises(SystemExit):
        gate_rp10.check_looks([logged, {"event": "result", "kind": "rp10", "final": True}], "h")


def test_the_slots_play_r11c_with_its_seed_rotated_by_window() -> None:
    src = (PIPE / "gate_rp10.py").read_text()
    assert 'slots = {"ml": lambda i: f"r11c_s{i % 5}"' in src
