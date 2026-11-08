"""Synthetic test of draw19.py (no download, no real data, no FROZEN from the repo): `stream`, `exclude_recordings` and the bucket listing are
monkeypatched, the registered draw14 (is_slow, enrich_select; the kit-tree file, sha-pinned and equal to HASHES14) is real.  Scratch dirs only.
  python3 -I pipeline/r14/w3/r19/test_draw19.py
Covers: (a) the guards: no --go / no FROZEN / no pinned LISTING19.json / a changed live listing all refuse and write nothing; the R18 draw
absent refuses in exclude_recordings; (b) draw19.json carries n = 6000 + npz_sha256, 3000 slow; (c) 12 distinct pool months, 10 draw + 2
reserves, restart after a crash reproduces output byte-identically, tampered order and a re-run after draw19.json refuse; (d) natural_slow_share
and the shortfall (pass 1); (e) the pass-2 extension path; (f) the reserve rule (1, 2 failures substitute in order; 3 exit); (g) listing:
metadata URL only, header-only day refused, WRITTEN / MATCH / DIFFER, and --check-listing never calls stream; (h) pool constants."""
import hashlib
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("draw19", HERE / "draw19.py")
D = importlib.util.module_from_spec(spec)
spec.loader.exec_module(D)
ORDER = D.month_order()
SHORT = ORDER[2]                 # a draw month with few slow windows
PER_MONTH = 4000
SHARES = {}                      # month -> slow share of the first-week kept windows (default 0.5); "x" extensions are always 0.5
FAIL = set()                     # months whose first week raises NoChunks
LIST_SIZES = {}


def fake_stream_factory():
    calls = {"n": 0}

    def fake_stream(days, is_slow, excl):
        calls["n"] += 1
        month, ext = days[0][:7], days[0][8:10] != "01"
        if month in FAIL and not ext:
            raise D.NoChunks(f"{days[0]}: no chunks (incomplete month)")
        rng = np.random.default_rng(int(hashlib.sha256((month + str(ext)).encode()).hexdigest()[:8], 16))
        share = 0.5 if ext else SHARES.get(month, 0.5)
        items = []
        for k in range(PER_MONTH):
            slow = rng.random() < share
            cap = np.full(240, 3000.0 if slow else 9000.0) + rng.random(240)
            nm = f"puffer/{month}{'x' if ext else ''}-{k:05d}#0"
            items.append((nm, cap.astype(np.float32), np.full(240, 50.0, dtype=np.float32)))
        ks = sum(bool(is_slow(c)) for _, c, _ in items)
        return items, (PER_MONTH + 500, ks, PER_MONTH - ks, ks)
    return fake_stream, calls


def fake_list_month(month):
    """Listing items of a complete month: every day, video_sent + video_acked, 50 MB (LIST_SIZES overrides by object name)."""
    import calendar
    import datetime as dt
    y, m = map(int, month.split("-"))
    items = []
    for k in range(calendar.monthrange(y, m)[1]):
        d0 = dt.date(y, m, 1) + dt.timedelta(days=k)
        day = f"{d0:%Y-%m-%d}T11_{d0 + dt.timedelta(days=1):%Y-%m-%d}T11"
        for kind in ("video_sent", "video_acked", "ssim"):
            name = f"{day}/{kind}_{day}.csv"
            items.append({"name": name, "size": str(LIST_SIZES.get(name, 50_000_000)), "updated": f"{d0 + dt.timedelta(days=1)}T12:00:00.000Z"})
    return items


def setup(tmp: Path, frozen=True, pin=True):
    D.HERE, D.OUT = tmp, tmp / "draw"
    if frozen:
        (tmp / "FROZEN").write_text("scratch\n")
    D.exclude_recordings = lambda also=None: (set(), {})
    D.stream, calls = fake_stream_factory()
    if pin and not (tmp / "LISTING19.json").exists():
        D.check_listing(fake_list_month, tmp / "LISTING19.json")
    return calls


def run(tmp: Path, argv=("--go",), **kw):
    calls = setup(tmp, **kw)
    sys.argv = ["draw19.py", *argv]
    D.main(fake_list_month)
    return calls


def expect_exit(f):
    try:
        f()
    except (SystemExit, AssertionError, RuntimeError) as e:
        return str(e)
    raise AssertionError("expected a refusal")


def mk(base, name):
    p = base / name
    p.mkdir()
    return p


def main():
    base = Path(tempfile.mkdtemp(prefix="t19_"))
    # (h) pool constants
    assert len(D.POOL) == 21 and "2025-12" not in D.POOL and min(D.POOL) == "2025-01" and max(D.POOL) == "2026-10", D.POOL
    assert D.N_TOTAL == 6000 and (D.PER_SLOW, D.PER_NORMAL) == (300, 300) and D.N_MONTHS == 10
    assert len(ORDER) == 12 and len(set(ORDER)) == 12 and set(ORDER) <= set(D.POOL) and ORDER == D.month_order()
    D.pool_asserts()
    # (a) guards
    t = mk(base, "g1")
    print("a: no --go:", expect_exit(lambda: run(t, argv=()))[:50])
    t = mk(base, "g2")
    print("a: no FROZEN:", expect_exit(lambda: run(t, frozen=False))[:50])
    t = mk(base, "g3")
    print("a: no pinned listing:", expect_exit(lambda: run(t, pin=False))[:60])
    t = mk(base, "g4")
    setup(t)
    LIST_SIZES["2025-03-02T11_2025-03-03T11/video_sent_2025-03-02T11_2025-03-03T11.csv"] = 49_999_999
    print("a: listing differs:", expect_exit(lambda: run(t))[:90])
    LIST_SIZES.clear()
    assert not (t / "draw" / "DRAW19.json").exists(), "nothing may be written before the listing matches"
    D.R18_DRAW = base / "absent" / "draw18.json"
    spec2 = importlib.util.spec_from_file_location("draw19b", HERE / "draw19.py")
    D2 = importlib.util.module_from_spec(spec2)
    spec2.loader.exec_module(D2)
    D2.R18_DRAW = base / "absent" / "draw18.json"
    print("a: R18 draw absent:", expect_exit(lambda: D2.exclude_recordings())[:70])
    # B1/M3: the draw reads only sha-pinned kit files; no sealed source, no R15_MAIN, no --also
    src = (HERE / "draw19.py").read_text()
    for bad_name in ("reserve_fresh", "holdout14b", "stageB14", "windows4_test", "windows*.npz", "claude/r14-w1", "origin/main", "conf_union", "devweek14", "browser14"):
        assert bad_name not in src, bad_name
    assert 'environ.get("R15_MAIN"' not in src and "subprocess" not in src, "the draw must not read R15_MAIN or call git"
    pins0 = dict(D.PINS)
    assert D.pins_check().keys() == pins0.keys()
    D.PINS["pipeline/puffer.py"] = "0" * 64
    print("a: pin differs:", expect_exit(lambda: D.pins_check())[:80])
    D.PINS.update(pins0)
    sys.argv = ["draw19.py", "--check", "--also", "x.json"]
    print("a: --also:", expect_exit(lambda: D.main(fake_list_month))[:60])
    xf = D.HERE / "EXCLUDED_MONTHS.json"
    keep = xf.read_bytes() if xf.is_file() else None
    xf.write_text(json.dumps({"months": {ORDER[0]: "test"}}))
    try:
        sys.argv = ["draw19.py", "--check"]
        print("a: excluded month in the order:", expect_exit(lambda: D.main(fake_list_month))[:70])
    finally:
        xf.write_bytes(keep) if keep is not None else xf.unlink()
    reg = json.loads((HERE / "EXCLUDED_MONTHS.json").read_text())["months"]
    assert reg and set(reg) <= set(D.POOL) and not set(reg) & set(ORDER), "registered excluded months: in the pool, outside the seed-19 order"
    # uninterrupted reference
    a, b, c, e1, e2, e3, x = (mk(base, n) for n in ("a", "b", "c", "e1", "e2", "e3", "x"))
    run(a)
    ra = json.loads((a / "draw" / "DRAW19.json").read_text())
    dj = json.loads((a / "draw" / "draw19.json").read_text())
    # (b)
    npz_sha = hashlib.sha256((a / "draw" / "draw19_windows.npz").read_bytes()).hexdigest()
    assert dj["n"] == 6000 == len(dj["windows"]) and dj["npz_sha256"] == npz_sha == ra["draw19"]["npz_sha256"] and ra["draw19"]["slow"] == 3000
    assert ra["order"] == ORDER and ra["draw_months"] == ORDER[:10] and ra["substitutions"] == [] and len(ra["listing_sha256"]) == 64
    assert {w["month"] for w in dj["windows"]} == set(ORDER[:10]) and not {w["month"] for w in dj["windows"]} & set(ORDER[10:])
    assert all(w["set"].startswith("r19_") for w in dj["windows"])
    # (d) natural slow share; no shortfall with a 50% month
    kept, slow = (sum(ra["months"][m][k] for m in ra["draw_months"]) for k in ("kept", "kept_slow"))
    assert abs(ra["natural_slow_share"] - slow / kept) < 1e-15 and ra["shortfall"] == []
    # (d) shortfall pass 1: one short month, the others have plenty of slow windows
    SHARES[SHORT] = 0.03
    run(c)
    rc = json.loads((c / "draw" / "DRAW19.json").read_text())
    assert rc["months"][SHORT]["slow"] < 300 and any(s.get("missing") for s in rc["shortfall"]) and rc["draw19"]["n"] == 6000
    assert all(not s.get("extension") for s in rc["shortfall"] if "from" in s), "pass 1 must suffice here"
    print("d: shortfall pass 1:", rc["shortfall"][:2])
    # (e) pass 2: every other month has only ~310 slow windows in the kept first week, so pass 1 cannot cover the 180 missing
    for m in ORDER[:10]:
        SHARES[m] = 0.0775
    SHARES[SHORT] = 0.03
    run(x)
    rx = json.loads((x / "draw" / "DRAW19.json").read_text())
    ext = [s for s in rx["shortfall"] if s.get("extension")]
    assert ext and rx["draw19"]["n"] == 6000 and rx["draw19"]["slow"] == 3000 and any(k.endswith("x") for k in rx["months"]), rx["shortfall"]
    xs = json.loads((x / "draw" / "draw19.json").read_text())["windows"]
    assert any(w["set"].endswith("x") for w in xs)
    print("e: pass 2:", ext)
    SHARES.clear()
    # (c) restart after a crash
    def crash():
        calls = {"n": 0}
        orig = D.stream

        def boom(days, is_slow, excl):
            calls["n"] += 1
            if calls["n"] == 4:
                raise RuntimeError("simulated network failure")
            return orig(days, is_slow, excl)
        setup(b)
        D.stream = boom
        sys.argv = ["draw19.py", "--go"]
        D.main(fake_list_month)
    print("c: crash:", expect_exit(crash))
    assert (b / "draw" / "DRAW19.json").exists() and not (b / "draw" / "draw19.json").exists()
    order0 = json.loads((b / "draw" / "DRAW19.json").read_text())["order"]
    run(b)
    rb = json.loads((b / "draw" / "DRAW19.json").read_text())
    assert rb["order"] == order0 == ra["order"] and len(rb["restarts"]) == 1
    for f in ("draw19.json", "draw19_windows.sha256"):
        assert (a / "draw" / f).read_bytes() == (b / "draw" / f).read_bytes(), f
    skip = ("utc_order_written", "restarts")
    assert {k: v for k, v in ra.items() if k not in skip} == {k: v for k, v in rb.items() if k not in skip}
    j = json.loads((b / "draw" / "DRAW19.json").read_text())
    (b / "draw" / "draw19.json").rename(b / "draw" / "keep.json")
    j["order"] = j["order"][::-1]
    (b / "draw" / "DRAW19.json").write_text(json.dumps(j))
    print("c: tampered order:", expect_exit(lambda: run(b))[:60])
    (b / "draw" / "keep.json").rename(b / "draw" / "draw19.json")
    print("c: after draw19.json:", expect_exit(lambda: run(b)))
    # (f) reserve rule
    FAIL.add(ORDER[4])
    run(e1)
    r1 = json.loads((e1 / "draw" / "DRAW19.json").read_text())
    assert r1["substitutions"][0]["substituted"] == ORDER[4] and r1["substitutions"][0]["by"] == ORDER[10]
    assert r1["draw_months"] == ORDER[:4] + [ORDER[10]] + ORDER[5:10] and r1["draw19"]["n"] == 6000
    FAIL.add(ORDER[7])
    run(e2)
    r2 = json.loads((e2 / "draw" / "DRAW19.json").read_text())
    assert [s["by"] for s in r2["substitutions"]] == [ORDER[10], ORDER[11]] and r2["draw_months"][7] == ORDER[11]
    FAIL.add(ORDER[1])
    print("f: reserves exhausted:", expect_exit(lambda: run(e3))[:70])
    assert (e3 / "draw" / "DRAW19.json").exists() and not (e3 / "draw" / "draw19.json").exists()
    FAIL.clear()
    # (g) listing
    url = D.listing_url("2025-03")
    assert "alt=media" not in url and "/storage/v1/b/puffer-data-release/o?" in url and "fields=" in url
    bad = "2025-03-05T11_2025-03-06T11/video_acked_2025-03-05T11_2025-03-06T11.csv"
    LIST_SIZES[bad] = 76
    print("g: header-only day:", expect_exit(lambda: D.month_objects("2025-03", fake_list_month("2025-03")))[:80])
    LIST_SIZES.clear()
    L = mk(base, "L")
    D.HERE = L
    never = lambda *a, **k: (_ for _ in ()).throw(AssertionError("stream called by --check-listing"))  # noqa: E731
    D.stream = never
    sys.argv = ["draw19.py", "--check-listing"]
    D.main(fake_list_month)
    assert (L / "LISTING19.json").is_file()
    first = (L / "LISTING19.json").read_bytes()
    D.main(fake_list_month)                                   # MATCH, file untouched
    assert (L / "LISTING19.json").read_bytes() == first
    LIST_SIZES["2026-01-02T11_2026-01-03T11/video_sent_2026-01-02T11_2026-01-03T11.csv"] = 60_000_000
    print("g: DIFFER:", expect_exit(lambda: D.main(fake_list_month))[:80])
    assert (L / "LISTING19.json").read_bytes() == first, "a pinned listing must never be overwritten"
    LIST_SIZES.clear()
    print("TEST_DRAW19_OK")


if __name__ == "__main__":
    main()
