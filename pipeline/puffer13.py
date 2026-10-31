#!/usr/bin/env python3
"""R13: Fugu's TTP training data from Puffer TRAIN days, with the TCP_INFO fields (R13_DESIGN.md section 2).

    python pipeline/puffer13.py build            # stream TRAIN's 14 days (2022-01-01..14), one npz per day
    python pipeline/puffer13.py stats            # TCP-field statistics used by the simulator's TCP_INFO estimate

The earlier parsers (``puffer.chunks_of_day``, ``puffer4``/``puffer6``) keep only size, rtt and delivery_rate: they
drop cwnd, in_flight and min_rtt, which Fugu's TTP reads. This module reads every column Fugu needs and builds the
samples exactly as Puffer's ``src/scripts/ttp.py`` (``calculate_trans_times``, ``append_past_chunks``,
``prepare_input_output``) does:

- a session is (session_id, index, channel, expt_id); its chunks are kept in send order while video_ts advances by
  one chunk (180180); as in ttp.py, the first gap ends the session's usable run;
- per chunk: delivery_rate / 1500 (packets/s), cwnd, in_flight (packets), min_rtt and rtt (s), size / 1500
  (packets), trans_time = ack time - send time (s);
- the input of the chunk sent at next_ts for step i (0..4): the 8 previous chunks' 7 fields (oldest first, padded
  with the nearest chunk, whose size and time are 0 when it is next_ts itself), next_ts's 5 TCP fields, and the size
  of the chunk at next_ts + i chunks; the target is that chunk's trans_time. 62 inputs.

Only TRAIN's days (``puffer.SPLITS3["train"]``) are read. Each day keeps a seeded uniform sample of at most
PER_DAY rows per step (14 days x 72000 = about 1M a step, Puffer's CL_MAX_DATA_SIZE). Output:
``datasets/puffer/ttp13/<day>.npz`` (x0..x4 float32 (n, 62), y0..y4 float32 trans_time s) and ``<day>.json``.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))

from puffer import BUCKET, CACHE, SPLITS3  # noqa: E402

OUT = CACHE / "ttp13"
DUR = 180180
PKT = 1500.0
PAST, FUTURE, DIM_IN = 8, 5, 62
PER_DAY = 72000
SEED = 13


def _read(url: str, tmp: Path, cols: list[str]):
    import urllib.request

    import pandas as pd
    req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=1800) as r, open(tmp, "wb") as f:
        while True:
            b = r.read(1 << 20)
            if not b:
                break
            f.write(b)
    with open(tmp, "rb") as f:
        gz = f.read(2) == b"\x1f\x8b"
    df = pd.read_csv(tmp, usecols=cols, compression="gzip" if gz else None)
    tmp.unlink(missing_ok=True)
    return df


def chunks(day: str):
    """One DataFrame row per sent chunk with its ack time, sorted by session key and send time."""
    import pandas as pd
    OUT.mkdir(parents=True, exist_ok=True)
    key = ["session_id", "index", "channel", "expt_id"]
    s = _read(f"{BUCKET}/{day}/video_sent_{day}.csv", OUT / f"_sent_{day}",
              ["time (ns GMT)", *key, "video_ts", "size", "cwnd", "in_flight", "min_rtt", "rtt", "delivery_rate"])
    a = _read(f"{BUCKET}/{day}/video_acked_{day}.csv", OUT / f"_acked_{day}", ["time (ns GMT)", *key, "video_ts"])
    a = a.drop_duplicates(subset=[*key, "video_ts"], keep="first").rename(columns={"time (ns GMT)": "ack_ns"})
    s = s.drop_duplicates(subset=[*key, "video_ts"], keep="first")
    df = s.merge(a, on=[*key, "video_ts"], how="left")
    df["trans"] = (df["ack_ns"] - df["time (ns GMT)"]) / 1e9
    df = df.sort_values([*key, "time (ns GMT)"], kind="stable").reset_index(drop=True)
    g = df.groupby(key, sort=False).ngroup().to_numpy()
    return df, g, pd


def _arrays(df):
    ts = df["video_ts"].to_numpy(np.int64)
    tcp = np.stack([df["delivery_rate"].to_numpy(float) / PKT, df["cwnd"].to_numpy(float),
                    df["in_flight"].to_numpy(float), df["min_rtt"].to_numpy(float) / 1e6,
                    df["rtt"].to_numpy(float) / 1e6], axis=1)
    size = df["size"].to_numpy(float) / PKT
    trans = df["trans"].to_numpy(float)
    return ts, tcp, size, trans, np.isfinite(trans) & (trans > 0)


def candidates(ts: np.ndarray, ok: np.ndarray, g: np.ndarray) -> tuple[np.ndarray, np.ndarray, int]:
    """For every chunk j in its session's first contiguous run: the run's start and end (exclusive)."""
    bounds = np.flatnonzero(np.diff(g)) + 1
    starts, ends = np.r_[0, bounds], np.r_[bounds, len(g)]
    run_a, run_e = np.full(len(g), -1), np.full(len(g), -1)
    n_runs = 0
    for a, b in zip(starts, ends, strict=True):
        # ttp.py: once video_ts skips, every later chunk of the session is dropped
        brk = np.flatnonzero(np.diff(ts[a:b]) != DUR)
        e = a + (brk[0] + 1 if len(brk) else b - a)
        run_a[a:e], run_e[a:e] = a, e
        n_runs += 1
    return run_a, run_e, n_runs


def row(j: int, h: int, a: int, tcp, size, trans, ok) -> np.ndarray:
    """ttp.py's input for the chunk sent at j, step h (append_past_chunks, the TCP fields of j, the size at j+h)."""
    past: list[float] = []
    i = 1
    while i <= PAST:
        p = j - i
        if p >= a and ok[p]:
            past = [*tcp[p], size[p], trans[p]] + past
        else:
            nts = p + 1
            pad = [*tcp[nts], 0.0, 0.0] if nts == j else [*tcp[nts], size[nts], trans[nts]]
            past = pad * (PAST - i + 1) + past
            break
        i += 1
    return np.asarray(past + list(tcp[j]) + [size[j + h]], dtype=np.float32)


def build_day(day: str) -> None:
    out = OUT / f"{day}.npz"
    if out.exists():
        return
    df, g, _ = chunks(day)
    ts, tcp, size, trans, ok = _arrays(df)
    run_a, run_e, n_runs = candidates(ts, ok, g)
    rng = np.random.default_rng([SEED, int(day[:10].replace("-", ""))])
    arrs, meta = {}, {"day": day, "chunks": int(len(df)), "runs": n_runs}
    j_all = np.flatnonzero((run_a >= 0) & ok)
    for h in range(FUTURE):
        k = j_all + h
        valid = j_all[(k < run_e[j_all]) & ok[np.minimum(k, len(ok) - 1)]]
        keep = np.sort(rng.permutation(len(valid))[:PER_DAY])
        js = valid[keep]
        arrs[f"x{h}"] = np.stack([row(int(j), h, int(run_a[j]), tcp, size, trans, ok) for j in js])
        arrs[f"y{h}"] = trans[js + h].astype(np.float32)
        meta[f"rows{h}"], meta[f"kept{h}"] = int(len(valid)), int(len(js))
    assert arrs["x0"].shape[1] == DIM_IN
    np.savez_compressed(out, **arrs)
    (OUT / f"{day}.json").write_text(json.dumps(meta))
    print(f"[puffer13] {day}: {meta}", flush=True)


def stats() -> dict:
    """Relations among the TCP fields at send time (current-chunk block, inputs 56..60), over TRAIN's samples."""
    xs = np.concatenate([np.load(p)["x0"] for p in sorted(OUT.glob("*.npz"))])
    dr, cwnd, infl, mrtt, rtt = (xs[:, 56 + k].astype(float) for k in range(5))
    bdp = dr * mrtt
    good = (bdp > 0) & (cwnd > 0)
    out = {"n": int(len(xs)),
           "cwnd_over_bdp_median": float(np.median(cwnd[good] / bdp[good])),
           "inflight_over_cwnd_median": float(np.median(infl[good] / cwnd[good])),
           "inflight_zero_share": float(np.mean(infl == 0)),
           "cwnd_median": float(np.median(cwnd)), "cwnd_q10": float(np.quantile(cwnd, 0.1)),
           "rtt_over_minrtt_median": float(np.median(rtt[mrtt > 0] / mrtt[mrtt > 0])),
           "size_pkts_q50_q99_max": [float(np.quantile(xs[:, 61], q)) for q in (0.5, 0.99, 1.0)],
           "trans_s_q50_q99": [float(np.quantile(np.load(sorted(OUT.glob('*.npz'))[0])["y0"], q)) for q in (0.5, 0.99)]}
    (OUT / "stats.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))
    return out


def main() -> None:
    if sys.argv[1] == "build":
        days = sys.argv[2:] or list(SPLITS3["train"])
        for d in days:
            if d not in SPLITS3["train"]:
                raise SystemExit(f"{d} is not a TRAIN day")
            build_day(d)
    elif sys.argv[1] == "stats":
        stats()


if __name__ == "__main__":
    main()
