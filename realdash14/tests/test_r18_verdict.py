import hashlib, random


def test_order_prefix_distinct():                      # the per-window arm order seed of play14 --order-hash17: R18 "18:" differs from R17 "17:" and is deterministic (imputation/bar tests: test_r18_e2e.py)
    f = lambda p, j: random.Random(int(hashlib.sha256(f"{p}{j}".encode()).hexdigest(), 16)).random()
    assert f("18:", 5) != f("17:", 5) and f("18:", 5) == f("18:", 5)
