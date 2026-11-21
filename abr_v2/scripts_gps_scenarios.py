#!/usr/bin/env python3
"""Ten real GPS scenarios, easy to hard, chosen by a rule fixed BEFORE any controller is scored.

Pool: only recordings that no model in this project has trained on: the 18 frozen held-out
recordings (eval_manifest.json, Norway 3G + Belgium 4G) and the 21 Irish 5G download sessions
(never in any training split). Every candidate is a non-overlapping 240 s window with GPS fixes on >= 90% of seconds;
in every mode except "static" the GPS track must cover >= 0.2 km (a moving scenario moves).

Difficulty uses the bandwidth series only (no controller, no QoE):
  dead     % of seconds below the lowest rung (0.2 Mb/s)
  collapse healthy-link collapses per minute (>= 2 Mb/s to < 0.5 Mb/s within 4 s)
  cv       coefficient of variation of the 1 s bandwidth
  low      -log(median Mb/s)
difficulty = mean of the four percentile ranks over the pool. The 10 picks sit at the
5, 15, ..., 95th difficulty percentiles; a pick whose (network, mode) is already taken moves to
the nearest unused one, so the ten cover different environments.

Usage (from abr_v2/): python scripts_gps_scenarios.py evidence/gps_scenarios/scenarios.json
"""
from __future__ import annotations

import csv
import io
import json
import math
import sys
import zipfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent / "datasets" / "real_traces"
WIN = 240
LOWEST = 200.0  # kbps
MIN_MOVE_KM = 0.2


def _haversine_km(a, b) -> float:
    (la1, lo1), (la2, lo2) = a, b
    p1, p2 = math.radians(la1), math.radians(la2)
    dp, dl = p2 - p1, math.radians(lo2 - lo1)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 12742.0 * math.asin(math.sqrt(min(1.0, h)))


def _per_second(rows):
    """rows of (t_s, lat, lon, kbps) -> 1 s series (kbps, lat, lon) by integer second."""
    out = {}
    for t, la, lo, k in rows:
        out.setdefault(int(t), []).append((la, lo, k))
    secs = sorted(out)
    if not secs:
        return []
    series = []
    for s in range(secs[0], secs[-1] + 1):
        v = out.get(s)
        if v:
            series.append((float(np.mean([x[2] for x in v])), v[-1][0], v[-1][1]))
        elif series:
            series.append((0.0, series[-1][1], series[-1][2]))
    return series


def _hsdpa_like(text: str):
    rows = []
    for line in text.splitlines():
        p = line.split()
        if len(p) < 6:
            continue
        t0, _ms, la, lo, nbytes, dt = p[:6]
        t = float(t0) / (1000.0 if float(t0) > 1e11 else 1.0)
        dt = float(dt)
        try:
            la, lo = float(la), float(lo)
        except ValueError:          # "NOFIX": no GPS fix this second
            la = lo = 0.0
        rows.append((t, la, lo, float(nbytes) * 8.0 / dt if dt > 0 else 0.0))
    return _per_second(rows)


def _ireland(text: str):
    """Same rules as real_traces._parse_5g_csv: first row of each second, idle rows (State I)
    dropped and split the session, short gaps held. Returns a list of 1 s pieces."""
    import datetime as dt
    from abr.data.real_traces import _MAX_HOLD_S
    per = {}
    for row in csv.DictReader(io.StringIO(text)):
        try:
            ts = dt.datetime.strptime(row["Timestamp"], "%Y.%m.%d_%H.%M.%S")
        except (KeyError, ValueError):
            continue
        if ts in per:
            continue
        try:
            per[ts] = None if row.get("State") == "I" else (
                float(row["DL_bitrate"]), float(row["Latitude"]), float(row["Longitude"]))
        except (KeyError, ValueError):
            per[ts] = None
    pieces, cur, last = [], [], None
    for ts in sorted(per):
        v = per[ts]
        gap = (ts - last).total_seconds() if last else 1.0
        if v is None or gap > _MAX_HOLD_S + 1:
            if cur:
                pieces.append(cur)
            cur, last = [], (None if v is None else ts)
            if v is None:
                continue
        elif gap > 1 and cur:
            cur.extend([cur[-1]] * int(gap - 1))
        cur.append(v)
        last = ts
    if cur:
        pieces.append(cur)
    return pieces


def recordings():
    man = json.loads((Path(__file__).resolve().parent / "evidence/data_v11/eval_manifest.json").read_text())
    held = {w["name"].split("#")[0] for w in man["eval_suite"]["windows"]}
    for name in sorted(held):
        if name.startswith("norway_3g/"):
            mode, rep = name.split("/")[1:]
            hits = list((ROOT / "norway_hsdpa_full").glob(f"{mode}.*/{rep}.log"))
            yield "3G Norway", mode, name, _hsdpa_like(hits[0].read_text())
    with zipfile.ZipFile(ROOT / "mobile_4g_lte" / "logs_all.zip") as z:
        for name in sorted(held):
            if name.startswith("belgium_4g/"):
                rep = name.split("/")[1]
                yield "4G Belgium", rep.split("_")[1], name, _hsdpa_like(z.read(f"{rep}.log").decode())
    with zipfile.ZipFile(ROOT / "ireland_5g" / "5G-production-dataset.zip") as z:
        for f in sorted(z.namelist()):
            if "/Download/" in f and f.endswith(".csv") and "__MACOSX" not in f:
                mode = "static" if "/Static/" in f else "driving"
                base = "ireland_5g/" + f.split("/")[-1][:-4]
                for i, piece in enumerate(_ireland(z.read(f).decode())):
                    yield "5G Ireland", mode, f"{base}_p{i}", piece


def window_stats(net, mode, rec, s):
    kb = np.array([x[0] for x in s])
    mb = kb / 1000.0
    coll = sum(1 for i in range(len(mb) - 4) if mb[i] >= 2.0 and mb[i + 1:i + 5].min() < 0.5)
    pts = [(x[1], x[2]) for x in s if abs(x[1]) > 1e-6 and abs(x[2]) > 1e-6]
    km = sum(_haversine_km(pts[i], pts[i + 1]) for i in range(len(pts) - 1)) if len(pts) > 1 else 0.0
    return {"network": net, "mode": mode, "recording": rec,
            "median_mbps": float(np.median(mb)), "mean_mbps": float(mb.mean()),
            "dead_pct": float(100.0 * (kb < LOWEST).mean()),
            "collapse_per_min": float(coll / (len(mb) / 60.0)),
            "cv": float(mb.std() / max(mb.mean(), 1e-9)),
            "gps_fix_pct": float(100.0 * len(pts) / len(s)), "gps_km": round(km, 2),
            "gps_start": pts[0] if pts else None}


def main() -> None:
    out = Path(sys.argv[1])
    cands = []
    for net, mode, rec, s in recordings():
        for w in range(len(s) // WIN):
            st = window_stats(net, mode, rec, s[w * WIN:(w + 1) * WIN])
            if st["gps_fix_pct"] < 90.0:
                continue
            if mode != "static" and st["gps_km"] < MIN_MOVE_KM:   # a moving scenario must move
                continue
            st["window"] = f"{rec}#{w}"
            st["start_s"] = w * WIN
            cands.append(st)
    n = len(cands)

    def pr(key, sign=1.0):
        v = np.array([sign * c[key] for c in cands])
        return v.argsort().argsort() / max(n - 1, 1)
    low = np.array([-math.log(max(c["median_mbps"], 1e-3)) for c in cands])
    score = (pr("dead_pct") + pr("collapse_per_min") + pr("cv") + low.argsort().argsort() / max(n - 1, 1)) / 4
    for c, d in zip(cands, score):
        c["difficulty"] = round(float(d), 4)
    cands.sort(key=lambda c: c["difficulty"])

    picks, used = [], set()
    for q in np.arange(0.05, 1.0, 0.10):
        target = q * (n - 1)
        order = sorted(range(n), key=lambda i: abs(i - target))
        for i in order:
            c = cands[i]
            if (c["network"], c["mode"]) not in used and c["window"] not in {p["window"] for p in picks}:
                picks.append(c)
                used.add((c["network"], c["mode"]))
                break
    picks.sort(key=lambda c: c["difficulty"])
    for k, p in enumerate(picks, 1):
        p["level"] = k
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"rule": __doc__, "pool_windows": n, "scenarios": picks,
                               "pool": cands}, indent=1))
    print(f"pool: {n} GPS windows")
    for p in picks:
        print(f"L{p['level']:2d} {p['network']:10s} {p['mode']:8s} diff={p['difficulty']:.2f} "
              f"median={p['median_mbps']:6.2f} dead={p['dead_pct']:5.1f}% collapse/min={p['collapse_per_min']:.2f} "
              f"cv={p['cv']:.2f} gps={p['gps_km']:.1f} km  {p['window']}")


if __name__ == "__main__":
    main()
