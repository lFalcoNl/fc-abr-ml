"""R16 browser-fidelity fit (LEDGER 'R16 browser-fidelity sim', prereg 10:35:56Z).
Profiles = sim15 Opts R16 fields built from knob groups; each knob value = measured_A.json value x a grid multiplier {0.5, 1, 1.5}.
Groups: floor (stall_floor_s), transfer (dl_scale - 1 and overhead_s scaled together), overhead (constant per-request overhead_s = req_overhead_s; never
together with transfer: two models of the same delay), start (start_delay_s), gaps (per-arm gap1/gap2/gap per measured_A).
Loss on half A slow windows = sum over the 5 arms of log(sim mean rebuffer_ratio / browser mean)^2.  Forward selection: start from none; each step adds the
(group, multiplier) with the lowest loss; it enters only if it cuts the current loss by >= 20%; stop otherwise.  -> r16/FIT16.json (+ every evaluated profile).
Selection (amendment 11:50Z, R16-V concerns 2-3): every candidate on members SCREEN_J = {0, .10, .20} s; best = lowest 3-member loss; if its multiplier is not x1 and the x1 loss is within the member sd of the best, x1 (measured) is taken; it enters iff loss <= 0.8 x current AND (current - loss) > member sd of its per-member losses; overhead grid {.5, 1, 1.5, 2}; final profile re-scored on all 5 members.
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
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
C = HERE.parent / "cand15"
M = HERE.parent / "progF" / "lc" / "models" / "r150"
ARMS = {"ml": "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2_fs_swk9.7_rdk0.000529_swr_tbk0.000126", "dashjs_throughput": "dashjs_throughput",
        "dashjs_bola": "dashjs_bola", "robustmpc": "released_robustmpc", "fugu": "released_fugu"}
MULT = (0.5, 1.0, 1.5)
MULTG = {"overhead": (0.5, 1.0, 1.5, 2.0)}   # V concern 3 (13:50Z amendment): the overhead grid extended one step
JIT = (0.0, 0.05, 0.10, 0.15, 0.20)     # timing-jitter ensemble (LEDGER 11:2xZ amendment): start offsets added to start_delay_s; member 0 = the plain profile
TOP = 3                                 # (superseded 11:50Z) per step: single-run screen, TOP best on the ensemble
SCREEN_J = (0, 2, 4)                    # V concern 2 (11:50Z amendment): every candidate on members {0, .10, .20} s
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


REMOTE = int(__import__("os").environ.get("FIT_REMOTE", "0"))     # > 0: the ML arm runs on fitq runners (r16/fitq_runner.sh), comparators here
ROOT = HERE.parents[3]
COMPS = [([str(C / "run_screen2.py"), "--variants", str(C / "comparators_thr_rmpc.json")]), ([str(C / "run_screen2.py"), "--variants", str(C / "comparators_bola.json"), "--bola-fix"]),
         ([str(HERE / "run_fugu_c.py"), "--variants", str(HERE / "comparators_fugu.json")])]


def _prof(sel: dict, j: int) -> Path:
    pf = C / "runs" / "m" / "r16fit" / f"{pname(sel, j)}.json"
    pf.parent.mkdir(parents=True, exist_ok=True)
    if not pf.exists():
        pf.write_text(json.dumps(profile(sel, j), indent=1) + "\n")
    return pf


def _nrows(d: Path, key: str) -> int:
    fs = list(d.glob(f"{key}.s*of*.jsonl"))
    assert len({f.name.rsplit(".s", 1)[1].split("of")[1] for f in fs}) <= 1, ("mixed shardings", d, key)   # R16-V guard: one sharding per arm directory
    return sum(sum(1 for _ in open(f)) for f in fs)


def prepare(items: list, listf: Path, tag: str, n: int) -> None:
    """Remote mode: submit the ML jobs of all (sel, j) items in one commit, run their comparators here (4 at a time)."""
    import os
    jobs, procs = [], []
    for sel, j in items:
        out = f"r16fit/{pname(sel, j)}_{tag}"
        d = C / "runs" / "m" / out
        if _nrows(d, ARMS["ml"]) < n:
            jf = HERE / "fitq" / f"{pname(sel, j)}_{tag}.json"
            if not jf.exists():
                jf.parent.mkdir(exist_ok=True)
                jf.write_text(json.dumps({"name": jf.stem, "list": listf.stem, "variant": "variants16_cells/c01_R15_n3cb3.json", "fc": "r150", "out": out,
                                          "profile": profile(sel, j)}, indent=1) + "\n")
                jobs.append(str(jf))
        pf = _prof(sel, j)
        common = ["--list", str(listf), "--out", out, "--plan-k", "76", "--fc-dir", str(M), "--rq-map", str(M / "rq_map.json")] + (["--fidelity", str(pf)] if (sel or j) else [])
        for cmd in COMPS:
            keys = ["released_fugu"] if "fugu" in cmd[-1] else (["dashjs_bola"] if "bola" in cmd[2] else ["dashjs_throughput", "released_robustmpc"])
            if any(_nrows(d, k) < n for k in keys):
                for k in keys:                       # an incomplete output (e.g. an interrupted run under older code) is redone from scratch
                    for f in list(d.glob(f"{k}.s*of*.jsonl")) + list(d.glob(f"{k}.s*of*.jsonl.manifest.json")):
                        f.unlink()
                procs.append([sys.executable, "-I", *cmd, *common])
    if jobs:
        subprocess.run(["git", "-C", str(ROOT), "add", *jobs], check=True)
        subprocess.run(["git", "-C", str(ROOT), "commit", "-q", "-m", f"R16 fitq: {len(jobs)} jobs", "--", str(HERE / "fitq")], check=True)
        for i in range(5):
            if subprocess.run(["git", "-C", str(ROOT), "push", "-q", "origin", "claude/r14-w3"]).returncode == 0:
                break
            time.sleep(2 ** (i + 1))
        print(f"submitted {len(jobs)} fitq jobs", flush=True)
    running = []
    while procs or running:
        while procs and len(running) < 4:
            running.append(subprocess.Popen(procs.pop(0), cwd=C, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE))
        p0 = running.pop(0)
        err = p0.communicate()[1]
        assert p0.returncode == 0, err.decode()[-1500:]


def collect(sel: dict, j: int, tag: str, n: int) -> Path:
    """Remote mode: wait until the ML rows of (sel, j) are on a fitq runner branch, copy them into the local rows dir."""
    out = f"r16fit/{pname(sel, j)}_{tag}"
    d = C / "runs" / "m" / out
    rel = f"pipeline/r14/w3/cand15/runs/m/{out}"
    while _nrows(d, ARMS["ml"]) < n:
        subprocess.run(["git", "-C", str(ROOT), "fetch", "-q", "origin", "+refs/heads/r16-fitq-*:refs/remotes/origin/r16-fitq-*"])
        for k in range(REMOTE):
            ref = f"origin/r16-fitq-{k}"
            ls = subprocess.run(["git", "-C", str(ROOT), "ls-tree", "--name-only", f"{ref}:{rel}"], capture_output=True, text=True)
            if ls.returncode != 0:
                continue
            d.mkdir(parents=True, exist_ok=True)
            for f in ls.stdout.split():
                if f.startswith(ARMS["ml"]):
                    (d / f).write_bytes(subprocess.run(["git", "-C", str(ROOT), "show", f"{ref}:{rel}/{f}"], capture_output=True, check=True).stdout)
            break
        if _nrows(d, ARMS["ml"]) < n:
            time.sleep(20)
    return d


def sim_means(d: Path, ids: list) -> dict:
    out = {}
    for a, key in ARMS.items():
        rs = {}
        for f in d.glob(f"{key}.s*of*.jsonl"):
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
    n = len(ids)

    def ev(sel):
        d = collect(sel, 0, "Aslow", n) if REMOTE else run(sel, lf, "Aslow")
        L, per = loss(br, sim_means(d, ids), ids)
        log["evals"].append({"profile": pname(sel), "sel": sel, "loss": L, "per_arm": per})
        (HERE / "FIT16.json").write_text(json.dumps(log, indent=1) + "\n")
        print(pname(sel), round(L, 4), {a: round(v["r"], 3) if v["r"] else None for a, v in per.items()}, flush=True)
        return L
    def ens(sel, js=tuple(range(len(JIT))), tag=""):
        if REMOTE:
            prepare([(sel, j) for j in js], lf, "Aslow", n)
        mem = [sim_means(collect(sel, j, "Aslow", n) if REMOTE else run(sel, lf, "Aslow", j), ids) for j in js]
        L, per = loss(br, None, ids, mem)
        Lm = [loss(br, m, ids)[0] for m in mem]
        sd = float(np.std(Lm, ddof=1)) if len(Lm) > 1 else 0.0
        log["evals"].append({"profile": pname(sel) + "_ENS" + tag, "sel": sel, "members": list(js), "loss": L, "member_losses": Lm, "member_loss_sd": sd, "per_arm": per})
        memlosses[pname(sel) + tag] = Lm
        (HERE / "FIT16.json").write_text(json.dumps(log, indent=1) + "\n")
        print(pname(sel) + "_ENS" + tag, round(L, 4), "sd", round(sd, 4), {a: (round(v["r"], 3), round(float(np.std([x for x in v["r_members"] if x])), 3)) for a, v in per.items()}, flush=True)
        return L, sd
    memlosses = {}
    cur = {}
    curL, _ = ens({}, SCREEN_J, "3")
    while True:
        gm = [(g, m) for g in GROUPS if g not in cur and not ({g} | set(cur)) >= {"transfer", "overhead"} for m in MULTG.get(g, MULT)]
        if not gm:
            break
        if REMOTE:
            prepare([({**cur, g: m}, j) for g, m in gm for j in SCREEN_J], lf, "Aslow", n)
        res = {(g, m): ens({**cur, g: m}, SCREEN_J, "3") for g, m in gm}
        (g, m), (L, sd) = min(res.items(), key=lambda kv: kv[1][0])
        note = ""
        if m != 1.0 and (g, 1.0) in res and abs(res[(g, 1.0)][0] - L) <= sd:          # prefer the measured value when the gain over it is within noise
            note = f"x{m:g} within member sd of x1 ({L:.4f} vs {res[(g, 1.0)][0]:.4f}, sd {sd:.4f}): measured x1 taken"
            m, (L, sd) = 1.0, res[(g, 1.0)]
        step = {"from": pname(cur), "best": pname({**cur, g: m}), "loss_before": curL, "loss_after": L, "member_loss_sd": sd, "cut": 1 - L / curL if curL > 0 else 0.0, "note": note}
        dl = np.array(memlosses[pname(cur) + "3"]) - np.array(memlosses[pname({**cur, g: m}) + "3"])      # per-member loss gains vs the current profile
        sd_pair = float(np.std(dl, ddof=1))
        step["paired_gain_sd"] = sd_pair
        step["enters"] = bool(curL > 0 and L <= 0.8 * curL and (curL - L) > sd and (curL - L) > sd_pair)   # coordinator 13:03Z: unpaired AND paired
        log["steps"].append(step)
        (HERE / "FIT16.json").write_text(json.dumps(log, indent=1) + "\n")
        print("STEP", step, flush=True)
        if not step["enters"]:
            break
        cur, curL = {**cur, g: m}, L
    Lall, sdall = ens(cur, tuple(range(len(JIT))), "5")
    log["final"] = {"profile": pname(cur), "sel": cur, "loss_A_3members": curL, "loss_A_5members": Lall, "member_loss_sd_5": sdall, "fidelity": profile(cur)}
    (HERE / "FIT16.json").write_text(json.dumps(log, indent=1) + "\n")
    print("FINAL", log["final"], flush=True)


if __name__ == "__main__":
    main()
