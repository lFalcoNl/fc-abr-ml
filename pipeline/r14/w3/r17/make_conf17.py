"""R17 §5: the simulator CONF list conf17 = Tier S U Tier G of the seed-17 draw (r17/draw17.py outputs), for runner mode.
Writes cand15/lists/conf17.json (cand15 list format; field 'tier' = S/G; stratum slow/normal as drawn), r17/draw/conf17_windows.npz
(set, pos, names, cap, rtt) and cand15/lists/conf17_windows.sha256.  Asserts: ids, (set, pos) keys and recordings unique; Tier S / Tier G
recording-disjoint; npz names match the tier npz entries.  Reads only the draw's own window files (no outcome exists yet).
  python3 -I r17/make_conf17.py"""
import hashlib
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
D = HERE / "draw"
L = HERE.parent / "cand15" / "lists"


def tier(name, tag):
    j = json.loads((D / f"{name}.json").read_text())["windows"]
    z = dict(np.load(D / f"{name}_windows.npz"))
    want = (D / f"{name}_windows.sha256").read_text().split()[0]
    assert hashlib.sha256((D / f"{name}_windows.npz").read_bytes()).hexdigest() == want, name
    assert [str(n) for n in z["names"]] == [w["name"] for w in j], name
    return [dict(w, tier=tag) for w in j], z


def main():
    s, zs = tier("tierS", "S")
    g, zg = tier("tierG", "G")
    ws = s + g
    rec = lambda w: w["name"].split("#")[0]  # noqa: E731
    assert len({w["i"] for w in ws}) == len(ws) and len({(w["set"], w["pos"]) for w in ws}) == len(ws)
    assert len({rec(w) for w in ws}) == len(ws) and not {rec(w) for w in s} & {rec(w) for w in g}
    cat = {k: np.concatenate([zs[k], zg[k]]) for k in ("set", "pos", "names", "cap", "rtt")}
    out = D / "conf17_windows.npz"
    np.savez(out, **cat)
    sha = hashlib.sha256(out.read_bytes()).hexdigest()
    (L / "conf17.json").write_text(json.dumps({"purpose": "R17 §5 simulator CONF list: Tier S U Tier G (draw17.py, seed 17)",
                                               "n_S": len(s), "n_G": len(g), "windows": ws}, indent=0) + "\n")
    (L / "conf17_windows.sha256").write_text(f"{sha}  conf17_windows.npz\n")
    print(json.dumps({"n": len(ws), "n_S": len(s), "n_G": len(g), "slow": sum(w["stratum"] == "slow" for w in ws), "npz_sha256": sha}))


if __name__ == "__main__":
    main()
