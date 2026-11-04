"""Parity of the RELEASED Puffer arms (released_fugu, released_robustmpc) in sim14 vs W1's real-browser decisions.  Development only.

    python3 -I parity_puffer14.py LOGDIR OUT.json [ROWS.jsonl]     # LOGDIR/<K>/pilot_rp13_<K>.jsonl(+.logs.jsonl.gz), copied with `git show`

Resumable: ROWS.jsonl (default OUT.json + '.rows') gets one line per finished window; a rerun skips those windows.

Window rule (LEDGER pipeline/LEDGER.jsonl line "parity of the released Puffer arms in sim14 vs W1's browser", fixed before any browser row was read):
the first 40 RP13 windows of W1's pilot branches origin/claude/r14-w1-pilot-K, in branch order K = 0..13 then position order within the branch's file,
that are NOT in an earlier set (first dash.js parity set = every row of branches 8..12; calibration set; second (first-download) parity set; the
lists are in notes14/PARITY.md and FIRSTDL.md and are repeated below), with both 'robustmpc' and 'fugu' slots.  Only pilot_rp13_K files are opened
(they hold RP13 rows only); pilot_rp9_K files are never opened.  If fewer than 40 exist, all are used and the shortfall is reported.

Tolerance (fixed): free-running; first rung 100 %; per-decision rung agreement >= 90 % per arm (decision k of the browser = extra.decisions
first entry of k, k = 1..n-1, n <= 50); per-arm means of Yin QoE / rebuffer ratio / mean VMAF (first n segments, same formulas both sides,
parity14.metrics) of the simulator inside the browser's 95 % window-bootstrap CI (percentile, 10000 resamples, seed 14); a degenerate CI
(all browser values equal) is reported, not a failure.  Startup is descriptive.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import math
import random
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "ladder14"))
import ladder14 as L  # noqa: E402

L.paths()
sys.path.insert(0, str(HERE / "vendor"))
import cta2066  # noqa: E402

NSEG = 50
SEG_S = 2.0
ARMS = {"robustmpc": "released_robustmpc", "fugu": "released_fugu"}
BRANCHES = tuple(range(14))

SECOND = {int(x) for x in ("0,250,350,700,950,1050,1400,1650,1750,2100,2350,2450,2800,2900,3000,3050,3150,3450,3500,3600,3700,3750,3850,4150,"
                           "4200,4300,4400,4450,4550,4850,4900,5000,5100,5150,5250,5550,5600,5700,5800,5850").split(",")}
CALIB = {100, 200, 650, 800, 900, 1350, 1500, 1600, 2050, 2200, 2300, 2750}


def read_branch(logdir: Path, k: int) -> tuple[list[dict[str, Any]], dict[int, dict[str, Any]]]:
    f = logdir / str(k) / f"pilot_rp13_{k}.jsonl"
    if not f.exists() or f.stat().st_size == 0:
        return [], {}
    rows = [json.loads(x) for x in f.read_text().splitlines() if x.strip()]
    logs: dict[int, dict[str, Any]] = {}
    with gzip.open(str(f) + ".logs.jsonl.gz", "rt") as fh:
        try:
            for line in fh:
                w = json.loads(line)
                logs[w["i"]] = w["logs"]
        except EOFError:
            pass                                    # branch 7: gzip trailer missing, lines before it parse
    return rows, logs


def select_windows(logdir: Path, limit: int = 40) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    first_set: set[int] = set()
    for k in range(8, 13):
        first_set |= {r["i"] for r in read_branch(logdir, k)[0]}
    used = first_set | CALIB | SECOND
    chosen: list[dict[str, Any]] = []
    info: dict[str, Any] = {"used_positions": len(used), "per_branch_rows": {}}
    for k in BRANCHES:
        rows, logs = read_branch(logdir, k)
        info["per_branch_rows"][k] = len(rows)
        for r in sorted(rows, key=lambda r: r["i"]):
            if r["i"] in used or r["i"] not in logs or not all(a in logs[r["i"]] for a in ARMS):
                continue
            chosen.append({"i": r["i"], "name": r["name"], "branch": k, "logs": logs[r["i"]]})
    info["eligible"] = len(chosen)
    return chosen[:limit], info


def browser_arm(log: dict[str, Any]) -> dict[str, Any] | None:
    ev = log["events"]
    first: dict[int, int] = {}
    last: dict[int, dict[str, Any]] = {}
    for e in ev:
        if e["type"] == "segment_loaded":
            first.setdefault(e["index"], e["rung"])
            last[e["index"]] = e
    n = 0
    while n < NSEG and n in last:
        n += 1
    if n < 2:
        return None
    dec: dict[int, int] = {}
    for d in log["extra"]["decisions"]:
        dec.setdefault(d["k"], d["rung"])
    t_cut = last[n - 1]["t"]
    cut = [e for e in ev if e["t"] <= t_cut and e["type"] != "session_end" and not (e["type"] == "quality_change" and e.get("from_rung") is None)]
    cut.append({"t": t_cut, "type": "session_end", "media_time_s": n * SEG_S})
    stall_s = sum(d for _, d in cta2066.stalls(cut))
    return {"n": n, "decisions": [dec.get(k, -1) for k in range(n)], "first_req": [first[k] for k in range(n)],
            "played": [last[k]["rung"] for k in range(n)], "stall_s": stall_s, "startup_s": cta2066.startup_time_s(cut),
            "abandons": len(log["extra"].get("abandons", [])),
            "redownloads": sum(1 for q in log["extra"]["requests"] if q["index"] < n) - n}


def metrics(rungs: list[int], stall_s: float, startup_s: float) -> dict[str, float]:
    import w2_yin_qoe as Y
    n = len(rungs)
    rates = [L.SIZES_BYTES[r][k % L.N_SEG] * 8 / L.SEG_S / 1e3 for k, r in enumerate(rungs)]
    vm = [L.VMAF[r][k % L.N_SEG] for k, r in enumerate(rungs)]
    return {"yin_qoe": Y.yin_bitrate_qoe(rates, stall_s, startup_s), "rebuffer_ratio": stall_s / (stall_s + n * L.SEG_S),
            "vmaf_mean": sum(vm) / n, "stall_s": stall_s, "startup_s": startup_s}


def boot_ci(xs: list[float], b: int = 10000, seed: int = 14) -> tuple[float, float, float]:
    rng = random.Random(seed)
    n = len(xs)
    ms = sorted(sum(xs[rng.randrange(n)] for _ in range(n)) / n for _ in range(b))
    return sum(xs) / n, ms[int(0.025 * b)], ms[int(0.975 * b) - 1]


def fugu5_browser(t: dict[str, float]) -> list[float]:
    return [t["delivery_rate_Bps"] / 1500.0, t["cwnd"], t["in_flight"], t["min_rtt_us"] / 1e6, t["rtt_us"] / 1e6]


def sim_arm(sim14: Any, arm: str, w: Any) -> dict[str, Any]:
    import released14 as rel
    pol, rule, first = sim14.policy_for(arm)
    rel.bind_sim(pol, w, sim14._D["C"]._W["tcp"])
    calls: dict[int, list[float]] = {}
    if getattr(pol, "tcp", None) is not None:
        inner = pol.tcp.at_send

        def at_send(k: int) -> Any:
            v = inner(k)
            calls[k] = [float(x) for x in v]
            return v
        pol.tcp.at_send = at_send
    s = sim14.run_session(pol, rule, w, first)
    return {"rungs": [int(r) for r in s.rungs[:NSEG]], "rebuf": [float(x) for x in s.rebuffer_s[:NSEG]], "startup_s": float(s.startup_s),
            "abandons": float(s.abandons), "tcp": {str(k): v for k, v in calls.items()}}


def browser_tcp(log: dict[str, Any]) -> dict[int, list[float]]:
    out: dict[int, list[float]] = {}
    for s in log.get("server", []):
        if s.get("tcp"):
            out[int(s["seg"])] = fugu5_browser(s["tcp"])          # last entry per seg wins, as RealTCP.segs
    return out


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    logdir, outp = Path(sys.argv[1]), Path(sys.argv[2])
    rowsp = Path(sys.argv[3]) if len(sys.argv) > 3 else Path(str(outp) + ".rows")
    wins, info = select_windows(logdir)
    print(f"{len(wins)} windows ({info['eligible']} eligible)", [(w['branch'], w['i']) for w in wins], flush=True)
    import sim14
    sim14.init()
    import datetime as dt

    import puffer6
    puffer6.FIRST_DAY["rp13"], puffer6.KEEP6["rp13"] = dt.date(2023, 12, 1), 6000
    puffer6.SEALED_OK = True
    done: dict[int, dict[str, Any]] = {}
    if rowsp.exists():
        for line in rowsp.read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                done[r["i"]] = r
    for b in wins:
        if b["i"] in done:
            continue
        w = puffer6.load("rp13", [b["i"]])[0]
        assert w.name == b["name"], (w.name, b["name"])
        row: dict[str, Any] = {"i": b["i"], "branch": b["branch"], "name": b["name"], "arms": {}}
        for bn, sn in ARMS.items():
            ba = browser_arm(b["logs"][bn])
            if ba is None:
                continue
            sm = sim_arm(sim14, sn, w)
            n = ba["n"]
            ent: dict[str, Any] = {"browser": ba, "sim_dec": sm["rungs"][:n], "sim_startup_s": sm["startup_s"],
                                   "sim_stall_s": sum(sm["rebuf"][:n]), "sim_abandons": sm["abandons"]}
            ent["browser_m"] = metrics(ba["played"], ba["stall_s"], ba["startup_s"])
            ent["sim_m"] = metrics(sm["rungs"][:n], ent["sim_stall_s"], sm["startup_s"])
            if bn == "fugu":
                ent["sim_tcp"], ent["browser_tcp"] = sm["tcp"], {str(k): v for k, v in browser_tcp(b["logs"][bn]).items()}
            row["arms"][bn] = ent
        with open(rowsp, "a") as fh:
            fh.write(json.dumps(row) + "\n")
        done[b["i"]] = row
        print("window", b["i"], "done", flush=True)

    res: dict[str, Any] = {"info": info, "windows": [(w["branch"], w["i"]) for w in wins], "arms": {},
                           "log_sha256": {k: [sha(logdir / str(k) / f"pilot_rp13_{k}.jsonl"), sha(logdir / str(k) / f"pilot_rp13_{k}.jsonl.logs.jsonl.gz")]
                                          for k in BRANCHES if (logdir / str(k) / f"pilot_rp13_{k}.jsonl").exists()
                                          and (logdir / str(k) / f"pilot_rp13_{k}.jsonl").stat().st_size}}
    for bn in ARMS:
        rs = [done[w["i"]]["arms"][bn] for w in wins if bn in done[w["i"]]["arms"]]
        s: dict[str, Any] = {"n_windows": len(rs)}
        s["first_rung_match"] = sum(1 for r in rs if r["sim_dec"][0] == r["browser"]["decisions"][0]) / len(rs)
        s["browser_first_rungs"] = sorted({r["browser"]["decisions"][0] for r in rs})
        tot = ag = agp = 0
        first_div: list[int | None] = []
        diffs: dict[int, int] = {}
        for r in rs:
            fd = None
            for k in range(1, r["browser"]["n"]):
                tot += 1
                a = r["sim_dec"][k] == r["browser"]["decisions"][k]
                ag += int(a)
                agp += int(r["sim_dec"][k] == r["browser"]["played"][k])
                if not a:
                    diffs[r["sim_dec"][k] - r["browser"]["decisions"][k]] = diffs.get(r["sim_dec"][k] - r["browser"]["decisions"][k], 0) + 1
                    fd = fd if fd is not None else k
            first_div.append(fd)
        s.update({"n_decisions": tot, "decision_agreement": ag / tot, "decision_vs_played_agreement": agp / tot,
                  "first_divergence_k_per_window": first_div, "diff_sim_minus_browser": dict(sorted(diffs.items())),
                  "browser_decision_ne_first_request": sum(1 for r in rs for k in range(r["browser"]["n"]) if r["browser"]["decisions"][k] != r["browser"]["first_req"][k]),
                  "browser_redownloads": sum(r["browser"]["redownloads"] for r in rs), "browser_abandons": sum(r["browser"]["abandons"] for r in rs)})
        for key in ("yin_qoe", "rebuffer_ratio", "vmaf_mean", "stall_s", "startup_s"):
            xs = [r["browser_m"][key] for r in rs]
            m, lo, hi = boot_ci(xs)
            sm = sum(r["sim_m"][key] for r in rs) / len(rs)
            s[key] = {"browser": m, "ci_lo": lo, "ci_hi": hi, "sim": sm, "degenerate": max(xs) == min(xs), "inside": lo <= sm <= hi}
        s["diag_yin_sim_with_browser_startup"] = sum(metrics(r["sim_dec"], r["sim_stall_s"], r["browser"]["startup_s"])["yin_qoe"] for r in rs) / len(rs)
        if bn == "fugu":
            ratios: dict[str, list[float]] = {n_: [] for n_ in ("delivery_rate", "cwnd", "in_flight", "min_rtt", "rtt")}
            for r in rs:
                for k, sv in r["sim_tcp"].items():
                    bv = r["browser_tcp"].get(k)
                    if bv and int(k) < r["browser"]["n"]:
                        for j, n_ in enumerate(ratios):
                            if bv[j] > 0:
                                ratios[n_].append(sv[j] / bv[j])
            s["tcp_sim_over_browser_median"] = {n_: (sorted(v)[len(v) // 2] if v else None) for n_, v in ratios.items()}
            s["tcp_n"] = {n_: len(v) for n_, v in ratios.items()}
        s["pass_first_rung"] = s["first_rung_match"] == 1.0
        s["pass_agreement"] = s["decision_agreement"] >= 0.9
        s["pass_primaries"] = all(s[k]["inside"] or s[k]["degenerate"] for k in ("yin_qoe", "rebuffer_ratio", "vmaf_mean"))
        res["arms"][bn] = {"summary": s}
    outp.write_text(json.dumps(res, indent=1))
    for bn in ARMS:
        print(bn, json.dumps(res["arms"][bn]["summary"], indent=1))


if __name__ == "__main__":
    main()
