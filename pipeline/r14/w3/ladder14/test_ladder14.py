"""Self-test: python3 -I pipeline/r14/w3/ladder14/test_ladder14.py  (hand-made session, ladder injection, dash.js ports)."""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ladder14 as L  # noqa: E402

L.paths()
lad = L.install()


def test_ladder() -> None:
    from abr.config import Config
    c = Config().ladder
    assert c is lad and c.segment_duration_s == 2.0 and c.n_rungs == 8 and len(c.real_sizes[3]) == 76
    assert abs(c.real_sizes[2][5] - L.SIZES_BYTES[2][5] * 8 / 1000) < 1e-9
    assert all(abs(a - b) / b < 0.025 for a, b in zip(c.bitrates_kbps, L.NOMINAL_KBPS, strict=True))
    from abr.eval.simulator import PlayerState, sizes_ahead
    ps = PlayerState(segment_index=75)
    sa = sizes_ahead(ps, c, 2)
    assert sa[0][4] == c.real_sizes[4][75] and sa[1][4] == c.real_sizes[4][0]          # loops after 76


def test_buffer_target() -> None:
    import r13  # noqa: F401
    import r9
    from p4 import sim_config

    from abr.eval.simulator import simulate

    class Fixed:
        def __init__(self, r: int) -> None:
            self.r = r
            self.name = f"fixed{r}"

        def reset(self) -> None:
            pass

        def decide(self, state: object) -> int:
            return self.r

    w = r9.windows("rp9", [0])[0]
    for r, cap in ((0, 12.0 + 2.0), (7, 30.0 + 2.0)):
        s = simulate(Fixed(r), w, lad, sim_config(False))
        mb = max(s.buffer_before_s)
        print(f"fixed rung {r}: max buffer at decision {mb:.2f} (limit {cap})")
        assert mb <= cap + 1e-6
    s = simulate(Fixed(0), w, lad, sim_config(False))
    assert max(s.buffer_before_s) > 11.0


def test_metrics_hand() -> None:
    from abr.eval.metrics import Session

    import real_metrics as M
    rungs = (0, 0, 3, 3, 7, 7)
    rebuf = (0.0, 0.0, 0.0, 1.5, 0.0, 0.5)
    s = Session(rungs=rungs, rebuffer_s=rebuf, ladder=lad, startup_s=2.0)
    m = M.metrics14(s)
    rates = [L.SIZES_BYTES[r][k] * 8 / 2.0 / 1e3 for k, r in enumerate(rungs)]
    smooth = sum(abs(b - a) for a, b in zip(rates, rates[1:]))
    yin = (sum(rates) - smooth - 3000 * 2.0 - 3000 * 2.0) / 6
    assert math.isclose(m["yin_qoe"], yin, rel_tol=1e-12), (m["yin_qoe"], yin)
    assert math.isclose(m["rebuffer_ratio"], 2.0 / (2.0 + 12.0), rel_tol=1e-12)
    vm = [L.VMAF[r][k] for k, r in enumerate(rungs)]
    assert math.isclose(m["vmaf_mean"], sum(vm) / 6, rel_tol=1e-12)
    assert m["stall_count"] == 2 and m["stall_s"] == 2.0 and m["startup_s"] == 2.0
    assert m["switches"] == 2 and m["switch_mag_rungs"] == 3 + 4
    assert math.isclose(m["bitrate_kbps"], sum(rates) / 6)
    m2 = M.metrics14(s, 3, with_p1203=False)
    assert m2["n_segments"] == 3 and m2["stall_count"] == 0 and m2["p1203"] is None
    print("hand session:", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in m.items()})


def test_dashjs() -> None:
    import dashjs
    dashjs.selftest()


if __name__ == "__main__":
    test_ladder()
    test_metrics_hand()
    test_buffer_target()
    if (Path(__file__).parent / "dashjs.py").exists():
        test_dashjs()
    print("OK")
