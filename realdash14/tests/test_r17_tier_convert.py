"""r17_tier_convert on a SYNTHETIC file pair in the assumed draw17 format (tier<T>.json + tier<T>_windows.npz): selwin-loadable output, stratum derivation, sha checks."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "realdash14"), str(ROOT / "abr_v2" / "src"), str(ROOT / "pipeline")]
import r17_tier_convert as C  # noqa: E402
import selwin  # noqa: E402


def make(d, n=6, with_stratum=False, bad_sha=False):
    rng = np.random.default_rng(1); cap = np.vstack([np.full(240, 300.0) if i % 2 == 0 else np.full(240, 40000.0) for i in range(n)]) + rng.normal(0, 1, (n, 240))
    arrs = dict(names=np.array([f"puffer/rec{i}=#{i}.0" for i in range(n)]), cap=cap, rtt=np.full((n, 240), 50.0), set=np.array(["m1"] * n), pos=np.arange(n) * 7)
    if with_stratum: arrs["stratum"] = np.array(["slow" if i % 2 == 0 else "normal" for i in range(n)])
    np.savez_compressed(d / "tierG_windows.npz", **arrs); sha = hashlib.sha256((d / "tierG_windows.npz").read_bytes()).hexdigest()
    (d / "tierG.json").write_text(json.dumps({"seed": 17, "N": n, "npz_sha256": ("0" * 64 if bad_sha else sha)}))


def test_conversion_loads_through_selwin_and_derives_strata(tmp_path):
    make(tmp_path); m = C.convert(tmp_path, "G", tmp_path / "out" / "r17tierG")
    assert m["N"] == 6 and m["n_slow"] == 3 and m["n_normal"] == 3                                             # draw14.is_slow on the synthetic caps: 300 kb/s slow, 40 Mb/s normal
    ids = json.loads((tmp_path / "out" / "r17tierG_ids.json").read_text()); assert ids == list(range(6))
    wins = selwin.load_selected(tmp_path / "out" / "r17tierG", ids); assert len(wins) == 6 and wins[0].name.startswith("puffer/rec0") and len(wins[0].samples) == 240
    z = np.load(tmp_path / "out" / "r17tierG.npz"); assert list(z["hash_pos"]) == [0, 7, 14, 21, 28, 35]


def test_given_stratum_wins_and_bad_sha_refuses(tmp_path):
    make(tmp_path, with_stratum=True); m = C.convert(tmp_path, "G", tmp_path / "o2"); assert m["n_slow"] == 3
    import pytest
    make(tmp_path / "bad" if (tmp_path / "bad").mkdir() is None else tmp_path, bad_sha=True)
    with pytest.raises(SystemExit): C.convert(tmp_path / "bad", "G", tmp_path / "o3")
