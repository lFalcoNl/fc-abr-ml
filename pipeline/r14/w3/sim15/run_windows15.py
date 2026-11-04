"""Run sim14 (replacement off), sim15 (on) and sim15 + 10 ms overhead / no ABANDON_LOAD block on the validation windows (resumable).
  python3 -I run_windows15.py OUT.jsonl SHARD NSHARDS
windows: precheck240 (rp13 positions) + W1 pilot (rp9 range(0,3000,25), rp13 range(0,6000,50)).  ML = frozen sw15, seed = position % 5."""
import datetime as dt
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sim15  # noqa: E402
import sim14  # noqa: E402

import os  # noqa: E402
PORT = os.environ.get("R15_PORT", "ladder14")          # R15_PORT=dashjs14: only the two native arms, on the 4.7.4 port (sim14/dashjs14.py)
ARMS = ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu", "ml"] if PORT == "ladder14" else ["dashjs_throughput", "dashjs_bola"]
def _o(replace, block, oh=0.0, qc=0.0):
    return sim15.Opts(replace=replace, abandon_block=block, overhead_s=oh, qc_delay_s=qc, port=PORT)


VARIANTS = {"sim14": _o(False, False), "sim15": _o(True, True), "sim15_oh10": _o(True, True, 0.010), "sim15_noblock": _o(True, False),
            "sim15_qc": _o(True, True, 0.0, 0.36)}
if os.environ.get("R15_ONLY"):                              # e.g. R15_ONLY=sim15_qc: add one variant to existing rows (separate output file)
    VARIANTS = {k: v for k, v in VARIANTS.items() if k in os.environ["R15_ONLY"].split(",")}


def windows():
    pc = json.loads((sim14.HERE / "notes14" / "precheck240.json").read_text())["windows"]
    out = [("precheck", "rp13", p) for _, p in pc["slow"] + pc["normal"]]
    out += [("pilot_rp9", "rp9", p) for p in range(0, 3000, 25)] + [("pilot_rp13", "rp13", p) for p in range(0, 6000, 50)]
    return out


def slow_flag(w):
    import numpy as np
    cap = np.array([s.bandwidth_kbps for s in w.samples[:100]], float)
    m8 = (np.convolve(cap, np.ones(8) / 8, "valid")).min()
    return bool(m8 < 1500 or np.median(cap) < 6000)


if __name__ == "__main__":
    out, shard, nsh = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    sim14.configure(sim14.HERE / "frozen" / "sw15_variant.json", sim14.HERE / "frozen" / "r14_shared_sw15.json")
    sim14.init()
    import puffer6
    puffer6.FIRST_DAY["rp13"], puffer6.KEEP6["rp13"] = dt.date(2023, 12, 1), 6000
    puffer6.SEALED_OK = True
    done = set()
    if out.exists():
        for l in out.read_text().splitlines():
            try:
                r = json.loads(l)
                done.add((r["set"], r["pos"]))
            except ValueError:
                pass
    keep = ("stall_count", "rebuffer_ratio", "yin_qoe_bitrate", "vmaf_mean")
    with out.open("a") as fh:
        for j, (st, ds, p) in enumerate(windows()):
            if j % nsh != shard or (st, p) in done:
                continue
            w = sim14._D["C"].window("rp9", p) if ds == "rp9" else puffer6.load("rp13", [p])[0]
            row = {"set": st, "ds": ds, "pos": p, "name": w.name, "slow": slow_flag(w), "arms": {}}
            for arm in ARMS:
                row["arms"][arm] = {}
                for vn, o in VARIANTS.items():
                    s = sim15.session(arm, w, p % 5, o)
                    m = sim14.score14.score14(s, sim14.K)
                    row["arms"][arm][vn] = {**{k: m[k] for k in keep}, **{k: v for k, v in s.sim15.items() if k in
                                            ("requests", "redo_requests", "redo_bytes", "total_bytes", "episodes", "applied", "blocked")},
                                            "abandons": int(s.abandons)}
            fh.write(json.dumps(row) + "\n")
            fh.flush()
