"""W3 round 9 lever check on n2 (sim14 via round8's harness; comparators and n2 rows reused from round8/runs). Development only.
  python3 -I run9.py play --shard K/N      arms ml_sw2 ml_sw4 ml_r30 ml_p05 ml_c2 (ML unit = seed i%5), 300 windows, resumable
  python3 -I run9.py gzip
Levers (each = n2 plus ONE change): sw2/sw4 spec switch_weight 2/4; r30 spec stall_weight 24; p05 variant key stall_p0=0.05 (round6 r6common R1:
value -= 458.1*max(0,p_stall-0.05)); c2: chunk 0 at rung 2 for the ML (harness-rule change, flag in this wrapper only; PENDING COORDINATOR APPROVAL).
"""
from __future__ import annotations

import copy
import gzip
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path.insert(0, str(W3 / "round8"))
sys.path.insert(0, str(W3 / "round6"))
import run8  # noqa: E402  (sets SIM14_DASHJS=dashjs14, imports sim14, candidate14)
import sim14  # noqa: E402
import candidate14 as CAND  # noqa: E402

LEVERS = {"sw2": {"spec": {"switch_weight": 2.0}}, "sw4": {"spec": {"switch_weight": 4.0}}, "r30": {"spec": {"stall_weight": 24.0}},
          "p05": {"variant": {"stall_p0": 0.05}}, "c2": {"variant": {"chunk0": "rung2"}}, "c2p": {"variant": {"chunk0": "planner", "chunk0_prior_kbps": 1500.0}},
          "c2q": {"variant": {"chunk0": "planner", "chunk0_prior_kbps": 4000.0}}}


GRID = {v["id"]: v for v in json.loads((HERE / "grid.json").read_text())["variants"]}
for _id, _v in GRID.items():
    LEVERS[_id] = {"variant": _v["variant"]}


def variant_of(vid, base=None):
    if vid in GRID:
        return copy.deepcopy(GRID[vid])
    v = copy.deepcopy(base or run8.variant("n2"))
    L = LEVERS[vid]
    v["id"] = vid
    v["why"] = f"n2 + lever {vid}: {L}"
    for sp in v["specs"].values():
        sp.update(L.get("spec", {}))
    v["variant"] = {**v["variant"], **L.get("variant", {})}
    v.pop("sha256", None)
    v["sha256"] = CAND.variant_sha(v)
    return v


_C = {}
_P = {"pol": None, "c0": []}
PRIOR_KBPS = float(os.environ.get("R9_PRIOR_KBPS", "1500"))
_cur = [None]


def install():
    import r6common as R6
    n2cfg = CAND.load_frozen(W3 / "round8/frozen/n2_shared.json")

    def ml_candidate(seed):
        vid = _cur[0]
        if (vid, seed) not in _C:
            v = variant_of(vid)
            spec = v["specs"][f"ml_s{seed}"]
            CAND.check_environment(n2cfg, spec)                      # same ladder/media/code/models as the frozen n2
            pol = R6.build_ml(spec, {k: x for k, x in v["variant"].items() if k not in ("chunk0", "chunk0_prior_kbps")})   # chunk0 is applied by this wrapper (see chunk0_rule)
            _C[(vid, seed)] = CAND.Candidate(pol, spec, v, n2cfg, f"ml_s{seed}")
        return _C[(vid, seed)]
    sim14.ml_candidate = ml_candidate
    orig = sim14.policy_for
    import abr.eval.simulator as SIM
    from abr.eval.simulator import FeatureExtractor, _sample_at, build_state
    from p4 import sim_config
    prev = SIM.player_step

    def player_step(ps, trace, ladder, rung, abandon=False):
        # chunk0 "planner": the planner decides segment 0 from the cold-start state (buffer 0, not playing, empty throughput history: its prior)
        if _P["pol"] is not None and ps.segment_index == 0:
            from abr.policy.base import State
            cfg = sim_config(True)
            sm = _sample_at(trace, ps.t_s)
            ex = FeatureExtractor(cfg.feature); ex.reset()
            ahead = SIM.sizes_ahead(ps, ladder)
            p0 = float(PRIOR_KBPS)
            dl = sm.rtt_ms / 1000.0 + ahead[0][0] / p0                       # the prior as a one-sample history (rung-0 size, prior goodput)
            st = State(buffer_s=0.0, last_rung=0, throughput_kbps=p0, throughput_history_kbps=(p0,), rtt_ms=sm.rtt_ms, lcb_kbps=p0,
                       features=ex.window_tensor(), playing=False, size_history_kbit=(ahead[0][0],), download_history_s=(dl,), sizes_ahead_kbit=ahead)
            rung = max(0, min(ladder.n_rungs - 1, int(_P["pol"].decide(st))))
            _P["pol"].reset()                          # the k=0 consultation leaves no state behind (the pseudo-sample is not a download)
            _P["c0"].append(rung)
        return prev(ps, trace, ladder, rung, abandon)
    SIM.player_step = player_step

    def policy_for(arm, seed=0):
        pol, rule, first = orig(arm, seed)
        c0 = LEVERS[_cur[0]].get("variant", {}).get("chunk0")
        global PRIOR_KBPS
        PRIOR_KBPS = LEVERS[_cur[0]].get("variant", {}).get("chunk0_prior_kbps", PRIOR_KBPS)
        _P["pol"] = pol if (arm == "ml" and c0 == "planner") else None
        if arm == "ml" and c0 == "rung2":
            first = 2
        return pol, rule, first
    sim14.policy_for = policy_for


ARMS = [f"ml_{v}" for v in (os.environ.get("R9_LEVERS") or ",".join(l for l in LEVERS if l not in GRID)).split(",")]


def run(shard, n):
    (HERE / "runs").mkdir(exist_ok=True)
    sim14.init(); run8.install_ml(); install()                         # run8.install_ml also installs the dashjs hook (harmless for ML)
    sim14.ml_candidate = sim14.ml_candidate                                 # (install() above replaced run8's ml_candidate)
    todo = [c for k, c in enumerate(run8.cells()) if k % n == shard]
    files = {a: HERE / "runs" / f"{a}.shard{shard}.jsonl" for a in ARMS}
    done = {a: ({(json.loads(l)["split"], json.loads(l)["i"]) for l in f.read_text().splitlines() if l.strip()} if f.exists() else set()) for a, f in files.items()}
    for split, i in todo:
        w = None
        for a in ARMS:
            if (split, i) in done[a]:
                continue
            w = w or sim14._D["C"].window(split, i)
            _cur[0] = a[3:]
            t0 = time.perf_counter(); n0 = sim14.STATS["not_playing"]
            ss = sim14.session("ml", w, i % 5)
            m = sim14.score14.score14(ss, sim14.K)
            r = {"arm": a, "split": split, "i": i, "name": w.name, "seed": i % 5, "chunk0_rung": int(ss.rungs[0]), "m": m, "ml": m,
                 "not_playing_decisions": sim14.STATS["not_playing"] - n0, "secs": round(time.perf_counter() - t0, 2)}
            with files[a].open("a") as f:
                f.write(json.dumps(r) + "\n")
        print(time.strftime("%H:%M:%S"), "done", split, i, flush=True)
    print("SHARD DONE", shard, flush=True)


def gz():
    for a in ARMS:
        rows = {}
        for f in sorted((HERE / "runs").glob(f"{a}.shard*.jsonl")):
            for l in f.read_text().splitlines():
                if l.strip():
                    r = json.loads(l); rows[(r["split"], r["i"])] = r
            f.unlink()
        if rows:
            with gzip.open(HERE / "runs" / f"{a}.jsonl.gz", "wt") as g:
                for k in sorted(rows): g.write(json.dumps(rows[k]) + "\n")


if __name__ == "__main__":
    if sys.argv[1] == "gzip": gz()
    else:
        k, n = map(int, sys.argv[sys.argv.index("--shard") + 1].split("/"))
        run(k, n)
