"""calib300 window npz for runners (screen.loader R15_SELNPZ mode): set, pos, names, cap, rtt of the 300 calib300 windows, from the dev box's loader;
writes lists/calib{A,B}_{slow,normal}_windows.sha256.   python3 -I r16/build_calib_npz.py OUT.npz"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

W3 = Path(__file__).resolve().parents[1]
C = W3 / "cand15"
sys.path.insert(0, str(C))
import run15 as R  # noqa: E402

R.init()
import importlib.util as u  # noqa: E402
spc = u.spec_from_file_location("screen", str(C / "screen.py")); S = u.module_from_spec(spc); sys.modules["screen"] = S; spc.loader.exec_module(S)
S.set_list(str(C / "lists" / "calib300_rp13.json"))
mk = S.loader()
ws = []
for h in ("A", "B"):
    for st in ("slow", "normal"):
        ws += json.loads((C / "lists" / f"calib{h}_{st}.json").read_text())["windows"]
ws.sort(key=lambda w: w["i"])
tr = [mk(w["set"], w["pos"]) for w in ws]
z = {"set": np.array([w["set"] for w in ws]), "pos": np.array([w["pos"] for w in ws]), "names": np.array([t.name for t in tr]),
     "cap": np.array([[s.bandwidth_kbps for s in t.samples] for t in tr]), "rtt": np.array([[s.rtt_ms for s in t.samples] for t in tr])}
assert all(t.name == w["name"] for t, w in zip(tr, ws))
np.savez(sys.argv[1], **z)
sha = hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()
for h in ("A", "B"):
    for st in ("slow", "normal"):
        (C / "lists" / f"calib{h}_{st}_windows.sha256").write_text(f"{sha}  calib300_windows.npz  (300 calib300 windows; r16/build_calib_npz.py)\n")
print(sha, z["cap"].shape)
