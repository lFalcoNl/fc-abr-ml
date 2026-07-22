"""Generate cross-check vectors from the FROZEN sim code: random tel histories ->
(precursor LCB at delta=0.2, certified-safe set at H in {1,2,5}). The JS port must
reproduce these exactly (up to fp tolerance). Uses the real precursor_lcb +
precursor_certificate, not a reimplementation."""
import json, os, sys
import numpy as np

_FCABR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_PENSIEVE = os.path.join(os.path.dirname(_FCABR), "scopus", "pensieve")
for _p in (_FCABR, _PENSIEVE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from sim import load_video_sizes  # noqa
from precursor_lcb import load_lcb, cqr_lower_offset, build_features, PrecursorLCB  # noqa
from precursor_certificate import certified_safe_set_rtt  # noqa
from precursor_env import PrecursorEnv, load_precursor_traces  # noqa
from train_precursor_lcb import collect, collection_policies, to_xy, COLLECT_OFFSETS  # noqa

vs = load_video_sizes()
lcb = load_lcb(os.path.join(_FCABR, "models", "lcb_precursor"), window=8)
# retarget to delta=0.2 (same as browser default)
env_cal = PrecursorEnv(load_precursor_traces(allowed_seeds=(123,)), vs, random_start=False, seed=4242)
rows_cal = collect(env_cal, collection_policies(vs), COLLECT_OFFSETS, 5)
Xp, yp = to_xy(rows_cal, use_precursor=True)
lcb.q = cqr_lower_offset(lcb.model, lcb.scaler, Xp, yp, 0.20)

rng = np.random.RandomState(12345)
cases = []
size_bits = vs * 8.0  # (8,60)

def rand_tel():
    return {
        "g_bps": float(rng.uniform(0.2, 18.0) * 1e6),
        "rtt_ms": float(rng.uniform(10, 300)),
        "queue_ms": float(rng.uniform(0, 250)),
        "loss_frac": float(rng.uniform(0, 0.08)),
        "cross_frac": float(rng.uniform(0, 0.9)),
        "jitter_ms": float(rng.uniform(0, 120)),
    }

for c in range(200):
    hlen = int(rng.randint(0, 9))          # 0..8 -> includes cold start
    hist = [rand_tel() for _ in range(hlen)]
    online = PrecursorLCB(lcb.model, lcb.scaler, lcb.q, use_precursor=True, window=8)
    for t in hist:
        online.observe(t)
    bw = online.lcb()                       # None on cold start
    rtt_ub = online.rtt_ub()
    b0 = float(rng.uniform(0.0, 15.0))
    start_idx = int(rng.randint(0, 60))
    for H in (1, 2, 5):
        idx = [(start_idx + n) % 60 for n in range(H)]
        sh = size_bits[:, idx]              # (8,H)
        safe = certified_safe_set_rtt(b0, bw, rtt_ub, sh, H)
        cases.append({
            "hist": hist, "b0": b0, "start_idx": start_idx, "H": H,
            "bw_lcb_bps": (None if bw is None else float(bw)),
            "rtt_ub_s": float(rtt_ub),
            "safe": [bool(x) for x in safe],
            "top": int(np.nonzero(safe)[0].max()) if safe.any() else 0,
        })

out = os.path.join(_FCABR, "browser", "xcheck_cases.json")
json.dump({"delta": 0.20, "cqr_offset": float(lcb.q), "cases": cases}, open(out, "w"))
print(f"wrote {out}: {len(cases)} cases from {len({id(c) for c in cases})} states, delta=0.2 Q={lcb.q:.6f}")
