"""released_l14 (R14 W3, development only): Puffer's RELEASED RobustMPC, Fugu, linear BBA and MPC on the real media (ladder14).

Nothing existing is edited. ``build_released_l14(name)`` returns (policy, fetch_rule) for name in ARMS; ``play_window`` plays one window
exactly as ladder14/pilot.py plays robustmpc_vq (simulate, SimTCP bound, no abandonment = released14.fetch_none, penalized(.,0.5)).

Inputs fed to the unmodified vendored C++ through released14's observation conversion:
  sizes   ladder14 real_sizes (kbit -> bytes), segment k uses column k % 76
  SSIM    pipeline/r14/media/ssim_table.json (origin/main 9bbf3532; copy here, sha256 checked). The adapter's "ssim" field is the SSIM
          INDEX and the vendored abr_algo.cc ssim_db() (-10 log10(1-s), clamp [0,60]) converts it. To make the algorithm see exactly the
          table's per-(segment, rung) ssim_db, the index fed is s = 1 - 10^(-ssim_db/10); ssim_db(s) then returns the table value to
          ~1e-12 (checked by selfcheck_ssim). Segments loop k % 76 as sizes do. The acked chunk's ssim is the same table entry.
  buffer  the player buffer unchanged: Puffer's own code clamps it (inside the vendored code, nothing applied here): linear_bba.cc:22
          min(max(buf,0), MAX_BUFFER_S); mpc.cc:82 / puffer.cc:70 curr_buffer_ = min(dis_buf_length_, discretize_buffer(buf)) with
          the grid ending at WebSocketClient::MAX_BUFFER_S = 15.0 (ws_client.hh:129; mpc.cc:33 unit_buf_length_ = MAX_BUFFER_S/dis_buf_length_;
          puffer.cc:30-31 dis_buf_length_ = discretize_buffer(MAX_BUFFER_S)). selfcheck_clamp verifies decisions at 15 s == 30 s.
  vduration round(2.0 * 90000) = 180000 (released14.PufferArm); Puffer's own chunks are 2.002 s = 180180; 2.0 s is the real media's duration.
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ladder14"))
import ladder14 as L  # noqa: E402

L.paths()
SSIM_PATH = HERE / "ssim_table.json"
SSIM_SHA256 = "fe90b2f6f4d7f29eb1199c5a01408694f6201d09771e01f48333a2c02e317494"   # pipeline/r14/media/ssim_table.json @ 9bbf3532
ARMS = {"released_robustmpc": "robustmpc", "released_fugu": "fugu", "released_bba": "bba", "released_mpc": "mpc"}


def ssim_tables() -> tuple[list[list[float]], list[list[float]]]:
    raw = SSIM_PATH.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SSIM_SHA256:
        raise RuntimeError("ssim_table.json differs from origin/main 9bbf3532")
    d = json.loads(raw)
    db = [[float(x) for x in d["ssim_db"][str(r)]] for r in range(L.N_RUNGS)]
    idx = [[1.0 - 10.0 ** (-x / 10.0) for x in row] for row in db]
    return db, idx


def _cpp_ssim_db(s: float) -> float:        # abr_algo.cc:6-12
    return 60.0 if s == 1 else max(0.0, min(60.0, -10.0 * math.log10(1.0 - s)))


def selfcheck_ssim() -> float:
    db, idx = ssim_tables()
    return max(abs(_cpp_ssim_db(s) - x) for rd, ri in zip(db, idx, strict=True) for s, x in zip(ri, rd, strict=True))


def build_released_l14(name: str) -> tuple[Any, Any]:
    """(policy, fetch rule) for name in ARMS. Call after ladder14.install()."""
    import released14 as rel
    from abr.config import Config
    rel.verify_vendor()
    key = ARMS[name]
    c = rel.table()["comparators"][key]
    cfg = dict(c["abr_config"])
    if "model_dir" in cfg:
        cfg["model_dir"] = str(rel.REPO / cfg["model_dir"])
        if json.loads(rel.STAMP.read_text()).get("ttp") is not True:
            raise RuntimeError("puffer_adapter built without puffer_ttp")
    _, idx = ssim_tables()
    res = [[int(x) for x in s.split("x")] for s in L.RESOLUTION]
    return rel.PufferArm(name, c["abr_name"], cfg, Config().ladder, idx, res), rel.fetch_none


def play_window(pol: Any, rule: Any, w: Any, tcp: dict[str, float]) -> dict[str, Any]:
    from p4 import sim_config
    from real_metrics import metrics14

    import released14 as rel
    from abr.config import Config
    from abr.eval.abandon9 import use
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    rel.bind_sim(pol, w, tcp)
    with use(penalized(rule, 0.5)):
        s = simulate(pol, w, Config().ladder, sim_config(True))
    return {"m": metrics14(s), "session": s}
