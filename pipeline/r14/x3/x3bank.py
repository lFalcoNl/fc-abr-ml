"""X3: the clean-pool forecaster banks of W3's f100 (progF/lc/lc_train.py, g8c recipe), rebuilt here in resumable parts because lc_train deletes its banks.
Same calls: forecast8._bank_part over the f100 positions (lists/subsets.json of W3 a800fd28) with g8c's behaviours (r1) / the ml6 DAgger policy with the r1
seed-0 net (dag, positions in g8c's dagger range).  Part j = positions pos[j::NP] (NP = 96 r1, 32 dag).  fut float32 as lc_train.
  (cd /home/user/fc-abr-fable/abr_v2 && python3 -I x3bank.py r1|dag K/N)      -> $X3_OUT/bank_f100/{r1,dag}/part_JJ.npz
  python3 -I x3bank.py r1s0                                                     -> $X3_OUT/bank_f100/rc8_f100r1_s0.pt (capacity6, g8c recipe, seed 1000)"""
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

FABLE = Path(os.environ.get("R15_FABLE", "/home/user/fc-abr-fable"))
sys.path[:0] = [str(FABLE / "pipeline"), str(FABLE / "abr_v2" / "src")]
OUT = Path(os.environ.get("X3_OUT", "/home/user/x3out")) / "bank_f100"
LC = Path(os.environ.get("X3_LC", "/home/user/x3lc"))
NP = {"r1": 96, "dag": 32}


def positions(stage, conf):
    pos = sorted(json.loads((LC / "subsets.json").read_text())["subsets"]["f100"]["positions"])
    assert not set(pos) & set(range(8000, 10000))
    if stage == "dag":
        pos = [p for p in pos if any(lo <= p < hi for lo, hi in conf["dagger"]["ranges"])]
    return pos


def main():
    import forecast8 as F8
    conf = json.loads((FABLE / "pipeline" / "p8_cycles" / "g8c.json").read_text())
    stage = sys.argv[1]
    if stage == "r1s0":                                       # lc_train.train_seed itself, on the bank rebuilt in lc_train's row order
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "w3" / "progF" / "lc"))
        import lc_train as T
        np.savez(OUT / "r1_merged.npz", **load_stage("r1", conf))
        print(json.dumps(T.train_seed((0, "f100r1", conf, [str(OUT / "r1_merged.npz")], str(OUT)))), flush=True)
        (OUT / "r1_merged.npz").unlink()
        return
    k, n = map(int, sys.argv[2].split("/"))
    pos = positions(stage, conf)
    if stage == "dag":
        net = OUT / "rc8_f100r1_s0.pt"
        assert net.exists()
        beh = {"dagger": {"kind": "ml6", "net_path": str(net), **conf["dagger"]["settings"]}}
    else:
        beh = conf["behaviours"]
    d = OUT / stage
    d.mkdir(parents=True, exist_ok=True)
    for j in range(NP[stage]):
        if j % n != k:
            continue
        f = d / f"part_{j:02d}.npz"
        if f.exists():
            continue
        t = time.time()
        r = F8._bank_part((pos[j::NP[stage]], beh, conf.get("features", "f6")))
        tmp = d / f"part_{j:02d}.tmp.npz"
        np.savez(tmp, x=r["x"].astype(np.float32), fut=r["fut"].astype(np.float32), group=r["group"].astype(np.int32))
        tmp.rename(f)
        print(f"{stage} part {j} {len(r['x'])} rows {time.time() - t:.0f}s", flush=True)


def load_stage(stage, conf):
    """All parts of a stage in lc_train's exact row order: lc_train.bank concatenates the parts pos[i::32] (WORKERS=4 -> 32 parts), i = 0..31, each in
    position order, and _bank_part writes a position's rows contiguously -> sort key (index % 32, index // 32) of the position in pos."""
    zs = [np.load(p) for p in sorted((OUT / stage).glob("part_??.npz"))]
    assert len(zs) == NP[stage], (stage, len(zs))
    x, fut, g = (np.concatenate([z[k] for z in zs]) for k in ("x", "fut", "group"))
    pos = positions(stage, conf)
    ix = {p: i for i, p in enumerate(pos)}
    gi = np.array([ix[int(v)] for v in g])
    o = np.lexsort((np.arange(len(g)), gi // 32, gi % 32))     # stable within a position
    return {"x": x[o], "fut": fut[o], "group": g[o].astype(np.int64)}


if __name__ == "__main__":
    main()
