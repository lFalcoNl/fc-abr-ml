#!/usr/bin/env python3
"""R19 (PRE-FREEZE, NOT REGISTERED): convert draw19's output files to the selwin format play14 reads (PREFIX.npz, PREFIX.json, PREFIX_ids.json).
    python realdash14/r19_tier_convert.py --tier-dir DIR --out-prefix PREFIX [--name draw19]
Inputs (draw19.py names): draw19.json = {"source", "n", "npz_sha256", "windows": [{i, set, pos, name, stratum, seed, month}]} (window k = npz row k, list id i = k = 0..n-1), draw19_windows.npz (set, pos, names, cap, rtt),
draw19_windows.sha256, optionally DRAW19.json. REFUSES unless npz_sha256 and n are present in draw19.json and match the npz and draw19_windows.sha256, ids are exactly 0..n-1, name/set/pos agree row by row, the json stratum equals
draw14.is_slow(cap) for every window, and (if DRAW19.json is present) its draw19 {n, slow, npz_sha256} agree."""
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14"))


def convert(tier_dir, out_prefix, name="draw19"):
    import selwin
    d = Path(tier_dir); npz, js, shaf = d / f"{name}_windows.npz", d / f"{name}.json", d / f"{name}_windows.sha256"
    man_in = json.loads(js.read_text()); sha_in = hashlib.sha256(npz.read_bytes()).hexdigest()
    if not man_in.get("npz_sha256") or man_in.get("n") is None: raise SystemExit(f"{js.name}: npz_sha256 and n must be present in the list json (draw19 writes them); refusing")
    if not shaf.exists(): raise SystemExit(f"{shaf.name} missing; refusing")
    for want, label in ((man_in["npz_sha256"], f"{js.name} npz_sha256"), (shaf.read_text().split()[0], shaf.name)):
        if want != sha_in: raise SystemExit(f"{npz.name}: sha256 {sha_in[:12]} differs from {label} {want[:12]}")
    z = np.load(npz, allow_pickle=True)
    for k in ("set", "pos", "names", "cap", "rtt"):
        if k not in z.files: raise SystemExit(f"{npz.name}: missing array {k!r} (has {z.files})")
    wins = man_in["windows"]; n = len(z["names"])
    if len(wins) != n or int(man_in["n"]) != n: raise SystemExit(f"{name}: json has {len(wins)} windows (n {man_in['n']}), npz {n} rows")
    ids = [int(w["i"]) for w in wins]
    if ids != list(range(n)): raise SystemExit(f"{name}.json: window ids must be exactly 0..{n - 1} in npz row order (list id = position)")
    for k, w in enumerate(wins):
        if str(z["names"][k]) != w["name"] or str(z["set"][k]) != w["set"] or int(z["pos"][k]) != int(w["pos"]): raise SystemExit(f"{name}: row {k} disagrees with json window {w['i']} (name/set/pos)")
    strat = np.array([str(w["stratum"]) for w in wins])
    if not set(strat) <= {"slow", "normal"}: raise SystemExit(f"{name}.json: strata {sorted(set(strat))} not in slow/normal")
    cap = np.asarray(z["cap"], float); rtt = np.asarray(z["rtt"], float)
    if cap.shape[0] != n or rtt.shape != cap.shape: raise SystemExit(f"{npz.name}: shapes disagree")
    sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "w4")); import draw14 as D        # the registered strict-slow rule re-derived from the capacity: must equal the json stratum
    rederived = np.array(["slow" if D.is_slow(c) else "normal" for c in cap])
    if (rederived != strat).any(): raise SystemExit(f"{name}: stratum of {int((rederived != strat).sum())} windows disagrees with draw14.is_slow(cap) (first rows {np.flatnonzero(rederived != strat)[:5].tolist()}); refusing")
    dj = d / "DRAW19.json"
    if dj.exists():                                         # cross-check against the draw record when it travels with the tier files
        rec = json.loads(dj.read_text()).get("draw19") or {}
        if rec and (int(rec.get("n", -1)) != n or rec.get("npz_sha256") != sha_in or int(rec.get("slow", -1)) != int((strat == "slow").sum())): raise SystemExit("DRAW19.json draw19 {n, slow, npz_sha256} disagrees with the tier files; refusing")
    rows = {"ids": np.array(ids, np.int32), "names": np.array([str(x) for x in z["names"]]), "cap": cap, "rtt": rtt, "rtt_filled_s": np.zeros(n), "hash_pos": np.asarray(z["pos"], np.int64), "stratum": strat}
    man = {"kind": "list", "week": "r19tier", "N": n, "status": "ok", "fallback": False, "source": man_in.get("source"), "source_npz_sha256": sha_in, "source_json_sha256": hashlib.sha256(js.read_bytes()).hexdigest(),
           "n_slow": int((strat == "slow").sum()), "n_normal": int((strat == "normal").sum()), "sets": sorted({str(x) for x in z["set"]})}
    p = Path(out_prefix); p.parent.mkdir(parents=True, exist_ok=True); selwin.write_selected(p, rows, man); Path(str(p) + "_ids.json").write_text(json.dumps(ids))
    return man


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--tier-dir", required=True); ap.add_argument("--out-prefix", required=True); ap.add_argument("--name", default="draw19")
    a = ap.parse_args(); m = convert(a.tier_dir, a.out_prefix, a.name); print(f"{a.name}: {m['N']} windows ({m['n_slow']} slow, {m['n_normal']} normal) -> {a.out_prefix}.npz/.json/_ids.json")


if __name__ == "__main__":
    main()
