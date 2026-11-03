"""pilot14.py: the repository is found from the file (or FCABR_REPO), the presets and the --slots option map to the right
windows and policies, and SEALED_OK is set only while the split "rp9" loads. No windows are loaded or played.

    cd abr_v2 && FCABR_REPO=<checkout> PYTHONPATH=src:../pipeline python -m pytest ../realplayer14/tests/test_pilot14.py -q
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

RP = Path(__file__).resolve().parent.parent
ROOT = Path(os.environ.get("FCABR_REPO") or RP.parent)
for p in (str(RP), str(ROOT / "pipeline"), str(ROOT / "abr_v2" / "src")):
    if p not in sys.path:
        sys.path.insert(0, p)

import pilot14  # noqa: E402


def test_the_repository_resolves_from_the_file_without_the_environment() -> None:
    code = ("import sys; sys.path.insert(0, %r); import pilot14; print(pilot14.ROOT)" % str(RP))
    env = {k: v for k, v in os.environ.items() if k != "FCABR_REPO"}
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env=env, check=True).stdout.strip()
    assert (Path(out) / "pipeline" / "lock_r13.py").exists() and Path(out) == RP.parent
    assert "/home/user/fc-abr" not in (RP / "pilot14.py").read_text().replace("/home/user/fc-abr-ml", "")


def test_pool_preset_is_step5_of_rp9_and_plays_the_whole_roster() -> None:
    idx = pilot14.indices("pool")
    assert idx == list(range(0, 3000, 5)) and len(idx) == 600
    s = pilot14.slots_for(idx, kind="pool")
    import control
    assert set(s) == {"ml", *control.COMPARATORS} and len(s) == 11
    assert [s["ml"](j) for j in range(6)] == [f"r11c:ml_s{(5 * j) % 5}" for j in range(6)]      # the seed rotates with the position
    assert all(s[c] == c for c in control.COMPARATORS)
    idx2 = [3, 4, 5, 6, 7]
    assert [pilot14.slots_for(idx2, kind="pool")["ml"](j) for j in range(5)] == [f"r11c:ml_s{i % 5}" for i in idx2]


def test_ablation_preset_is_unchanged() -> None:
    idx = pilot14.indices("ablation")
    assert len(idx) == 238 and idx == sorted(set(idx))
    s = pilot14.slots_for(idx, kind="ablation")
    assert list(s) == ["ml", "a1", "ttpt", "ttpa", "rmpct", "rmpc"] and s["ttpa"] == "a1:ttp_mpc" and s["rmpc"] == "robustmpc"
    assert s["a1"](0) == f"a1:r11c:ml_s{idx[0] % 5}" and s["ttpt"](1) == f"trig:ttp_mpc:s{idx[1] % 5}"


def test_slots_option_overrides_the_preset(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    seen: dict = {}
    monkeypatch.setattr(pilot14, "load_rp9", lambda idx: seen.setdefault("idx", idx) and [])
    import play
    monkeypatch.setattr(play, "play", lambda wins, slots, lanes, out, order_seed: seen.update(slots=list(slots), out=out) or [])
    monkeypatch.setattr(pilot14, "HERE", tmp_path)
    pilot14.main(["--windows", "step1000", "--slots", "ablation", "--tag", "t"])
    assert seen["idx"] == [0, 1000, 2000] and seen["slots"] == ["ml", "a1", "ttpt", "ttpa", "rmpct", "rmpc"]
    assert seen["out"] == tmp_path / "runs" / "t.jsonl"
    import json
    assert json.loads((tmp_path / "runs" / "t.indices.json").read_text()) == [0, 1000, 2000]
    assert json.loads((tmp_path / "runs" / "t.meta.json").read_text())["slots"] == "ablation"
    pilot14.main(["--windows", "pool", "--tag", "u"])
    assert len(seen["slots"]) == 11 and len(json.loads((tmp_path / "runs" / "u.indices.json").read_text())) == 600
    with pytest.raises(SystemExit):
        pilot14.main(["--windows", "pool", "--slots", "nope", "--tag", "v"])


def test_sealed_ok_is_set_only_while_rp9_loads(monkeypatch: pytest.MonkeyPatch) -> None:
    import gate_rp9
    import puffer6
    state: list[tuple[str, bool]] = []
    monkeypatch.setattr(puffer6, "load", lambda split, idx: state.append((split, puffer6.SEALED_OK)) or ["w"])
    monkeypatch.setattr(gate_rp9, "first_day", lambda: puffer6.FIRST_DAY["dev6"])
    assert puffer6.SEALED_OK is False
    assert pilot14.load_rp9([1, 2]) == ["w"]
    assert state == [("rp9", True)] and puffer6.SEALED_OK is False

    def boom(split: str, idx: list[int]) -> None:
        raise RuntimeError("x")
    monkeypatch.setattr(puffer6, "load", boom)
    with pytest.raises(RuntimeError):
        pilot14.load_rp9([1])
    assert puffer6.SEALED_OK is False                                     # reset even when the load fails
    src = (RP / "pilot14.py").read_text()
    assert src.count("    puffer6.SEALED_OK = True") == 1 and 'split = "rp9"' in src
