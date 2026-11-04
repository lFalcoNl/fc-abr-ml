"""DAgger driver (2 rounds, per lambda): the learner of round r-1 plays the fresh group d<r> (recording-disjoint) in the oracle's world, oracle B (beam 4) relabels
its states, aggregate (oracle states of r0 + learner states of d1..d<r>), retrain.  One process per lambda (2 cores).
  python3 -I dagger.py LAM"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
lam = sys.argv[1]
py = [sys.executable, "-I"]
files = ["--files", "oracle_b4_r0.s*"]
for r in (1, 2):
    prev = f"models/imit_lam{lam}_r{r - 1}.npz"
    subprocess.run(py + [str(HERE / "label.py"), "learner", "--model", str(HERE / prev), "--lam", lam, "--round", str(r), "--group", f"d{r}", "--beam", "4"], check=True, cwd=HERE)
    files += ["--files", f"learner_r{r}_lam{lam}_d{r}.s*"]
    subprocess.run(py + [str(HERE / "train.py"), "--lam", lam, *files, "--out", f"models/imit_lam{lam}_r{r}.npz"], check=True, cwd=HERE,
                   stdout=open(HERE / "logs" / f"train_r{r}_{lam}.log", "w"))
