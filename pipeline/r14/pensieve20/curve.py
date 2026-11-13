"""Training curve summary: per 5000 epochs, mean of the logged avg_reward over the preceding 5000 epochs (moving average, as the
released log_central is read), entropy, beta, and the validation row at that epoch.  python3 curve.py RUNDIR [RUNDIR ...]"""
import sys
import numpy as np
for d in sys.argv[1:]:
    c = np.genfromtxt(f"{d}/log_central.tsv", names=True, delimiter="\t")
    v = np.genfromtxt(f"{d}/log_test.tsv", names=True, delimiter="\t")
    vm = {int(r["epoch"]): r for r in v}
    print(f"== {d}\n| epoch | train reward (mean of last 5000 ep) | entropy | beta | val mean | val p5 | val rebuf s |\n|---|---|---|---|---|---|---|")
    for e in range(5000, int(c["epoch"].max()) + 1, 5000):
        m = (c["epoch"] > e - 5000) & (c["epoch"] <= e)
        r = vm.get(e)
        print(f"| {e} | {c['avg_reward'][m].mean():.1f} | {c['avg_entropy'][m].mean():.3f} | {c['beta'][m].mean():.3f} | "
              + (f"{r['val_mean']:.1f} | {r['val_p5']:.1f} | {r['val_rebuf_s']:.2f} |" if r is not None else "- | - | - |"))
