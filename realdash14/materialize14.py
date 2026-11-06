#!/usr/bin/env python3
"""Window lists of W3's reserve_fresh / CONF / dev-week (holdout14b, stageB14) -> a selected-window file (selwin contract, kind 'list') for play14 --windows-npz.

    python realdash14/materialize14.py --spec LIST.json --out PREFIX [--npz-dir datasets/puffer]

Accepted spec shapes: reserve_fresh.json {"windows": {"slow": [[set, pos, name]...], "normal": [...]}}; conf.json {"windows": [{"set","pos","name","stratum"}...]};
devweek lists {"positions": [...], "names": [...], "slow": [bool...]} (set 'dev14'). Window data come from <npz-dir>/windows6_<set>.npz (names are verified).
Writes PREFIX.npz/.json (ids 0..M-1 in spec order, N = M, status ok) and PREFIX_ids.json. Only caps/rtts of the listed windows are copied; nothing is scored or read."""
import argparse, hashlib, json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import selwin  # noqa: E402


def items(spec: dict):
    w = spec.get("windows")
    if isinstance(w, dict):
        for stratum in ("slow", "normal"):
            for s, pos, name in w[stratum]:
                yield s, int(pos), name, stratum
    elif isinstance(w, list):
        for x in w:
            yield x["set"], int(x["pos"]), x["name"], x.get("stratum", "")
    elif "positions" in spec:
        for pos, name, sl in zip(spec["positions"], spec["names"], spec.get("slow", [None] * len(spec["names"]))):
            yield "dev14", int(pos), name, "" if sl is None else ("slow" if sl else "normal")
    else:
        raise SystemExit("unrecognised window-list shape")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True); ap.add_argument("--out", required=True); ap.add_argument("--npz-dir", default="datasets/puffer"); ap.add_argument("--limit", type=int, default=0, help="only the first LIMIT windows of the spec, in spec order (e.g. holdout14b: 500)")
    a = ap.parse_args()
    spec = json.loads(Path(a.spec).read_text())
    cache, rows = {}, {"names": [], "cap": [], "rtt": [], "rtt_filled_s": [], "hash_pos": [], "stratum": []}
    for n_it, (s, pos, name, stratum) in enumerate(items(spec)):
        if a.limit and n_it >= a.limit:
            break
        if s not in cache:
            z = np.load(Path(a.npz_dir) / f"windows6_{s}.npz")
            cache[s] = {k: z[k] for k in ("names", "cap", "rtt", "rtt_filled_s")}
        c = cache[s]
        if str(c["names"][pos]) != name:
            raise SystemExit(f"{s}[{pos}] is {c['names'][pos]!r}, the list says {name!r}")
        rows["names"].append(name); rows["cap"].append(c["cap"][pos]); rows["rtt"].append(c["rtt"][pos]); rows["rtt_filled_s"].append(c["rtt_filled_s"][pos])
        rows["hash_pos"].append(pos); rows["stratum"].append(stratum)
    m = len(rows["names"])
    arr = {"ids": np.arange(m, dtype=np.int32), "names": np.array(rows["names"]), "cap": np.array(rows["cap"], dtype=np.float64), "rtt": np.array(rows["rtt"], dtype=np.float64),
           "rtt_filled_s": np.array(rows["rtt_filled_s"]), "hash_pos": np.array(rows["hash_pos"], dtype=np.int64), "stratum": np.array(rows["stratum"])}
    man = {"kind": "list", "week": Path(a.spec).stem, "N": m, "status": "ok", "fallback": False, "spec_sha256": hashlib.sha256(Path(a.spec).read_bytes()).hexdigest(),
           "sets": sorted(cache)}
    npz = selwin.write_selected(Path(a.out), arr, man)
    Path(str(a.out) + "_ids.json").write_text(json.dumps(list(range(m))))
    print(f"{m} windows -> {npz}")


if __name__ == "__main__":
    main()
