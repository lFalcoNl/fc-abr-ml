"""R14 X1 N4: R15-0's sharded forecaster recipe (W3 progF/lc/lc_shard.py, unchanged, imported) with the 8 N4 inputs (x1/n4feat.py) in every bank
rollout and forecaster call.  Positions = R15-0's r150 (lists/subsets_r15.json), outputs under x1/n4/{bank,models}/r150n4*.  Same rng, seeds,
shards, bank_max, epochs as R15-0: the only difference is the 36-input feature vector.
  python3 -I n4_shard.py bank r150n4 r1|r2 K N   |   python3 -I n4_shard.py train r150n4 SEED r1|final      (cwd: fable abr_v2, as lc_shard)"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LC = HERE.parents[1] / "w3" / "progF" / "lc"
sys.path[:0] = [str(LC), str(HERE.parent)]
import lc_shard as LS  # noqa: E402
import n4feat  # noqa: E402

n4feat.install_bank()                     # bank: fetch recorder + per-rollout reset + 36-input features6; train: harmless
_pos0 = LS.positions


def _positions(tag, rnd, conf):
    h, LS.HERE = LS.HERE, LC                                      # the position lists live in W3's lc/lists
    try:
        return _pos0("r150" if tag == "r150n4" else tag, rnd, conf)
    finally:
        LS.HERE = h


LS.positions = _positions
LS.HERE, LS.BANK = HERE, HERE / "bank"



def train_stream(tag, seed, what, srcs):
    """W3's lc_shard.train_stream (R15-0 amendment 21:05Z: chunks read from the shard branches in memory, same order, forecast8's own subsample,
    identical rows to train()) for x1/n4/bank paths; models under x1/n4/models/<tag>."""
    import hashlib
    import io
    import json
    import os
    import subprocess
    import numpy as np
    import torch
    conf = json.loads((LS.LT.FABLE / "pipeline" / "p8_cycles" / "g8c.json").read_text())
    rounds = ["r1"] if what == "r1" else ["r1", "r2"]
    root = HERE.parents[3]
    loc = {}
    for b in srcs:
        subprocess.run(["git", "-C", str(root), "fetch", "-q", "origin", b], check=True)
        for f in subprocess.run(["git", "-C", str(root), "ls-tree", "-r", "--name-only", f"origin/{b}"], check=True, capture_output=True, text=True).stdout.split():
            n = Path(f).name
            if f"/x1/n4/bank/{tag}_" in f and n.endswith(".npz") and n.split("_")[1] in rounds:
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
    assert x.shape[1] == n4feat.D_N4, x.shape
    torch.set_num_threads(int(os.environ.get("TORCH_THREADS", "1")))
    from abr.training.capacity6 import save, train as _train
    name = f"{tag}r1" if what == "r1" else tag
    k = int(seed)
    net, meta = _train(x, fut, grp, seed=1000 + k, hidden=conf["hidden"], epochs=conf["epochs"],
                       log=lambda s_: print(f"[n4 {name} s{k}] {s_}", flush=True), grid=np.asarray(conf["grid"], dtype=np.float64))
    out = HERE / "models" / tag
    out.mkdir(parents=True, exist_ok=True)
    pt = out / f"rc8_{name}_s{k}.pt"
    save(str(pt), net, {**meta, "seed": 1000 + k, "banks": names})
    if what == "final":
        (out / f"rc8_lc_s{k}.pt").write_bytes(pt.read_bytes())
    res = {"seed": k, "net": str(pt), "sha256": hashlib.sha256(pt.read_bytes()).hexdigest(), "val_pinball": meta["val_pinball"], "n_bank": int(len(x)),
           "n_bank_total": tot, "chunks": len(names), "streamed": True}
    (out / f"train_{name}_s{k}.json").write_text(json.dumps(res))
    print(f"[n4] trained {name} s{k}: {res}", flush=True)


if __name__ == "__main__":
    assert sys.argv[2] == "r150n4"
    if sys.argv[1] == "bank":
        LS.bank(sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]))
    else:
        train_stream(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5].split(","))
