"""F1 training pool: train6 positions 0..7999 and 10000..29999 whose RECORDING is (a) in the SEL half of the recording split of cand15/lists/build_selconf.py
(re-derived as recal15/calpool.py does, seed 15090: never a CONF recording), (b) not the recording of any SEL window, (c) not a reserve_fresh recording.
So no training example shares a recording with any SEL, CONF or reserve window.   python3 -I pool.py OUT.json"""
import json
import random
import sys
from pathlib import Path

import numpy as np

W3 = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(W3 / "recal15"))
import calpool as CP  # noqa: E402


def allowed():
    import hashlib
    f6 = CP.CACHE / "windows6_train6.npz"
    assert hashlib.sha256(f6.read_bytes()).hexdigest().startswith("491a57ff")
    names = {s: [str(x) for x in dict(np.load(CP.CACHE / f"windows6_{s}.npz"))["names"]] for s in ("rp9", "rp13", "train6")}
    pos = {"rp9": range(3000), "rp13": range(6000), "train6": list(range(8000)) + list(range(10000, 30000))}
    res = json.loads((W3 / "browser14/lists/reserve_fresh.json").read_text())
    res_rec = {x[2].split("#")[0] for k in ("slow", "normal") for x in res["windows"][k]}
    recs = sorted({names[s][p].split("#")[0] for s in pos for p in pos[s] if names[s][p].split("#")[0] not in res_rec})
    random.Random(15090).shuffle(recs)
    sel_split = set(recs[:round(len(recs) * 2 / 3)])
    sel_rec = {w["name"].split("#")[0] for w in json.loads((W3 / "cand15/lists/sel.json").read_text())["windows"]}
    assert sel_rec <= sel_split, "re-derived split does not reproduce sel.json"
    conf_rec = {w["name"].split("#")[0] for w in json.loads((W3 / "cand15/lists/conf.json").read_text())["windows"]}
    assert not (conf_rec & sel_split), "a CONF recording in the SEL half"
    ok = [p for p in pos["train6"] if (r := names["train6"][p].split("#")[0]) in sel_split and r not in sel_rec and r not in res_rec]
    assert not ({names["train6"][p].split("#")[0] for p in ok} & (sel_rec | conf_rec | res_rec))
    return ok, {"recordings": len({names["train6"][p].split("#")[0] for p in ok}), "positions": len(ok)}


if __name__ == "__main__":
    ok, info = allowed()
    Path(sys.argv[1]).write_text(json.dumps({"rule": __doc__.split("   python3")[0], **info, "positions": ok}))
    print(info)
