"""Launch-kit plan: segments scale with N (up to 12000), the replicate segment "r" (fastSwitch off, +dashjs_dynamic) takes 10 of 500 windows per machine."""
import importlib.util
import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
os.environ.pop("RD14_SEG_LEN", None)
spec = importlib.util.spec_from_file_location("gate14", ROOT / "pipeline/realdash14/launch/gate14.py")
G = importlib.util.module_from_spec(spec)
sys.modules["gate14"] = G
spec.loader.exec_module(G)


def lst(n, rep=0):
    d = {"week": "rp13", "windows": list(range(n))}
    if rep:
        d["replicate"] = {"windows": [100000 + i for i in range(rep)]}
    return d


@pytest.mark.parametrize("n,nseg,last", [(500, 1, 10), (1500, 1, 30), (2500, 1, 50), (3000, 1, 60), (3500, 2, 10), (6000, 2, 60), (9000, 3, 60), (12000, 4, 60)])
def test_segments_scale_with_n(n, nseg, last):
    """N in multiples of 500: N/50 windows per machine in segments of 60, the last one shorter when N/50 is not a multiple of 60 (DECISIONS 14:09Z)."""
    L = lst(n, 500)
    assert G.segment_ids(L) == list(range(nseg)) + ["r"]
    seen = set()
    for K in range(50):
        for S in range(nseg):
            p = G.plan(L, K, S, None)
            assert len(p["indices"]) == (60 if S < nseg - 1 else last)
            seen |= set(p["indices"])
    assert seen == set(range(n))                     # every window played exactly once across machines/segments


def test_replicate_partition():
    L = lst(12000, 500)
    got = []
    for K in range(50):
        p = G.plan(L, K, "r", None)
        assert p["replicate"] and len(p["indices"]) == 10
        got += p["indices"]
    assert sorted(got) == L["replicate"]["windows"]


def test_no_replicate_block_refuses():
    with pytest.raises(G.Refuse):
        G.plan(lst(6000), 0, "r", None)
    assert G.segment_ids(lst(6000)) == [0, 1]


def test_w4_draw14_lists_and_machine_files():
    """Lists and machine files exactly as main's draw14 writes them (N = 3000): the 5 registered arms are played (dashjs_dynamic dropped)."""
    sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "w4"))
    import draw14 as D
    L = D.list_record(3000, "rp13")
    wl = D.window_lists(3000, 14)
    for K in (0, 7, 49):
        mf = {"machine": K, "week": "rp13", "N": 3000, **wl[K]}
        p0 = G.plan(L, K, 0, mf)
        assert len(p0["indices"]) == 60 and all(len(v) == 5 and "dashjs_dynamic" not in v for v in p0["arm_orders"].values())
        pr = G.plan(L, K, "r", mf)
        assert len(pr["indices"]) == 10 and pr["indices"][0] >= 3000 and all(len(v) == 5 and "dashjs_dynamic" not in v for v in pr["arm_orders"].values())
    assert G.segment_ids(L) == [0, "r"]


def test_draw14_n1500_lists_and_machine_files():
    """N = 1500 as the time-fit rule will give it: 30 windows per machine, one short segment; plan() agrees with draw14's own machine files."""
    sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "w4"))
    import draw14 as D
    L = D.list_record(1500, "rp13", replicate=0)
    L.pop("replicate", None)
    wl = D.window_lists(1500, 14, replicate=0)
    assert G.segment_ids(L) == [0]
    seen = set()
    for K in range(50):
        mf = {"machine": K, "week": "rp13", "N": 1500, **wl[K]}
        p = G.plan(L, K, 0, mf)
        assert len(p["indices"]) == 30 and all(len(v) == 5 for v in p["arm_orders"].values())
        seen |= set(p["indices"])
    assert seen == set(range(1500))
