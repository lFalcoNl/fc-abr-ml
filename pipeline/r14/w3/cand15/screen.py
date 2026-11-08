"""Screening run: 18 ML variants (repl_scale x repl_guard x qc_s on frozen sw15) + 4 comparators, in sim15 (replacement ON, abandon block ON,
dash.js 4.7.4 port, qc_delay_s 0.36 for ALL arms), on lists/screen.json.  Resumable, append-only jsonl, one file per shard.
  python3 -I screen.py play K/N [--limit M]     rows -> results/rows/shardK.jsonl  (line = one window x one arm/variant)
  python3 -I screen.py launch [N]               N detached processes (nohup setsid nice), logs in results/logs
  python3 -I screen.py status
"""
from __future__ import annotations

import datetime as dt
import itertools
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run15 as R  # noqa: E402

LIST = HERE / "lists" / "screen.json"
LIST_NAME = "screen"


def set_list(arg: str) -> Path:
    """--list screen|sel|conf or a path to a list json (same schema: windows[{i,set,pos,name,stratum,seed}]); sets S.LIST / S.LIST_NAME."""
    global LIST, LIST_NAME
    p = Path(arg)
    LIST = p if p.exists() else HERE / "lists" / f"{arg}.json"
    LIST_NAME = LIST.stem
    return LIST
OUT = HERE / "results" / "rows"
COMPARATORS = ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu"]
GRID = [dict(repl_scale=c, repl_guard=g, qc_s=q) for c, g, q in itertools.product((0.0, 0.5, 1.0), (None, 8, 12), (0.0, 0.36))]
VARIANTS = {R.key_of(lv): lv for lv in GRID}                 # c0_gnone_q0 = sw15 baseline
BASE_KEY = "c0_gnone_q0"


def loader():
    import numpy as np
    if os.environ.get("R15_SELNPZ"):                           # runner mode (audit-1 scale-out): the list's windows only, from one npz (lists/<list>_windows.sha256)
        import hashlib
        from abr.data.traces import Trace, TraceSample
        f = Path(os.environ["R15_SELNPZ"])
        want = (HERE / "lists" / f"{LIST_NAME}_windows.sha256").read_text().split()[0]
        assert hashlib.sha256(f.read_bytes()).hexdigest() == want, "window npz differs from the committed sha256"
        z = dict(np.load(f))
        ix = {(str(a), int(b)): i for i, (a, b) in enumerate(zip(z["set"], z["pos"]))}
        for w in json.loads(LIST.read_text())["windows"]:
            assert str(z["names"][ix[(w["set"], w["pos"])]]) == w["name"], w

        def mk_sel(s_, p_):
            i = ix[(s_, int(p_))]
            return Trace(name=str(z["names"][i]), seed=0, samples=tuple(
                TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0)
                for b, r in zip(z["cap"][i], z["rtt"][i])))
        return mk_sel
    sys.path[:0] = [os.environ.get("R15_MAIN", "/home/user/fc-abr") + "/pipeline"]
    import puffer6
    from puffer4 import CACHE
    from abr.data.traces import Trace, TraceSample
    puffer6.FIRST_DAY["rp13"], puffer6.KEEP6["rp13"] = dt.date(2023, 12, 1), 6000
    puffer6.SEALED_OK = True
    sets = {w["set"] for w in json.loads(LIST.read_text())["windows"]}
    z = {s: dict(np.load(CACHE / f"windows6_{s}.npz")) for s in ("rp13", "rp9")}       # read once
    if "train6" in sets:                                       # train6 lives only in the main checkout (the fable worktree has no copy)
        import hashlib
        f6 = Path(os.environ.get("R15_MAIN", "/home/user/fc-abr")) / "datasets" / "puffer" / "windows6_train6.npz"
        want = "491a57ff43329fa4b16e09dad32d598bff223b12155609b79f8294eadd594499"
        if os.environ.get("R15_TRAIN6"):                   # learning-curve runners: train6 with every non-needed position blanked (progF/lc/make_train6_lc.py)
            f6, want = Path(os.environ["R15_TRAIN6"]), os.environ["R15_TRAIN6_SHA"]
        assert hashlib.sha256(f6.read_bytes()).hexdigest() == want, "train6 window file changed"
        z["train6"] = dict(np.load(f6))

    def mk(s, p):
        d = z[s]
        return Trace(name=str(d["names"][p]), seed=0, samples=tuple(
            TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0)
            for b, r in zip(d["cap"][p], d["rtt"][p])))
    # parity with the library loaders on one window per set
    w9 = R.sim14._D["C"].window("rp9", 7)
    assert w9.name == mk("rp9", 7).name and w9.samples == mk("rp9", 7).samples
    w13 = puffer6.load("rp13", [11])[0]
    assert w13.name == mk("rp13", 11).name and w13.samples == mk("rp13", 11).samples
    if "train6" in z:       # same Trace construction as puffer6.load("train6", ...) (rp9/rp13 parity above uses the same constructor code)
        assert len(z["train6"]["names"]) == 30000 or (os.environ.get("R15_TRAIN6") and len(z["train6"]["names"]) == 135000)   # R15-0: extended file (train6 + train15x, positions unchanged)
    return mk


def play_one(w, key: str, seed: int):
    sim15 = R.sim15
    if key in VARIANTS:
        s = R.ml_session(w, seed, VARIANTS[key])
    else:
        s = sim15.session(key, w, 0, R.SCREEN_OPTS)
    m = R.sim14.score14.score14(s, R.sim14.K)
    st = {k: v for k, v in s.sim15.items() if k in ("requests", "redo_requests", "redo_bytes", "total_bytes", "episodes", "applied", "blocked", "wasted_redo")}
    rg = list(s.rungs)
    st["upswitches"] = sum(1 for a, b in zip(rg, rg[1:]) if b > a)
    st["abandons"] = int(s.abandons)
    return m, st


_REFUSED = False


FIDELITY = None          # R16 browser-fidelity profile (set_fidelity): {"common": {Opts field: value}, "arms": {"ml" | comparator: {Opts field: value}}}


def set_fidelity(path: str) -> dict:
    """R16: load a browser-fidelity profile (sim15 Opts fields, see sim15.Opts 'R16'); None / never called = unchanged behaviour."""
    global FIDELITY
    FIDELITY = json.loads(Path(path).read_text())
    return FIDELITY


def _fid(o, key: str):
    if not FIDELITY:
        return o
    import dataclasses
    return dataclasses.replace(o, **FIDELITY.get("common", {}), **FIDELITY.get("arms", {}).get(key if key in COMPARATORS else "ml", {}))


def play_one_v2(w, key: str, seed: int, start0: bool = False):
    """v2 row payload: (m, alt, st).  m = metrics under the PRIMARY rule (onscreen_tw); alt = {mode: {field: value}} only the fields of the other two modes that differ
    from m (stall/startup fields are identical in all modes), so that all three metric sets are stored: {**m, **alt[mode]}.  st also holds the per-index copies
    [[rung, arrival_t], ...] and the playhead breakpoints [[wall_t, media_pos], ...] (sim15/onscreen.py inputs).  Released arms start at rung 2 (R.SCREEN_OPTS_V2)."""
    sim15 = R.sim15
    o = R.SCREEN_OPTS_V2 if not start0 else __import__('dataclasses').replace(R.SCREEN_OPTS_V2, puffer_first_rung=0)   # start0: released arms start at rung 0 (the old rule), for the start-rung decomposition
    o = _fid(o, key)                                                     # R16 browser-fidelity profile (default: none)
    if key in VARIANTS:
        s = R.ml_session(w, seed, VARIANTS[key], o)
    else:
        s = sim15.session(key, w, 0, o)
    import score15
    try:
        if _REFUSED:                 # the pin check refused once in this process (it git-fetches main per call, ~0.5 s): same outcome, skip the call
            raise RuntimeError("refusing to run (cached)")
        ms = score15.score_modes(s, R.sim14.K)
        m = ms["onscreen_tw"]
        alt = {k: {f: v for f, v in ms[k].items() if m.get(f) != v} for k in ("last_download", "strict_in_time")}
    except RuntimeError as e:        # sim14.score14 refuses (its pins != main's MANIFEST since main 53b0c107): rows carry the logs only; sim15/score_main.py (rescore_main.py) scores them
        if "refusing to run" not in str(e):
            raise
        globals()["_REFUSED"] = True
        rb = [float(x) for x in s.rebuffer_s]
        m = {"unscored": True, "stall_duration_s": sum(rb), "startup_time_s": float(s.startup_s), "stall_count": float(sum(1 for x in rb if x > 1e-6)),
             "rebuffer_ratio": sum(rb) / (sum(rb) + 2.0 * R.sim14.K), "worst_stall_s": max(rb)}
        alt = {}
    st = {k: v for k, v in s.sim15.items() if k in ("requests", "redo_requests", "redo_bytes", "total_bytes", "episodes", "applied", "blocked", "wasted_redo")}
    rg = list(s.rungs)
    st["upswitches"] = sum(1 for a, b in zip(rg, rg[1:]) if b > a)
    st["abandons"] = int(s.abandons)
    st["first_rung"] = int(s.sim15["seq"][0][1])
    st["copies"] = [[[r, round(t, 6)] for r, t in c] for c in s.sim15["copies"]]
    st["playhead"] = [[round(t, 6), round(p, 6)] for t, p in s.sim15["playhead"]]
    return m, alt, st


def mode_rows(r: dict, mode: str) -> dict:
    """A v2 row as a v1-shaped row for one scoring mode (r["m"] replaced)."""
    if mode == r.get("m_mode", "onscreen_tw") or "alt" not in r:
        return r
    return {**r, "m": {**r["m"], **r["alt"][mode]}}


def rows_done(shard_files):
    done = set()
    for f in shard_files:
        if f.exists():
            for l in f.read_text().splitlines():
                try:
                    r = json.loads(l)
                    done.add((r["i"], r["key"]))
                except ValueError:
                    pass
    return done


def play(k: int, n: int, limit: int | None):
    OUT.mkdir(parents=True, exist_ok=True)
    wins = json.loads(LIST.read_text())["windows"]
    R.init()
    mk = loader()
    keys = list(VARIANTS) + COMPARATORS
    f = OUT / f"shard{k}.jsonl"
    done = rows_done([f])
    cnt = 0
    with f.open("a") as fh:
        for w in wins:
            if w["i"] % n != k:
                continue
            need = [x for x in keys if (w["i"], x) not in done]
            if not need:
                continue
            if limit is not None and cnt >= limit:
                break
            cnt += 1
            tr = mk(w["set"], w["pos"])
            assert tr.name == w["name"], (tr.name, w["name"])
            t0 = time.perf_counter()
            for key in need:
                t1 = time.perf_counter()
                m, st = play_one(tr, key, w["seed"])
                fh.write(json.dumps({"i": w["i"], "name": w["name"], "stratum": w["stratum"], "key": key, "m": m, "st": st,
                                     "secs": round(time.perf_counter() - t1, 3)}) + "\n")
                fh.flush()
            print(time.strftime("%H:%M:%S"), "window", w["i"], f"{time.perf_counter() - t0:.1f}s", flush=True)
    print("SHARD DONE", k, flush=True)


def launch(n: int):
    (HERE / "results" / "logs").mkdir(parents=True, exist_ok=True)
    for k in range(n):
        with open(HERE / "results" / "logs" / f"play{k}.log", "ab") as lg:
            p = subprocess.Popen(["nohup", "setsid", "nice", "-n", "10", sys.executable, "-I", str(HERE / "screen.py"), "play", f"{k}/{n}"],
                                 stdout=lg, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, start_new_session=True, cwd=str(HERE))
        print("started shard", k, "pid", p.pid)


def status():
    wins = json.loads(LIST.read_text())["windows"]
    done = rows_done(sorted(OUT.glob("shard*.jsonl")))
    tot = len(wins) * (len(VARIANTS) + len(COMPARATORS))
    print(f"{len(done)}/{tot} rows ({len(wins)} windows x {len(VARIANTS) + len(COMPARATORS)} arms)")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "play":
        k, n = map(int, sys.argv[2].split("/"))
        lim = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
        play(k, n, lim)
    elif cmd == "launch":
        launch(int(sys.argv[2]) if len(sys.argv) > 2 else 3)
    else:
        status()
