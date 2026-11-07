"""Wiring test of score_r18_sim.py on SYNTHETIC random rows (8 windows, B 200, stand-in output dir; no real or R18 row is touched).
  python3 -I pipeline/r14/w3/r18/test_score_r18_sim.py
Checks: sealed without --unblocked; refused with --unblocked but no DECISIONS 'R18 verdict unblocked' header; per-arm score_gate14 on the same
comparator rows; paired R18c - R15 table + label computed (values meaningless); R18c == R15 -> no paired table."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import conf_r18 as CF  # noqa: E402
import score_r18_sim as S  # noqa: E402
import score_gate14 as SG  # noqa: E402

N = 8


def refuses(argv):
    r = subprocess.run([sys.executable, "-I", str(HERE / "score_r18_sim.py"), *argv], capture_output=True, text=True)
    assert r.returncode != 0
    return (r.stderr.strip().splitlines() or [""])[-1]


def main():
    print("no flag:", refuses([])[:90])
    print("flag, no DECISIONS line:", refuses(["--unblocked"])[:90])
    A, _ = SG.load_analysis("origin/main", Path("/tmp"))
    keys = [*A.PRIMARY, *A.SECONDARY, *A.YIN_SENSITIVITY, "ssim_db_switch_part", "ssim_db_abs_change"]
    rng = np.random.default_rng(1)

    def rows(seed):
        r = np.random.default_rng(seed)
        return {i: {"i": i, "name": f"puffer/rec{i}=#{i}", "stratum": "slow" if i % 2 else "normal",
                    "m": {k: float(r.random() + 1) for k in keys}} for i in range(N)}
    comps = {a: rows(10 + j) for j, a in enumerate(CF.COMPS)}
    ml = {"r15": rows(1), "r18c": rows(2)}
    cfg = dict(CF.SLOTS)
    CF.load = lambda prof, key: comps[next(a for a, k in CF.COMPS.items() if k == key)] if key in CF.COMPS.values() else ml[next(s for s, c in cfg.items() if c == key)]
    base = CF.G / "results_standin" if hasattr(CF, "G") else S.G / "results_standin"
    try:
        res = S.score(b=200, n=N, base=base, standin=True)
        assert set(res["arms"]) == {"r15", "r18c"} and set(res["paired"]) == {"pooled", "slow", "normal"}
        assert isinstance(res["label"]["label_R18c_better_than_R15"], bool)
        assert res["paired"]["slow"]["n"] == N // 2 and res["paired"]["pooled"]["n"] == N
        print("paired keys:", sorted(res["paired"]["pooled"]), "| label conditions:", sorted(res["label"]["conditions"]))
        CF.SLOTS.pop("r18c")
        res1 = S.score(b=200, n=N, base=base, standin=True)
        assert set(res1["arms"]) == {"r15"} and isinstance(res1["paired"], str)
        S.markdown(res)
        print("TEST_SCORE_R18_OK")
    finally:
        for s in ("r15", "r18c"):
            shutil.rmtree(S.G / "results_standin" / f"R18_CONF_none_{s}", ignore_errors=True)


if __name__ == "__main__":
    main()
