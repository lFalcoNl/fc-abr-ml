"""N6 (LEDGER_X3): R15-0's exact training rows for seed s, streamed from W3's bank shard branches without keeping the bank on disk.
lc_shard.train concatenates the chunks bank/r150_{r1,r2}_kKK_cCC.npz in (round, sorted file name) order and draws keep = sort(rng(1000+s).choice(n,
bank_max)); this script does the same over the shards fetched one at a time into a scratch repo (deleted after each shard):
  python3 -I x3r15.py lens            pass 1: per-chunk row counts -> $X3_OUT/r15/lens.json  (needs every r1/r2 shard branch pushed)
  python3 -I x3r15.py sub 0,1         pass 2: rows of seeds 0 and 1 -> $X3_OUT/r15/sub_s{S}.npz with x (float32), y = capacity6.log_mean_capacity(fut)
                                      (float32, the exact training target), group.  train_fc.py --r15 reads these."""
import json
import os
import shutil
import subprocess
import time
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import x3common as X  # noqa: E402

OUT = X.OUT / "r15"
ROOT = HERE.parents[2]
BANK_MAX = 4_000_000
N_SHARDS = {"r1": 16, "r2": 8}                                    # W3 20:00Z: r2 = 8 contiguous shards (6204 dagger-range positions)


def branches():
    r = subprocess.run(["git", "ls-remote", "origin", "refs/heads/r14-w3-r15b-*"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return sorted(l.split("refs/heads/")[1] for l in r.splitlines())


def shard_files(branch):
    """Fetch BRANCH (depth 1) into a scratch repo; yield (name, npz path) of its bank chunks; the scratch repo is removed afterwards."""
    url = subprocess.run(["git", "config", "--get", "remote.origin.url"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    tmp = OUT / "_scratch"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    try:
        subprocess.run(["git", "init", "-q"], cwd=tmp, check=True)
        for i in range(6):                                      # network retries (2, 4, 8, 16, 32 s)
            if subprocess.run(["git", "fetch", "-q", "--depth", "1", url, branch], cwd=tmp).returncode == 0:
                break
            if i == 5:
                raise RuntimeError(f"git fetch {branch} failed 6 times")
            time.sleep(2 ** (i + 1))
        names = subprocess.run(["git", "ls-tree", "-r", "--name-only", "FETCH_HEAD", "pipeline/r14/w3/progF/lc/bank/"], cwd=tmp, capture_output=True,
                               text=True, check=True).stdout.split()
        for n in sorted(names):
            f = tmp / Path(n).name
            with open(f, "wb") as fh:
                subprocess.run(["git", "show", f"FETCH_HEAD:{n}"], cwd=tmp, stdout=fh, check=True)
            yield Path(n).name, f
            f.unlink()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def need():
    have = branches()
    want = [f"r14-w3-r15b-{r}-{k}" for r in ("r1", "r2") for k in range(N_SHARDS[r])]
    missing = [b for b in want if b not in have]
    if missing:
        raise SystemExit(f"missing shard branches: {missing}")
    return want


def lens():
    """Resumable per shard branch ($X3_OUT/r15/lens_part.json); lens.json is written only when every wanted branch is done."""
    OUT.mkdir(parents=True, exist_ok=True)
    pf = OUT / "lens_part.json"
    part = json.loads(pf.read_text()) if pf.exists() else {"done": [], "lens": {}}
    want = [f"r14-w3-r15b-{r}-{k}" for r in ("r1", "r2") for k in range(N_SHARDS[r])]
    have = set(branches())
    for b in want:
        if b in part["done"] or b not in have:
            continue
        for name, f in shard_files(b):
            if name.startswith("r150_"):
                part["lens"][name] = int(len(np.load(f)["group"]))
        part["done"].append(b)
        pf.write_text(json.dumps(part))
        print(b, len(part["lens"]), flush=True)
    if all(b in part["done"] for b in want):
        (OUT / "lens.json").write_text(json.dumps(part["lens"], indent=0))
    else:
        raise SystemExit(f"lens incomplete: missing {[b for b in want if b not in part['done']]}")


def sub(seeds):
    L = json.loads((OUT / "lens.json").read_text())
    order = sorted([n for n in L if n.startswith("r150_r1_")]) + sorted([n for n in L if n.startswith("r150_r2_")])   # lc_shard.train order
    off = dict(zip(order, np.cumsum([0] + [L[n] for n in order])[:-1].tolist()))
    n = sum(L.values())
    keep = {s: np.sort(np.random.default_rng(1000 + s).choice(n, size=BANK_MAX, replace=False)) for s in seeds}
    parts = {s: {k: [] for k in ("x", "y", "group", "pos")} for s in seeds}
    for b in need():
        for name, f in shard_files(b):
            if name not in off:
                continue
            z = np.load(f)
            assert len(z["group"]) == L[name], name
            fut = None
            for s in seeds:
                sel = keep[s][(keep[s] >= off[name]) & (keep[s] < off[name] + L[name])] - off[name]
                if len(sel):
                    fut = z["fut"] if fut is None else fut
                    parts[s]["x"].append(z["x"][sel].astype(np.float32))
                    parts[s]["y"].append(X.log_mean_capacity(fut[sel]))
                    parts[s]["group"].append(z["group"][sel])
                    parts[s]["pos"].append(sel + off[name])
        print(b, {s: sum(len(a) for a in parts[s]["x"]) for s in seeds}, flush=True)
    for s in seeds:
        p = {k: np.concatenate(v) for k, v in parts[s].items()}
        o = np.argsort(p.pop("pos"), kind="stable")                  # global concatenation order = forecast8's row order after its subsample
        assert len(o) == BANK_MAX
        np.savez(OUT / f"sub_s{s}.npz", **{k: v[o] for k, v in p.items()})


if __name__ == "__main__":
    {"lens": lambda: lens(), "sub": lambda: sub([int(x) for x in sys.argv[2].split(",")])}[sys.argv[1]]()
