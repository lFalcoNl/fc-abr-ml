"""Tests of RP9 Amendment 3: several machines, each playing its own windows (no sealed data is read).

    cd abr_v2 && python -m pytest ../pipeline/test_gate_rp9_shards.py -q
"""
from __future__ import annotations

import gzip
import hashlib
import json
import sys
from pathlib import Path

import pytest

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(PIPE.parent / "realplayer9"))
sys.path.insert(0, str(PIPE.parent / "abr_v2" / "src"))

import gate_rp9  # noqa: E402


def _row(i: int) -> dict:
    return {"i": i, "name": f"w{i}", "lane": 0, "order": [], "real": {}, "sim": {}, "hiccups": {}, "cpu_busy": {}}


def _lines(rows: list[dict]) -> str:
    return "".join(json.dumps(r) + "\n" for r in rows)


@pytest.fixture
def out(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setattr(gate_rp9, "OUT", tmp_path)
    monkeypatch.setattr(gate_rp9, "SHARD_DIR", tmp_path / "shards")
    return tmp_path


def _switchover(out: Path, rows: list[dict]) -> dict:
    (out / "rows_switchover.jsonl").write_text(_lines(rows))
    return {"machines": 3, "switchover_sha256": hashlib.sha256((out / "rows_switchover.jsonl").read_bytes()).hexdigest()}


def test_every_window_left_is_played_by_exactly_one_machine() -> None:
    before = set(range(1000)) | {1001, 1005, 2999}
    for i in range(3000):
        owners = [m for m in range(3) if gate_rp9.assigned(i, m, 3, before)]
        assert owners == ([] if i in before else [i % 3])


def test_a_new_machine_starts_from_the_switchover_rows(out: Path) -> None:
    p = _switchover(out, [_row(i) for i in range(5)])
    assert gate_rp9.check_switchover(p) == set(range(5))
    assert (out / "rows.jsonl").read_text() == (out / "rows_switchover.jsonl").read_text()


def test_switchover_refusals(out: Path) -> None:
    p = _switchover(out, [_row(i) for i in range(5)])
    with pytest.raises(SystemExit):
        gate_rp9.check_switchover({**p, "switchover_sha256": "0" * 64})
    (out / "rows.jsonl").write_text(_lines([_row(i) for i in range(4)]))       # a machine missing a played window
    with pytest.raises(SystemExit):
        gate_rp9.check_switchover(p)
    (out / "rows.jsonl").write_text(_lines([_row(i) for i in range(5)] + [_row(9)]))   # played on after it: fine
    assert gate_rp9.check_switchover(p) == set(range(5))


def test_merge_takes_every_machine_and_refuses_a_foreign_window(out: Path) -> None:
    before = set(range(3))
    (out / "rows.jsonl").write_text(_lines([_row(i) for i in range(3)] + [_row(3)]))
    (out / "shards").mkdir()
    (out / "shards" / "m1.jsonl").write_text(_lines([_row(4), _row(7)]))
    (out / "shards" / "m2.jsonl").write_text(_lines([_row(5), _row(8)]))
    (out / "shards" / "m0.jsonl").write_text(_lines([_row(3), _row(6)]))
    rows = gate_rp9.merged_rows(3, before)
    assert sorted(rows) == list(range(9))
    (out / "shards" / "m2.jsonl").write_text(_lines([_row(5), _row(7)]))       # 7 is machine 1's
    with pytest.raises(SystemExit):
        gate_rp9.merged_rows(3, before)


def test_identity_check_refuses_a_row_from_another_window() -> None:
    class W:
        def __init__(self, name: str) -> None:
            self.name = name
    wins = [W(f"w{i}") for i in range(4)]
    gate_rp9.check_identity([_row(i) for i in range(4)], wins)
    with pytest.raises(SystemExit):
        gate_rp9.check_identity([{**_row(2), "name": "w3"}], wins)


def test_shard_file_holds_only_its_machines_new_windows_with_their_logs(out: Path) -> None:
    rows = [_row(i) for i in [0, 1, 2, 3, 4, 5, 6, 9, 7]]
    (out / "rows.jsonl").write_text(_lines(rows))
    with gzip.open(out / "rows.jsonl.logs.jsonl.gz", "wt") as fh:
        for r in rows:
            fh.write(json.dumps({"i": r["i"], "logs": {"x": r["i"]}}) + "\n")
    rows_p, logs_p = gate_rp9._write_shard(1, {0, 1, 2}, 3)
    assert [r["i"] for r in gate_rp9.read_rows(rows_p)] == [4, 7]
    with gzip.open(logs_p, "rt") as fh:
        assert sorted(json.loads(x)["i"] for x in fh if x.strip()) == [4, 7]


def test_play_with_a_filter_plays_nothing_it_does_not_accept(tmp_path: Path) -> None:
    from play import play
    rows = tmp_path / "rows.jsonl"
    rows.write_text(_lines([_row(0), _row(2)]))
    got = play([object()] * 4, {"x": "bola"}, 1, rows, order_seed=1, only=lambda i: i in (0, 2))
    assert [r["i"] for r in got] == [0, 2]                   # windows 1 and 3 are another machine's: not played


def test_a_new_container_gets_back_the_rows_its_machine_pushed(out: Path) -> None:
    p = _switchover(out, [_row(i) for i in range(3)])
    before = gate_rp9.check_switchover(p)                    # a fresh machine: rows.jsonl = the switch-over rows
    (out / "shards").mkdir()
    pushed = [_row(4), _row(7)]
    (out / "shards" / "m1.jsonl").write_text(_lines(pushed))
    with gzip.open(out / "shards" / "m1.logs.jsonl.gz", "wt") as fh:
        for r in pushed:
            fh.write(json.dumps({"i": r["i"], "logs": {}}) + "\n")
    assert gate_rp9.restore_own(1, 3, before) == 2
    assert [r["i"] for r in gate_rp9.read_rows(out / "rows.jsonl")] == [0, 1, 2, 4, 7]
    assert gate_rp9.restore_own(1, 3, before) == 0           # idempotent
    with gzip.open(out / "rows.jsonl.logs.jsonl.gz", "rt") as fh:
        assert [json.loads(x)["i"] for x in fh if x.strip()] == [4, 7]
    (out / "shards" / "m2.jsonl").write_text(_lines([_row(10)]))     # 10 is machine 1's
    with pytest.raises(SystemExit):
        gate_rp9.restore_own(2, 3, before)


def _member(lines: list[dict], finish: bool) -> bytes:
    """One gzip member as play() appends it; ``finish=False`` is a run killed after flushing its lines."""
    import io
    buf = io.BytesIO()
    g = gzip.GzipFile(fileobj=buf, mode="wb")
    for x in lines:
        g.write((json.dumps(x) + "\n").encode())
        g.flush()
    if finish:
        g.close()
    return buf.getvalue()


def test_log_reader_reads_every_line_of_unfinished_and_empty_members(tmp_path: Path) -> None:
    rows = [{"i": i, "logs": {"x": "y" * (i * 997 % 5000)}} for i in range(12)]
    blob = (_member(rows[:3], True) + _member([], False) + _member(rows[3:7], False) + _member([], True)
            + _member(rows[7:10], False) + _member(rows[10:], True))
    p = tmp_path / "rows.jsonl.logs.jsonl.gz"
    p.write_bytes(blob)
    assert [e["i"] for e in gate_rp9.log_lines(p)] == list(range(12))


def test_log_reader_skips_a_line_cut_by_a_kill(tmp_path: Path) -> None:
    noise = __import__("random").Random(3).randbytes(150000).hex()          # does not compress: a long line
    whole = _member([{"i": 0}, {"i": 1, "logs": noise}], False)
    cut = whole[: len(whole) - 2000]                        # killed while writing window 1's line
    p = tmp_path / "logs.gz"
    p.write_bytes(_member([{"i": 9}], True) + cut + _member([{"i": 2}], True))
    assert [e["i"] for e in gate_rp9.log_lines(p)] == [9, 0, 2]


def test_amendment_4_adds_machines_only_from_window_2000() -> None:
    before = set(range(1024))
    share = {m: 0 for m in range(10)}
    for i in range(1024, 3000):
        owners = [m for m in range(10) if gate_rp9.assigned(i, m, 10, before, below=5)]
        assert len(owners) == 1                              # every window exactly one machine
        if i < gate_rp9.SPLIT:                               # unchanged below 2000: Amendment 3's machine
            assert owners == [m for m in range(5) if gate_rp9.assigned(i, m, 5, before)]
        else:
            share[owners[0]] += 1
    assert not any(gate_rp9.assigned(i, m, 10, before, below=5) for i in range(2000) for m in range(5, 10))
    assert share == {**{m: 40 for m in range(5)}, **{m: 160 for m in range(5, 10)}}     # 20% old, 80% new machines


def test_amendment_5_moves_only_the_listed_windows_in_turn() -> None:
    from collections import Counter
    before = set(range(1024))
    start = {6: 2750, 7: 2750, 9: 2500}
    p = {"machines": 10, "machines_below_2000": 5,
         "moves": {"from": {str(k): s for k, s in start.items()}, "to": [0, 1, 2, 3, 4, 5, 6, 6, 0, 0]}}
    mv = gate_rp9.moved_windows(p, before)
    assert Counter(mv.values()) == {0: 48, 6: 32, **{m: 16 for m in (1, 2, 3, 4, 5)}}     # 160 windows
    for i in range(1024, 3000):
        owners = [m for m in range(10) if gate_rp9.assigned(i, m, 10, before, below=5, moved=mv)]
        assert len(owners) == 1                              # every window exactly one machine
        old = gate_rp9.owner(i, 10, 5)
        if i in mv:
            assert i >= start[old]                           # only machines 6, 7 and 9's later windows move
        else:
            assert owners == [old]                           # every other window keeps its machine
    assert gate_rp9.moved_windows({"machines": 10, "machines_below_2000": 5}, before) is None


def test_amendment_5_sets_aside_a_moved_window_its_old_machine_pushed(out: Path) -> None:
    before = set(range(3))
    (out / "rows.jsonl").write_text(_lines([_row(i) for i in range(3)]))
    (out / "shards").mkdir()
    mv = {7: 0, 8: 1}                                        # 7 and 8 were machine 1's and 2's (i mod 3)
    (out / "shards" / "m1.jsonl").write_text(_lines([_row(4), _row(7), _row(8)]))   # 7 played by its old code
    (out / "shards" / "m2.jsonl").write_text(_lines([_row(5)]))
    (out / "shards" / "m0.jsonl").write_text(_lines([_row(3), _row(6), {**_row(7), "lane": 5}]))
    rows = gate_rp9.merged_rows(3, before, moved=mv)
    assert sorted(rows) == list(range(9)) and rows[7]["lane"] == 5      # window 7 from its new machine
    (out / "shards" / "m2.jsonl").write_text(_lines([_row(5), _row(7)]))   # 7 was never machine 2's: refused
    with pytest.raises(SystemExit):
        gate_rp9.merged_rows(3, before, moved=mv)
    (out / "shards" / "m2.jsonl").write_text(_lines([_row(5)]))
    (out / "rows.jsonl").write_text(_lines([_row(i) for i in range(3)]))
    with gzip.open(out / "shards" / "m1.logs.jsonl.gz", "wt") as fh:
        for i in (4, 7, 8):
            fh.write(json.dumps({"i": i, "logs": {}}) + "\n")
    assert gate_rp9.restore_own(1, 3, before, moved=mv) == 2          # 4 and 8 back; 7 (moved away) is not
    assert [r["i"] for r in gate_rp9.read_rows(out / "rows.jsonl")] == [0, 1, 2, 4, 8]
