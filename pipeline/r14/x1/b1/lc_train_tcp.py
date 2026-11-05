"""R14 X1 B1: W3 progF/lc/lc_train.py (copied at 9f593870) with the TCP_INFO inputs of x1/tcpfeat.py installed in every bank/DAgger rollout and the
output under x1/b1/models/<TAG>tcp.  Only the feature set and paths differ.  ORIGINAL DOC: Forecaster learning curve, training of one subset (owner task 13:00Z; LEDGER pre-registration).  Development only.

The g8c recipe unchanged (fc-abr-fable pipeline/forecast8.py with pipeline/p8_cycles/g8c.json, read as is): bank round 1 = the five behaviours rolled out
under rule A1 on the subset's positions (features6 with context, 64-s future / lvl, group = position), 5 seeds trained (capacity6.train, seed 1000+k,
hidden/epochs/grid/bank_max of g8c); DAgger round = the 'ml6' policy with the round-1 seed-0 net and g8c's dagger settings rolled out on the subset's
positions inside g8c's dagger range (0..7999); the 5 final seeds trained from scratch on both banks.  forecast8's own functions are called
(_bank_part, capacity6 train/save); only the position list and the output directory differ.  Banks are deleted after training (disk).
  WORKERS=4 TRAIN_WORKERS=1 python3 -I lc_train.py TAG      (TAG in lists/subsets.json: f25a f25b f50a f50b) -> models/TAG/rc8_lc_s{0..4}.pt + TAG.json"""
import hashlib
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
FABLE = Path(os.environ.get("R15_FABLE", "/home/user/fc-abr-fable"))
sys.path[:0] = [str(FABLE / "pipeline"), str(FABLE / "abr_v2" / "src")]
import forecast8 as F8  # noqa: E402
sys.path.insert(0, str(HERE.parent))
import tcpfeat  # noqa: E402
tcpfeat.install()
_ro = F8.rollout_a1


def _rollout_tcp(policy, trace, ladder, on_decision):
    tcpfeat.set_world(trace)
    return _ro(policy, trace, ladder, on_decision)


F8.rollout_a1 = _rollout_tcp
LCDIR = HERE.parents[1] / "w3" / "progF" / "lc"

N_SEEDS = 5


def bank(behaviours, pos, path, fset):
    workers = int(os.environ.get("WORKERS", "4"))
    parts = [pos[i::workers * 8] for i in range(workers * 8)]
    parts = [p for p in parts if p]
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(F8._bank_part, [(p, behaviours, fset) for p in parts]))
    np.savez(path, **{k: np.concatenate([r[k] for r in res]) for k in ("x", "fut", "group")})


def train_seed(job):
    """forecast8._train_seed with the output directory as an argument (same code otherwise)."""
    import torch
    torch.set_num_threads(int(os.environ.get("TORCH_THREADS", "1")))
    from abr.training.capacity6 import save, train
    k, tag, conf, banks, out_dir = job
    zs = [np.load(b) for b in banks]
    x, fut, grp = (np.concatenate([z[key] for z in zs]) for key in ("x", "fut", "group"))
    rng = np.random.default_rng(1000 + k)
    if len(x) > conf["bank_max"]:
        keep = np.sort(rng.choice(len(x), size=conf["bank_max"], replace=False))
        x, fut, grp = x[keep], fut[keep], grp[keep]
    net, meta = train(x, fut, grp, seed=1000 + k, hidden=conf["hidden"], epochs=conf["epochs"],
                      log=lambda s: print(f"[lc {tag} s{k}] {s}", flush=True), grid=np.asarray(conf["grid"], dtype=np.float64))
    out = Path(out_dir) / f"rc8_{tag}_s{k}.pt"
    save(str(out), net, {**meta, "seed": 1000 + k, "banks": [Path(b).name for b in banks]})
    return {"seed": k, "net": str(out), "sha256": hashlib.sha256(out.read_bytes()).hexdigest(), "val_pinball": meta["val_pinball"], "n_bank": int(len(x))}


def main():
    tag = sys.argv[1]
    sub = json.loads((LCDIR / "lists" / "subsets.json").read_text())["subsets"][tag]
    pos = sorted(sub["positions"])
    assert not set(pos) & set(range(8000, 10000))
    conf = json.loads((FABLE / "pipeline" / "p8_cycles" / "g8c.json").read_text())
    fset = conf.get("features", "f6")
    out = HERE / "models" / (tag + "tcp")
    out.mkdir(parents=True, exist_ok=True)
    work = Path(os.environ.get("LC_WORK", str(out)))
    t0 = time.time()
    b1 = work / f"bank_{tag}_r1.npz"
    if not b1.exists():
        bank(conf["behaviours"], pos, b1, fset)
    print(f"[lc {tag}] bank r1 {time.time() - t0:.0f}s", flush=True)
    tw = int(os.environ.get("TRAIN_WORKERS", "1"))
    r1 = [out / f"rc8_{tag}r1_s{k}.pt" for k in range(N_SEEDS)]
    if all(f.exists() for f in r1):
        seeds = [{"seed": k, "net": str(f)} for k, f in enumerate(r1)]
    else:
        with ProcessPoolExecutor(tw) as ex:
            seeds = list(ex.map(train_seed, [(k, f"{tag}r1", conf, [str(b1)], str(out)) for k in range(N_SEEDS)]))
    d = conf["dagger"]
    dpos = [p for p in pos if any(lo <= p < hi for lo, hi in d["ranges"])]
    b2 = work / f"bank_{tag}_r2.npz"
    if not b2.exists():
        ml = {"kind": "ml8" if fset == "f8" else "ml6", "net_path": seeds[0]["net"], **d["settings"]}
        bank({"dagger": ml}, dpos, b2, fset)
    print(f"[lc {tag}] bank r2 {time.time() - t0:.0f}s", flush=True)
    with ProcessPoolExecutor(tw) as ex:
        final = list(ex.map(train_seed, [(k, tag, conf, [str(b1), str(b2)], str(out)) for k in range(N_SEEDS)]))
    for k in range(N_SEEDS):                                          # the name R15_FC_DIR loads
        (out / f"rc8_lc_s{k}.pt").write_bytes((out / f"rc8_{tag}_s{k}.pt").read_bytes())
    (out / f"{tag}.json").write_text(json.dumps({"tag": tag, "recipe": "g8c (fc-abr-fable pipeline/p8_cycles/g8c.json)", "positions": len(pos),
                                                 "recordings": sub["recordings"], "dagger_positions": len(dpos), "seeds": final,
                                                 "seconds": round(time.time() - t0)}, indent=1))
    for b in (b1, b2):
        b.unlink()
    print(f"[lc {tag}] done {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
