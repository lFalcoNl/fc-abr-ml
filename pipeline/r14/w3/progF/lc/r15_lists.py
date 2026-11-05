"""R15-0 forecaster lists (owner R15 base; coordinator 17:35Z/18:12Z; LEDGER R15-0): clean f100 pool + train15x, rq calibrated OUT OF FOLD by recording.
  * positions: train6 positions of the f100 clean pool (lists/subsets.json f100) and train15x positions (30000 .. 134999 of the extended file:
    pipeline/r15/load15x.py extend, train6 positions unchanged), both minus the calibration fold's recordings; train15x has no protected recording
    (R15-D MANIFEST15x protected_overlap_in_kept 0) and no recording shared with train6 (load15x drops any).
  * calibration fold: 10% of ALL pool recordings (f100 train6 pool + train15x; sorted, shuffled with seed 15400, first 10%), excluded from forecaster
    training; the rq bins map is fit only on windows of those recordings (lists/cal_r150.json): every recal15 cal_train6 window of a fold recording, plus
    train15x windows of fold recordings sampled (seed 15401) to bring the list to 1942 windows with the f100 cal list's slow share (742/1942), stratum by
    recal15 calpool.w4b on the window's capacity -> out of fold by recording.  train15x is read in memory from the r15-data branches (sha256-checked).
  * evaluation: progF/lc/lists/eval_E.json (held out from every training position and every protected list), unchanged.
  python3 -I r15_lists.py  -> lists/subsets_r15.json (subset "r150"), lists/cal_r150.json"""
import json
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lc_lists as LL  # noqa: E402

N15X, BASE = 105000, 30000


def load15x():
    import hashlib
    import io
    import subprocess
    root = LL.W3.parents[2]
    man = json.loads(subprocess.run(["git", "-C", str(root), "show", "origin/claude/r15-data:pipeline/r15/MANIFEST15x.json"], check=True,
                                    capture_output=True).stdout)
    names, slow = [], []
    for m in man["months"]:
        subprocess.run(["git", "-C", str(root), "fetch", "-q", "origin", m["branch"]], check=True)
        for c in m["chunks"]:
            b = subprocess.run(["git", "-C", str(root), "show", f"origin/{m['branch']}:pipeline/r15/data/{c['file']}"], check=True, capture_output=True).stdout
            assert hashlib.sha256(b).hexdigest() == c["sha256"], c["file"]
            z = np.load(io.BytesIO(b))
            names += [str(n) for n in z["names"]]
            slow += [bool(LL.CP.w4b(cp)) for cp in z["cap"]]
    assert len(names) == N15X
    return names, slow


def main():
    sub = json.loads((HERE / "lists" / "subsets.json").read_text())["subsets"]["f100"]["positions"]
    z6 = dict(np.load(LL.CP.CACHE / "windows6_train6.npz"))
    rec = [str(n).split("#")[0] for n in z6["names"]]
    n15, s15 = load15x()
    rec15 = [n.split("#")[0] for n in n15]
    assert not set(rec15) & set(rec), "train15x shares a recording with train6 (load15x extend would drop it and shift positions)"
    recs = sorted({rec[p] for p in sub} | set(rec15))
    r = list(recs)
    random.Random(15400).shuffle(r)
    fold = set(r[:round(len(r) * 0.10)])
    pos6 = [p for p in sub if rec[p] not in fold]
    pos15 = [BASE + j for j in range(N15X) if rec15[j] not in fold]
    pos = pos6 + pos15
    cal = json.loads((LL.W3 / "recal15/lists/cal_train6.json").read_text())["windows"]
    calw = [w for w in cal if w["rec"] in fold]
    cand = [j for j in range(N15X) if rec15[j] in fold]
    want_slow, want = 742, 1942
    ns = max(0, want_slow - sum(w["stratum"] == "slow" for w in calw))
    nn = max(0, want - len(calw) - ns)
    rr = random.Random(15401)
    sl = [j for j in cand if s15[j]]
    no = [j for j in cand if not s15[j]]
    pick = rr.sample(sl, min(ns, len(sl))) + rr.sample(no, min(nn, len(no)))
    for j in sorted(pick):
        calw.append({"pos": BASE + j, "name": n15[j], "stratum": "slow" if s15[j] else "normal", "rec": rec15[j], "i": len(calw), "seed": (BASE + j) % 5,
                     "set": "train6"})
    trainrec = {rec[p] for p in pos6} | {rec15[p - BASE] for p in pos15}
    assert not any(w["rec"] in trainrec for w in calw)
    (HERE / "lists" / "subsets_r15.json").write_text(json.dumps({"subsets": {"r150": {"positions": pos, "train6_positions": len(pos6),
                                                                                       "train15x_positions": len(pos15), "cal_fold_recordings": len(fold)}}}))
    (HERE / "lists" / "cal_r150.json").write_text(json.dumps({"windows": calw}))
    print("r150 positions", len(pos), "(train6", len(pos6), "+ train15x", len(pos15), ") cal fold recordings", len(fold), "cal windows", len(calw),
          "slow", sum(w["stratum"] == "slow" for w in calw))


if __name__ == "__main__":
    main()
