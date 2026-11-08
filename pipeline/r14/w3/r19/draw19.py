"""R19 §4 confirmation draw (pipeline/r19/R19_PREREG.md v2, coordinator freeze commit FREEZE_COMMIT). A parameterised copy of
pipeline/r14/w3/r18/draw18.py (helpers unchanged: draw14.is_slow sha-checked vs HASHES14, puffer6 stream path, recording exclusion incl. d1).
Committed BEFORE any draw; refuses without --go AND pipeline/r14/w3/r19/FROZEN (written by the coordinator only) AND a pinned
LISTING19.json that still matches the live bucket listing; single draw.

Pool: POOL = the 21 complete Puffer months 2025-01 .. 2026-10 without 2025-12 (FRESH_DATA.md; 2025-12 has header-only days 26..30).
Procedure (SEED = 19):
 1. order = random.Random(SEED).sample(sorted(POOL), 12): the first N_MONTHS = 10 are the draw months, the last 2 are reserves.  Written to
    r19/draw/DRAW19.json BEFORE anything is downloaded.  A reserve replaces a draw month (same position) ONLY if that month's first week has
    a hard stream failure (a day with no chunks) before any window of the month is selected; each substitution is logged in
    rec["substitutions"].  No other substitution.  Reserves exhausted -> exit (DRAW19.json remains, no draw19.json).
 2. Every draw month: first week (days 01..07) streamed with the locked PREREG4 trace rule (puffer6 hash order), first KEEP_M = 20000 windows
    kept; every window of the week classified on the fly by draw14.is_slow (trace metadata only).
 3. Eligible = recording not in the R18 draw (sha-pinned copy of draw18.json in the kit; the ONLY recording exclusion).  Disjointness from every earlier
    round is by MONTH: no pool month is a used month, a R18 month or 2023-09, min(POOL) > 2024-12 (pool_asserts).  No sealed or protected list is read
    (B1), nothing is read from R15_MAIN or another branch (M3): puffer.py, puffer4.py, draw14.py and draw18.json are in the kit tree and sha256-pinned
    (PINS, checked at --go and --check).  EXCLUDED_MONTHS.json (M7 dry-run months) is asserted disjoint from the seed-19 order.
 4. Per month: the first PER_SLOW = 300 eligible slow and first PER_NORMAL = 300 eligible normal windows in hash order (cross-checked against
    draw14.enrich_select, n = 600).  SHORTFALL as R18: pass 1 = next slow windows after their own 300 within the kept 20,000 (seeded order),
    pass 2 = full-month extensions (days 08..end, sets r19_YYYY-MMx), the short month's own days 08..end included.  Still short -> exit.
 5. One tier of N = 6000 (3000 slow + 3000 normal).  Analysis order: sort by (month position, extension flag, hash position), then
    random.Random("19:enrich").shuffle; list id i = position, seed = i % 5.
 6. Outputs (r19/draw/): DRAW19.json, draw19.json {source, n, npz_sha256, windows}, draw19_windows.npz, draw19_windows.sha256.
 7. Restart rule (one draw only): as R18.  DRAW19.json is written first; if the process dies before draw19.json exists, the SAME command is
    re-run: it must reproduce the identical 12-month order (asserted), reuses DRAW19.json (restarts log appended).  draw19.json exists -> refuse.
 8. --check-listing (no FROZEN needed; reads bucket LISTINGS only, never an object's content): lists each pool month's objects through the
    storage JSON API metadata endpoint (fields name,size,updated), asserts every day of every pool month has video_sent and video_acked
    with size > MIN_BYTES, and writes LISTING19.json (or, if it exists, compares and never overwrites).  --go compares the live listing
    with the pinned file and refuses on any difference.
--check: only the exclusion-set size + d1 report (no download, no order, no draw).
  python3 -I pipeline/r14/w3/r19/draw19.py --check-listing                     # listing only
  python3 -I pipeline/r14/w3/r19/draw19.py --go"""
import calendar
import datetime as dt
import hashlib
import heapq
import importlib.util
import json
import os
import random
import re
import ssl
import sys
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np

SEED = 19
POOL = [f"{y}-{m:02d}" for y in (2025, 2026) for m in range(1, 13) if f"{y}-{m:02d}" <= "2026-10" and f"{y}-{m:02d}" != "2025-12"]
R18_MONTHS = ["2022-05", "2022-08", "2022-10", "2022-12", "2023-04", "2023-06", "2024-02", "2024-03", "2024-09", "2024-11"]
N_MONTHS, N_RESERVE = 10, 2
USED_MONTHS = (["2021-07", "2021-08", "2021-09", "2021-10", "2021-11", "2021-12", "2022-01", "2022-02", "2022-03", "2022-04", "2022-06",
                "2022-07", "2022-09", "2022-11", "2023-01", "2023-02", "2023-03", "2023-05", "2023-08", "2023-10", "2023-11", "2023-12",
                "2024-01", "2024-04", "2024-05", "2024-06", "2024-07", "2024-08"]               # CONF_SOURCES16.md "Already used"
               + R18_MONTHS + ["2023-09"])                                       # + the R18 draw months and the undocumented 2023-09
PER_SLOW, PER_NORMAL = 300, 300
N_TOTAL = 6000
KEEP_M = 20000
HERE = Path(__file__).resolve().parent
W3 = HERE.parent
ROOT = W3.parents[2]
OUT = HERE / "draw"
R18_DRAW = W3 / "r18" / "draw" / "draw18.json"           # the R18 draw (sha-pinned copy in the kit): its recordings are the only recording exclusion
PINS = {                                                  # M3: sha256 of every file the draw reads (all in the kit tree)
    "pipeline/puffer.py": "7325875fc138f6717e19d60540facdfdd0496f142aa29dd6caabf619a79ce6cc",
    "pipeline/puffer4.py": "dae19b7804cf5bead96fc5432e825f85af10f07b08dc6d157045f52eb548eee5",
    "pipeline/r14/w4/draw14.py": "426a8a1df21c260634e7dec31c64d3c3ece4a075e62a5c86083e3c50ae490fd2",
    "pipeline/r14/w3/r18/draw/draw18.json": "3539befe64f5bbe5236bc8738f7c2f2b35d31ddcc9b5563bc40cec5b43a8ac7d",
}
BUCKET_API = "https://storage.googleapis.com/storage/v1/b/puffer-data-release/o"
MIN_BYTES = 1_000_000                                       # a day file under this is header-only / defective (header-only = 76 B)
NAME_RE = re.compile(r"puffer/[A-Za-z0-9+/=]+(?:#[0-9.]+)?")
rec_of = lambda n: str(n).split("#")[0]  # noqa: E731


def is_slow_fn():
    """draw14.is_slow from the kit tree (pipeline/r14/w4/draw14.py), sha256 pinned in PINS and equal to HASHES14.json (the registered strict-slow rule, G9)."""
    got = pins_check()["pipeline/r14/w4/draw14.py"]
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("draw14_r19", ROOT / "pipeline/r14/w4/draw14.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["draw14_r19"] = mod
    spec.loader.exec_module(mod)
    return mod.is_slow, got


def pins_check() -> dict:
    """M3 / B1 (DECISIONS 2026-11-08 14:20): everything the draw reads is IN the kit tree and sha256-pinned; nothing is read from R15_MAIN,
    from another branch, or from any list of the earlier rounds.  Refuses on any difference."""
    got = {}
    for rel, want in PINS.items():
        f = ROOT / rel
        if not f.is_file():
            raise SystemExit(f"draw19: pinned file {rel} is absent from the kit tree")
        got[rel] = hashlib.sha256(f.read_bytes()).hexdigest()
        if got[rel] != want:
            raise SystemExit(f"draw19: {rel} sha256 {got[rel]} != pinned {want}")
    hashes = json.loads((ROOT / "pipeline/r14/w4/HASHES14.json").read_text())
    if hashes["draw14.py"] != PINS["pipeline/r14/w4/draw14.py"]:
        raise SystemExit("draw19: HASHES14.json draw14.py sha != the pinned draw14.py sha")
    return got


def excluded_months() -> dict:
    """EXCLUDED_MONTHS.json: pool months used by a dry run (FRESH_DATA.md section 8); they must lie in the pool and outside the seed-19 order."""
    f = HERE / "EXCLUDED_MONTHS.json"
    ex = json.loads(f.read_text())["months"] if f.is_file() else {}
    assert set(ex) <= set(POOL), f"excluded months outside the pool: {sorted(set(ex) - set(POOL))}"
    return ex


def exclude_recordings(also=None) -> tuple[set[str], dict]:
    """The ONLY recording exclusion: the recordings of the R18 draw (sha-pinned copy of draw18.json in the kit).  Month-disjointness
    (pool_asserts) carries the rest; no sealed or protected list is read (B1)."""
    assert not also, "draw19: --also is removed (B1): no further list is read"
    pins_check()
    if not R18_DRAW.is_file():
        raise SystemExit(f"draw19: {R18_DRAW} is absent: the R18 draw must be in the exclusion set")
    names = {rec_of(n) for n in NAME_RE.findall(R18_DRAW.read_text())}
    return names, {"r18:draw18.json": len(names)}


def days_of(month: str, ext: bool) -> list[str]:
    y, m = map(int, month.split("-"))
    ks = range(7, calendar.monthrange(y, m)[1]) if ext else range(7)
    d0 = dt.date(y, m, 1)
    return [f"{d0 + dt.timedelta(days=k):%Y-%m-%d}T11_{d0 + dt.timedelta(days=k + 1):%Y-%m-%d}T11" for k in ks]


class NoChunks(Exception):
    """A day of a month has no chunks (header-only / empty file): the month's stream is unusable (reserve rule, §4 step 1)."""


def stream(days, is_slow, excl):
    """First KEEP_M windows (name, cap, rtt) of these days in hash order (puffer6 heap) + (windows seen, eligible slow, eligible normal,
    slow among the KEPT windows) over ALL windows of the days (each classified on the fly)."""
    pins_check()
    sys.dont_write_bytecode = True
    sys.path[:0] = [str(ROOT / "pipeline")]                                       # M3: puffer.py / puffer4.py of the kit tree, sha-pinned
    from puffer import _order_key, chunks_of_day
    from puffer4 import BUCKET, CACHE, _stream_rows, session_windows4
    tmp = Path(os.environ.get("R19_STREAM_TMP") or (CACHE / "_stream19"))
    tmp.mkdir(parents=True, exist_ok=True)
    heap, total, es, en = [], 0, 0, 0
    for day in days:
        ts, ta = tmp / "sent", tmp / "acked"
        ch = chunks_of_day(_stream_rows(f"{BUCKET}/{day}/video_sent_{day}.csv", ts), _stream_rows(f"{BUCKET}/{day}/video_acked_{day}.csv", ta))
        if not ch:
            raise NoChunks(f"draw19: {day}: no chunks (incomplete month)")
        for sid, c in ch.items():
            for nm, cap, rtt, _filled in session_windows4(sid, c):
                total += 1
                sl = bool(is_slow(cap))                                      # classified on the fly (trace metadata only)
                if rec_of(nm) not in excl:
                    if sl:
                        es += 1
                    else:
                        en += 1
                item = (tuple(-ord(x) for x in _order_key(nm)), nm, cap.astype(np.float32), rtt.astype(np.float32), sl)
                if len(heap) < KEEP_M:
                    heapq.heappush(heap, item)
                elif item[0] > heap[0][0]:
                    heapq.heapreplace(heap, item)
        del ch
        for p in (ts, ta):
            p.unlink(missing_ok=True)
        print(f"[draw19] {day}: {total} windows seen, keeping {len(heap)}", flush=True)
    kept = sorted(heap, key=lambda it: _order_key(it[1]))
    return [it[1:4] for it in kept], (total, es, en, sum(it[4] for it in kept))




# ---------------------------------------------------------------------------------------------------------------------------------
# Listing check (metadata only): the storage JSON API LISTING endpoint, fields name,size,updated.  Never `alt=media`, never an object read.
def listing_url(month: str, token: str | None = None) -> str:
    q = {"prefix": f"{month}-", "maxResults": "1000", "fields": "nextPageToken,items(name,size,updated)"}
    if token:
        q["pageToken"] = token
    url = BUCKET_API + "?" + urllib.parse.urlencode(q)
    assert "alt=media" not in url and url.startswith("https://storage.googleapis.com/storage/v1/b/puffer-data-release/o?"), url
    return url


def fetch_month_listing(month: str) -> list[dict]:
    """All listing items (name, size, updated) whose name starts with the month's date prefix.  Honours SSL_CERT_FILE / R19_CA_BUNDLE."""
    cafile = os.environ.get("R19_CA_BUNDLE") or os.environ.get("SSL_CERT_FILE")
    ctx = ssl.create_default_context(cafile=cafile) if cafile else ssl.create_default_context()
    items, token = [], None
    while True:
        with urllib.request.urlopen(listing_url(month, token), context=ctx, timeout=120) as r:
            d = json.load(r)
        items += d.get("items", [])
        token = d.get("nextPageToken")
        if not token:
            return items


DAY_OBJ = re.compile(r"^(\d{4}-\d{2}-\d{2})T11_(\d{4}-\d{2}-\d{2})T11/(video_sent|video_acked)_\1T11_\2T11\.csv$")


def month_objects(month: str, items: list[dict]) -> dict:
    """{object name: {size, updated}} of the video_sent / video_acked day files of the month; asserts every day of the month has both
    files with size > MIN_BYTES (a complete month, first week and days 08..end alike)."""
    y, m = map(int, month.split("-"))
    ndays = calendar.monthrange(y, m)[1]
    out = {}
    for it in items:
        mm = DAY_OBJ.match(it["name"])
        if mm and mm.group(1).startswith(month + "-"):
            out[it["name"]] = {"size": int(it["size"]), "updated": it["updated"]}
    for k in range(ndays):
        d0 = dt.date(y, m, 1) + dt.timedelta(days=k)
        day = f"{d0:%Y-%m-%d}T11_{d0 + dt.timedelta(days=1):%Y-%m-%d}T11"
        for kind in ("video_sent", "video_acked"):
            name = f"{day}/{kind}_{day}.csv"
            if name not in out or out[name]["size"] <= MIN_BYTES:
                raise SystemExit(f"draw19 listing: {month}: {name} missing or <= {MIN_BYTES} bytes ({out.get(name)})")
    return out


def build_listing(list_month=fetch_month_listing) -> dict:
    objs = {}
    for month in sorted(POOL):
        objs.update(month_objects(month, list_month(month)))
    return {"bucket": "puffer-data-release", "pool": sorted(POOL), "min_bytes": MIN_BYTES, "n_objects": len(objs), "objects": objs}


def listing_bytes(lst: dict) -> bytes:
    return (json.dumps(lst, indent=0, sort_keys=True) + "\n").encode()


def check_listing(list_month=fetch_month_listing, path: Path | None = None) -> str:
    """Write LISTING19.json if absent (print its sha256); if present compare and never overwrite.  Returns 'WRITTEN' / 'MATCH'; exits on DIFFER."""
    path = path or (HERE / "LISTING19.json")
    fresh = listing_bytes(build_listing(list_month))
    if not path.exists():
        path.write_bytes(fresh)
        print(f"[draw19] LISTING19.json written: sha256 {hashlib.sha256(fresh).hexdigest()}  n_objects {json.loads(fresh)['n_objects']}", flush=True)
        return "WRITTEN"
    if path.read_bytes() != fresh:
        pin, live = json.loads(path.read_text())["objects"], json.loads(fresh)["objects"]
        diff = sorted(k for k in set(pin) | set(live) if pin.get(k) != live.get(k))
        raise SystemExit(f"draw19 listing: live listing differs from the pinned {path.name} in {len(diff)} objects, e.g. {diff[:3]}")
    print(f"[draw19] listing MATCHES the pinned {path.name}: sha256 {hashlib.sha256(fresh).hexdigest()}", flush=True)
    return "MATCH"


def pool_asserts():
    assert len(POOL) == 21 and len(set(POOL)) == 21, POOL
    assert min(POOL) > "2024-12", "a pool month is not after the 2022-2024 draw universe"
    assert not set(POOL) & set(USED_MONTHS), "a pool month is a used month, an R18 month or 2023-09"


def month_order() -> list[str]:
    return random.Random(SEED).sample(sorted(POOL), N_MONTHS + N_RESERVE)


def main(list_month=fetch_month_listing):
    pool_asserts()
    if "--also" in sys.argv:
        raise SystemExit("draw19: --also is removed (B1/M3): the only recording exclusion is the pinned draw18.json")
    xm = excluded_months()                                                        # M7: months used by a dry run
    assert not set(xm) & set(month_order()), f"an excluded month is in the seed-19 order: {sorted(set(xm) & set(month_order()))}"
    if "--check-listing" in sys.argv:                                             # listings only, no FROZEN needed
        check_listing(list_month)
        return
    if "--check" in sys.argv:
        ex, src = exclude_recordings()
        print(json.dumps({"excluded_recordings_n": len(ex), "sources": src, "months_disjoint_from_used": True, "excluded_months": sorted(xm),
                          "pins": pins_check()}))
        return
    if "--go" not in sys.argv or not (HERE / "FROZEN").is_file():
        raise SystemExit("draw19: refuses (needs --go and r19/FROZEN, written only by the coordinator after the R19 freeze)")
    if (OUT / "draw19.json").exists():
        raise SystemExit("draw19: draw19.json exists: single draw only")
    if not (HERE / "LISTING19.json").is_file():
        raise SystemExit("draw19: refuses: no pinned LISTING19.json (run --check-listing at the freeze)")
    pins_check()                                                                  # M3: every file the draw reads is sha-pinned, before anything is written
    check_listing(list_month)                                                     # live listing must equal the pinned one, before anything is written
    OUT.mkdir(exist_ok=True)                                                      # first write (minor 5): only after every guard has passed
    listing_sha = hashlib.sha256((HERE / "LISTING19.json").read_bytes()).hexdigest()
    order = month_order()
    if (OUT / "DRAW19.json").exists():                                           # restart of a draw that died before draw19.json (§4)
        old = json.loads((OUT / "DRAW19.json").read_text())
        assert old["seed"] == SEED and old["order"] == order, "draw19: restart: DRAW19.json month order != the seeded order"
        rec = {k: old[k] for k in ("seed", "order", "per_month", "n_total", "keep_per_month", "utc_order_written")}
        rec.update(months={}, shortfall=[], substitutions=[], restarts=old.get("restarts", []) + [dt.datetime.now(dt.timezone.utc).isoformat()])
        print(f"[draw19] RESTART {len(rec['restarts'])}: DRAW19.json reused, month order identical", flush=True)
    else:
        rec = {"seed": SEED, "order": order, "per_month": [PER_SLOW, PER_NORMAL], "n_total": N_TOTAL, "keep_per_month": KEEP_M,
               "utc_order_written": dt.datetime.now(dt.timezone.utc).isoformat(), "months": {}, "shortfall": [], "substitutions": []}
    rec["listing_sha256"] = listing_sha
    (OUT / "DRAW19.json").write_text(json.dumps(rec, indent=1) + "\n")           # the order exists before any download
    is_slow, d14 = is_slow_fn()
    D14 = sys.modules["draw14_r19"]                                               # loaded by is_slow_fn (sha-pinned tree file)
    rec["draw14_sha256"] = d14
    excl, src = exclude_recordings()
    rec["excluded_months"] = xm
    rec["pins"] = pins_check()
    rec["excluded_recordings_n"], rec["exclusion_sources"] = len(excl), src
    weeks, sel = {}, []
    draw_months, reserves = list(order[:N_MONTHS]), list(order[N_MONTHS:])

    def eligible(month, ext):
        items, (total, es, en, ks) = stream(days_of(month, ext), is_slow, excl)
        el = [(pos, nm, cap, rtt, is_slow(cap)) for pos, (nm, cap, rtt) in enumerate(items) if rec_of(nm) not in excl]
        return el, {"windows_seen": total, "eligible_slow_all": es, "eligible_normal_all": en, "kept": len(items), "kept_slow": ks}

    def take(month, ext, el, k_slow, k_norm, skip_slow=0):
        slow = [w for w in el if w[4]][skip_slow:skip_slow + k_slow]
        norm = [w for w in el if not w[4]][:k_norm]
        s = "r19_" + month + ("x" if ext else "")
        return [{"set": s, "pos": p, "name": nm, "stratum": "slow" if f else "normal", "month": month, "_cap": c, "_rtt": r}
                for p, nm, c, r, f in slow + norm]
    short, idx = 0, 0
    while idx < len(draw_months):
        month = draw_months[idx]
        try:
            el, info = eligible(month, 0)
        except NoChunks as e:                                                    # reserve rule: nothing of this month has been selected yet
            if not reserves:
                (OUT / "DRAW19.json").write_text(json.dumps(rec, indent=1) + "\n")
                raise SystemExit(f"draw19: {month}: {e}; no reserve month left (DRAW19.json, the month order, remains; no draw19.json)")
            rep = reserves.pop(0)
            rec["substitutions"].append({"substituted": month, "by": rep, "reason": str(e)})
            print(f"[draw19] SUBSTITUTION {month} -> {rep}: {e}", flush=True)
            draw_months[idx] = rep
            (OUT / "DRAW19.json").write_text(json.dumps(rec, indent=1) + "\n")
            continue
        weeks[month] = el
        ns = sum(w[4] for w in el)
        assert sum(not w[4] for w in el) >= PER_NORMAL, f"{month}: fewer than {PER_NORMAL} normal windows in the kept prefix"
        if ns >= PER_SLOW:                                                       # literal draw14.enrich_select on the eligible prefix
            es = D14.enrich_select([w[4] for w in el], PER_SLOW + PER_NORMAL, SEED)
            assert es["status"] == "ok" and not es["fallback"]
            got = take(month, 0, el, PER_SLOW, PER_NORMAL)
            assert sorted(el[x["hash_pos"]][0] for x in es["windows"]) == sorted(w["pos"] for w in got), "enrich_select mismatch"
        else:
            assert info["eligible_slow_all"] == ns or ns < PER_SLOW, month
            got = take(month, 0, el, ns, PER_NORMAL)
            short += PER_SLOW - ns
            rec["shortfall"].append({"month": month, "slow_available_first_week": info["eligible_slow_all"], "missing": PER_SLOW - ns})
        sel += got
        rec["months"][month] = dict(info, slow=sum(w["stratum"] == "slow" for w in got), normal=sum(w["stratum"] == "normal" for w in got))
        (OUT / "DRAW19.json").write_text(json.dumps(rec, indent=1) + "\n")
        idx += 1
    rec["draw_months"] = list(draw_months)
    for ext in (0, 1):                                                           # SHORTFALL (§4): seeded month order, first weeks then full months
        for month in draw_months:
            if short <= 0:
                break
            if ext == 0:
                el, used = weeks[month], rec["months"][month]["slow"]
                extra = take(month, 0, el, short, 0, skip_slow=used)
            else:
                el, info = eligible(month, 1)
                extra = take(month, 1, el, short, 0)
                rec["months"][month + "x"] = info
            sel += extra
            short -= len(extra)
            if extra:
                rec["shortfall"].append({"from": month, "extension": bool(ext), "slow_taken": len(extra)})
    if short > 0:
        raise SystemExit(f"draw19: {short} slow windows missing after the full shortfall rule (reported; DRAW19.json, the month order, remains; "
                         "no draw19.json / npz / sha256 is written)")
    sel.sort(key=lambda w: (draw_months.index(w["month"]), w["set"].endswith("x"), w["pos"]))
    random.Random(f"{SEED}:enrich").shuffle(sel)
    for i, w in enumerate(sel):
        w["i"], w["seed"] = i, i % 5
    n_s = sum(w["stratum"] == "slow" for w in sel)
    assert len(sel) == N_TOTAL and n_s == N_TOTAL // 2, (len(sel), n_s)
    assert len({(w["set"], w["pos"]) for w in sel}) == len(sel)
    assert not {rec_of(w["name"]) for w in sel} & excl, "disjointness check failed"
    kept_n = sum(rec["months"][m]["kept"] for m in draw_months)                   # first weeks only (the "x" entries are extensions)
    kept_s = sum(rec["months"][m]["kept_slow"] for m in draw_months)
    rec["natural_slow_share"] = kept_s / kept_n
    rec["natural_slow_share_counts"] = {"slow": kept_s, "classified": kept_n, "scope": "kept KEEP_M windows of the ten first weeks"}
    rec["disjointness"] = {"draw_vs_excluded_recordings": 0, "recordings_in_draw": len({rec_of(w["name"]) for w in sel})}
    np.savez(OUT / "draw19_windows.npz", set=np.array([w["set"] for w in sel]), pos=np.array([w["pos"] for w in sel]),
             names=np.array([w["name"] for w in sel]), cap=np.array([w["_cap"] for w in sel], dtype=np.float64),
             rtt=np.array([w["_rtt"] for w in sel], dtype=np.float64))
    sha = hashlib.sha256((OUT / "draw19_windows.npz").read_bytes()).hexdigest()
    meta = [{k: w[k] for k in ("i", "set", "pos", "name", "stratum", "seed", "month")} for w in sel]
    rec["draw19"] = {"n": len(sel), "slow": n_s, "npz_sha256": sha}
    (OUT / "draw19_windows.sha256").write_text(f"{sha}  draw19_windows.npz\n")
    (OUT / "DRAW19.json").write_text(json.dumps(rec, indent=1) + "\n")           # complete record first, draw19.json last (its existence = done)
    (OUT / "draw19.json").write_text(json.dumps({"source": f"R19 draw (draw19.py, seed {SEED})", "n": len(sel), "npz_sha256": sha,
                                                 "windows": meta}, indent=0) + "\n")
    print(json.dumps({k: v for k, v in rec.items() if k != "exclusion_sources"}, indent=1))


if __name__ == "__main__":
    main()
