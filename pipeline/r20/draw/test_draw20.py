"""Synthetic test of draw20.py (no download, no real data, no REGISTERED from the repo).  `stream`, the recording exclusion and the bucket listing
are monkeypatched; draw14 (is_slow, enrich_select) is the real sha-pinned kit file.  The registered seed-20 month order is NEVER computed here: the
test runs on a scratch DRAW20_PARAMS.json with seed 7 and small sizes.  Scratch dirs only.
  python3 -I pipeline/r20/draw/test_draw20.py
Covers: (a) pool = R19 pool minus R19 draw months, substitutes, dry-run month and R20-ruled months (sizes only, months not printed);
(b) guards: no --go, no REGISTERED, bad / foreign commit, changed draw20.py or params vs the registered commit, tag mismatch, no pinned listing, live
listing differs -> refuse and write nothing; a correct REGISTERED in a scratch clone passes; (c) outputs: sizes, strata, browser subset, ids, seeds,
sha256 files, disjointness from the R18/R19 recordings; (d) restart reproduces byte-identical outputs, second run refuses; (e) shortfall pass 1 and
pass 2; (f) reserve rule."""
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def load():
    spec = importlib.util.spec_from_file_location("draw20_t", HERE / "draw20.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


D = load()
P = {"seed": 7, "n_months": 8, "n_reserve": 0, "sim_slow": 84, "sim_normal": 40, "browser_slow": 27, "browser_normal": 10, "keep_per_month": 400, "natural_share_prefix": 200}
PER_MONTH = 400
SHARES, FAIL = {}, set()
EXT_SHARE = [0.5]                # slow share of the days 08..end extensions


def fake_stream(days, is_slow, excl):
    month, ext = days[0][:7], days[0][8:10] != "01"
    if month in FAIL and not ext:
        raise D.D19.NoChunks(f"{days[0]}: no chunks")
    rng = np.random.default_rng(int(hashlib.sha256((month + str(ext)).encode()).hexdigest()[:8], 16))
    share = EXT_SHARE[0] if ext else SHARES.get(month, 0.5)
    items = []
    for k in range(PER_MONTH):
        slow = rng.random() < share
        cap = np.full(240, 3000.0 if slow else 9000.0) + rng.random(240)
        items.append((f"puffer/{month}{'x' if ext else ''}-{k:05d}#0", cap.astype(np.float32), np.full(240, 50.0, dtype=np.float32)))
    ks = sum(bool(is_slow(c)) for _, c, _ in items)
    return items, (PER_MONTH + 50, ks, PER_MONTH - ks, ks)


def fake_list_month(month, sizes={}):
    import calendar
    import datetime as dt
    y, m = map(int, month.split("-"))
    out = []
    for k in range(calendar.monthrange(y, m)[1]):
        d0 = dt.date(y, m, 1) + dt.timedelta(days=k)
        day = f"{d0:%Y-%m-%d}T11_{d0 + dt.timedelta(days=1):%Y-%m-%d}T11"
        for kind in ("video_sent", "video_acked"):
            nm = f"{day}/{kind}_{day}.csv"
            out.append({"name": nm, "size": str(sizes.get(nm, 50_000_000)), "updated": "2026-01-01T00:00:00.000Z"})
    return out


def setup(tmp: Path, listing=True):
    D.OUT, D.LISTING = tmp, tmp / "LISTING20.json"
    pp = tmp / "params.json"
    pp.write_text(json.dumps(P))
    D.PARAMS = pp
    D.D19.stream = fake_stream
    D.exclude_recordings = lambda: ({"puffer/excluded"}, {"test": 1})
    if listing and not D.LISTING.exists():
        D.check_listing(fake_list_month)


def run(tmp, argv=("--go",), guards=False, listing=True, lm=fake_list_month):
    setup(tmp, listing)
    sys.argv = ["draw20.py", *argv]
    D.main(lm, guards=guards)


def refuse(f):
    try:
        f()
    except (SystemExit, AssertionError) as e:
        return str(e)
    raise AssertionError("expected a refusal")


def files(t):
    return {f.name: f.read_bytes() for f in sorted(t.iterdir()) if f.name.startswith(("draw20", "DRAW20"))}


def main():
    base = Path(tempfile.mkdtemp(prefix="t20_"))
    # (a) pool
    pool = D.pool20()
    used, src = D.used_months_r19()
    assert len(D.D19.POOL) == 21 and len(pool) == 21 - len(used & set(D.D19.POOL)), (len(pool), src)
    assert src["r19_draw"] == 10 and src["r19_dry_run"] == 1 and src["r20_ruled_used"] == 2 and len(pool) == 8, src
    assert not set(pool) & set(json.loads((ROOT / "pipeline/r19/draw/DRAW19.json").read_text())["draw_months"])
    print("a: pool months", len(pool), "used sources", src)
    ex = D.EXCL20
    D.EXCL20 = base / "ex20.json"
    D.EXCL20.write_text(json.dumps({"months": {pool[0]: "test"}}))
    assert len(D.pool20()) == 9   # the scratch exclusion file names one month instead of the two ruled months
    D.EXCL20 = ex
    # (b) guards
    t = base / "g1"; t.mkdir()
    print("b: no --go:", refuse(lambda: run(t, argv=()))[:40])
    D.REGISTERED = base / "absent"
    print("b: no REGISTERED:", refuse(lambda: run(t, guards=True))[:70])
    for body, what in (("prereg_commit 1234", "short sha"), ("prereg_commit " + "0" * 40, "unknown commit")):
        (base / "reg").write_text(body + "\n")
        print(f"b: {what}:", refuse(lambda: D.registered_guard(base / "reg"))[:80])
    t = base / "g2"; t.mkdir()
    print("b: no pinned listing:", refuse(lambda: run(t, listing=False))[:60])
    assert not (t / "DRAW20.json").exists()
    t = base / "g3"; t.mkdir()
    setup(t)
    bad = lambda m: fake_list_month(m, {next(iter(D.D19.month_objects(m, fake_list_month(m)))): 7_000_000})  # noqa: E731
    print("b: listing differs:", refuse(lambda: run(t, lm=bad))[:70])
    assert not (t / "DRAW20.json").exists(), "nothing may be written before every guard passes"
    # (b2) a correct REGISTERED in a scratch clone (shared objects, no checkout): commit with the prereg + this draw20.py + params, then the guard passes,
    # a changed params file / a wrong tag refuse
    cl = base / "clone"
    subprocess.run(["git", "clone", "-q", "--shared", "-n", str(ROOT), str(cl)], check=True)
    g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false", *a], cwd=cl, check=True,  # noqa: E731
                                  capture_output=True, text=True).stdout.strip()
    g("read-tree", "HEAD")
    for rel in D.REGISTERED_FILES:                                                # the working-tree versions of every registered file
        (cl / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / rel, cl / rel)
    g("add", *D.REGISTERED_FILES)
    g("commit", "-q", "--allow-empty", "-m", "scratch prereg")
    sha = g("rev-parse", "HEAD")
    g("tag", "r20-prereg-test", sha)
    root0 = D.ROOT
    D.ROOT = cl
    (cl / "pipeline/r20/REGISTERED").write_text(f"prereg_commit {sha}\ntag r20-prereg-test\n")
    ok = D.registered_guard(cl / "pipeline/r20/REGISTERED")
    assert ok["prereg_commit"] == sha, ok
    print("b: correct REGISTERED passes:", sha[:12])
    (cl / "pipeline/r20/REGISTERED").write_text(f"prereg_commit {sha}\ntag HEAD~1\n")
    print("b: tag mismatch:", refuse(lambda: D.registered_guard(cl / "pipeline/r20/REGISTERED"))[:60])
    (cl / "pipeline/r20/REGISTERED").write_text(f"prereg_commit {sha}\n")
    for rel, edit in ((D.PARAMS_REL, lambda t: t.replace('"seed": 20', '"seed": 21')), ("pipeline/r20/FREEZE_MANIFEST.json", lambda t: t + " "),
                      ("pipeline/r20/draw/EXCLUDED_MONTHS_R20.json", lambda t: t.replace("2025-03", "2025-04")), ("pipeline/r20/draw/LISTING20.json", lambda t: t + " "),
                      (D.PREREG_REL, lambda t: t + "\nchanged")):
        keep = (cl / rel).read_text()
        (cl / rel).write_text(edit(keep))
        msg = refuse(lambda: D.registered_guard(cl / "pipeline/r20/REGISTERED"))
        assert "differs from its version in the registered commit" in msg, (rel, msg)
        print(f"b: {rel.split('/')[-1]} changed after registration: refused")
        (cl / rel).write_text(keep)
    # a commit WITHOUT the prereg (review D1: built in the clone, HEAD of the kit now holds the prereg)
    g("rm", "-q", "--cached", D.PREREG_REL)
    g("commit", "-q", "--allow-empty", "-m", "no prereg")
    nop = g("rev-parse", "HEAD")
    (cl / "pipeline/r20/REGISTERED_NOP").write_text(f"prereg_commit {nop}\n")
    msg = refuse(lambda: D.registered_guard(cl / "pipeline/r20/REGISTERED_NOP"))
    assert "absent from the registered commit" in msg, msg
    print("b: commit without the prereg file:", msg[:70])
    # main(guards=True) end to end in the clone (review D9): REGISTERED -> the scratch prereg commit, freeze check stubbed, scratch outputs
    g("reset", "-q", "--soft", sha)
    D.ROOT = root0                                                               # the pinned draw inputs are read from the kit tree
    rg0, fg0 = D.registered_guard, D.freeze_guard

    def rg_in_clone(path=None):                                                  # the REGISTERED check runs against the scratch clone's git history
        D.ROOT = cl
        try:
            return rg0(cl / "pipeline/r20/REGISTERED")
        finally:
            D.ROOT = root0
    D.registered_guard = rg_in_clone
    D.freeze_guard = lambda: "FREEZE_MANIFEST MATCH (stub)"
    tg = base / "guarded"; tg.mkdir()
    setup(tg)
    sys.argv = ["draw20.py", "--go"]
    D.main(fake_list_month, guards=True)
    rg = json.loads((tg / "DRAW20.json").read_text())
    assert rg["registered"]["prereg_commit"] == sha and rg["freeze_check"].startswith("FREEZE_MANIFEST MATCH") and (tg / "draw20.json").exists()
    print("b: main(guards=True) with a correct REGISTERED: draw written, registered", sha[:12])
    D.freeze_guard = lambda: (_ for _ in ()).throw(SystemExit("draw20: refuses: freeze manifest check failed: stub"))
    tg2 = base / "guarded2"; tg2.mkdir()
    setup(tg2)
    print("b: main(guards=True) with a failing freeze check:", refuse(lambda: D.main(fake_list_month, guards=True))[:60])
    assert not (tg2 / "DRAW20.json").exists()
    D.freeze_guard, D.registered_guard = fg0, rg0
    D.ROOT = root0
    shutil.rmtree(cl)
    # (c) outputs
    t = base / "c"; t.mkdir()
    run(t)
    d = json.loads((t / "draw20.json").read_text())
    rec = json.loads((t / "DRAW20.json").read_text())
    w = d["windows"]
    assert d["n"] == len(w) == 124 and sum(x["stratum"] == "slow" for x in w) == 84
    assert [x["i"] for x in w] == list(range(124)) and all(x["seed"] == x["i"] % 5 for x in w)
    b = [x for x in w if x["browser"]]
    assert d["n_browser"] == 37 and sum(x["stratum"] == "slow" for x in b) == 27 and sum(x["stratum"] == "normal" for x in b) == 10
    assert len(rec["order"]) == 8 and len(set(rec["order"])) == 8 and set(rec["order"]) <= set(pool) and rec["draw_months"] == rec["order"]
    dm = rec["draw_months"]                                       # quotas: 84 slow = 11,11,11,11,10,10,10,10; 40 normal = 5 each; browser 27 slow = 4,4,4,3,..
    assert [rec["months"][m]["slow"] for m in dm] == [11] * 4 + [10] * 4 and all(rec["months"][m]["normal"] == 5 for m in dm)
    for k, m in enumerate(dm):                                   # browser = the first windows of each stratum of the month in hash order
        for st, q in (("slow", 4 if k < 3 else 3), ("normal", 2 if k < 2 else 1)):
            mw = sorted((x for x in w if x["month"] == m and x["stratum"] == st), key=lambda x: (x["set"].endswith("x"), x["pos"]))
            assert [x["browser"] for x in mw] == [True] * q + [False] * (len(mw) - q), (m, st)
    assert rec["natural_slow_share_counts"]["classified"] == 8 * 200
    assert hashlib.sha256((t / "draw20_windows.npz").read_bytes()).hexdigest() == d["npz_sha256"] == (t / "draw20_windows.sha256").read_text().split()[0]
    assert hashlib.sha256((t / "draw20.json").read_bytes()).hexdigest() == (t / "draw20.json.sha256").read_text().split()[0]
    z = np.load(t / "draw20_windows.npz")
    assert z["cap"].shape == (124, 240) and list(z["names"]) == [x["name"] for x in w]
    print("c: outputs ok; natural slow share", round(rec["natural_slow_share"], 3))
    # (d) restart and single draw
    first = files(t)
    (t / "draw20.json").unlink()
    run(t)
    again = files(t)
    assert {k: v for k, v in again.items() if k != "DRAW20.json"} == {k: v for k, v in first.items() if k != "DRAW20.json"}, "restart differs"
    assert len(json.loads((t / "DRAW20.json").read_text())["restarts"]) == 1
    print("d: restart byte-identical; second run:", refuse(lambda: run(t))[:50])
    # (e) shortfall: one draw month with few slow windows
    t = base / "e"; t.mkdir()
    setup(t)
    order = D.month_order(P)
    SHARES[order[1]] = 0.01
    run(t)
    rec = json.loads((t / "DRAW20.json").read_text())
    assert rec["shortfall"] and json.loads((t / "draw20.json").read_text())["n"] == 124
    print("e: shortfall pass 1 entries:", len(rec["shortfall"]))
    t = base / "e2"; t.mkdir()
    for m in order[:8]:
        SHARES[m] = 0.02
    run(t)
    rec = json.loads((t / "DRAW20.json").read_text())
    assert any(s.get("extension") for s in rec["shortfall"]), rec["shortfall"]
    print("e: shortfall pass 2 used:", sum(bool(s.get("extension")) for s in rec["shortfall"]), "extension entries")
    t = base / "e3"; t.mkdir()                                                   # still short after both passes: refusal, no draw20.json (review D9)
    for m in order[:8]:
        SHARES[m] = 0.0
    EXT_SHARE[0] = 0.0
    print("e: still short after the shortfall rule:", refuse(lambda: run(t))[:70])
    assert not (t / "draw20.json").exists() and json.loads((t / "DRAW20.json").read_text())["shortfall"]
    EXT_SHARE[0] = 0.5
    SHARES.clear()
    # (f) reserve rule: with no reserve (registered n_reserve 0) a failed month exits; with 2 reserves (scratch: the ruled months readmitted) it substitutes
    t = base / "f0"; t.mkdir()
    FAIL.add(order[0])
    print("f: no reserve, failed month:", refuse(lambda: run(t))[:60])
    assert not (t / "draw20.json").exists()
    D.EXCL20 = base / "none.json"
    D.EXCL20.write_text(json.dumps({"months": {}}))
    P["n_reserve"] = 2
    order = D.month_order(P)
    FAIL.clear(); FAIL.add(order[0])
    t = base / "f"; t.mkdir()
    run(t)
    rec = json.loads((t / "DRAW20.json").read_text())
    assert rec["substitutions"][0]["substituted"] == order[0] and rec["substitutions"][0]["by"] == order[8]
    t = base / "f2"; t.mkdir()
    FAIL.update(order[1:3])
    print("f: reserves exhausted:", refuse(lambda: run(t))[:60])
    assert not (t / "draw20.json").exists()
    FAIL.clear()
    P["n_reserve"] = 0
    D.EXCL20 = ex
    shutil.rmtree(base)
    print("TEST_DRAW20_OK")


if __name__ == "__main__":
    os.environ.setdefault("R19_STREAM_TMP", tempfile.mkdtemp(prefix="t20s_"))
    main()
