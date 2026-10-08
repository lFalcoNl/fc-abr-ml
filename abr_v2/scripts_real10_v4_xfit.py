#!/usr/bin/env python3
"""v4 forecasters trained on more data, cross-fitted on the development pool.

The forecasters so far (onpbig, recipe of v2) learned only from the v1 TRAIN windows, which hold almost no
volatile 2 to 5 Mb/s mobile 4G, the regime that decides the v4 test (MALAYSIA_NOTES.md; d19/d20: there the
controller ties BOLA). Here each development window is scored only by forecasters that never saw its
recording:

* the development pool (879 windows) is split into two folds by RECORDING (blake2b of the recording name);
* ``train <fold> [seeds]``: forecasters trained on the v1 TRAIN windows plus the development windows of the
  OTHER fold, with the onpbig recipe (on-policy bank with rc_s0, hidden 256, 24 epochs), saved as
  evidence/real10/models/xf<fold>_s<seed>.pt;
* ``merge <run> <tagA> <tagB> <name>``: a dev run that scored variant tagA (forecasters xfA, never trained on
  fold A) and tagB (xfB) on every window becomes one cross-fitted column <name>: each window takes the
  column of the forecaster that did not see it. Written as <run>_xf/rows.json for the criterion scripts.

The Malaysian test set is never read. For the final test the same recipe is trained on the whole
development pool (fold "all"), recorded in the v4 RULE.md before scoring.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np

import scripts_real10_v4 as V4  # noqa: N812

V1 = V4.V2.V1
SEEDS = (0, 1, 2, 3, 4)
ONPOLICY = "evidence/real10/models/rc_s0.pt"


def recording(name: str) -> str:
    return name.split("#")[0]


def fold_of(name: str) -> str:
    return "A" if hashlib.blake2b(recording(name).encode(), digest_size=4).digest()[0] % 2 == 0 else "B"


def extra_norway_outside_dev() -> list:
    """Expanded Norway HSDPA recordings with NO window in the development pool (the v2 external pool came
    from this release, so 149 of its 248 windows are development windows; whole recordings are excluded)."""
    from abr.data.real_traces import load_extra, recording_digest, windows
    suite, _, _ = V4.dev_pool()
    dev = {recording_digest(w) for _, w in suite}
    keep = [t for t in load_extra(V4.ROOT.parent) if t.name.startswith("norway_3g_full")
            and not any(recording_digest(w) in dev for w in windows([t], V4.WINDOW_S))]
    return windows(keep, V4.WINDOW_S)


def cmd_train(fold: str, seeds: tuple[int, ...] = SEEDS) -> None:
    from concurrent.futures import ProcessPoolExecutor
    scen, splits = V1.load_split()
    recs = [w for _, w in V1.suite_of(scen, splits, "train")]
    suite, _, _ = V4.dev_pool()
    gen = "xf"
    if fold.endswith("2"):            # generation 2: also the expanded Norway recordings outside the pool
        fold, gen = fold[:-1], "xf2"
    dev = [w for _, w in suite if fold == "all" or fold_of(w.name) != fold]
    print(f"[xfit {fold}] {len(recs)} v1 TRAIN windows + {len(dev)} development windows "
          f"(fold {fold} held out)", flush=True)
    if gen == "xf2":
        extra = extra_norway_outside_dev()
        print(f"[xfit {fold}] + {len(extra)} expanded-Norway windows outside the development pool", flush=True)
        dev = dev + extra
    data = recs + dev
    w = V1.workers()
    with ProcessPoolExecutor(w) as ex:
        parts = list(ex.map(V4.V2._bank_part_onpolicy, [(data[i::w], ONPOLICY) for i in range(w)]))
    x = np.concatenate([p[0] for p in parts]).astype(np.float32)
    fut = np.concatenate([p[1] for p in parts]).astype(np.float32)
    print(f"[xfit {fold}] bank: {x.shape[0]} situations", flush=True)
    out = {}
    for s in seeds:
        path = V1.train_forecaster(f"{gen}{fold}", x[:, :9], fut, int(s), 24, 256)
        out[path] = {"fold": fold, "generation": gen, "seed": int(s), "sha256": V4.V3.sha256(Path(path))}
        print(f"[xfit {fold}] saved {path}", flush=True)
    m = V4.OUT / "xfit_models.json"
    prev = json.loads(m.read_text()) if m.exists() else {}
    m.write_text(json.dumps({**prev, **out}, indent=1))


def cmd_merge_all(run: str) -> None:
    """Merge every pair <x>_xA / <x>_xB of a dev run into <x>_xf (one output: <run>_xf)."""
    src = V4.OUT / "dev" / run
    d = json.loads((src / "rows.json").read_text())
    pairs = sorted(t[:-3] for t in d["specs"] if t.endswith("_xA") and t[:-3] + "_xB" in d["specs"])
    extra = [n for n in d["rows"][0]["m"] if n not in d["specs"] and n not in V4._ORIG_NAMES]
    V4.add_competitors(extra)
    rows = []
    for r in d["rows"]:
        m = dict(r["m"])
        for x in pairs:
            m[x + "_xf"] = m[x + "_xA"] if fold_of(r["name"]) == "A" else m[x + "_xB"]
        drop = {x + s for x in pairs for s in ("_xA", "_xB")}
        rows.append({**r, "m": {k: v for k, v in m.items() if k not in drop}})
    specs = {k: v for k, v in d["specs"].items() if not (k.endswith("_xA") or k.endswith("_xB"))}
    for x in pairs:
        specs[x + "_xf"] = {"cross_fitted": [d["specs"][x + "_xA"], d["specs"][x + "_xB"]]}
    scopes = {"all": rows, "irish4g": [r for r in rows if r["part"] == "irish4g"],
              "v3pool": [r for r in rows if r["part"] != "irish4g"]}
    ws = {sc: {t: V4.V3.weak_spots(sr, t) for t in specs} for sc, sr in scopes.items()}
    out = V4.OUT / "dev" / f"{run}_xf"
    out.mkdir(parents=True, exist_ok=True)
    (out / "rows.json").write_text(json.dumps({"rows": rows, "specs": specs, "weak_spots": ws}, indent=0))
    print(f"[xfit] merged {len(pairs)} pairs -> {out / 'rows.json'}", flush=True)


def cmd_merge(run: str, tag_a: str, tag_b: str, name: str) -> None:
    src = V4.OUT / "dev" / run
    d = json.loads((src / "rows.json").read_text())
    # the weak-spot checks read the competitor list from the module: register every learned competitor
    # present in the rows (Pensieve), or the recomputed checks would silently compare against the 7 only
    extra = [n for n in d["rows"][0]["m"] if n not in d["specs"] and n not in V4._ORIG_NAMES]
    V4.add_competitors(extra)
    rows = []
    for r in d["rows"]:
        m = dict(r["m"])
        m[name] = m[tag_a] if fold_of(r["name"]) == "A" else m[tag_b]
        rows.append({**r, "m": {k: v for k, v in m.items() if k not in (tag_a, tag_b)}})
    specs = {k: v for k, v in d["specs"].items() if k not in (tag_a, tag_b)}
    specs[name] = {"cross_fitted": [d["specs"][tag_a], d["specs"][tag_b]]}
    scopes = {"all": rows, "irish4g": [r for r in rows if r["part"] == "irish4g"],
              "v3pool": [r for r in rows if r["part"] != "irish4g"]}
    ws = {sc: {t: V4.V3.weak_spots(sr, t) for t in specs} for sc, sr in scopes.items()}
    out = V4.OUT / "dev" / f"{run}_xf"
    out.mkdir(parents=True, exist_ok=True)
    (out / "rows.json").write_text(json.dumps({"rows": rows, "specs": specs, "weak_spots": ws}, indent=0))
    print(f"[xfit] merged {tag_a}/{tag_b} -> {name}: {out / 'rows.json'}", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "train":
        cmd_train(sys.argv[2], tuple(int(s) for s in sys.argv[3].split(",")) if len(sys.argv) > 3 else SEEDS)
    elif sys.argv[1] == "merge_all":
        cmd_merge_all(sys.argv[2])
    elif sys.argv[1] == "merge":
        cmd_merge(*sys.argv[2:6])
    else:
        sys.exit(f"unknown command {sys.argv[1]}")
