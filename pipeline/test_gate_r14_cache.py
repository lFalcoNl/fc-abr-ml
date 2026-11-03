"""T4 tests of the week cache of gate_r14.py (build-cache, verify_week_cache, the no-build rule of _week_windows) on a tiny
fake week. No sealed data, no network, no git: `_checks`, `puffer6.build` and `_commit` are replaced.

    cd abr_v2 && PYTHONPATH=../pipeline python -m pytest -q ../pipeline/test_gate_r14_cache.py
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gate_r14 as g  # noqa: E402
import puffer4  # noqa: E402
import puffer6  # noqa: E402

N = 12


@pytest.fixture()
def env(tmp_path, monkeypatch):
    live = tmp_path / "datasets"
    live.mkdir()
    draw = tmp_path / "draw.json"
    draw.write_text('{"fake": 1}')
    wc = tmp_path / "week_cache"
    monkeypatch.setattr(g, "WEEK_CACHE", wc)
    monkeypatch.setattr(g, "CACHE_REC", wc / "windows6_rp14.sha256")
    monkeypatch.setattr(g, "CACHE_META", wc / "windows6_rp14.meta.json")
    monkeypatch.setattr(g, "DRAW", draw)
    monkeypatch.setattr(g, "RP_WINDOWS", N)
    monkeypatch.setattr(g, "week", lambda kind: dt.date(2024, 8, 1))
    monkeypatch.setattr(g, "_checks", lambda kind: "candsha")
    monkeypatch.setattr(puffer4, "CACHE", live)
    monkeypatch.setattr(puffer6, "CACHE", live)
    calls = {"build": 0, "commit": []}

    def fake_build(split):
        calls["build"] += 1
        names = [f"w{i:03d}" for i in range(N)]
        np.savez_compressed(live / f"windows6_{split}.npz", names=np.array(names), cap=np.ones((N, 4)), rtt=np.ones((N, 4)),
                            rtt_filled_s=np.zeros(N), total_windows=np.array(99))
        (live / f"windows6_{split}.json").write_text(json.dumps({"split": split, "kept": N, "seen": 99}))
        return live / f"windows6_{split}.npz"

    monkeypatch.setattr(puffer6, "build", fake_build)
    monkeypatch.setattr(g, "_commit", lambda msg, paths, copies=(): calls["commit"].append((msg, [Path(p).name for p in paths])))
    return live, wc, calls


def test_build_cache_writes_committed_files_and_record(env):
    live, wc, calls = env
    g.cmd_build_cache()
    assert calls["build"] == 1
    assert sorted(p.name for p in wc.iterdir()) == ["windows6_rp14.json", "windows6_rp14.meta.json", "windows6_rp14.npz",
                                                     "windows6_rp14.sha256"]
    msg, files = calls["commit"][0]
    assert "windows6_rp14.npz" in files and "windows6_rp14.sha256" in files and "not inspected" in msg
    rec = g.cache_record()
    assert rec["windows6_rp14.npz"] == g._sha_file(wc / "windows6_rp14.npz") == g._sha_file(live / "windows6_rp14.npz")
    meta = json.loads(g.CACHE_META.read_text())
    assert meta["windows"] == N and meta["seen"] == 99 and meta["draw_sha256"] == g._sha(g.DRAW)
    assert g.verify_week_cache(live, expect=rec["windows6_rp14.npz"]) == rec
    # the record is `sha256sum -c` compatible (keeper_r14.sh install-cache uses it)
    import subprocess
    assert subprocess.run(["sha256sum", "-c", "--quiet", g.CACHE_REC.name], cwd=wc).returncode == 0


def test_build_cache_is_once_and_refuses_a_foreign_live_table(env):
    live, wc, calls = env
    (live / "windows6_rp14.npz").write_bytes(b"x")
    with pytest.raises(SystemExit, match="already exists"):
        g.cmd_build_cache()
    assert calls["build"] == 0
    (live / "windows6_rp14.npz").unlink()
    g.cmd_build_cache()
    with pytest.raises(SystemExit, match="built once"):
        g.cmd_build_cache()
    assert calls["build"] == 1


def test_build_cache_refuses_a_short_week(env, monkeypatch):
    live, wc, calls = env
    monkeypatch.setattr(g, "RP_WINDOWS", N + 1)
    with pytest.raises(SystemExit, match="expected 13"):
        g.cmd_build_cache()
    assert not g.CACHE_REC.exists() and not calls["commit"]


def test_verify_refuses_tampering_missing_and_wrong_hash(env, monkeypatch):
    live, wc, calls = env
    g.cmd_build_cache()
    rec = g.cache_record()
    g.verify_week_cache(live)
    with pytest.raises(SystemExit, match="differs from the LAUNCH message"):
        g.verify_week_cache(live, expect="0" * 64)
    (live / "windows6_rp14.npz").write_bytes((live / "windows6_rp14.npz").read_bytes() + b"x")
    with pytest.raises(SystemExit, match="differs from the committed cache"):
        g.verify_week_cache(live)
    (live / "windows6_rp14.npz").unlink()
    with pytest.raises(SystemExit, match="install-cache"):
        g.verify_week_cache(live)
    (live / "windows6_rp14.npz").write_bytes((wc / "windows6_rp14.npz").read_bytes())
    g.verify_week_cache(live)
    g.DRAW.write_text('{"fake": 2}')                                    # another draw than the cache was built for
    with pytest.raises(SystemExit, match="not built for this draw"):
        g.verify_week_cache(live)
    g.DRAW.write_text('{"fake": 1}')
    g.CACHE_REC.unlink()
    with pytest.raises(SystemExit, match="has not built and committed"):
        g.verify_week_cache(live)
    assert rec


def test_a_player_never_builds_the_rp14_week(env, monkeypatch):
    live, wc, calls = env
    monkeypatch.setattr(puffer6, "load", lambda kind, pos: [kind] * len(pos))
    with pytest.raises(SystemExit, match="has not built and committed"):
        g._week_windows(g.RP_KIND, N)                                    # no record: refuse, do not build
    g.cmd_build_cache()
    calls["build"] = 0
    (live / "windows6_rp14.npz").unlink()
    with pytest.raises(SystemExit, match="install-cache"):
        g._week_windows(g.RP_KIND, N)                                    # not installed: refuse, do not build
    assert calls["build"] == 0
    (live / "windows6_rp14.npz").write_bytes((wc / "windows6_rp14.npz").read_bytes())
    assert g._week_windows(g.RP_KIND, N) == ["rp14"] * N and calls["build"] == 0
    # the simulator weeks keep their own behaviour (build when absent)
    monkeypatch.setattr(g, "week", lambda kind: dt.date(2024, 8, 1))
    g._week_windows("confirm14", 3)
    assert calls["build"] == 1
