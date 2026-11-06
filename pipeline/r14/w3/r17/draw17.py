"""R17 §5 confirmation draw (pipeline/r17/R17_PREREG.md, main 9d5265d0: §5, G9, G10, G11). Committed BEFORE any draw; RUNS ONLY
AFTER A WINNER IS FROZEN.

Source: W3's Option A never-read months (r16/CONF_SOURCES16.md a3fa477c, R16-V verified), the 10 with complete first weeks:
    2022-05 2022-08 2022-10 2022-12 2023-04 2023-06 2024-02 2024-03 2024-09 2024-11
Procedure (SEED = 17, fixed here):
 1. Month order = random.Random(SEED).shuffle(sorted(MONTHS)); written to r17/draw/DRAW17.json BEFORE anything is downloaded.
 2. Every month contributes its first week (days 01..07, the unit of every earlier draw), streamed with the locked PREREG4 trace
    rule (puffer4.session_windows4 via the puffer6 stream path). Exactly like puffer6.build (windows6_dev14 etc.), each month keeps
    the first KEEP_M = 6000 windows of the week in hash order (puffer._order_key), a fixed pseudo-random subsample. All 7 days must
    have data (all 10 months were checked complete from bucket metadata), else the draw stops.
 3. Classification from trace METADATA ONLY (G9): strict-slow = draw14.is_slow(capacity trace) (m8 < 1500 kbps or median < 6000
    kbps over the first 100 s; the rule of W1's realdash14/lists/screen_primary_meta.json), loaded from git origin/main
    pipeline/r14/w4/draw14.py and checked against HASHES14.json (426a8a1d...). No ABR is run, nothing else is read.
 4. Disjointness (G11): every Option A month is outside the used-month list of CONF_SOURCES16 (USED_MONTHS, asserted), so by date no
    recording can be in train6, train15x, SEL, D300, conf, confirm14b, holdout14b, holdout500, stageB14, stageB500, reserve_fresh,
    calib300, smoke20, rp13/rp9, dev14/dev14x, windows4_dev/test or the R16 screen lists. Verified again by recording like dev4
    (W1's index-only lists resolved through their parent npz and asserted excluded: d1, index_lists_check):
    recording = window name before '#'; the set of recordings of every windows*.npz on the dev box, every list JSON in
    cand15/devweek14/browser14 lists, r16/conf_union_recordings.json, W1's realdash14/lists/*.json (git origin/claude/r14-w1) and
    any list given with --also FILE (the R17 Step 0 list) is excluded; then one window per recording (first in month order, hash
    order). The script asserts zero overlap of Tier G / Tier S with that set and with each other.
 5. Order: eligible strict-slow windows and eligible other windows are each put in Random(SEED) shuffled order (after sorting by
    (month order, hash position)).
    Tier G FIRST (G10): the first G/2 strict-slow + the first G/2 other windows, G = --tier-g (default 500; W1's POWER RULE may
    raise it before freeze, cap 1000).
    Tier S pool: the remaining strict-slow windows in that shuffled order. Tier S = the first N_S of the pool, N_S = min(2000,
    max(1000, N_req of the frozen winner)), fixed by the freeze (--n-s), recording-disjoint from Tier G by construction.
 6. SHORTFALL (G9): if the first weeks give fewer than N_S strict-slow windows for the pool, the months are extended in the drawn
    order to their full months (days 08..end, never-read; the same KEEP_M hash-order rule per extension), until the pool holds N_S.
    If still short, N_S = what is available; below 1000 -> NO confirmation (exit 3, reported as a deviation).
 7. Outputs (r17/draw/): DRAW17.json (order, per-month counts, exclusion size, sha256s), tierG.json, tierS.json, tierS_pool.json
    (lists in the cand15/lists format: i, set, pos, name, stratum, seed = pos % 5) and *_windows.npz (set, pos, names, cap, rtt) with
    *_windows.sha256 for runner mode. Lists are committed before any confirmation session runs.
--check prints only the exclusion-set size and the used-month assertion (no download, no order, no draw).
Guards: refuses unless --go AND pipeline/r14/w3/r17/FROZEN exists (written only when the coordinator reports the freeze), and
refuses if r17/draw/DRAW17.json already exists (single draw). Nothing in this file reads an outcome.
  python3 -I pipeline/r14/w3/r17/draw17.py --go --n-s N_S [--tier-g 500] [--also STEP0_LIST.json]   (R15_MAIN=/home/user/fc-abr)"""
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

SEED = 17
MONTHS = ["2022-05", "2022-08", "2022-10", "2022-12", "2023-04", "2023-06", "2024-02", "2024-03", "2024-09", "2024-11"]
USED_MONTHS = (["2021-07", "2021-08", "2021-09", "2021-10", "2021-11", "2021-12", "2022-01", "2022-02", "2022-03", "2022-04", "2022-06",
                "2022-07", "2022-09", "2022-11", "2023-01", "2023-02", "2023-03", "2023-05", "2023-08", "2023-10", "2023-11", "2023-12",
                "2024-01", "2024-04", "2024-05", "2024-06", "2024-07", "2024-08"])               # CONF_SOURCES16.md "Already used"
KEEP_M = 6000
NS_MAX, NS_MIN = 2000, 1000
HERE = Path(__file__).resolve().parent
W3 = HERE.parent
ROOT = W3.parents[2]
OUT = HERE / "draw"
MAIN = os.environ.get("R15_MAIN", "/home/user/fc-abr")
ID0 = 300000                  # window id i = ID0 + month_index * 100000 + extension * 10000 + hash position (< KEEP_M)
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
    spec = importlib.util.spec_from_file_location("draw14_r17", p)
    mod = importlib.util.module_from_spec(spec)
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
    print("[draw17 d1] index-only W1 lists:", json.dumps(rep), flush=True)
    return rep


def days_of(month: str, ext: bool) -> list[str]:
    y, m = map(int, month.split("-"))
    ks = range(7, calendar.monthrange(y, m)[1]) if ext else range(7)
    d0 = dt.date(y, m, 1)
    return [f"{d0 + dt.timedelta(days=k):%Y-%m-%d}T11_{d0 + dt.timedelta(days=k + 1):%Y-%m-%d}T11" for k in ks]


def stream(days: list[str]) -> tuple[list, int]:
    """First KEEP_M windows (name, cap, rtt) of these days in hash order (locked PREREG4 rule, puffer6.build's heap), + windows seen."""
    sys.path[:0] = [MAIN + "/pipeline"]
    from puffer import _order_key, chunks_of_day
    from puffer4 import BUCKET, CACHE, _stream_rows, session_windows4
    tmp = CACHE / "_stream17"
    tmp.mkdir(parents=True, exist_ok=True)
    heap, total = [], 0
    for day in days:
        ts, ta = tmp / "sent", tmp / "acked"
        ch = chunks_of_day(_stream_rows(f"{BUCKET}/{day}/video_sent_{day}.csv", ts), _stream_rows(f"{BUCKET}/{day}/video_acked_{day}.csv", ta))
        if not ch:
            raise RuntimeError(f"{day}: no chunks")
        for sid, c in ch.items():
            for nm, cap, rtt, _filled in session_windows4(sid, c):
                total += 1
                item = (tuple(-ord(x) for x in _order_key(nm)), nm, cap.astype(np.float32), rtt.astype(np.float32))
                if len(heap) < KEEP_M:
                    heapq.heappush(heap, item)
                elif item[0] > heap[0][0]:
                    heapq.heapreplace(heap, item)
        del ch
        for p in (ts, ta):
            p.unlink(missing_ok=True)
        print(f"[draw17] {day}: {total} windows seen, keeping {len(heap)}", flush=True)
    return [it[1:] for it in sorted(heap, key=lambda it: _order_key(it[1]))], total


def arg(k, d=None):
    return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d


def main():
    assert not set(MONTHS) & set(USED_MONTHS), "an Option A month is a used month"
    also = [sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == "--also"]
    if "--check" in sys.argv:
        ex, src = exclude_recordings(also)
        print(json.dumps({"excluded_recordings_n": len(ex), "sources": len(src), "months_disjoint_from_used": True}))
        return
    if "--go" not in sys.argv or not (HERE / "FROZEN").is_file() or arg("--n-s") is None:
        raise SystemExit("draw17: refuses (needs --go, --n-s and r17/FROZEN, written only after the coordinator reports a frozen winner)")
    n_s, n_g = int(arg("--n-s")), int(arg("--tier-g", "500"))
    assert NS_MIN <= n_s <= NS_MAX and 500 <= n_g <= 1000 and n_g % 2 == 0, (n_s, n_g)
    OUT.mkdir(exist_ok=True)
    if (OUT / "DRAW17.json").exists():
        raise SystemExit("draw17: DRAW17.json exists: single draw only")
    order = sorted(MONTHS)
    random.Random(SEED).shuffle(order)
    rec = {"seed": SEED, "order": order, "n_s_requested": n_s, "tier_g": n_g, "keep_per_month": KEEP_M,
           "utc_order_written": dt.datetime.now(dt.timezone.utc).isoformat(), "months": [], "deviations": []}
    (OUT / "DRAW17.json").write_text(json.dumps(rec, indent=1) + "\n")           # the order exists before any download
    is_slow, d14 = is_slow_fn()
    rec["draw14_sha256"] = d14
    excl, src = exclude_recordings(also)
    rec["excluded_recordings_n"], rec["exclusion_sources"] = len(excl), src
    slow, other, seen = [], [], set()

    def take(mi, month, ext):
        items, total = stream(days_of(month, ext))
        n_slow = n_other = dropped = 0
        for pos, (nm, cap, rtt) in enumerate(items):
            r = rec_of(nm)
            if r in excl or r in seen:
                dropped += 1
                continue
            seen.add(r)
            w = {"i": ID0 + mi * 100000 + ext * 10000 + pos, "set": f"r17_{month}" + ("x" if ext else ""), "pos": pos, "name": nm,
                 "seed": pos % 5, "_cap": cap, "_rtt": rtt}
            if is_slow(cap):
                slow.append(w)
                n_slow += 1
            else:
                other.append(w)
                n_other += 1
        rec["months"].append({"month": month, "extension": bool(ext), "windows_seen": total, "kept": len(items), "slow": n_slow,
                              "other": n_other, "dropped_recording": dropped})
        (OUT / "DRAW17.json").write_text(json.dumps(rec, indent=1) + "\n")
    for mi, month in enumerate(order):
        take(mi, month, 0)
    for mi, month in enumerate(order):                                             # SHORTFALL rule (G9)
        if len(slow) - n_g // 2 >= n_s:
            break
        take(mi, month, 1)
    if len(other) < n_g // 2 or len(slow) < n_g // 2:
        raise SystemExit("draw17: Tier G cannot be filled")
    for lst in (slow, other):
        random.Random(SEED).shuffle(lst)
    g = [dict(w, stratum="slow") for w in slow[:n_g // 2]] + [dict(w, stratum="normal") for w in other[:n_g // 2]]
    pool = [dict(w, stratum="slow") for w in slow[n_g // 2:]]
    if len(pool) < n_s:
        rec["deviations"].append(f"SHORTFALL: {len(pool)} strict-slow available < N_S {n_s}; N_S = {len(pool)}")
        n_s = len(pool)
    rec["n_s"] = n_s
    rg_, rp_ = {rec_of(w["name"]) for w in g}, {rec_of(w["name"]) for w in pool}
    assert len(rg_) == len(g) and len(rp_) == len(pool) and not rg_ & rp_ and not (rg_ | rp_) & excl, "disjointness check failed"
    rec["disjointness"] = {"tierG_vs_excluded": 0, "pool_vs_excluded": 0, "tierG_vs_pool": 0}

    def save(name, ws):
        np.savez(OUT / f"{name}_windows.npz", set=np.array([w["set"] for w in ws]), pos=np.array([w["pos"] for w in ws]),
                 names=np.array([w["name"] for w in ws]), cap=np.array([w["_cap"] for w in ws], dtype=np.float64),
                 rtt=np.array([w["_rtt"] for w in ws], dtype=np.float64))
        sha = hashlib.sha256((OUT / f"{name}_windows.npz").read_bytes()).hexdigest()
        meta = [{k: v for k, v in w.items() if not k.startswith("_")} for w in ws]
        (OUT / f"{name}.json").write_text(json.dumps({"source": f"R17 draw (draw17.py, seed {SEED})", "windows": meta}, indent=0) + "\n")
        (OUT / f"{name}_windows.sha256").write_text(f"{sha}  {name}_windows.npz\n")
        return {"n": len(ws), "npz_sha256": sha}
    rec["tierG"] = save("tierG", g)
    rec["tierS_pool"] = save("tierS_pool", pool)
    rec["tierS"] = save("tierS", pool[:n_s])
    (OUT / "DRAW17.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps({k: v for k, v in rec.items() if k != "exclusion_sources"}, indent=1))
    if n_s < NS_MIN:
        print(f"draw17: N_S = {n_s} < {NS_MIN}: NO confirmation (G9)")
        sys.exit(3)


if __name__ == "__main__":
    main()
