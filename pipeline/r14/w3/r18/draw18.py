"""R18 §3 confirmation draw (pipeline/r18/R18_PREREG.md, coordinator freeze commit FREEZE_COMMIT). A parameterised copy of r17/draw17.py
(R17 G9-G11 helpers unchanged: draw14.is_slow sha-checked vs HASHES14, puffer6 stream path, recording exclusion incl. d1).
Committed BEFORE any draw; refuses without --go AND pipeline/r14/w3/r18/FROZEN (written by the coordinator only); single draw.

Pool: the 10 complete Option A months (CONF_SOURCES16.md a3fa477c) 2022-05 2022-08 2022-10 2022-12 2023-04 2023-06 2024-02 2024-03 2024-09 2024-11.
Procedure (SEED = 18):
 1. Seeded month order = random.Random(SEED).shuffle(sorted(MONTHS)) (used for the shortfall rule and for reporting); written to
    r18/draw/DRAW18.json BEFORE anything is downloaded.
 2. Every month: its first week (days 01..07) streamed with the locked PREREG4 trace rule (puffer4.session_windows4 via the puffer6 stream
    path), keeping the first KEEP_M = 20000 windows of the week in hash order (puffer._order_key; puffer6.build's heap rule); every window of
    the week is classified on the fly so the week's full slow count is known.  slow = draw14.is_slow(capacity) (trace metadata only).
 3. Eligible = window whose recording is in no used/protected list (R17 G11 list set + d1 index lists + --also, e.g. the R17 Step 0 list;
    asserted month-level too: no Option A month is a used month).
 4. Per month, draw14.enrich_select rule (DECISIONS 2026-11-04 02:35Z): the first PER_SLOW = 200 eligible slow and the first PER_NORMAL = 200
    eligible normal windows in hash order (computed by draw14.enrich_select itself on the eligible prefix's slow flags, n = 400).
    SHORTFALL (§3): a month whose first week has fewer than 200 eligible slow windows gives all of them (+ its 200 normal); the missing slow
    windows are taken, in the seeded month order, from the months' first weeks as the NEXT slow windows in hash order after their own
    200 (pass 1, within the kept 20,000), then (if still short) pass 2 walks the seeded order again over the months' full-month extensions
    (days 08..end, same rule: the first still-needed slow windows in hash order of those days); the short month's own days 08..end are
    included in pass 2.  Realised per-month counts are recorded.  Still short after pass 2: exit; DRAW18.json (the month order) remains,
    no draw18.json / npz / sha256 is written.
 5. One tier of N = 4000 windows (2000 slow + 2000 normal).  Analysis order: the selected windows sorted by (seeded month order, hash
    position), then random.Random(f"{SEED}:enrich").shuffle (draw14's rule, so strata and months mix across slices); window id i = position
    in that order (0..N-1); the sort key is (seeded month order, extension flag, hash position): first-week windows of a month precede its
    "x" (days 08..end) windows.  Recordings are not de-duplicated (as SEL/CONF/reserve_fresh: the analysis is recording-clustered).
 6. Asserts: N == 4000, 2000 per stratum, (set, pos) unique, no recording of the draw in the exclusion set.
 7. Outputs (r18/draw/): DRAW18.json (seed, order, per-month counts incl. full-week slow counts, shortfall log, exclusion sources, sha256s),
    draw18.json (cand15/lists format: i, set, pos, name, stratum, seed = i % 5, month) and draw18_windows.npz (set, pos, names, cap, rtt;
    float64 [N, 240]) with draw18_windows.sha256 (runner-mode loader format; set = "r18_YYYY-MM", "r18_YYYY-MMx" for a full-month extension).
    draw18.json = {source, n, npz_sha256, windows}.  DRAW18.json also carries natural_slow_share = slow / classified over the kept 20,000
    windows of the ten first weeks (classified on the fly while streaming; sum over months), with its counts.
 8. Restart rule (one draw only): DRAW18.json is written before any download.  If the process dies before draw18.json exists, the SAME command
    is re-run: it must reproduce the identical month order, reuses the written DRAW18.json (derived fields are recomputed; "restarts" log
    appended) and continues.  Once draw18.json exists a re-run refuses.  Asserts r17/draw/DRAW17.json is absent (R17 drew nothing).
--check: only the exclusion-set size + d1 report (no download, no order, no draw).
  python3 -I pipeline/r14/w3/r18/draw18.py --go [--also STEP0_LIST.json]      (R15_MAIN=/home/user/fc-abr)"""
import calendar
import datetime as dt
import hashlib
import heapq
import importlib.util
import json
import os
import random
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

SEED = 18
MONTHS = ["2022-05", "2022-08", "2022-10", "2022-12", "2023-04", "2023-06", "2024-02", "2024-03", "2024-09", "2024-11"]
USED_MONTHS = (["2021-07", "2021-08", "2021-09", "2021-10", "2021-11", "2021-12", "2022-01", "2022-02", "2022-03", "2022-04", "2022-06",
                "2022-07", "2022-09", "2022-11", "2023-01", "2023-02", "2023-03", "2023-05", "2023-08", "2023-10", "2023-11", "2023-12",
                "2024-01", "2024-04", "2024-05", "2024-06", "2024-07", "2024-08"])               # CONF_SOURCES16.md "Already used"
PER_SLOW, PER_NORMAL = 200, 200
N_TOTAL = 4000
KEEP_M = 20000
HERE = Path(__file__).resolve().parent
W3 = HERE.parent
ROOT = W3.parents[2]
OUT = HERE / "draw"
DRAW17 = W3 / "r17" / "draw" / "DRAW17.json"          # R17 drew nothing: must stay absent
MAIN = os.environ.get("R15_MAIN", "/home/user/fc-abr")
NAME_RE = re.compile(r"puffer/[A-Za-z0-9+/=]+(?:#[0-9.]+)?")
rec_of = lambda n: str(n).split("#")[0]  # noqa: E731


def git(*a) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, check=True).stdout


def is_slow_fn():
    """draw14.is_slow from origin/main, sha256 checked against HASHES14.json (the registered strict-slow rule, G9)."""
    src = git("show", "origin/main:pipeline/r14/w4/draw14.py")
    want = json.loads(git("show", "origin/main:pipeline/r14/w4/HASHES14.json"))["draw14.py"]
    got = hashlib.sha256(src.encode()).hexdigest()
    if got != want:
        raise SystemExit(f"draw14.py sha256 {got} != HASHES14 {want}")
    p = OUT / "draw14_from_git.py"
    p.write_text(src)
    spec = importlib.util.spec_from_file_location("draw14_r18", p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["draw14_r18"] = mod
    spec.loader.exec_module(mod)
    return mod.is_slow, got


def exclude_recordings(also: list[str]) -> tuple[set[str], dict]:
    out: set[str] = set()
    src: dict[str, int] = {}

    def add(tag, names):
        s = {rec_of(n) for n in names}
        src[tag] = len(s)
        out.update(s)
    for f in sorted((Path(MAIN) / "datasets" / "puffer").glob("windows*.npz")):
        add(f.name, np.load(f)["names"])
    for d in (W3 / "cand15" / "lists", W3 / "devweek14" / "lists", W3 / "browser14" / "lists"):
        for f in sorted(d.glob("*.json")):
            add(f"{d.parent.name}/{f.name}", NAME_RE.findall(f.read_text()))
    u = W3 / "r16" / "conf_union_recordings.json"
    add(u.name, json.loads(u.read_text())["recordings"])
    git("fetch", "-q", "origin", "claude/r14-w1")
    idx_only = []
    for f in git("ls-tree", "--name-only", "origin/claude/r14-w1", "realdash14/lists/").split():
        if f.endswith(".json"):
            txt = git("show", f"origin/claude/r14-w1:{f}")
            names = NAME_RE.findall(txt)
            add("w1:" + f, names)
            if not names:
                idx_only.append((f, json.loads(txt)))
    d1 = index_lists_check(idx_only, out, src)                       # R16-V2 d1 (CHECKS2 §R17-5)
    for f in also:
        add("also:" + f, NAME_RE.findall(Path(f).read_text()))
    src["_d1_index_lists"] = d1
    return out, src


def _pairs(x):
    """[set, pos] pairs anywhere in a JSON value."""
    if isinstance(x, list) and len(x) == 2 and isinstance(x[0], str) and isinstance(x[1], int):
        return [(x[0], x[1])]
    if isinstance(x, list):
        return [p for y in x for p in _pairs(y)]
    if isinstance(x, dict):
        return [p for y in x.values() for p in _pairs(y)]
    return []


def _ints(x):
    if isinstance(x, list) and x and all(isinstance(v, int) for v in x):
        return list(x)
    if isinstance(x, dict):
        return [v for y in x.values() for v in _ints(y)]
    return []


PARENT = {"rp13": "windows6_rp13.npz", "rp9": "windows6_rp9.npz", "dev4": "windows4_dev.npz"}


def index_lists_check(idx_only, excl, src) -> dict:
    """d1 (R16-V2, CHECKS2 §R17-5): W1's index-only list files (no window names) resolved through their parent windows*.npz.
    Conventions (W1's realdash14 lists): a file named *_rp13 / *_rp9 / *_dev4 holds plain positions of that parent (dev4 = windows4_dev);
    any other index file holds W1 global ids (rp13 = pos, rp9 = 100000 + pos, dev4 = 200000 + pos; checked: calib300_halfB / screen200 /
    screen_primary groups are subsets of their per-parent lists); [set, pos] pairs in metadata files and parity40 'positions' (week rp13)
    are resolved directly.  Asserted: every parent is an exclusion source and every resolved window's recording is excluded."""
    P = Path(MAIN) / "datasets" / "puffer"
    names, rep = {}, {}

    def nm(parent, pos):
        f = PARENT[parent]
        assert f in src, f"d1: parent {f} is not an exclusion source"
        if f not in names:
            names[f] = np.load(P / f)["names"]
        assert 0 <= pos < len(names[f]), f"d1: position {pos} outside {f}"
        return str(names[f][pos])
    for f, j in idx_only:
        stem = f.rsplit("/", 1)[1]
        lab = next((k for k in PARENT if stem.endswith(f"_{k}.json")), None)
        win = []
        if isinstance(j, list) and lab:
            win = [(lab, i) for i in j]
        elif isinstance(j, list) or stem.endswith("_groups.json"):
            win = [("rp13", i) if i < 100000 else ("rp9", i - 100000) if i < 200000 else ("dev4", i - 200000) for i in _ints(j)]
        else:
            win = [(a, b) for a, b in _pairs(j) if a in PARENT]
            if isinstance(j, dict) and "positions" in j and "rp13" in str(j.get("week", "")):
                win += [("rp13", i) for i in j["positions"]]
        if not win:
            rep[stem] = "metadata (no window reference)"
            continue
        bad = [w for w in set(win) if rec_of(nm(*w)) not in excl]
        assert not bad, f"d1: {stem}: {len(bad)} windows resolve outside the exclusion set"
        rep[stem] = {"windows": len(set(win)), "parents": sorted({PARENT[a] for a, _ in win}), "all_excluded": True}
    print("[draw18 d1] index-only W1 lists:", json.dumps(rep), flush=True)
    return rep


def days_of(month: str, ext: bool) -> list[str]:
    y, m = map(int, month.split("-"))
    ks = range(7, calendar.monthrange(y, m)[1]) if ext else range(7)
    d0 = dt.date(y, m, 1)
    return [f"{d0 + dt.timedelta(days=k):%Y-%m-%d}T11_{d0 + dt.timedelta(days=k + 1):%Y-%m-%d}T11" for k in ks]


def stream(days, is_slow, excl):
    """First KEEP_M windows (name, cap, rtt) of these days in hash order (puffer6 heap) + (windows seen, eligible slow, eligible normal,
    slow among the KEPT windows) over ALL windows of the days (each classified on the fly)."""
    sys.path[:0] = [MAIN + "/pipeline"]
    from puffer import _order_key, chunks_of_day
    from puffer4 import BUCKET, CACHE, _stream_rows, session_windows4
    tmp = CACHE / "_stream18"
    tmp.mkdir(parents=True, exist_ok=True)
    heap, total, es, en = [], 0, 0, 0
    for day in days:
        ts, ta = tmp / "sent", tmp / "acked"
        ch = chunks_of_day(_stream_rows(f"{BUCKET}/{day}/video_sent_{day}.csv", ts), _stream_rows(f"{BUCKET}/{day}/video_acked_{day}.csv", ta))
        if not ch:
            raise SystemExit(f"draw18: {day}: no chunks (incomplete month)")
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
        print(f"[draw18] {day}: {total} windows seen, keeping {len(heap)}", flush=True)
    kept = sorted(heap, key=lambda it: _order_key(it[1]))
    return [it[1:4] for it in kept], (total, es, en, sum(it[4] for it in kept))


def main():
    assert not set(MONTHS) & set(USED_MONTHS), "an Option A month is a used month"
    assert not DRAW17.exists(), f"{DRAW17} exists: R17 drew nothing, the R18 pool assumption is void"
    also = [sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == "--also"]
    if "--check" in sys.argv:
        ex, src = exclude_recordings(also)
        print(json.dumps({"excluded_recordings_n": len(ex), "sources": len(src), "months_disjoint_from_used": True}))
        return
    if "--go" not in sys.argv or not (HERE / "FROZEN").is_file():
        raise SystemExit("draw18: refuses (needs --go and r18/FROZEN, written only by the coordinator after the R18 freeze)")
    OUT.mkdir(exist_ok=True)
    if (OUT / "draw18.json").exists():
        raise SystemExit("draw18: draw18.json exists: single draw only")
    order = sorted(MONTHS)
    random.Random(SEED).shuffle(order)
    if (OUT / "DRAW18.json").exists():                                           # restart of a draw that died before draw18.json (§3)
        old = json.loads((OUT / "DRAW18.json").read_text())
        assert old["seed"] == SEED and old["order"] == order, "draw18: restart: DRAW18.json month order != the seeded order"
        rec = {k: old[k] for k in ("seed", "order", "per_month", "n_total", "keep_per_month", "utc_order_written")}
        rec.update(months={}, shortfall=[], restarts=old.get("restarts", []) + [dt.datetime.now(dt.timezone.utc).isoformat()])
        print(f"[draw18] RESTART {len(rec['restarts'])}: DRAW18.json reused, month order identical", flush=True)
    else:
        rec = {"seed": SEED, "order": order, "per_month": [PER_SLOW, PER_NORMAL], "n_total": N_TOTAL, "keep_per_month": KEEP_M,
               "utc_order_written": dt.datetime.now(dt.timezone.utc).isoformat(), "months": {}, "shortfall": []}
    (OUT / "DRAW18.json").write_text(json.dumps(rec, indent=1) + "\n")           # the order exists before any download
    is_slow, d14 = is_slow_fn()
    import draw14_r18 as D14                                                      # loaded by is_slow_fn (sha-checked)
    rec["draw14_sha256"] = d14
    excl, src = exclude_recordings(also)
    rec["excluded_recordings_n"], rec["exclusion_sources"] = len(excl), src
    weeks, sel = {}, []

    def eligible(month, ext):
        items, (total, es, en, ks) = stream(days_of(month, ext), is_slow, excl)
        el = [(pos, nm, cap, rtt, is_slow(cap)) for pos, (nm, cap, rtt) in enumerate(items) if rec_of(nm) not in excl]
        return el, {"windows_seen": total, "eligible_slow_all": es, "eligible_normal_all": en, "kept": len(items), "kept_slow": ks}

    def take(month, ext, el, k_slow, k_norm, skip_slow=0):
        slow = [w for w in el if w[4]][skip_slow:skip_slow + k_slow]
        norm = [w for w in el if not w[4]][:k_norm]
        s = "r18_" + month + ("x" if ext else "")
        return [{"set": s, "pos": p, "name": nm, "stratum": "slow" if f else "normal", "month": month, "_cap": c, "_rtt": r}
                for p, nm, c, r, f in slow + norm]
    short = 0
    for month in order:
        el, info = eligible(month, 0)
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
        (OUT / "DRAW18.json").write_text(json.dumps(rec, indent=1) + "\n")
    for ext in (0, 1):                                                           # SHORTFALL (§3): seeded month order, first weeks then full months
        for month in order:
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
        raise SystemExit(f"draw18: {short} slow windows missing after the full shortfall rule (reported; DRAW18.json, the month order, remains; "
                         "no draw18.json / npz / sha256 is written)")
    sel.sort(key=lambda w: (order.index(w["month"]), w["set"].endswith("x"), w["pos"]))
    random.Random(f"{SEED}:enrich").shuffle(sel)
    for i, w in enumerate(sel):
        w["i"], w["seed"] = i, i % 5
    n_s = sum(w["stratum"] == "slow" for w in sel)
    assert len(sel) == N_TOTAL and n_s == N_TOTAL // 2, (len(sel), n_s)
    assert len({(w["set"], w["pos"]) for w in sel}) == len(sel)
    assert not {rec_of(w["name"]) for w in sel} & excl, "disjointness check failed"
    kept_n = sum(rec["months"][m]["kept"] for m in order)                         # first weeks only (the "x" entries are extensions)
    kept_s = sum(rec["months"][m]["kept_slow"] for m in order)
    rec["natural_slow_share"] = kept_s / kept_n
    rec["natural_slow_share_counts"] = {"slow": kept_s, "classified": kept_n, "scope": "kept KEEP_M windows of the ten first weeks"}
    rec["disjointness"] = {"draw_vs_excluded_recordings": 0, "recordings_in_draw": len({rec_of(w["name"]) for w in sel})}
    np.savez(OUT / "draw18_windows.npz", set=np.array([w["set"] for w in sel]), pos=np.array([w["pos"] for w in sel]),
             names=np.array([w["name"] for w in sel]), cap=np.array([w["_cap"] for w in sel], dtype=np.float64),
             rtt=np.array([w["_rtt"] for w in sel], dtype=np.float64))
    sha = hashlib.sha256((OUT / "draw18_windows.npz").read_bytes()).hexdigest()
    meta = [{k: w[k] for k in ("i", "set", "pos", "name", "stratum", "seed", "month")} for w in sel]
    rec["draw18"] = {"n": len(sel), "slow": n_s, "npz_sha256": sha}
    (OUT / "draw18_windows.sha256").write_text(f"{sha}  draw18_windows.npz\n")
    (OUT / "DRAW18.json").write_text(json.dumps(rec, indent=1) + "\n")           # complete record first, draw18.json last (its existence = done)
    (OUT / "draw18.json").write_text(json.dumps({"source": f"R18 draw (draw18.py, seed {SEED})", "n": len(sel), "npz_sha256": sha,
                                                 "windows": meta}, indent=0) + "\n")
    print(json.dumps({k: v for k, v in rec.items() if k != "exclusion_sources"}, indent=1))


if __name__ == "__main__":
    main()
