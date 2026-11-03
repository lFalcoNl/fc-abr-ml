"""operations-6: stage() copies ONLY the pinned Chromium and checks the RAM copy against CHROME_SHA; no session starts on a
mismatch; the hash goes into the session result. No browser, no mahimahi: a fake 'chrome' file in a temp directory.

    cd abr_v2 && FCABR_REPO=<checkout> PYTHONPATH=src:../pipeline python -m pytest ../realplayer14/tests/test_harness14.py -q
"""
from __future__ import annotations

import hashlib
import os
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

RP = Path(__file__).resolve().parent.parent
ROOT = Path(os.environ.get("FCABR_REPO") or RP.parent)
for p in (str(RP), str(ROOT / "pipeline"), str(ROOT / "abr_v2" / "src")):
    if p not in sys.path:
        sys.path.insert(0, p)

import harness  # noqa: E402


def make_chrome(d: Path, payload: bytes) -> str:
    c = d / "chrome-linux" / "chrome"
    c.parent.mkdir(parents=True)
    c.write_bytes(payload)
    return hashlib.sha256(payload).hexdigest()


@pytest.fixture()
def world(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> SimpleNamespace:
    media = tmp_path / "media"
    media.mkdir()
    (media / "a.bin").write_bytes(b"xx")
    (media / "manifest.json").write_text("{}")
    pinned = tmp_path / "pw" / "chromium-1194"
    other = tmp_path / "pw" / "chromium-9999"           # a newer install: the old stage() took the lexicographically LAST glob
    sha = make_chrome(pinned, b"PINNED-BUILD")
    make_chrome(other, b"NEWER-BUILD")
    ram = tmp_path / "ram"
    monkeypatch.setattr(harness, "MEDIA", media)
    monkeypatch.setattr(harness, "RAM", ram)
    monkeypatch.setattr(harness, "CHROME_SRC", pinned)
    monkeypatch.setattr(harness, "CHROME_SHA", sha)
    monkeypatch.setattr(harness, "manifest", lambda: {"k": 1})
    monkeypatch.setattr(harness.subprocess, "run", lambda *a, **k: None)          # the chmod -R a+rX of /dev/shm/rp
    harness._SHA_CACHE.clear()
    return SimpleNamespace(pinned=pinned, other=other, ram=ram, sha=sha)


def test_stage_copies_the_pinned_build_only_and_records_the_hash(world: SimpleNamespace) -> None:
    harness.stage()
    assert harness.chrome().read_bytes() == b"PINNED-BUILD"
    assert harness.chrome_sha256() == world.sha
    assert (world.ram / "chrome.sha256").read_text().strip() == world.sha
    assert not (world.ram / "chromium" / "chromium-9999").exists()


def test_stage_remakes_a_ram_copy_of_another_build_from_the_pinned_one(world: SimpleNamespace) -> None:
    """L5 (phase B review): a stale or altered RAM copy used to make every lane exit while the keeper's preflight (which
    hashes /opt, not /dev/shm) passed, so the loop ran to give-up. stage() now makes the copy again from the pinned build."""
    (world.ram / "chromium" / "chrome-linux").mkdir(parents=True)
    (world.ram / "chromium" / "chrome-linux" / "chrome").write_bytes(b"NEWER-BUILD")      # a stale copy from an earlier run
    harness.stage()
    assert harness.chrome().read_bytes() == b"PINNED-BUILD" and harness.chrome_sha256() == world.sha


def test_stage_still_refuses_when_the_pinned_source_itself_differs(world: SimpleNamespace, monkeypatch: pytest.MonkeyPatch) -> None:
    (world.ram / "chromium" / "chrome-linux").mkdir(parents=True)
    (world.ram / "chromium" / "chrome-linux" / "chrome").write_bytes(b"NEWER-BUILD")
    monkeypatch.setattr(harness, "CHROME_SRC", world.other)                               # source is not the pinned build either
    with pytest.raises(harness.ChromeMismatch, match="refusing to start a session"):
        harness.stage()


def test_an_environment_override_of_the_pin_is_visible(monkeypatch: pytest.MonkeyPatch) -> None:
    """L5: RP14_CHROME_SRC / RP14_CHROME_SHA replace the pin only for tests; chrome_override() says so (the gate refuses)."""
    assert harness.chrome_override() is False
    monkeypatch.setattr(harness, "CHROME_SHA", "0" * 64)
    assert harness.chrome_override() is True


def test_stage_refuses_when_the_pinned_build_is_not_installed(world: SimpleNamespace, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(harness, "CHROME_SRC", world.pinned.parent / "chromium-1194-missing")
    with pytest.raises(harness.ChromeMismatch, match="not installed"):
        harness.stage()


def test_run_session_refuses_to_start_on_a_mismatch(world: SimpleNamespace, monkeypatch: pytest.MonkeyPatch) -> None:
    harness.stage()
    harness.chrome().write_bytes(b"TAMPERED-AFTER-STAGING")                         # changed under a running lane
    called = []
    monkeypatch.setattr(harness.subprocess, "run", lambda *a, **k: called.append(a))
    decider = SimpleNamespace(proc=SimpleNamespace(poll=lambda: None), socket="/tmp/none.sock")
    with pytest.raises(harness.ChromeMismatch):
        harness.run_session(decider, "w1-ml", "bba", [1000.0] * 5, [40.0] * 5, 3)
    assert called == []                                                              # no mahimahi shell was started
    assert not issubclass(harness.ChromeMismatch, Exception)                         # SystemExit: no retry loop swallows it


def test_run_session_names_a_dead_decider(world: SimpleNamespace) -> None:
    harness.stage()
    decider = SimpleNamespace(proc=SimpleNamespace(poll=lambda: 1, returncode=1), socket="/tmp/none.sock")
    with pytest.raises(RuntimeError, match="decider.*dead"):
        harness.run_session(decider, "w1-ml", "bba", [1000.0] * 5, [40.0] * 5, 3)
    import from_findings14 as ff
    assert ff.classify_failure("the decider of /tmp/none.sock is dead (exit 1)") == "decider_dead"


def test_the_session_result_carries_the_hash(world: SimpleNamespace, monkeypatch: pytest.MonkeyPatch) -> None:
    import json
    harness.stage()

    def fake_run(cmd, cwd, **k):                                                      # the mm-delay shell: write result.json
        Path(cmd[cmd.index("--out") + 1]).write_text(json.dumps({"log": [], "stalls": [], "startup_s": 1.0, "t_end": 9.0}))
        return SimpleNamespace(returncode=0, stderr="")
    monkeypatch.setattr(harness.subprocess, "run", fake_run)
    monkeypatch.setattr(harness.SegmentServer, "log", staticmethod(lambda sid: []))
    decider = SimpleNamespace(proc=SimpleNamespace(poll=lambda: None), socket="/tmp/none.sock")
    res = harness.run_session(decider, "w1-ml", "bba", [1000.0] * 5, [40.0] * 5, 3)
    assert res["chrome_sha256"] == world.sha
