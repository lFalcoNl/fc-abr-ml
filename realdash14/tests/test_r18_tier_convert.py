"""r18_tier_convert on a SYNTHETIC pair in draw17's real schema (npz set/pos/names/cap/rtt; json windows[{i,set,pos,name,seed,stratum}]): selwin-loadable output and refusals."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
import pytest
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "realdash14"), str(ROOT / "abr_v2" / "src"), str(ROOT / "pipeline")]
import r18_tier_convert as C  # noqa: E402
import selwin  # noqa: E402


def make(d, n=8, bad=None, drop=()):
    d.mkdir(parents=True, exist_ok=True); rng = np.random.default_rng(2)
    names = [f"puffer/rec{i}=#{i}.0" for i in range(n)]; sets = ["r18_2022-05"] * n; pos = [i * 11 for i in range(n)]
    np.savez_compressed(d / "draw18_windows.npz", set=np.array(sets), pos=np.array(pos, np.int64), names=np.array(names), cap=np.array([np.full(240, 300.0) if k % 2 == 0 else np.full(240, 40000.0) for k in range(n)]) + rng.normal(0, 1, (n, 240)), rtt=np.full((n, 240), 40.0))
    sha = hashlib.sha256((d / "draw18_windows.npz").read_bytes()).hexdigest()
    wins = [{"i": k, "set": sets[k], "pos": pos[k], "name": names[k], "seed": pos[k] % 5, "stratum": "slow" if k % 2 == 0 else "normal"} for k in range(n)]
    if bad == "name": wins[3]["name"] = "puffer/other=#9.9"
    if bad == "dup": wins[2]["i"] = wins[1]["i"]
    if bad == "stratum": wins[1]["stratum"] = "slow"
    js = {"source": "draw18", "windows": wins, "n": n, "npz_sha256": ("0" * 64 if bad == "sha" else sha)}
    for k in drop: js.pop(k)
    (d / "draw18.json").write_text(json.dumps(js))
    if bad == "draw18rec": (d / "DRAW18.json").write_text(json.dumps({"draw18": {"n": n, "slow": 1, "npz_sha256": sha}}))
    (d / "draw18_windows.sha256").write_text(f"{sha}  draw18_windows.npz\n")


def test_converts_and_loads_through_selwin(tmp_path):
    make(tmp_path); m = C.convert(tmp_path, tmp_path / "o" / "r18tier")
    assert m["N"] == 8 and m["n_slow"] == 4 and m["n_normal"] == 4
    ids = json.loads((tmp_path / "o" / "r18tier_ids.json").read_text()); assert ids == list(range(8))
    w = selwin.load_selected(tmp_path / "o" / "r18tier", ids); assert len(w) == 8 and w[0].name.startswith("puffer/rec0") and len(w[0].samples) == 240
    assert list(np.load(tmp_path / "o" / "r18tier.npz")["stratum"][:2]) == ["slow", "normal"]               # stratum from the json, not re-derived


@pytest.mark.parametrize("bad", ["sha", "name", "dup", "stratum", "draw18rec"])
def test_refusals(tmp_path, bad):
    make(tmp_path, bad=bad)
    with pytest.raises(SystemExit): C.convert(tmp_path, tmp_path / "o" / "x")


@pytest.mark.parametrize("drop", [("npz_sha256",), ("n",)])
def test_refuses_without_npz_sha256_or_n(tmp_path, drop):
    make(tmp_path, drop=drop)
    with pytest.raises(SystemExit): C.convert(tmp_path, tmp_path / "o" / "x")


def test_refuses_without_sha_file(tmp_path):
    make(tmp_path); (tmp_path / "draw18_windows.sha256").unlink()
    with pytest.raises(SystemExit): C.convert(tmp_path, tmp_path / "o" / "x")
