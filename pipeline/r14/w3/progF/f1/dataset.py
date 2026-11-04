#!/usr/bin/env python3
"""Program F1 dataset: per-decision training examples from train6 recordings (positions 8000..9999 = TRAIN-select are excluded).  Development only.

  python3 -I dataset.py build K/N [--out DIR] [--behaviours a,b,..] [--stride S] [--block 50] [--workers W] [--pos P1,P2,..] [--ladder r14|old]
  python3 -I dataset.py info DIR

Rollouts: the forecast8 bank recipe -- every window of train6 positions {0..7999, 10000..29999} is played under rule A1
(forecast8.rollout_a1: physics-v4 simulator) by each behaviour policy of the g8c cycle (ttp_mpc, mpc, bola, robustmpc, random) and, on
positions 0..7999 (g8c's DAgger range), by the ML itself ("ml" = RC-ABR 6 dp planner with rc8_g8c_s0, the g8c DAgger settings).
At every consulted decision (k >= 1) one example is written:
  inputs (observable by a browser player; see "Observability" below):
    feats   features6(sizes, dls, rtts, context=True)  (28,) -- the existing forecaster's input, and `lvl` its reference level
    tok     raw per-download tokens of the whole rollout, (T, 7) = TOK_COLS; example i uses the last SEQ_LEN rows ending at its n_dl
            (stored once per rollout; `tok_off[i]` = row of the rollout's first download in `tok`)
    scal    (7,) = SCAL_COLS decision scalars
  targets:
    y[j]    log( max(mean capacity over [t0, t0 + GRID[j]], 1) / lvl ),  t0 = decision clock + the real-time wait the simulator applies
            before the download starts (max(0, buffer + seg - buffer_cap) while playing)
    valid[j] interval [t0, t0+GRID[j]] lies inside the 240 s window (False = the trace wrapped, as in forecast8 / recal15)
  grouping / strata:
    rec_ix -> rec_names (recording id; `fold` = fold_of(rec), group 5-fold), pos, roll (rollout id), k
    slow_on  online W4b flag on the measured goodputs so far (what recal15 / rq use);  slow_gt  W4b on the window's first 100 s of capacity
  win_pos / win_cap: the windows' capacity traces (240 s, kbit/s), for the dip-onset metric.  These are never model inputs.
--ladder r14 (default) plays the windows on the deployment media of sim14/15 (2-s real segments, 8 rungs, 12 s / 30 s buffer target: ladder14.install());
"old" is forecast8's training media (4.004-s segments).  The current forecaster was trained on "old"; the planner runs on r14 in sim15.
Observability (dash.js sees per-request Resource Timing and its own player state, nothing of the channel between requests):
  USED: per download -- size (transferSize / Content-Length), download time (requestStart..responseEnd), RTT of the request (the simulator charges the
  trace's RTT at request time; in a browser the TTFB / responseStart - requestStart proxy; features6 already uses it), buffer level after the download,
  whether the fetch was abandoned, the played rung, the idle time before the request started (timestamps); decision scalars -- elapsed clock, buffer, playing,
  last rung, download count, cumulative stall time (stalls are player events), abandon count.  Goodput is derived (features6.transfer_goodputs).
  EXCLUDED from inputs (kept only as target / evaluation material): the per-second bandwidth channel `bandwidth_kbps` (it IS the target; a player sees it only
  through completed transfers), the per-second `rtt_ms` between requests (only the RTT of a request is seen), `queue_delay_ms`, `jitter_ms`, `packet_loss`,
  `cross_traffic` (no browser API exposes them; they are also identically 0 in the train6 traces built by puffer6.load), Puffer's server-side tcp_info
  (cwnd, delivery_rate, min_rtt; not available to a browser), the manifest's future segment sizes (observable, but a function of the rung chosen next, so not
  a capacity input), the trace position / recording id / stratum label.  Replacement (fastSwitch) events do not exist in this physics-v4 rollout
  (forecast8.rollout_a1); only abandonments are logged.
Shards are npz blocks of `--block` consecutive positions (block b is built by shard K iff b % N == K); an existing block file is skipped (resumable);
files are written atomically (tmp + rename).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fcommon as F  # noqa: E402

DEFAULT_OUT = F.HERE / "data"
SCHEMA = 1
ML_SPEC = {"kind": "ml6", "net_path": "pipeline/p8_models/rc8_g8c_s0.pt", "planner": "dp", "horizon": 12, "persistence": 0.9,
           "risk_tau": 0.1, "stall_weight": 32.0}          # g8c.json "dagger" settings
ML_RANGE = range(0, 8000)


def behaviour_specs(names: list[str] | None = None) -> dict[str, dict]:
    spec = dict(json.loads((F.PIPE / "p8_cycles" / "g8c.json").read_text())["behaviours"])
    spec["ml"] = dict(ML_SPEC)
    names = names or list(spec)
    return {n: spec[n] for n in names}


def assert_positions_ok(pos) -> None:
    bad = sorted(set(pos) & set(F.SELECT_RANGE))
    if bad:
        raise SystemExit(f"TRAIN-select positions may not be used: {bad[:5]}...")
    if any(not 0 <= p < F.N_POS for p in pos):
        raise SystemExit("position outside train6")


def install_ladder(ladder: str) -> None:
    """ladder "r14": the deployment media of sim14/15 (ladder14.install(): 8 rungs, 2-s real segments, buffer target 12 s / 30 s at the top rung) -- the
    default; "old": forecast8's own Config().ladder (4.004-s segments, buffer cap 15 s)."""
    if ladder == "old":
        return
    if ladder != "r14":
        raise ValueError(ladder)
    p = str(F.W3 / "ladder14")
    if p not in sys.path:
        sys.path.insert(0, p)
    import ladder14
    ladder14.install()


def wait_before_download(ps, lad, ladder: str) -> float:
    """Real-time wait the simulator applies before the next download starts (0 until playback starts)."""
    if not ps.playing:
        return 0.0
    if ladder == "r14":
        import ladder14
        return max(0.0, ps.buffer_s - ladder14.target_s(ps.last_rung, lad.n_rungs))
    return max(0.0, ps.buffer_s + lad.segment_duration_s - lad.buffer_cap_s)


def rollout_examples(tr, cap: np.ndarray, policy, lad, stride: int, offset: int, ladder: str = "old") -> dict:
    """Play one window under A1 with `policy`; return per-decision columns and the rollout's tokens."""
    import forecast8
    from abr.config import REAL_TIME_PLAYBACK
    from abr.policy.rcabr6 import History, features6
    hist = History()
    toks: list[list[float]] = []
    cols: dict[str, list] = {k: [] for k in ("feats", "lvl", "t0", "scal", "n_dl", "slow_on", "k")}
    st = {"prev_end": 0.0, "prev_ab": 0, "k": 0}

    def on_decision(ps, state) -> None:
        sizes, dls, rtts = hist.observe(state)
        t_end = ps.t_s
        start = t_end - ps.dl_history[-1]
        toks.append([ps.size_history[-1], ps.dl_history[-1], ps.last_rtt_ms, ps.buffer_s, float(ps.abandons - st["prev_ab"]),
                     float(ps.last_rung), max(0.0, start - st["prev_end"]) if len(toks) else 0.0])
        st["prev_end"], st["prev_ab"] = t_end, ps.abandons
        st["k"] += 1
        if (st["k"] + offset) % stride:
            return
        feats, lvl = features6(sizes, dls, rtts, context=True)
        wait = wait_before_download(ps, lad, ladder) if REAL_TIME_PLAYBACK else 0.0
        cols["feats"].append(feats)
        cols["lvl"].append(lvl)
        cols["t0"].append(t_end + wait)
        cols["scal"].append([t_end, ps.buffer_s, float(ps.playing), float(ps.last_rung), float(len(toks)), ps.cum_stall_s, float(ps.abandons)])
        cols["n_dl"].append(len(toks))
        cols["slow_on"].append(int(F.slow_of(ps.tp_history)))
        cols["k"].append(st["k"])

    forecast8.rollout_a1(policy, tr, lad, on_decision)
    out = {k: np.asarray(v) for k, v in cols.items()}
    out["tok"] = np.asarray(toks, np.float32).reshape(-1, F.N_TOK)
    return out


def build_block(positions: list[int], behaviours: dict[str, dict], stride: int = 1, ml_range=ML_RANGE, ladder: str = "r14") -> dict[str, np.ndarray]:
    """All examples of the windows at `positions` (train6 hash order) under every behaviour."""
    F.repo_imports()
    import torch
    torch.set_num_threads(1)
    import forecast8
    import puffer6
    from abr.config import Config
    assert_positions_ok(positions)
    install_ladder(ladder)
    lad = Config().ladder
    beh_names = list(behaviours)
    traces = puffer6.load("train6", positions)
    acc: dict[str, list] = {k: [] for k in ("feats", "y", "valid", "lvl", "t0", "scal", "n_dl", "tok_off", "slow_on", "slow_gt", "beh", "pos", "roll", "rec", "k")}
    toks: list[np.ndarray] = []
    tok_n = 0
    wcap = []
    for p, tr in zip(positions, traces, strict=True):
        cap = np.asarray([s.bandwidth_kbps for s in tr.samples], np.float64)
        wcap.append(cap.astype(np.float32))
        gt = int(F.w4b_window(cap))
        rec = F.recording_of(tr.name)
        for bi, label in enumerate(beh_names):
            if label == "ml" and p not in ml_range:
                continue
            pol = forecast8._behaviour(label, behaviours[label], p)
            off = int(hashlib.sha1(f"{p}|{label}".encode()).hexdigest()[:6], 16) % stride
            r = rollout_examples(tr, cap, pol, lad, stride, off, ladder)
            n = len(r["lvl"])
            if n == 0:
                continue
            y, valid = F.targets(cap, r["t0"], r["lvl"])
            acc["feats"].append(r["feats"]); acc["y"].append(y); acc["valid"].append(valid)
            acc["lvl"].append(r["lvl"]); acc["t0"].append(r["t0"]); acc["scal"].append(r["scal"]); acc["n_dl"].append(r["n_dl"])
            acc["tok_off"].append(np.full(n, tok_n, np.int64)); acc["slow_on"].append(r["slow_on"]); acc["slow_gt"].append(np.full(n, gt))
            acc["beh"].append(np.full(n, bi)); acc["pos"].append(np.full(n, p)); acc["roll"].append(np.full(n, p * 16 + bi)); acc["k"].append(r["k"])
            acc["rec"].append(np.full(n, rec))
            toks.append(r["tok"])
            tok_n += len(r["tok"])
    if not acc["lvl"]:
        raise SystemExit("no examples")
    cat = {k: np.concatenate(v) for k, v in acc.items()}
    rec_names, rec_ix = np.unique(cat.pop("rec"), return_inverse=True)
    dt = {"feats": np.float32, "lvl": np.float32, "t0": np.float32, "scal": np.float32, "n_dl": np.int16, "slow_on": np.int8, "slow_gt": np.int8,
          "beh": np.int8, "pos": np.int32, "roll": np.int32, "k": np.int16}
    out = {k: v.astype(dt[k]) if k in dt else v for k, v in cat.items()}
    out.update(rec_names=rec_names, rec_ix=rec_ix.astype(np.int32), tok=np.concatenate(toks), win_pos=np.asarray(positions, np.int32),
               win_cap=np.stack(wcap), fold=np.asarray([F.fold_of(str(r)) for r in rec_names], np.int8)[rec_ix],
               meta=np.asarray(json.dumps({"schema": SCHEMA, "ladder": ladder, "behaviours": beh_names, "stride": stride, "tok_cols": F.TOK_COLS,
                                           "scal_cols": F.SCAL_COLS, "grid": F.GRID.tolist(), "seq_len": F.SEQ_LEN})))
    return out


def save_atomic(path: Path, arrays: dict[str, np.ndarray]) -> None:
    tmp = path.with_name(path.name + ".tmp.npz")
    np.savez_compressed(tmp, **arrays)
    os.replace(tmp, path)


def _job(a):
    path, positions, behaviours, stride, ladder = a
    t = time.time()
    arr = build_block(positions, behaviours, stride, ladder=ladder)
    save_atomic(Path(path), arr)
    return str(path), len(arr["lvl"]), time.time() - t


def blocks_of(block: int, positions=None) -> list[tuple[int, list[int]]]:
    pos = F.TRAIN6_POSITIONS if positions is None else sorted(positions)
    by: dict[int, list[int]] = {}
    for p in pos:
        by.setdefault(p // block, []).append(p)
    return sorted(by.items())


def build(k: int, n: int, out: Path, behaviours: dict, stride: int, block: int, workers: int, positions=None, ladder: str = "r14") -> None:
    out.mkdir(parents=True, exist_ok=True)
    jobs = []
    for b, pos in blocks_of(block, positions):
        path = out / f"b{b:04d}_{ladder}_s{stride}.npz"
        if b % n == k and not path.exists():
            jobs.append((path, pos, behaviours, stride, ladder))
    print(f"[f1 dataset] shard {k}/{n}: {len(jobs)} blocks to build", flush=True)
    t0 = time.time()
    if workers > 1:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(workers) as ex:
            for r in ex.map(_job, jobs):
                print(f"[f1 dataset] {r[0]} {r[1]} examples {r[2]:.0f}s (elapsed {time.time() - t0:.0f}s)", flush=True)
    else:
        for j in jobs:
            r = _job(j)
            print(f"[f1 dataset] {r[0]} {r[1]} examples {r[2]:.0f}s (elapsed {time.time() - t0:.0f}s)", flush=True)


# --------------------------------------------------------------------------------------------------- loading
class Data:
    """Concatenated shards: arrays by name; `rec` (global recording names), `rec_id`, `fold`; `seq(ix)` gathers raw tokens."""

    def __init__(self, files: list[Path], max_examples: int | None = None, seed: int = 0):
        parts = [dict(np.load(f)) for f in files]
        if not parts:
            raise SystemExit("no shards")
        names = sorted({str(r) for p in parts for r in p["rec_names"]})
        gix = {r: i for i, r in enumerate(names)}
        off = 0
        tok, win_pos, win_cap = [], [], []
        cat: dict[str, list] = {}
        for p in parts:
            p["rec_id"] = np.asarray([gix[str(r)] for r in p["rec_names"]], np.int32)[p["rec_ix"]]
            p["tok_off"] = p["tok_off"] + off
            off += len(p["tok"])
            tok.append(p["tok"]); win_pos.append(p["win_pos"]); win_cap.append(p["win_cap"])
            for k in ("feats", "y", "valid", "lvl", "t0", "scal", "n_dl", "tok_off", "slow_on", "slow_gt", "beh", "pos", "roll", "k", "fold", "rec_id"):
                cat.setdefault(k, []).append(p[k])
        self.a = {k: np.concatenate(v) for k, v in cat.items()}
        self.tok = np.concatenate(tok)
        self.win_pos, self.win_cap = np.concatenate(win_pos), np.concatenate(win_cap)
        self.rec = np.asarray(names)
        if max_examples and len(self.a["lvl"]) > max_examples:
            keep = np.sort(np.random.default_rng(seed).choice(len(self.a["lvl"]), max_examples, replace=False))
            self.a = {k: v[keep] for k, v in self.a.items()}
        assert not (set(self.a["pos"].tolist()) & set(F.SELECT_RANGE))

    def __len__(self) -> int:
        return len(self.a["lvl"])

    def __getitem__(self, k: str) -> np.ndarray:
        return self.a[k]

    def seq(self, ix: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """(raw tokens (B, SEQ_LEN, N_TOK) front-padded with zeros, n_valid (B,))."""
        ix = np.asarray(ix)
        n = self.a["n_dl"][ix].astype(np.int64)
        off = self.a["tok_off"][ix]
        L = F.SEQ_LEN
        rows = (off + n)[:, None] - L + np.arange(L)[None, :]
        ok = rows >= off[:, None]
        t = np.where(ok[..., None], self.tok[np.maximum(rows, 0)], 0.0)
        return t.astype(np.float32), np.minimum(n, L)

    def win_cap_of(self, pos: int) -> np.ndarray:
        return self.win_cap[int(np.flatnonzero(self.win_pos == pos)[0])]


def shard_files(d: Path, stride: int | None = None) -> list[Path]:
    return sorted(Path(d).glob("b*_s*.npz" if stride is None else f"b*_s{stride}.npz"))


def info(d: Path) -> None:
    fs = shard_files(d)
    size = sum(f.stat().st_size for f in fs)
    data = Data(fs)
    print(f"{len(fs)} blocks, {size / 1e6:.1f} MB on disk, {len(data)} examples ({size / max(len(data), 1):.0f} B/example), "
          f"{len(data.win_pos)} windows, {len(data.rec)} recordings, folds {np.bincount(data['fold'].astype(int), minlength=F.N_FOLDS).tolist()}, "
          f"slow_on {data['slow_on'].mean():.3f} slow_gt {data['slow_gt'].mean():.3f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["build", "info"])
    ap.add_argument("arg", help="K/N for build; DIR for info")
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    ap.add_argument("--behaviours", default=None)
    ap.add_argument("--stride", type=int, default=1)
    ap.add_argument("--block", type=int, default=50)
    ap.add_argument("--ladder", default="r14", choices=["r14", "old"])
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--pos", default=None, help="explicit comma list of positions (smoke tests)")
    ap.add_argument("--pos-file", default=None, help="JSON with 'positions' (pool.py: the recording-disjoint training pool)")
    a = ap.parse_args()
    if a.cmd == "info":
        info(Path(a.arg))
    else:
        kk, nn = map(int, a.arg.split("/"))
        build(kk, nn, Path(a.out), behaviour_specs(a.behaviours.split(",") if a.behaviours else None), a.stride, a.block, a.workers,
              [int(x) for x in a.pos.split(",")] if a.pos else (json.loads(Path(a.pos_file).read_text())["positions"] if a.pos_file else None), a.ladder)
