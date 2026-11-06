import hashlib, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import r18_verdict as V


def test_impute_directions():
    arms = {"a": {"rebuffer_ratio": 0.1, "vmaf_mean": 80}, "b": {"rebuffer_ratio": 0.3, "vmaf_mean": 70}}
    ml = V.impute(arms, True, {"rebuffer_ratio"}, {"rebuffer_ratio", "vmaf_mean"}); cp = V.impute(arms, False, {"rebuffer_ratio"}, {"rebuffer_ratio", "vmaf_mean"})
    assert (ml["rebuffer_ratio"], ml["vmaf_mean"]) == (0.3, 70) and (cp["rebuffer_ratio"], cp["vmaf_mean"]) == (0.1, 80)


def test_order_prefix_distinct():
    f = lambda p, j: random.Random(int(hashlib.sha256(f"{p}{j}".encode()).hexdigest(), 16)).random()
    assert f("18:", 5) != f("17:", 5) and f("18:", 5) == f("18:", 5)
