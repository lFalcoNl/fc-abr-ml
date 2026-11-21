#!/usr/bin/env python3
"""R14 week builder (DECISIONS 18:10Z): one pinned script that turns a drawn Puffer week + seed into the selected windows.

    python pipeline/r14/w4/build_week14.py --week 2023-12-01 --seed 14 --n 40 --replicate 250 --out DIR

--week and --seed are REQUIRED (no defaults, no discovery: the script touches exactly the 7 days START..START+6).
Streams each day's video_sent / video_acked CSV (puffer.chunks_of_day, puffer4.session_windows4, puffer4._stream_rows),
builds every 240 s window exactly as puffer6.build does, orders them by puffer._order_key (sha256 hash order),
classifies ALL of them with draw14.is_slow (first 100 s, trace only), runs draw14.enrich_select(flags, N, SEED,
replicate_each) unchanged, and writes ONLY the selected windows:
  DIR/sel14_<week>.npz   ids int32, names, cap f64 [M,240], rtt f64 [M,240], rtt_filled_s, hash_pos int64, stratum,
                         total_windows (M = N + replicate rows sorted by id; ids = enrich_select 'i')
  DIR/sel14_<week>.json  week, N, seed, replicate_each, status, counts, rule, draw14/script sha, npz_sha256, id map
  DIR/manifest14_<week>.json  sha256 of npz, json, this script, draw14.py, and every day file (size, sha256, md5 header)
Raw day CSVs are deleted right after each day. Output is byte-identical for the same week + seed (+ same inputs).
select_and_write(windows_iter, ...) is the pure core (iterator of (name, cap, rtt, filled) in hash order).
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import heapq
import json
import shutil
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "pipeline"))
sys.path.insert(0, str(HERE))
import draw14  # noqa: E402  (imported, never modified)
from puffer import BUCKET, _order_key, chunks_of_day  # noqa: E402
from puffer4 import _stream_rows, session_windows4  # noqa: E402

T = 240
MIN_FREE_GB = 2.0


def sha256_file(p) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def week_days(start: str) -> list[str]:
    d0 = dt.date.fromisoformat(start)
    return [f"{d0 + dt.timedelta(days=k):%Y-%m-%d}T11_{d0 + dt.timedelta(days=k + 1):%Y-%m-%d}T11" for k in range(7)]


def write_npz(path: Path, arrays: dict) -> None:
    """Deterministic .npz (fixed zip timestamps; np.savez would stamp the current time)."""
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zf:
        for k, a in arrays.items():
            zi = zipfile.ZipInfo(f"{k}.npy", date_time=(1980, 1, 1, 0, 0, 0))
            zi.compress_type, zi.external_attr = zipfile.ZIP_DEFLATED, 0o600 << 16
            with zf.open(zi, "w", force_zip64=True) as f:
                np.lib.format.write_array(f, np.asarray(a), allow_pickle=False)


def select_and_write(windows_iter, week: str, n: int, seed: int, replicate_each: int, out_dir, extra: dict | None = None
                     ) -> dict:
    """windows_iter yields (name, cap, rtt, filled) for EVERY window of the week in hash order. Windows deeper than the
    first n/2 + replicate_each of their stratum can never be selected, so `rtt` may be None for them (cap then needs only
    the first 100 s); selected windows must carry full data. Classification, selection: draw14.is_slow / enrich_select."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    keep_depth = n // 2 + replicate_each
    names, flags, data = [], [], {}
    cnt = {True: 0, False: 0}
    for name, cap, rtt, filled in windows_iter:
        slow = draw14.is_slow(cap[:draw14.SLOW_HORIZON_S])
        p = len(names)
        names.append(name)
        flags.append(slow)
        if cnt[slow] < keep_depth and rtt is not None:
            data[p] = (np.asarray(cap, np.float64), np.asarray(rtt, np.float64), int(filled))
        cnt[slow] += 1
    sel = draw14.enrich_select(flags, n, seed, replicate_each=replicate_each)
    if sel["status"] != "ok" or sel["fallback"]:
        raise SystemExit(f"enrich_select did not return a clean sample (status={sel['status']}, fallback="
                         f"{sel.get('fallback')}, n_slow={sel.get('n_slow')}): refusing to write; detail: "
                         f"{json.dumps({k: v for k, v in sel.items() if k != 'windows'})}")
    rep = sel.get("replicate", {"windows": [], "n_slow": 0, "n_normal": 0, "short": False, "rule": ""})
    rows = [dict(w, replicate=False) for w in sel["windows"]] + [dict(w, replicate=True) for w in rep["windows"]]
    rows.sort(key=lambda w: w["i"])
    assert [w["i"] for w in rows] == list(range(len(rows)))
    miss = [w["hash_pos"] for w in rows if w["hash_pos"] not in data]
    if miss:
        raise SystemExit(f"selected windows without full data: {miss[:5]} (iterator gave rtt=None)")
    arr = {
        "ids": np.array([w["i"] for w in rows], np.int32),
        "names": np.array([names[w["hash_pos"]] for w in rows]),
        "cap": np.stack([data[w["hash_pos"]][0] for w in rows]),
        "rtt": np.stack([data[w["hash_pos"]][1] for w in rows]),
        "rtt_filled_s": np.array([data[w["hash_pos"]][2] for w in rows], np.int64),
        "hash_pos": np.array([w["hash_pos"] for w in rows], np.int64),
        "stratum": np.array([w["stratum"] for w in rows]),
        "total_windows": np.array(len(names)),
    }
    assert arr["cap"].shape[1] == T
    npz = out_dir / f"sel14_{week}.npz"
    write_npz(npz, arr)
    rec = {"week": week, "N": n, "seed": seed, "replicate_each": replicate_each, "status": sel["status"],
           "fallback": sel["fallback"], "n_slow": sel["n_slow"], "n_normal": sel["n_normal"],
           "natural_slow_share": sel["natural_slow_share"], "scanned_prefix": sel["scanned_prefix"],
           "windows_seen": len(names), "windows_slow_total": int(sum(flags)),
           "replicate": {"n_slow": rep["n_slow"], "n_normal": rep["n_normal"], "short": rep["short"]},
           "rule": draw14.SLOW_RULE, "draw14_sha256": sha256_file(draw14.__file__),
           "builder_sha256": sha256_file(__file__), "builder_commit": _commit(), "npz": npz.name,
           "npz_sha256": sha256_file(npz),
           "map": [{"id": w["i"], "row": w["i"], "name": names[w["hash_pos"]], "hash_pos": w["hash_pos"],
                    "stratum": w["stratum"], "replicate": w["replicate"]} for w in rows]}
    if extra:
        rec.update(extra)
    jpath = out_dir / f"sel14_{week}.json"
    jpath.write_text(json.dumps(rec, indent=1, sort_keys=True) + "\n")
    return rec


def _commit() -> str:
    try:
        return subprocess.run(["git", "-C", str(REPO), "rev-parse", "HEAD"], capture_output=True, text=True,
                              check=True).stdout.strip()
    except Exception:
        return "unknown"


def _free_gb() -> float:
    return shutil.disk_usage(str(REPO) if REPO.exists() else "/").free / 1e9


def _md5_header(url: str) -> str:
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=60) as r:
            return ";".join(v for k, v in r.headers.items() if k.lower() == "x-goog-hash")
    except Exception:
        return ""


def stream_week(week: str, tmpdir: Path, keep_depth: int, dayinfo: list, stats: dict):
    """Stream the week's 7 days, return an iterator over ALL windows in hash order. Full data is held only for the
    first keep_depth windows (hash order) of each stratum seen so far (bounded heaps); the rest keep cap[:100]."""
    tmpdir.mkdir(parents=True, exist_ok=True)
    meta: list = []                                    # (hash key, name, cap100 float32)
    heaps = {True: [], False: []}
    for day in week_days(week):
        if _free_gb() < MIN_FREE_GB:
            raise SystemExit(f"free disk {_free_gb():.2f} GB < {MIN_FREE_GB} GB: stopping before {day}")
        files = {}
        for kind in ("video_sent", "video_acked"):
            url = f"{BUCKET}/{day}/{kind}_{day}.csv"
            files[kind] = (url, tmpdir / f"{kind}_{day}.csv")
        ch = chunks_of_day(_stream_rows(*files["video_sent"]), _stream_rows(*files["video_acked"]))
        if not ch:
            raise SystemExit(f"{day}: no chunks (empty day file); refusing")
        for kind, (url, p) in files.items():
            dayinfo.append({"day": day, "kind": kind, "bytes": p.stat().st_size, "sha256": sha256_file(p),
                            "x_goog_hash": _md5_header(url)})
            p.unlink()
        for sid, c in ch.items():
            for nm, cap, rtt, filled in session_windows4(sid, c):
                cap32, rtt32 = cap.astype(np.float32), rtt.astype(np.float32)
                key = _order_key(nm)
                meta.append((key, nm, cap32[:draw14.SLOW_HORIZON_S].copy()))
                slow = draw14.is_slow(cap32[:draw14.SLOW_HORIZON_S])
                item = (tuple(-ord(x) for x in key), nm, cap32, rtt32, int(filled))
                h = heaps[slow]
                if len(h) < keep_depth:
                    heapq.heappush(h, item)
                elif item[0] > h[0][0]:
                    heapq.heapreplace(h, item)
        del ch
        print(f"[build_week14] {day}: {len(meta)} windows seen", flush=True)
    full = {it[1]: it for h in heaps.values() for it in h}
    meta.sort(key=lambda m: m[0])
    stats["windows_seen"] = len(meta)

    def gen():
        for key, nm, cap100 in meta:
            it = full.get(nm)
            yield (nm, it[2], it[3], it[4]) if it else (nm, cap100, None, None)
    return gen()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--week", required=True, help="START_DATE YYYY-MM-DD; days START..START+6 only")
    ap.add_argument("--seed", required=True, type=int)
    ap.add_argument("--n", required=True, type=int, help="main sample size (N/2 slow + N/2 normal)")
    ap.add_argument("--replicate", type=int, default=draw14.REPLICATE_EACH, help="replicate_each (250 slow + 250 normal)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    dt.date.fromisoformat(a.week)
    out = Path(a.out)
    dayinfo: list = []
    stats: dict = {}
    it = stream_week(a.week, out / "_stream", a.n // 2 + a.replicate, dayinfo, stats)
    rec = select_and_write(it, a.week, a.n, a.seed, a.replicate, out, {"days": week_days(a.week)})
    shutil.rmtree(out / "_stream", ignore_errors=True)
    man = {"week": a.week, "seed": a.seed, "N": a.n, "replicate_each": a.replicate,
           "sha256": {rec["npz"]: rec["npz_sha256"], f"sel14_{a.week}.json": sha256_file(out / f"sel14_{a.week}.json"),
                      "build_week14.py": sha256_file(__file__), "draw14.py": sha256_file(draw14.__file__)},
           "day_files": dayinfo, "builder_commit": rec["builder_commit"]}
    (out / f"manifest14_{a.week}.json").write_text(json.dumps(man, indent=1, sort_keys=True) + "\n")
    print(json.dumps({k: rec[k] for k in ("week", "N", "seed", "n_slow", "n_normal", "windows_seen", "replicate",
                                          "npz_sha256")}))


if __name__ == "__main__":
    main()
