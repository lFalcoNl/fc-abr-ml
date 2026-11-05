"""Learning curve: train6 for runners with only the needed positions kept (clean training pool of lists/subsets.json f100 and the held-out E windows);
every other position's cap and rtt are zeroed (names kept).  No protected recording's capacity leaves this machine.
  python3 -I make_train6_lc.py OUT.npz"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
z = dict(np.load("/home/user/fc-abr/datasets/puffer/windows6_train6.npz"))
keep = set(json.loads((HERE / "lists/subsets.json").read_text())["subsets"]["f100"]["positions"])
keep |= {w["pos"] for w in json.loads((HERE / "lists/eval_E.json").read_text())["windows"]}
cal = json.loads((HERE.parents[1] / "recal15/lists/cal_train6.json").read_text())["windows"]
assert {w["pos"] for w in cal} <= keep
drop = np.array([i not in keep for i in range(len(z["names"]))])
z["cap"] = np.where(drop[:, None], 0.0, z["cap"])
z["rtt"] = np.where(drop[:, None], 0.0, z["rtt"])
np.savez_compressed(sys.argv[1], **z)
print("kept", len(keep), "zeroed", int(drop.sum()), "sha256", hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest())
