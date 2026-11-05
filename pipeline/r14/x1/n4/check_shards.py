"""Check the N4 bank shards on their branches: real segment sizes (size inputs vary) and, on chunk 0, the first 28 inputs + targets equal to
R15-0's shard (W3 branch r14-w3-r15b-<rnd>-K), when that branch exists.   python3 -I check_shards.py r1 16"""
import io, subprocess, sys
import numpy as np
rnd, n = sys.argv[1], int(sys.argv[2])
PFX = sys.argv[3] if len(sys.argv) > 3 else "r14-x1-n4b"
g = lambda *a: subprocess.run(["git", *a], capture_output=True, check=False)
for k in range(n):
    b = f"{PFX}-{rnd}-k{k}"
    if g("fetch", "-q", "origin", b).returncode:
        print(k, "no branch"); continue
    fs = [f for f in g("ls-tree", "-r", "--name-only", f"origin/{b}").stdout.decode().split() if f"/x1/n4/bank/r150n4_{rnd}_k{k:02d}_c" in f]
    if not fs:
        print(k, "no chunks"); continue
    z = np.load(io.BytesIO(g("show", f"origin/{b}:{sorted(fs)[0]}").stdout))
    sizes_vary = float(np.std(z["x"][:2000, 8:16]))
    par = "n/a"
    wb = f"r14-w3-r15b-{rnd}-{k}"
    if not g("fetch", "-q", "origin", wb).returncode:
        wf = [f for f in g("ls-tree", "-r", "--name-only", f"origin/{wb}").stdout.decode().split() if f"bank/r150_{rnd}_k{k:02d}_c00" in f]
        if wf:
            w = np.load(io.BytesIO(g("show", f"origin/{wb}:{wf[0]}").stdout))
            par = (w["x"].shape[0] == z["x"].shape[0] and np.array_equal(w["group"], z["group"]) and float(np.abs(w["x"] - z["x"][:, :28]).max()) == 0.0
                   and float(np.abs(w["fut"] - z["fut"]).max()) == 0.0)
    print(k, len(fs), "chunks; size-input std", round(sizes_vary, 4), "; parity with R15-0 chunk 0:", par, flush=True)
