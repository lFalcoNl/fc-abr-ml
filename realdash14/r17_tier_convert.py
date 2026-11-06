#!/usr/bin/env python3
"""R17 C2: convert draw17's tier outputs (tier<T>.json + tier<T>_windows.npz) to the selwin format that play14 --windows-npz reads (PREFIX.npz, PREFIX.json, PREFIX_ids.json).
    python realdash14/r17_tier_convert.py --tier-dir DIR --tier S|G --out-prefix PREFIX
Assumed draw17 schema (to be confirmed by W3 BEFORE any draw; the test uses a synthetic file in exactly this format): tier<T>_windows.npz holds names [N] ('puffer/<rec>#<offset>'), cap [N,T] kb/s,
rtt [N,T] ms, and optionally set [N], pos [N] (position in that set's hash order), stratum [N] ('slow'|'normal'), rtt_filled_s [N]; tier<T>.json is the draw manifest (kept by hash only).
Window id (list id) = row index 0..N-1 in the npz order. The stratum comes from the npz when present, else draw14.is_slow(cap) ('slow' = strict-slow, W1's rule). Verifies the npz against the sha256 in the json when
the json carries one ('npz_sha256')."""
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14")); sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "w4"))


def convert(tier_dir, tier, out_prefix):
    import selwin
    d = Path(tier_dir); npz, js = d / f"tier{tier}_windows.npz", d / f"tier{tier}.json"
    man_in = json.loads(js.read_text()); sha_in = hashlib.sha256(npz.read_bytes()).hexdigest()
    if man_in.get("npz_sha256") and man_in["npz_sha256"] != sha_in: raise SystemExit(f"{npz.name}: sha256 {sha_in[:12]} differs from tier{tier}.json npz_sha256 {man_in['npz_sha256'][:12]}")
    z = np.load(npz, allow_pickle=True)
    for k in ("names", "cap", "rtt"):
        if k not in z.files: raise SystemExit(f"{npz.name}: missing array {k!r} (has {z.files})")
    n = len(z["names"]); cap = np.asarray(z["cap"], float); rtt = np.asarray(z["rtt"], float)
    if cap.shape[0] != n or rtt.shape != cap.shape: raise SystemExit(f"{npz.name}: shapes names {n}, cap {cap.shape}, rtt {rtt.shape} disagree")
    if "stratum" in z.files: strat = np.array([str(x) for x in z["stratum"]])
    else:
        import draw14 as D
        strat = np.array(["slow" if D.is_slow(c) else "normal" for c in cap])
    rows = {"ids": np.arange(n, dtype=np.int32), "names": np.array([str(x) for x in z["names"]]), "cap": cap, "rtt": rtt,
            "rtt_filled_s": np.asarray(z["rtt_filled_s"], float) if "rtt_filled_s" in z.files else np.zeros(n), "hash_pos": np.asarray(z["pos"], np.int64) if "pos" in z.files else np.arange(n, dtype=np.int64), "stratum": strat}
    man = {"kind": "list", "week": f"r17tier{tier}", "N": n, "status": "ok", "fallback": False, "source": "draw17", "source_npz_sha256": sha_in, "source_json_sha256": hashlib.sha256(js.read_bytes()).hexdigest(),
           "n_slow": int((strat == "slow").sum()), "n_normal": int((strat == "normal").sum()), "sets": sorted({str(x) for x in z["set"]}) if "set" in z.files else None}
    p = Path(out_prefix); p.parent.mkdir(parents=True, exist_ok=True); selwin.write_selected(p, rows, man); Path(str(p) + "_ids.json").write_text(json.dumps([int(i) for i in rows["ids"]]))
    return man


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--tier-dir", required=True); ap.add_argument("--tier", choices=("S", "G"), required=True); ap.add_argument("--out-prefix", required=True)
    a = ap.parse_args(); m = convert(a.tier_dir, a.tier, a.out_prefix); print(f"tier {a.tier}: {m['N']} windows ({m['n_slow']} slow, {m['n_normal']} normal) -> {a.out_prefix}.npz/.json/_ids.json")


if __name__ == "__main__":
    main()
