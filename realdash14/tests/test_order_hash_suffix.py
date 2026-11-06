"""play14 --order-hash-suffix: seed string = prefix + str(id + offset) + suffix; the default suffix reproduces the R17 string byte for byte (synthetic)."""
import hashlib, os, random, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "realdash14"), str(ROOT / "realplayer13"), str(ROOT / "abr_v2" / "src"), str(ROOT / "pipeline"), str(ROOT / "pipeline" / "r14")]
import play14  # noqa: E402
ARMS = ("ml", "ml_brcal", "ml_f1", "dashjs_throughput")


def ref(arms, seed_str):
    o = sorted(arms); random.Random(int(hashlib.sha256(seed_str.encode()).hexdigest(), 16)).shuffle(o); return o


def test_default_is_the_old_expression():
    for pre, wid in (("17:", 5), ("18:", 200086), ("17:", 0)):
        assert play14.hash_order(ARMS, wid, pre) == ref(ARMS, f"{pre}{wid}")


def test_prefix_and_suffix():
    for i in (86, 279, 5153, 0):
        for rep in (0, 1):
            assert play14.hash_order(ARMS, i + 0, "18s:rp13:", f":{rep}") == ref(ARMS, f"18s:rp13:{i}:{rep}")
    assert sorted(play14.hash_order(ARMS, 86, "18s:rp13:", ":1")) == sorted(ARMS)
    # suffix matters: some id differs between replays
    assert any(play14.hash_order(ARMS, i, "18s:rp13:", ":0") != play14.hash_order(ARMS, i, "18s:rp13:", ":1") for i in range(50))
