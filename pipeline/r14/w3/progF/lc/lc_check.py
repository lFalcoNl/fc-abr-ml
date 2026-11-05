"""B1/D3 (coordinator audit R3 14:34Z): leakage test for the f100 forecaster bank.
For every bank chunk TAG_r{1,2}_kKK_cCC.npz (read straight from the given git branches, nothing written): the chunk's group ids (= train6 positions,
forecast8._bank_part) must all be f100 positions (lists/subsets.json), and none of their recordings may be in a protected list (lc_lists.PROTECTED).
Also writes models/TAG/TAG.json fields position_list_sha256 (sha256 of the sorted position list as JSON) and the per-chunk check result.
  python3 -I lc_check.py TAG BRANCH[,BRANCH...]      exit 1 on any violation"""
import hashlib
import io
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lc_lists as LL  # noqa: E402

ROOT = HERE.parents[4]


def main(tag, branches):
    subs = json.loads((HERE / "lists" / "subsets.json").read_text())["subsets"]
    if tag not in subs:                                          # R15-0 (r15_lists.py): train6 + train15x positions; train15x names from the branches
        subs = json.loads((HERE / "lists" / "subsets_r15.json").read_text())["subsets"]
    pos = sorted(subs[tag]["positions"])
    sha = hashlib.sha256(json.dumps(pos).encode()).hexdigest()
    pset = set(pos)
    import calpool as CP
    names = [str(x) for x in np.load(CP.CACHE / "windows6_train6.npz")["names"]]
    if max(pos) >= len(names):                                   # extended file: append train15x names in load15x order
        import r15_lists as RL
        names += RL.load15x()[0]
    prot = LL.protected_recs()
    assert not any(names[p].split("#")[0] in prot for p in pos), "f100 position list itself hits a protected recording"
    res, bad = {}, 0
    for b in branches:
        subprocess.run(["git", "-C", str(ROOT), "fetch", "-q", "origin", b], check=True)
        files = [f for f in subprocess.run(["git", "-C", str(ROOT), "ls-tree", "-r", "--name-only", f"origin/{b}"], check=True, capture_output=True,
                                           text=True).stdout.split() if f"progF/lc/bank/{tag}_r" in f and f.endswith(".npz")]
        for f in files:
            raw = subprocess.run(["git", "-C", str(ROOT), "show", f"origin/{b}:{f}"], check=True, capture_output=True).stdout
            g = np.unique(np.load(io.BytesIO(raw))["group"])
            out = [int(p) for p in g if int(p) not in pset]
            hit = [int(p) for p in g if names[int(p)].split("#")[0] in prot]
            res[Path(f).name] = {"branch": b, "groups": len(g), "not_in_subset": len(out), "protected_hits": len(hit)}
            bad += bool(out or hit)
    summ = {"position_list_sha256": sha, "positions": len(pos), "chunks_checked": len(res), "violations": bad, "chunks": res}
    out = HERE / "models" / tag
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{tag}_leakcheck.json").write_text(json.dumps(summ, indent=1))
    print(json.dumps({k: v for k, v in summ.items() if k != "chunks"}))
    return bad


if __name__ == "__main__":
    sys.path.insert(0, str(LL.W3 / "recal15"))
    sys.exit(1 if main(sys.argv[1], sys.argv[2].split(",")) else 0)
