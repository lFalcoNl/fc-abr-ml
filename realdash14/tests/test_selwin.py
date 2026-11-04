"""Selected-window contract: selection by draw14 on a hash-ordered source, hash-verified load by list id."""
import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "realdash14"), str(ROOT / "abr_v2" / "src"), str(ROOT / "pipeline" / "r14" / "w4")]
import selwin  # noqa: E402


def source(n=400):
    rng = np.random.default_rng(1)
    for k in range(n):
        slow = k % 4 == 0                                   # 25 % slow
        cap = np.full(240, 800.0 if slow else 20000.0) + rng.random(240)
        yield f"w{k}", cap, np.full(240, 20.0), 0


def test_roundtrip_and_tamper(tmp_path):
    rows, man = selwin.select_from_source(source(), "t", 40, 14, replicate_each=5)
    assert list(rows["ids"]) == list(range(50)) and man["n_slow"] == 20 and man["replicate"]["n_slow"] == 5
    assert len(set(rows["hash_pos"])) == 50 and set(rows["stratum"]) == {"slow", "normal"}
    selwin.write_selected(tmp_path / "sel", rows, man)
    tr = selwin.load_selected(tmp_path / "sel", [3, 0, 45])
    assert [t.name for t in tr] == [str(rows["names"][3]), str(rows["names"][0]), str(rows["names"][45])] and len(tr[0].samples) == 240
    with pytest.raises(SystemExit):
        selwin.load_selected(tmp_path / "sel", [999])
    p = tmp_path / "sel.json"
    m = json.loads(p.read_text()); m["npz_sha256"] = "0" * 64; p.write_text(json.dumps(m))
    with pytest.raises(SystemExit):
        selwin.load_selected(tmp_path / "sel")


def test_too_few_slow_refuses():
    with pytest.raises(SystemExit):
        selwin.select_from_source(source(100), "t", 100, 14)            # 25 slow of 100, fallback / too_few_slow
