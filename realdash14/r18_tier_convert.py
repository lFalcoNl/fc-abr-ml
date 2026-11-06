#!/usr/bin/env python3
"""R18 (PRE-FREEZE, NOT REGISTERED): convert draw18's tier files to the selwin format play14 reads (PREFIX.npz, PREFIX.json, PREFIX_ids.json).
    python realdash14/r18_tier_convert.py --tier-dir DIR --out-prefix PREFIX [--name tierR]
draw17's real schema (W3, 21:xxZ; draw18 assumed identical, names/ids to be confirmed): <name>_windows.npz has exactly set [N], pos [N] int64, names [N], cap [N,240] kb/s, rtt [N,240] ms (no stratum, no rtt_filled_s);
<name>.json = {"source", "windows": [{i, set, pos, name, seed, stratum}], optionally n and npz_sha256}; windows[k] is npz row k. Window id = json i (unique int; R18: the list id = position 0..3999), stratum = json
stratum (authoritative, not re-derived). Refuses on any disagreement: sha256 (json npz_sha256 / <name>_windows.sha256), row count, names/set/pos vs json, duplicate ids."""
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14"))


def convert(tier_dir, out_prefix, name="tierR"):
    import selwin
    d = Path(tier_dir); npz, js, shaf = d / f"{name}_windows.npz", d / f"{name}.json", d / f"{name}_windows.sha256"
    man_in = json.loads(js.read_text()); sha_in = hashlib.sha256(npz.read_bytes()).hexdigest()
    for want, label in ((man_in.get("npz_sha256"), f"{name}.json npz_sha256"), ((shaf.read_text().split()[0] if shaf.exists() else None), shaf.name)):
        if want and want != sha_in: raise SystemExit(f"{npz.name}: sha256 {sha_in[:12]} differs from {label} {want[:12]}")
    z = np.load(npz, allow_pickle=True)
    for k in ("set", "pos", "names", "cap", "rtt"):
        if k not in z.files: raise SystemExit(f"{npz.name}: missing array {k!r} (has {z.files})")
    wins = man_in["windows"]; n = len(z["names"])
    if len(wins) != n or (man_in.get("n") is not None and int(man_in["n"]) != n): raise SystemExit(f"{name}: json has {len(wins)} windows (n {man_in.get('n')}), npz {n} rows")
    ids = [int(w["i"]) for w in wins]
    if len(set(ids)) != n: raise SystemExit(f"{name}.json: duplicate window ids")
    for k, w in enumerate(wins):
        if str(z["names"][k]) != w["name"] or str(z["set"][k]) != w["set"] or int(z["pos"][k]) != int(w["pos"]): raise SystemExit(f"{name}: row {k} disagrees with json window {w['i']} (name/set/pos)")
    strat = np.array([str(w["stratum"]) for w in wins])
    if not set(strat) <= {"slow", "normal"}: raise SystemExit(f"{name}.json: strata {sorted(set(strat))} not in slow/normal")
    cap = np.asarray(z["cap"], float); rtt = np.asarray(z["rtt"], float)
    if cap.shape[0] != n or rtt.shape != cap.shape: raise SystemExit(f"{npz.name}: shapes disagree")
    rows = {"ids": np.array(ids, np.int32), "names": np.array([str(x) for x in z["names"]]), "cap": cap, "rtt": rtt, "rtt_filled_s": np.zeros(n), "hash_pos": np.asarray(z["pos"], np.int64), "stratum": strat}
    man = {"kind": "list", "week": "r18tier", "N": n, "status": "ok", "fallback": False, "source": man_in.get("source"), "source_npz_sha256": sha_in, "source_json_sha256": hashlib.sha256(js.read_bytes()).hexdigest(),
           "n_slow": int((strat == "slow").sum()), "n_normal": int((strat == "normal").sum()), "sets": sorted({str(x) for x in z["set"]})}
    p = Path(out_prefix); p.parent.mkdir(parents=True, exist_ok=True); selwin.write_selected(p, rows, man); Path(str(p) + "_ids.json").write_text(json.dumps(ids))
    return man


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--tier-dir", required=True); ap.add_argument("--out-prefix", required=True); ap.add_argument("--name", default="tierR")
    a = ap.parse_args(); m = convert(a.tier_dir, a.out_prefix, a.name); print(f"{a.name}: {m['N']} windows ({m['n_slow']} slow, {m['n_normal']} normal) -> {a.out_prefix}.npz/.json/_ids.json")


if __name__ == "__main__":
    main()
