"""Synthetic test of draw18.py (no download, no real data, no FROZEN): `stream` and `exclude_recordings` are monkeypatched, the registered
draw14 (is_slow, enrich_select; sha-checked against origin/main HASHES14) is real.  Scratch dir only.
  python3 -I pipeline/r14/w3/r18/test_draw18.py
Covers: (a) DRAW17.json present -> refuses; (b) draw18.json carries n + npz_sha256; (c) restart: a crash after the month order is written,
re-run reproduces the order, reuses DRAW18.json, finishes with output byte-identical to an uninterrupted run; once draw18.json exists a re-run
refuses; (d) natural_slow_share = kept slow / kept classified (first weeks); shortfall fill (one month 3% slow) + 4000 / 2000 asserts."""
import hashlib
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("draw18", HERE / "draw18.py")
D = importlib.util.module_from_spec(spec)
spec.loader.exec_module(D)
SHORT = "2023-06"
PER_MONTH = 3000


def fake_stream_factory(crash_at=None):
    calls = {"n": 0}

    def fake_stream(days, is_slow, excl):
        calls["n"] += 1
        if crash_at is not None and calls["n"] == crash_at:
            raise RuntimeError("simulated network failure")
        month, ext = days[0][:7], days[0][8:10] != "01"
        rng = np.random.default_rng(int(hashlib.sha256((month + str(ext)).encode()).hexdigest()[:8], 16))
        share = 0.03 if month == SHORT else 0.5
        items = []
        for k in range(PER_MONTH):
            slow = rng.random() < share
            cap = np.full(240, 3000.0 if slow else 9000.0) + rng.random(240)
            nm = f"puffer/{month}{'x' if ext else ''}-{k:05d}#0"
            items.append((nm, cap.astype(np.float32), np.full(240, 50.0, dtype=np.float32)))
        assert all(bool(is_slow(c)) == (c[0] < 5000) for _, c, _ in items[:50])
        ks = sum(bool(is_slow(c)) for _, c, _ in items)
        return items, (PER_MONTH + 500, ks, PER_MONTH - ks, ks)
    return fake_stream, calls


def run(tmp: Path, crash_at=None, draw17=False):
    D.HERE, D.OUT = tmp, tmp / "draw"
    D.DRAW17 = tmp / "DRAW17.json"
    if draw17:
        D.DRAW17.write_text("{}")
    (tmp / "FROZEN").write_text("scratch\n")
    D.exclude_recordings = lambda also: (set(), {})
    D.stream, calls = fake_stream_factory(crash_at)
    sys.argv = ["draw18.py", "--go"]
    D.main()


def expect_exit(f):
    try:
        f()
    except (SystemExit, AssertionError, RuntimeError) as e:
        return str(e)
    raise AssertionError("expected a refusal")


def main():
    base = Path(tempfile.mkdtemp(prefix="t18_"))
    a, b, c = (base / x for x in "abc")
    for x in (a, b, c):
        x.mkdir()
    # (a) DRAW17 present
    print("a:", expect_exit(lambda: run(c, draw17=True))[:60])
    assert not (c / "draw" / "DRAW18.json").exists(), "nothing may be written when DRAW17 exists"
    # uninterrupted reference
    run(a)
    ra = json.loads((a / "draw" / "DRAW18.json").read_text())
    dj = json.loads((a / "draw" / "draw18.json").read_text())
    # (b)
    npz_sha = hashlib.sha256((a / "draw" / "draw18_windows.npz").read_bytes()).hexdigest()
    assert dj["n"] == 4000 == len(dj["windows"]) and dj["npz_sha256"] == npz_sha == ra["draw18"]["npz_sha256"]
    assert ra["draw18"]["slow"] == 2000
    # (d)
    kept, slow = (sum(ra["months"][m][k] for m in ra["order"]) for k in ("kept", "kept_slow"))
    assert kept == 10 * PER_MONTH and abs(ra["natural_slow_share"] - slow / kept) < 1e-15, ra["natural_slow_share"]
    print("d: natural_slow_share", round(ra["natural_slow_share"], 5), ra["natural_slow_share_counts"])
    assert ra["months"][SHORT]["slow"] < 200 and any(s.get("missing") for s in ra["shortfall"]), "short month must fire the shortfall rule"
    print("d: shortfall", [s for s in ra["shortfall"]])
    # (c) restart: crash on the 4th stream call (after the order was written), then re-run
    print("c: crash:", expect_exit(lambda: run(b, crash_at=4)))
    assert (b / "draw" / "DRAW18.json").exists() and not (b / "draw" / "draw18.json").exists()
    order0 = json.loads((b / "draw" / "DRAW18.json").read_text())["order"]
    run(b)
    rb = json.loads((b / "draw" / "DRAW18.json").read_text())
    assert rb["order"] == order0 == ra["order"] and len(rb["restarts"]) == 1
    for f in ("draw18.json", "draw18_windows.sha256"):
        assert (a / "draw" / f).read_bytes() == (b / "draw" / f).read_bytes(), f
    assert {k: v for k, v in ra.items() if k not in ("utc_order_written", "restarts")} == {k: v for k, v in rb.items() if k not in ("utc_order_written", "restarts")}
    # a tampered order refuses
    j = json.loads((b / "draw" / "DRAW18.json").read_text())
    (b / "draw" / "draw18.json").rename(b / "draw" / "keep.json")
    j["order"] = j["order"][::-1]
    (b / "draw" / "DRAW18.json").write_text(json.dumps(j))
    print("c: tampered order:", expect_exit(lambda: run(b))[:60])
    (b / "draw" / "keep.json").rename(b / "draw" / "draw18.json")
    print("c: after draw18.json:", expect_exit(lambda: run(b)))
    print("TEST_DRAW18_OK")


if __name__ == "__main__":
    main()
