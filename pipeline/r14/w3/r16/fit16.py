"""R16 browser-fidelity fit (LEDGER 'R16 browser-fidelity sim', prereg 10:35:56Z).
Profiles = sim15 Opts R16 fields built from knob groups; each knob value = measured_A.json value x a grid multiplier {0.5, 1, 1.5}.
Groups: floor (stall_floor_s), transfer (dl_scale - 1 and overhead_s scaled together), overhead (constant per-request overhead_s = req_overhead_s; never
together with transfer: two models of the same delay), start (start_delay_s), gaps (per-arm gap1/gap2/gap per measured_A).
Loss on half A slow windows = sum over the 5 arms of log(sim mean rebuffer_ratio / browser mean)^2.  Forward selection: start from none; each step adds the
(group, multiplier) with the lowest loss; it enters only if it cuts the current loss by >= 20%; stop otherwise.  -> r16/FIT16.json (+ every evaluated profile).
Timing-jitter ensemble (amendment, coordinator 11:13Z): the sim's ML stall swings ~+-20% under ~0.2 s timing changes, so every step screens each candidate on
one run, re-scores the TOP 3 on a 5-member ensemble (start offsets JIT added to start_delay_s; member 0 = the plain run) and selects / applies the 20% rule on the
ensemble loss (sim mean = mean over members); the spread (sd of r over members) is reported per arm.
  python3 -I r16/fit16.py BROWSER_PKL          (resumable: rows under cand15/runs/m/r16fit/<profile>)"""
import hashlib
import json
import math
import pickle
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
C = HERE.parent / "cand15"
M = HERE.parent / "progF" / "lc" / "models" / "r150"
ARMS = {"ml": "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2_fs_swk9.7_rdk0.000529_swr_tbk0.000126", "dashjs_throughput": "dashjs_throughput",
        "dashjs_bola": "dashjs_bola", "robustmpc": "released_robustmpc", "fugu": "released_fugu"}
MULT = (0.5, 1.0, 1.5)
JIT = (0.0, 0.05, 0.10, 0.15, 0.20)     # timing-jitter ensemble (LEDGER 11:2xZ amendment): start offsets added to start_delay_s; member 0 = the plain profile
TOP = 3                                 # per step: single-run screen of every candidate, the TOP best re-scored on the ensemble, selection by ensemble loss
GROUPS = ("floor", "transfer", "overhead", "start", "gaps")


def profile(sel: dict, j: int = 0) -> dict:
    ms = json.loads((HERE / "measured_A.json").read_text())
    common, arms = {}, {}
    if j:
        common["start_delay_s"] = JIT[j]
    if "floor" in sel:
        common["stall_floor_s"] = round(ms["stall_floor_s"] * sel["floor"], 4)
    if "transfer" in sel:
        common["dl_scale"] = round(1 + (ms["dl_scale"] - 1) * sel["transfer"], 4)
        common["overhead_s"] = round(ms["overhead_s"] * sel["transfer"], 4)
    if "overhead" in sel:                         # constant per-request cost (added after the 10:47Z diagnosis, LEDGER prereg_detail 2); exclusive with transfer
        common["overhead_s"] = round(ms["req_overhead_s"] * sel["overhead"], 4)
    if "start" in sel:
        common["start_delay_s"] = round(ms["start_delay_s"] * sel["start"] + (JIT[j] if j else 0.0), 4)
    if "gaps" in sel:
        for a, g in ms["gaps"].items():
            arms[a] = {k: round(v * sel["gaps"], 4) for k, v in g.items()}
    return {"sel": sel, "jitter_member": j, "common": common, "arms": arms}


def pname(sel: dict, j: int = 0) -> str:
    return "p_" + ("_".join(f"{g}{sel[g]:g}" for g in GROUPS if g in sel) or "none") + (f"_j{j}" if j else "")


def run(sel: dict, listf: Path, tag: str, j: int = 0) -> Path:
    name = pname(sel, j)
    pf = C / "runs" / "m" / "r16fit" / f"{name}.json"
    pf.parent.mkdir(parents=True, exist_ok=True)
    if not pf.exists():
        pf.write_text(json.dumps(profile(sel, j), indent=1) + "\n")
    out = f"r16fit/{name}_{tag}"
    common = ["--list", str(listf), "--out", out, "--plan-k", "76", "--fc-dir", str(M), "--rq-map", str(M / "rq_map.json")] + (["--fidelity", str(pf)] if (sel or j) else [])
    jobs = [([str(C / "run_screen2.py"), "--variants", str(C / "variants15_n3cb3.json")], []), ([str(C / "run_screen2.py"), "--variants", str(C / "comparators_thr_rmpc.json")], []),
            ([str(C / "run_screen2.py"), "--variants", str(C / "comparators_bola.json"), "--bola-fix"], []), ([str(HERE / "run_fugu_c.py"), "--variants", str(HERE / "comparators_fugu.json")], [])]
    for cmd, _ in jobs:
        ps = [subprocess.Popen([sys.executable, "-I", *cmd, "--shard", f"{k}/4", *common], cwd=C, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE) for k in range(4)]
        for p in ps:
            err = p.communicate()[1]
            assert p.returncode == 0, err.decode()[-1500:]
    return C / "runs" / "m" / out


def sim_means(d: Path, ids: list) -> dict:
    out = {}
    for a, key in ARMS.items():
        rs = {}
        for f in d.glob(f"{key}.s*of4.jsonl"):
            for line in open(f):
                r = json.loads(line)
                rs[r["i"]] = r["m"]["rebuffer_ratio"]
        assert set(ids) <= set(rs), (a, len(rs))
        out[a] = rs
    return out


def browser(pkl: str) -> dict:
    B = pickle.load(open(pkl, "rb"))
    return {a: {i: v["m"]["rebuffer_ratio"] for (i, s), v in B.items() if s == a and v["m"]} for a in ARMS}


def loss(br: dict, sm: dict, ids: list, members: list | None = None) -> tuple[float, dict]:
    """sm = one run's rows, or with members = [rows of each ensemble member]: sim mean = mean over members (spread = their sd)."""
    per = {}
    for a in ARMS:
        ii = [i for i in ids if i in br[a]]
        b = np.mean([br[a][i] for i in ii])
        ms_ = [np.mean([m[a][i] for i in ii]) for m in (members or [sm])]
        s = float(np.mean(ms_))
        per[a] = {"browser": float(b), "sim": s, "r": float(b / s) if s > 0 else None, "n": len(ii), "sim_members": [float(x) for x in ms_],
                  "r_members": [float(b / x) if x > 0 else None for x in ms_]}
    return float(sum(math.log(per[a]["sim"] / per[a]["browser"]) ** 2 for a in ARMS)), per


def main():
    br = browser(sys.argv[1])
    lf = HERE / "lists" / "calibA_slow.json"
    ids = [w["i"] for w in json.loads(lf.read_text())["windows"]]
    log = {"rule": __doc__.split("\n")[1:4], "measured_A_sha256": hashlib.sha256((HERE / "measured_A.json").read_bytes()).hexdigest(), "evals": [], "steps": []}
    def ev(sel):
        d = run(sel, lf, "Aslow")
        L, per = loss(br, sim_means(d, ids), ids)
        log["evals"].append({"profile": pname(sel), "sel": sel, "loss": L, "per_arm": per})
        (HERE / "FIT16.json").write_text(json.dumps(log, indent=1) + "\n")
        print(pname(sel), round(L, 4), {a: round(v["r"], 3) if v["r"] else None for a, v in per.items()}, flush=True)
        return L
    def ens(sel):
        mem = [sim_means(run(sel, lf, "Aslow", j), ids) for j in range(len(JIT))]
        L, per = loss(br, None, ids, mem)
        log["evals"].append({"profile": pname(sel) + "_ENS", "sel": sel, "ensemble": list(JIT), "loss": L, "per_arm": per})
        (HERE / "FIT16.json").write_text(json.dumps(log, indent=1) + "\n")
        print(pname(sel) + "_ENS", round(L, 4), {a: (round(v["r"], 3), round(float(np.std([x for x in v["r_members"] if x])), 3)) for a, v in per.items()}, flush=True)
        return L
    ev({})
    cur, curL = {}, ens({})
    while True:
        cands = [(ev({**cur, g: m}), g, m) for g in GROUPS if g not in cur and not ({g} | set(cur)) >= {"transfer", "overhead"} for m in MULT]
        if not cands:
            break
        cands = sorted((ens({**cur, g: m}), g, m) for _, g, m in sorted(cands)[:TOP])
        L, g, m = cands[0]
        step = {"from": pname(cur), "best": pname({**cur, g: m}), "loss_before": curL, "loss_after": L, "cut": 1 - L / curL if curL > 0 else 0.0}
        step["enters"] = bool(curL > 0 and L <= 0.8 * curL)
        log["steps"].append(step)
        (HERE / "FIT16.json").write_text(json.dumps(log, indent=1) + "\n")
        print("STEP", step, flush=True)
        if not step["enters"]:
            break
        cur, curL = {**cur, g: m}, L
    log["final"] = {"profile": pname(cur), "sel": cur, "loss_A": curL, "fidelity": profile(cur)}
    (HERE / "FIT16.json").write_text(json.dumps(log, indent=1) + "\n")
    print("FINAL", log["final"], flush=True)


if __name__ == "__main__":
    main()
