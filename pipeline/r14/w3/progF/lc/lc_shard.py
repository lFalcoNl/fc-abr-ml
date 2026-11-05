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


def _cache_puffer6_load():
    """R15-0: the extended train6 file (train6 + train15x, 135000 windows) is large; puffer6.load re-reads cap/rtt from the npz for EVERY window.
    Same function with the split's arrays read once per process (identical Trace objects); forked bank workers inherit it."""
    import puffer6
    if getattr(puffer6.load, "_cached", False):
        return
    f0, memo = puffer6.load, {}

    def load(split, positions=None):
        if split not in puffer6.OPEN and not puffer6.SEALED_OK:
            return f0(split, positions)
        from abr.data.traces import Trace, TraceSample
        if split not in memo:
            z = np.load(puffer6.CACHE / f"windows6_{split}.npz")
            memo[split] = (z["names"], z["cap"], z["rtt"])
        nm, cap, rtt = memo[split]
        idx = list(positions) if positions is not None else range(len(nm))
        return [Trace(name=str(nm[i]), seed=0, samples=tuple(TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0,
                                                                          packet_loss=0.0, cross_traffic=0.0) for b, r in zip(cap[i], rtt[i]))) for i in idx]
    load._cached = True
    puffer6.load = load


_cache_puffer6_load()


def positions(tag, rnd, conf):
    subs = json.loads((HERE / "lists" / "subsets.json").read_text())["subsets"]
    if tag not in subs:                                         # R15-0 (r15_lists.py)
        subs = json.loads((HERE / "lists" / "subsets_r15.json").read_text())["subsets"]
    pos = sorted(subs[tag]["positions"])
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


def train_stream(tag, seed, what, srcs):
    """R15-0 (bank too large for a runner's disk): the chunks are read straight from the shard branches (git show, in memory), in the same order as
    train() concatenates them (sorted chunk names, r1 before r2); forecast8._train_seed's subsample (rng 1000+seed over the concatenation) is drawn once
    the chunk lengths are known, the selected rows are gathered chunk by chunk, and the net is trained on exactly those rows (identical to train())."""
    import io
    import subprocess
    import torch
    conf = json.loads((LT.FABLE / "pipeline" / "p8_cycles" / "g8c.json").read_text())
    rounds = ["r1"] if what == "r1" else ["r1", "r2"]
    root = HERE.parents[4]
    loc = {}
    for b in srcs:
        subprocess.run(["git", "-C", str(root), "fetch", "-q", "origin", b], check=True)
        for f in subprocess.run(["git", "-C", str(root), "ls-tree", "-r", "--name-only", f"origin/{b}"], check=True, capture_output=True, text=True).stdout.split():
            n = Path(f).name
            if f"/lc/bank/{tag}_" in f and n.endswith(".npz") and n.split("_")[1] in rounds:
                loc[n] = (b, f)
    names = sorted(loc, key=lambda n: (rounds.index(n.split("_")[1]), n))
    show = lambda n: np.load(io.BytesIO(subprocess.run(["git", "-C", str(root), "show", f"origin/{loc[n][0]}:{loc[n][1]}"], check=True,   # noqa: E731
                                                       capture_output=True).stdout))
    lens = [len(show(n)["group"]) for n in names]
    tot = int(sum(lens))
    rng = np.random.default_rng(1000 + int(seed))
    keep = np.sort(rng.choice(tot, size=conf["bank_max"], replace=False)) if tot > conf["bank_max"] else np.arange(tot)
    off = np.cumsum([0] + lens)
    parts = {k_: [] for k_ in ("x", "fut", "group")}
    for j, n in enumerate(names):
        sel = keep[(keep >= off[j]) & (keep < off[j + 1])] - off[j]
        if len(sel):
            z = show(n)
            for k_ in parts:
                parts[k_].append(z[k_][sel])
    x, fut, grp = (np.concatenate(parts[k_]) for k_ in ("x", "fut", "group"))
    torch.set_num_threads(int(os.environ.get("TORCH_THREADS", "1")))
    from abr.training.capacity6 import save, train as _train
    name = f"{tag}r1" if what == "r1" else tag
    k = int(seed)
    net, meta = _train(x, fut, grp, seed=1000 + k, hidden=conf["hidden"], epochs=conf["epochs"],
                       log=lambda s_: print(f"[lc {name} s{k}] {s_}", flush=True), grid=np.asarray(conf["grid"], dtype=np.float64))
    out = HERE / "models" / tag
    out.mkdir(parents=True, exist_ok=True)
    pt = out / f"rc8_{name}_s{k}.pt"
    save(str(pt), net, {**meta, "seed": 1000 + k, "banks": names})
    import hashlib
    res = {"seed": k, "net": str(pt), "sha256": hashlib.sha256(pt.read_bytes()).hexdigest(), "val_pinball": meta["val_pinball"], "n_bank": int(len(x)),
           "n_bank_total": tot, "chunks": len(names), "streamed": True}
    if what == "final":
        (out / f"rc8_lc_s{k}.pt").write_bytes(pt.read_bytes())
    (out / f"train_{name}_s{k}.json").write_text(json.dumps(res))
    print(f"[lc_shard] trained {name} s{k} (streamed {len(names)} chunks, {tot} rows): {res}", flush=True)


def train(tag, seed, what):
    conf = json.loads((LT.FABLE / "pipeline" / "p8_cycles" / "g8c.json").read_text())
    rounds = ["r1"] if what == "r1" else ["r1", "r2"]
    files = []
    allf = []
    for r in rounds:
        fs = sorted(BANK.glob(f"{tag}_{r}_k*_c*.npz"))
        assert fs, (tag, r)
        allf += fs
    lens = [len(np.load(f)["group"]) for f in allf]
    n = int(sum(lens))
    if n > conf["bank_max"]:                                    # R15-0 (bank too large to merge): forecast8._train_seed's OWN subsample, drawn here over the
        rng = np.random.default_rng(1000 + int(seed))           # same concatenation (rounds, shards, chunks in order) with the same rng; train_seed then
        keep = np.sort(rng.choice(n, size=conf["bank_max"], replace=False))      # sees exactly bank_max rows and draws nothing -> identical training set
        off = np.cumsum([0] + lens)
        parts = {k_: [] for k_ in ("x", "fut", "group")}
        for j, f in enumerate(allf):
            sel = keep[(keep >= off[j]) & (keep < off[j + 1])] - off[j]
            if len(sel):
                z = np.load(f)
                for k_ in parts:
                    parts[k_].append(z[k_][sel])
        merged = BANK / f"_{tag}_{what}_s{seed}_sub.npz"
        np.savez(merged, **{k_: np.concatenate(v) for k_, v in parts.items()})
        files.append(str(merged))
    else:
        for r in rounds:
            fs = sorted(BANK.glob(f"{tag}_{r}_k*_c*.npz"))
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
    elif os.environ.get("R15_BANK_SRCS"):
        train_stream(sys.argv[2], sys.argv[3], sys.argv[4], os.environ["R15_BANK_SRCS"].split(","))
    else:
        train(sys.argv[2], sys.argv[3], sys.argv[4])
