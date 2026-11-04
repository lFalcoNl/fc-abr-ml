#!/usr/bin/env python3
"""Selected-window data of the drawn week (R14): contract shared with W3's builder.

    sel14_<week>.npz   ids int32 [M] (list ids: 0..N-1 enriched main sample in analysis order, N..N+R-1 replicate), names, cap [M,T] kb/s, rtt [M,T],
                       rtt_filled_s, hash_pos int64 (position in the whole week's hash order), stratum ('slow'/'normal')
    sel14_<week>.json  manifest: week, N, seed, replicate_each, status 'ok', fallback False, n_slow, n_normal, natural_slow_share, windows_seen, rule,
                       replicate {n_slow, n_normal, short}, npz_sha256, draw14_sha256

select_from_source(): classification + selection stage for ANY hash-ordered window source (trace-only draw14.is_slow, then draw14.enrich_select unchanged);
the whole-week builder streams the week through it, the RP13 test feeds it windows6_rp13.npz. load_selected() verifies the hash and returns abr Traces
built exactly like puffer6.load does.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Iterable

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "pipeline" / "r14" / "w4"))


def _sha(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def select_from_source(source: Iterable[tuple[str, Any, Any, Any]], week: str, n: int, seed: int, replicate_each: int = 250, keep_all_caps: bool = False):
    """source: iterable of (name, cap_kbps[T], rtt_ms[T], rtt_filled_s) in the week's HASH ORDER. Returns (rows, manifest); rows sorted by list id."""
    import draw14 as D
    names, caps, rtts, fills, flags = [], [], [], [], []
    for nm, cap, rtt, fl in source:               # whole week classified trace-only; only the selected rows are kept below (all are kept here for simplicity,
        names.append(nm); caps.append(np.asarray(cap, dtype=np.float64)); rtts.append(np.asarray(rtt, dtype=np.float64)); fills.append(fl)   # the streaming
        flags.append(D.is_slow(caps[-1]))         # builder drops the unselected ones as it goes)
    sel = D.enrich_select(flags, n, seed, replicate_each=replicate_each)
    if sel["status"] != "ok" or sel["fallback"] or sel["n"] != n:
        raise SystemExit(f"enrich_select not usable for N={n}: {json.dumps({k: sel.get(k) for k in ('status', 'fallback', 'n', 'n_slow', 'n_normal', 'slow_min')})}")
    rep = sel.get("replicate", {"windows": [], "short": False, "n_slow": 0, "n_normal": 0})
    picks = [(w["i"], w["hash_pos"], w["stratum"]) for w in sel["windows"]] + [(w["i"], w["hash_pos"], w["stratum"]) for w in rep["windows"]]
    picks.sort()
    if len({p[1] for p in picks}) != len(picks):
        raise SystemExit("a window is selected twice")
    rows = {"ids": np.array([p[0] for p in picks], dtype=np.int32), "names": np.array([names[p[1]] for p in picks]),
            "cap": np.array([caps[p[1]] for p in picks], dtype=np.float64), "rtt": np.array([rtts[p[1]] for p in picks], dtype=np.float64),
            "rtt_filled_s": np.array([fills[p[1]] for p in picks]), "hash_pos": np.array([p[1] for p in picks], dtype=np.int64),
            "stratum": np.array([p[2] for p in picks])}
    man = {"week": week, "N": n, "seed": seed, "replicate_each": replicate_each, "status": "ok", "fallback": False, "n_slow": sel["n_slow"], "n_normal": sel["n_normal"],
           "natural_slow_share": sel["natural_slow_share"], "windows_seen": len(names), "rule": sel["rule"],
           "replicate": {"n_slow": rep["n_slow"], "n_normal": rep["n_normal"], "short": rep["short"]},
           "draw14_sha256": _sha(HERE.parent / "pipeline" / "r14" / "w4" / "draw14.py")}
    return rows, man


def write_selected(prefix: Path, rows: dict, man: dict) -> Path:
    prefix = Path(prefix)
    npz = prefix.with_suffix(".npz")
    np.savez_compressed(npz, **rows)
    man = dict(man, npz_sha256=_sha(npz), n_rows=int(len(rows["ids"])))
    prefix.with_suffix(".json").write_text(json.dumps(man, indent=1) + "\n")
    return npz


def load_selected(prefix: Path, ids: list[int] | None = None) -> list[Any]:
    """Verify the npz against its manifest and return the windows of `ids` (list ids) as abr Traces, in the order of `ids`."""
    from abr.data.traces import Trace, TraceSample
    prefix = Path(prefix)
    npz, js = prefix.with_suffix(".npz"), prefix.with_suffix(".json")
    man = json.loads(js.read_text())
    if man.get("status") != "ok" or man.get("fallback"):
        raise SystemExit(f"{js.name}: status {man.get('status')!r} fallback {man.get('fallback')!r}: not a usable selection")
    if _sha(npz) != man["npz_sha256"]:
        raise SystemExit(f"{npz.name}: sha256 differs from the manifest: refusing")
    z = np.load(npz)
    pos = {int(i): k for k, i in enumerate(z["ids"])}
    want = list(ids) if ids is not None else sorted(pos)
    miss = [i for i in want if i not in pos]
    if miss:
        raise SystemExit(f"{npz.name}: ids not in the selection: {miss[:5]}")
    return [Trace(name=str(z["names"][pos[i]]), seed=0,
                  samples=tuple(TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0)
                                for b, r in zip(z["cap"][pos[i]], z["rtt"][pos[i]]))) for i in want]
