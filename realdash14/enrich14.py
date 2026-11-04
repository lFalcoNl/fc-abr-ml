#!/usr/bin/env python3
"""Coordinator step (once): selection stage on a hash-ordered window source -> sel14_<week>.npz/.json (see selwin.py). For the drawn week the whole-week builder
(W3's shared script) streams the week through selwin.select_from_source; this CLI feeds the same stage from an existing windows6_<split>.npz (RP13 test).

    cd abr_v2 && PYTHONPATH=$PWD/src:$PWD/../pipeline python ../realdash14/enrich14.py --source-npz ../datasets/puffer/windows6_rp13.npz --week rp13 --n 250 --seed 14 \
        --replicate-each 10 --out /tmp/sel14_rp13
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np  # noqa: E402
import selwin  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source-npz", required=True)
    ap.add_argument("--week", required=True)
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--replicate-each", type=int, default=250)
    ap.add_argument("--out", required=True, help="prefix of sel14_<week>.npz / .json")
    a = ap.parse_args()
    z = np.load(a.source_npz)
    names, cap, rtt, fill = z["names"], z["cap"], z["rtt"], z["rtt_filled_s"]      # each key access decompresses the whole array: read once
    src = ((str(names[i]), cap[i], rtt[i], fill[i]) for i in range(len(names)))
    rows, man = selwin.select_from_source(src, a.week, a.n, a.seed, a.replicate_each)
    npz = selwin.write_selected(Path(a.out), rows, man)
    print(f"{len(rows['ids'])} windows -> {npz} (slow {man['n_slow']}, normal {man['n_normal']}, replicate {man['replicate']}, windows seen {man['windows_seen']})")


if __name__ == "__main__":
    main()
