#!/usr/bin/env python3
"""R20 harness warm-up: offline proof that decisions are unchanged (KIT_BUILDER v2 step 2).

For every decision-service policy of the R20 arms (ml = R19n, r20 = r20b_5, r15 = frozen R15, robustmpc, fugu, and the "bba" placeholder the native
dash.js arms open) the SAME synthetic closed-loop sessions are played through the kit's browser decider path (decider14.make_session +
realplayer13 decider.answer, exactly the calls the dash.js custom rule forwards) twice, each in a FRESH process:
  cold: the real session as in R19 (no warm-up);
  warm: decider14.warmup_session(policy, ms, sid) first (throwaway session + one dummy decision; released arms: adapter handed over), then the real session.
Each session: 60 decisions; the download of segment k uses the rung the policy chose (closed loop), a per-session seeded capacity process
(slow and normal regimes), the media's real segment sizes, a simple buffer model.  Fugu's TCP_INFO comes from a deterministic stub (RealTCP.at_send
patched; observe is a no-op), identical in both modes.  PASS = every reply (rung, rule, check) of every decision identical between cold and warm.
Also printed: the first decision's latency (ms) per policy, cold vs warm, in the fresh process (offline analogue of the browser start-up effect).
    cd abr_v2 && PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14 python3 ../realdash14/tests/test_r20_warmup.py [--sessions 20]"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
RD = HERE.parent
REPO = RD.parent
POLICIES = {"ml": "ml_s{seed}", "r20": "ml_r20_s{seed}", "r15": "ml_r15_s{seed}", "robustmpc": "robustmpc", "fugu": "fugu", "pensieve": "pensieve", "bba(native arms)": "bba"}
ENV = {"RD14_ML": "fcabr", "RD14_FCABR_CONFIG": "r19n",
       "RD14_ML_CONFIGS": json.dumps({"r20": "r20b_5", "r15": "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"}),
       "RD14_MEDIA_SPEC": str(RD / "media14" / "media_spec.json"), "PYTHONDONTWRITEBYTECODE": "1"}


def child(policy_tpl: str, mode: str, n_sessions: int) -> dict:
    for p in (REPO / "abr_v2" / "src", REPO / "pipeline", REPO / "pipeline" / "r14", RD, REPO / "realplayer13", REPO / "third_party" / "itu_p1203"):
        sys.path.insert(0, str(p))
    import numpy as np
    import control
    control.RealTCP.observe = lambda self, state: None                                  # deterministic TCP_INFO stub, both modes
    control.RealTCP.at_send = lambda self, k: (400.0 + 37.0 * (k % 11), 12.0 + (k % 7), float(k % 4), 0.04, 0.05 + 0.002 * (k % 9))
    import torch
    torch.set_num_threads(1)
    import decider14
    spec = json.loads(Path(os.environ["RD14_MEDIA_SPEC"]).read_text())
    sizes = spec["sizes_bytes"]
    out = {"replies": [], "first_ms": None, "warmup": None}
    for s in range(n_sessions):
        policy = policy_tpl.format(seed=s % 5)
        rng = np.random.default_rng(1000 + s)
        mean = float(rng.choice([300.0, 700.0, 1500.0, 4000.0, 9000.0]))
        t0 = time.perf_counter()
        ms = decider14.make_session(policy, f"s{s}")
        if mode == "warm":
            w = decider14.warmup_session(policy, ms, f"s{s}")
            out["warmup"] = out["warmup"] or w
        buf, rung, playing, reps = 0.0, 0, False, []
        for k in range(1, 61):
            cap = max(50.0, mean * float(rng.lognormal(0.0, 0.5)))
            b = sizes[rung][(k - 1) % len(sizes[rung])]
            fetch = b * 8 / 1000.0 / cap + 0.05
            buf = max(0.0, buf - fetch) + 2.0
            playing = playing or buf >= 4.0
            body = {"path": "/decide", "k": k, "buffer_s": round(min(buf, 30.0), 3), "playing": playing,
                    "last": {"rung": rung, "bytes": b, "fetch_s": round(fetch, 4), "final_s": round(fetch - 0.01, 4), "ttfb_s": 0.05, "abandoned": False}}
            t1 = time.perf_counter()
            rep = decider14.answer(ms, body)
            if s == 0 and k == 1:
                out["first_ms"] = round(1000 * (time.perf_counter() - t1), 2)
                out["session_build_ms"] = round(1000 * (t1 - t0), 2)
            reps.append([int(rep["rung"]), rep.get("rule"), bool(rep.get("check"))])
            rung = int(rep["rung"])
            buf = min(buf, 30.0)
        out["replies"].append(reps)
        if hasattr(ms.policy, "close"):
            ms.policy.close()
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sessions", type=int, default=20)
    ap.add_argument("--child", nargs=2)
    a = ap.parse_args()
    if a.child:
        print("RESULT " + json.dumps(child(a.child[0], a.child[1], a.sessions)))
        return
    env = {**os.environ, **ENV}
    ok, table = True, []
    for name, tpl in POLICIES.items():
        res = {}
        for mode in ("cold", "warm"):
            p = subprocess.run([sys.executable, str(Path(__file__).resolve()), "--sessions", str(a.sessions), "--child", tpl, mode],
                               capture_output=True, text=True, env=env, cwd=REPO / "abr_v2")
            line = next((x for x in p.stdout.splitlines() if x.startswith("RESULT ")), None)
            if line is None:
                print(f"{name} {mode}: FAILED\n{p.stderr[-2000:]}")
                sys.exit(1)
            res[mode] = json.loads(line[7:])
        same = res["cold"]["replies"] == res["warm"]["replies"]
        n = sum(len(x) for x in res["cold"]["replies"])
        diff = sum(c != w for cs, ws in zip(res["cold"]["replies"], res["warm"]["replies"]) for c, w in zip(cs, ws))
        ok &= same
        table.append({"arm": name, "decisions": n, "differ": diff, "identical": same, "first_decision_ms_cold": res["cold"]["first_ms"],
                      "first_decision_ms_warm": res["warm"]["first_ms"], "warmup": res["warm"]["warmup"]})
        print(json.dumps(table[-1]), flush=True)
    print("WARMUP_IDENTITY_OK" if ok else "WARMUP_IDENTITY_FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
