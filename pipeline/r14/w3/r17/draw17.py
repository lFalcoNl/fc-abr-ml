"""R17 §5 confirmation draw (pipeline/r17/R17_PREREG.md, main 9d5265d0). Committed BEFORE any draw; RUNS ONLY AFTER A WINNER IS FROZEN.

Source: W3's Option A never-read months (r16/CONF_SOURCES16.md a3fa477c, R16-V verified), the 10 with complete first weeks:
    2022-05 2022-08 2022-10 2022-12 2023-04 2023-06 2024-02 2024-03 2024-09 2024-11
Procedure (seed SEED = 17, fixed here):
 1. Month order = random.Random(SEED).shuffle(sorted(MONTHS)); written to r17/DRAW17.json BEFORE anything is downloaded.
 2. Take months in that order; each month contributes its first week (days 01..07, the unit of every earlier draw), streamed with the
    locked PREREG4 trace rule (puffer4.session_windows4 via the puffer6 stream path) and, exactly like puffer6.build, keeps the
    first KEEP_M = 20000 windows of the week in hash order (puffer._order_key). Every day of the week must have data, else the month
    is skipped (recorded).
 3. Each window is classified from trace METADATA ONLY: strict-slow = recal15.calpool.w4b(capacity trace) (R16's strict-slow rule:
    8-s mean < 1500 kbps or median < 6000 kbps over the first 100 s; it reproduces W1's 392 dev4 strict-slow windows). No ABR is run.
 4. Recordings (window name before '#') that appear in ANY used or protected list are dropped (EXCLUDE below; checked like dev4).
    One window per recording (the first in hash order).
 5. Tier G FIRST: 500 windows, seeded (Random(SEED + 1)) stratified random sample of the eligible draw, 250 strict-slow + 250 not
    strict-slow (the R15 browser looks' 50/50 strata), distinct recordings.
 6. Tier S pool: every other eligible strict-slow window, recording-disjoint from Tier G, in hash order. Months are added in the
    drawn order until the pool holds >= POOL_MIN = 2000 (the R17 cap). At freeze, Tier S = the first N_S of the pool,
    N_S = min(2000, max(1000, N_req of the frozen winner)) (R17 §5) — chosen by the freeze, not by this script.
 7. Outputs (all under r17/draw/): DRAW17.json (order, months used, counts, sha256s), tierG.json, tierS_pool.json (lists in the
    cand15/lists format: i, set, pos, name, stratum, seed = pos % 5) and tierG/tierS_pool window npz (set, pos, names, cap, rtt) for
    runner mode, plus their *_windows.sha256. Lists are committed before any confirmation session runs.
--check prints only the exclusion-set size (no download, no draw). Guards: refuses unless --go is given AND pipeline/r14/w3/r17/FROZEN exists (written only when the coordinator reports the freeze),
and refuses if r17/draw/DRAW17.json already exists (single draw). Nothing in this file reads an outcome.
  python3 -I pipeline/r14/w3/r17/draw17.py --go          (W3 dev box; R15_MAIN = /home/user/fc-abr for the puffer modules)"""
import datetime as dt
import hashlib
import json
import os
import random
import sys
from pathlib import Path

import numpy as np

SEED = 17
MONTHS = ["2022-05", "2022-08", "2022-10", "2022-12", "2023-04", "2023-06", "2024-02", "2024-03", "2024-09", "2024-11"]
POOL_MIN = 2000
KEEP_M = 20000                         # per month, first in hash order (puffer6.build's heap rule)
G_SLOW, G_NORM = 250, 250
HERE = Path(__file__).resolve().parent
W3 = HERE.parent
OUT = HERE / "draw"
ID0 = 300000                           # window ids i = ID0 + month_index * 100000 + pos, pos < KEEP_M  (disjoint from SEL/calib/w1scr/dev4 ids)


def exclude_recordings() -> set[str]:
    """Recordings of every used or protected list available on the dev box (names only; recording = name before '#')."""
    rec = lambda n: str(n).split("#")[0]  # noqa: E731
    out: set[str] = set()
    P = Path(os.environ.get("R15_MAIN", "/home/user/fc-abr")) / "datasets" / "puffer"
    for f in sorted(P.glob("windows*.npz")):                       # train6, rp13, rp9, dev14, dev14x, windows4 dev/test ...
        out |= {rec(n) for n in np.load(f)["names"]}
    for d in (W3 / "cand15" / "lists", W3 / "devweek14" / "lists", W3 / "browser14" / "lists"):
        for f in sorted(d.glob("*.json")):
            try:
                j = json.loads(f.read_text())
            except Exception:
                continue
            s = json.dumps(j)
            out |= {rec(t) for t in __import__("re").findall(r"puffer/[A-Za-z0-9+/=]+(?:#[0-9.]+)?", s)}
    u = W3 / "r16" / "conf_union_recordings.json"
    if u.is_file():
        out |= set(json.loads(u.read_text())["recordings"])
    return out


def week_days(month: str) -> list[str]:
    d0 = dt.date.fromisoformat(month + "-01")
    return [f"{d0 + dt.timedelta(days=k):%Y-%m-%d}T11_{d0 + dt.timedelta(days=k + 1):%Y-%m-%d}T11" for k in range(7)]


def stream_week(month: str):
    """The first KEEP_M windows (name, cap, rtt) of the month's first week in hash order (locked PREREG4 rule, puffer6 heap)."""
    import heapq
    sys.path[:0] = [os.environ.get("R15_MAIN", "/home/user/fc-abr") + "/pipeline"]
    from puffer import _order_key, chunks_of_day
    from puffer4 import BUCKET, CACHE, _stream_rows, session_windows4
    tmp = CACHE / "_stream17"
    tmp.mkdir(parents=True, exist_ok=True)
    heap = []
    for day in week_days(month):
        ts, ta = tmp / "sent", tmp / "acked"
        ch = chunks_of_day(_stream_rows(f"{BUCKET}/{day}/video_sent_{day}.csv", ts), _stream_rows(f"{BUCKET}/{day}/video_acked_{day}.csv", ta))
        if not ch:
            raise RuntimeError(f"{day}: empty day")
        for sid, c in ch.items():
            for nm, cap, rtt, _filled in session_windows4(sid, c):
                item = (tuple(-ord(x) for x in _order_key(nm)), nm, cap.astype(np.float32), rtt.astype(np.float32))
                if len(heap) < KEEP_M:
                    heapq.heappush(heap, item)
                elif item[0] > heap[0][0]:
                    heapq.heapreplace(heap, item)
        del ch
        for p in (ts, ta):
            p.unlink(missing_ok=True)
    return [it[1:] for it in sorted(heap, key=lambda it: _order_key(it[1]))]


def main():
    if "--check" in sys.argv:                      # no download, no order: only the exclusion set size (pre-draw sanity check)
        print(json.dumps({"excluded_recordings_n": len(exclude_recordings())}))
        return
    if "--go" not in sys.argv or not (HERE / "FROZEN").is_file():
        raise SystemExit("draw17: refuses (needs --go and r17/FROZEN, written only after the coordinator reports a frozen winner)")
    OUT.mkdir(exist_ok=True)
    if (OUT / "DRAW17.json").exists():
        raise SystemExit("draw17: DRAW17.json exists: single draw only")
    sys.path.insert(0, str(W3 / "recal15"))
    from calpool import w4b
    order = sorted(MONTHS)
    random.Random(SEED).shuffle(order)
    rec = {"seed": SEED, "months": MONTHS, "order": order, "utc_order_written": dt.datetime.now(dt.timezone.utc).isoformat(), "used": [],
           "skipped": [], "rule": __doc__.split("Procedure")[1].split("Guards")[0]}
    (OUT / "DRAW17.json").write_text(json.dumps(rec, indent=1) + "\n")          # the order exists before any download
    excl = exclude_recordings()
    rec["excluded_recordings_n"] = len(excl)
    slow, norm, seen_rec = [], [], set()
    for mi, month in enumerate(order):
        try:
            items = stream_week(month)
        except RuntimeError as e:
            rec["skipped"].append({"month": month, "why": str(e)})
            continue
        n0 = len(items)
        for pos, (nm, cap, rtt) in enumerate(items):
            r = nm.split("#")[0]
            if r in excl or r in seen_rec:
                continue
            seen_rec.add(r)
            w = {"i": ID0 + mi * 100000 + pos, "set": f"r17_{month}", "pos": pos, "name": nm, "seed": pos % 5, "_cap": cap, "_rtt": rtt}
            (slow if w4b(cap[:100]) else norm).append(w)
        rec["used"].append({"month": month, "windows_seen": n0, "eligible_slow_cum": len(slow), "eligible_norm_cum": len(norm)})
        (OUT / "DRAW17.json").write_text(json.dumps(rec, indent=1) + "\n")
        if len(slow) >= POOL_MIN + G_SLOW and len(norm) >= G_NORM:
            break
    if len(slow) < POOL_MIN + G_SLOW or len(norm) < G_NORM:
        raise SystemExit(f"draw17: not enough eligible windows over all 10 months ({len(slow)} slow, {len(norm)} normal)")
    rg = random.Random(SEED + 1)
    g = [dict(w, stratum="slow") for w in rg.sample(slow, G_SLOW)] + [dict(w, stratum="normal") for w in rg.sample(norm, G_NORM)]
    g_ids = {w["i"] for w in g}
    pool = [dict(w, stratum="slow") for w in slow if w["i"] not in g_ids]          # recording-disjoint by construction (one per rec)
    rg_, rp_ = {w["name"].split("#")[0] for w in g}, {w["name"].split("#")[0] for w in pool}
    assert len(rg_) == len(g) and len(rp_) == len(pool) and not (rg_ & rp_) and not ((rg_ | rp_) & excl), "disjointness check failed"
    rec["disjointness"] = {"vs_used_protected": 0, "tierG_vs_pool": 0, "excluded_recordings_n": len(excl)}

    def save(name, ws):
        meta = [{k: v for k, v in w.items() if not k.startswith("_")} for w in ws]
        np.savez(OUT / f"{name}_windows.npz", set=np.array([w["set"] for w in ws]), pos=np.array([w["pos"] for w in ws]),
                 names=np.array([w["name"] for w in ws]), cap=np.array([w["_cap"] for w in ws], dtype=np.float64),
                 rtt=np.array([w["_rtt"] for w in ws], dtype=np.float64))
        sha = hashlib.sha256((OUT / f"{name}_windows.npz").read_bytes()).hexdigest()
        (OUT / f"{name}.json").write_text(json.dumps({"source": f"R17 draw (draw17.py, seed {SEED})", "windows": meta}, indent=0) + "\n")
        (OUT / f"{name}_windows.sha256").write_text(f"{sha}  {name}_windows.npz\n")
        return sha
    rec["tierG"] = {"n": len(g), "slow": G_SLOW, "normal": G_NORM, "npz_sha256": save("tierG", g)}
    rec["tierS_pool"] = {"n": len(pool), "npz_sha256": save("tierS_pool", pool), "note": "Tier S = first N_S of this pool (hash order), N_S fixed at freeze"}
    (OUT / "DRAW17.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps({k: v for k, v in rec.items() if k != "rule"}, indent=1))


if __name__ == "__main__":
    main()
