#!/usr/bin/env python3
"""Self-test of build_week14.py on the burned RP13 week (never run it on another week).

  python selftest_week14.py compare DIR_A [DIR_B]   # DIR_* = build_week14.py output for week 2023-12-01
  python selftest_week14.py npzfeed OUT_DIR N REP   # same select_and_write fed from windows6_rp13.npz (no network)

compare: (1) every selected window with hash_pos < 6000 has the same name and bit-identical cap/rtt as row hash_pos of
datasets/puffer/windows6_rp13.npz (sha256 90dceff0...); (2) the streamed week saw total_windows = 468736 (puffer6 record);
(3) with DIR_B: npz, json and manifest-relevant files byte-identical.
"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_week14 as b
import draw14

RP13 = b.REPO / "datasets" / "puffer" / "windows6_rp13.npz"
WEEK = "2023-12-01"


def compare(a: Path, other: Path | None) -> None:
    z0 = np.load(RP13)
    ref = {k: z0[k] for k in z0.files}
    assert b.sha256_file(RP13).startswith("90dceff0"), "rp13 cache hash changed"
    zz = np.load(a / f"sel14_{WEEK}.npz")
    z = {k: zz[k] for k in zz.files}
    rec = json.loads((a / f"sel14_{WEEK}.json").read_text())
    ok = within = 0
    for r, hp in enumerate(z["hash_pos"]):
        if hp < len(ref["names"]):
            within += 1
            assert str(ref["names"][hp]) == str(z["names"][r]), (r, hp)
            assert np.array_equal(ref["cap"][hp], z["cap"][r]) and np.array_equal(ref["rtt"][hp], z["rtt"][r]), (r, hp)
            assert int(ref["rtt_filled_s"][hp]) == int(z["rtt_filled_s"][r])
            ok += 1
    n = len(z["ids"])
    print(f"selected rows {n}; hash_pos < {len(ref['names'])}: {within}, names+cap+rtt+filled identical: {ok}")
    print(f"windows_seen {rec['windows_seen']} (puffer6 record for rp13: {int(ref['total_windows'])}); "
          f"n_slow {rec['n_slow']} n_normal {rec['n_normal']} replicate {rec['replicate']} fallback {rec['fallback']}")
    assert rec["windows_seen"] == int(ref["total_windows"])
    assert (z["ids"] == np.arange(n)).all()
    if other:
        for f in (f"sel14_{WEEK}.npz", f"sel14_{WEEK}.json", f"manifest14_{WEEK}.json"):
            assert (a / f).read_bytes() == (other / f).read_bytes(), f
        print("run A / run B: npz, json, manifest byte-identical", b.sha256_file(a / f"sel14_{WEEK}.npz"))


def npzfeed(out: Path, n: int, rep: int) -> None:
    z = np.load(RP13)
    names, cap, rtt, fl = z["names"], z["cap"], z["rtt"], z["rtt_filled_s"]      # np.load is lazy: load each once
    it = ((str(names[i]), cap[i], rtt[i], int(fl[i])) for i in range(len(names)))
    r = b.select_and_write(it, "rp13prefix", n, 14, rep, out)
    print({k: r[k] for k in ("n_slow", "n_normal", "windows_seen", "replicate", "npz_sha256")})


if __name__ == "__main__":
    if sys.argv[1] == "compare":
        compare(Path(sys.argv[2]), Path(sys.argv[3]) if len(sys.argv) > 3 else None)
    else:
        npzfeed(Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
