"""Learning curve, sharded f100 (coordinator 14:02Z): the bank build split over runners; trainings unchanged (lc_train.train_seed = forecast8's).
  bank  TAG ROUND K N   build shard K of N of the ROUND bank (r1: the subset's positions; r2: the subset's positions inside g8c's dagger range,
                        rolled out by ml6 with the round-1 seed-0 net models/TAG/rc8_TAGr1_s0.pt) = contiguous position range K; saved as compressed
                        chunks bank/TAG_ROUND_kKK_cCC.npz (<= CHUNK rows each)
  train TAG SEED WHAT   WHAT r1: train round-1 seed SEED on all r1 chunks; final: train final seed SEED on r1 + r2 chunks; chunks concatenated in
                        (round, shard, chunk) order; then models/TAG/rc8_lc_sSEED.pt = the final net
Bank rows of a shard are in forecast8's _bank_part order for that range (one job per WORKERS*8 interleaved slice of the range, concatenated)."""
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lc_train as LT  # noqa: E402

CHUNK = 200_000
BANK = HERE / "bank"


def positions(tag, rnd, conf):
    pos = sorted(json.loads((HERE / "lists" / "subsets.json").read_text())["subsets"][tag]["positions"])
    if rnd == "r2":
        pos = [p for p in pos if any(lo <= p < hi for lo, hi in conf["dagger"]["ranges"])]
    return pos


def bank(tag, rnd, k, n):
    conf = json.loads((LT.FABLE / "pipeline" / "p8_cycles" / "g8c.json").read_text())
    fset = conf.get("features", "f6")
    pos = positions(tag, rnd, conf)
    lo, hi = len(pos) * k // n, len(pos) * (k + 1) // n
    pk = pos[lo:hi]
    if rnd == "r1":
        beh = conf["behaviours"]
    else:
        d = conf["dagger"]
        beh = {"dagger": {"kind": "ml8" if fset == "f8" else "ml6", "net_path": str(HERE / "models" / tag / f"rc8_{tag}r1_s0.pt"), **d["settings"]}}
    workers = int(os.environ.get("WORKERS", "4"))
    parts = [p for p in (pk[i::workers * 8] for i in range(workers * 8)) if p]
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(LT.F8._bank_part, [(p, beh, fset) for p in parts]))
    z = {key: np.concatenate([r[key] for r in res]) for key in ("x", "fut", "group")}
    BANK.mkdir(exist_ok=True)
    for c, s in enumerate(range(0, len(z["x"]), CHUNK)):
        np.savez_compressed(BANK / f"{tag}_{rnd}_k{k:02d}_c{c:02d}.npz", **{key: v[s:s + CHUNK] for key, v in z.items()})
    print(f"[lc_shard] {tag} {rnd} shard {k}/{n}: positions {lo}..{hi - 1} ({len(pk)}), rows {len(z['x'])}", flush=True)


def train(tag, seed, what):
    conf = json.loads((LT.FABLE / "pipeline" / "p8_cycles" / "g8c.json").read_text())
    rounds = ["r1"] if what == "r1" else ["r1", "r2"]
    files = []
    for r in rounds:
        fs = sorted(BANK.glob(f"{tag}_{r}_k*_c*.npz"))
        assert fs, (tag, r)
        merged = BANK / f"_{tag}_{r}_merged.npz"
        if not merged.exists():
            zs = [np.load(f) for f in fs]
            np.savez(merged, **{key: np.concatenate([z[key] for z in zs]) for key in ("x", "fut", "group")})
        files.append(str(merged))
    out = HERE / "models" / tag
    out.mkdir(parents=True, exist_ok=True)
    name = f"{tag}r1" if what == "r1" else tag
    res = LT.train_seed((int(seed), name, conf, files, str(out)))
    if what == "final":
        (out / f"rc8_lc_s{seed}.pt").write_bytes((out / f"rc8_{tag}_s{seed}.pt").read_bytes())
    (out / f"train_{name}_s{seed}.json").write_text(json.dumps(res))
    print(f"[lc_shard] trained {name} s{seed}: {res}", flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "bank":
        bank(sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]))
    else:
        train(sys.argv[2], sys.argv[3], sys.argv[4])
