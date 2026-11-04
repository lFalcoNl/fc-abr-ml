"""Parity of the dashjs14 simulator arms against W1's browser logs (dash.js 4.7.4 in Chrome over mahimahi).  Development only.

    python3 -I parity14.py LOGDIR OUT.json            # LOGDIR holds pilot_rp13_K.jsonl(+.logs.jsonl.gz) copied with `git show` (sha256 in notes)

Window rule (fixed BEFORE any outcome was looked at; notes14/PARITY.md): every RP13 window of the pilot branches claude/r14-w1-pilot-K that
had its full 8 RP13 rows when fetched (K = 8, 9, 10, 11, 12 -> 40 windows), both dash.js slots present.  No rp9 row is read.
Fixed tolerance (LEDGER main 84651c72): first rung 100 %; per-decision rung agreement >= 90 % per arm; per-arm means of Yin QoE /
rebuffer ratio / mean VMAF (first 50 segments) of the simulator inside the browser's 95 % CI (t interval over windows).

Browser side (first 50 segment indices, i.e. truncated at index 49): decision rung of index k = rung of the FIRST request of k; played rung =
rung of the LAST request of k (fast switch re-downloads, W1 README); startup = first_frame - play_request; stalls = waiting->playing
intervals (cta2066.stalls) starting before the played copy of index 49 completed. The three metrics are then computed with the same formulas
as ladder14/real_metrics.metrics14 (Yin: per-segment delivered kbit/s from the media table, mu = mu_s = 3000; rebuffer ratio = stall /
(stall + n x 2 s); VMAF table), so only the session facts (rungs, stall seconds, startup) differ between the two sides.
"""
from __future__ import annotations

import gzip
import json
import math
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "ladder14"))
import ladder14 as L  # noqa: E402

L.paths()
sys.path.insert(0, "/tmp/claude-0/-home-user-fc-abr-ml/a1815ec3-fc5d-5747-befd-8fd7bfd692ca/scratchpad/w1")   # cta2066.py (W1 branch copy, sha256 in notes)
import cta2066  # noqa: E402
import dashjs14 as D  # noqa: E402

NSEG = 50
SEG_S = 2.0
BR_ARMS = ("dashjs_throughput", "dashjs_bola")
KS = (8, 9, 10, 11, 12)


def load_browser(logdir: Path) -> dict[int, dict[str, Any]]:
    out: dict[int, dict[str, Any]] = {}
    for k in KS:
        rows = [json.loads(x) for x in (logdir / f"pilot_rp13_{k}.jsonl").read_text().splitlines() if x.strip()]
        names = {r["i"]: r["name"] for r in rows}
        with gzip.open(logdir / f"pilot_rp13_{k}.jsonl.logs.jsonl.gz", "rt") as fh:
            for line in fh:
                w = json.loads(line)
                if w["i"] in names and all(a in w["logs"] for a in BR_ARMS):
                    out[w["i"]] = {"name": names[w["i"]], "logs": w["logs"], "branch": k}
    return dict(sorted(out.items()))


def browser_arm(log: dict[str, Any]) -> dict[str, Any] | None:
    ev = log["events"]
    seg = [e for e in ev if e["type"] == "segment_loaded"]
    first: dict[int, int] = {}
    last: dict[int, dict[str, Any]] = {}
    for e in seg:
        first.setdefault(e["index"], e["rung"])
        last[e["index"]] = e
    n = 0
    while n < NSEG and n in last:
        n += 1
    if n < 2:
        return None
    t_cut = last[n - 1]["t"]
    cut = [e for e in ev if e["t"] <= t_cut and e["type"] != "session_end" and not (e["type"] == "quality_change" and (e.get("from_rung") is None))]
    cut.append({"t": t_cut, "type": "session_end", "media_time_s": n * SEG_S})
    stalls = cta2066.stalls(cut)
    stall_s = sum(d for _, d in stalls)
    startup = cta2066.startup_time_s(cut)
    played = [last[k]["rung"] for k in range(n)]
    return {"n": n, "decisions": [first[k] for k in range(n)], "played": played, "stall_s": stall_s, "startup_s": startup,
            "abandons": len(log["extra"].get("abandons", [])), "dropped": None}


def metrics(rungs: list[int], stall_s: float, startup_s: float) -> dict[str, float]:
    import w2_yin_qoe as Y
    n = len(rungs)
    rates = [L.SIZES_BYTES[r][k % L.N_SEG] * 8 / L.SEG_S / 1e3 for k, r in enumerate(rungs)]
    vm = [L.VMAF[r][k % L.N_SEG] for k, r in enumerate(rungs)]
    return {"yin_qoe": Y.yin_bitrate_qoe(rates, stall_s, startup_s), "rebuffer_ratio": stall_s / (stall_s + n * L.SEG_S),
            "vmaf_mean": sum(vm) / n, "stall_s": stall_s, "startup_s": startup_s}


def mean_ci(xs: list[float]) -> tuple[float, float, float]:
    n = len(xs)
    m = sum(xs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1)) if n > 1 else 0.0
    t = {9: 2.262, 19: 2.093, 29: 2.045, 39: 2.023, 49: 2.010}.get(n - 1, 1.96)
    h = t * sd / math.sqrt(n)
    return m, m - h, m + h


def main() -> None:
    logdir, outp = Path(sys.argv[1]), Path(sys.argv[2])
    arms_sim = list(sys.argv[3].split(",")) if len(sys.argv) > 3 else list(D.ARMS)
    br = load_browser(logdir)
    print(f"{len(br)} windows", flush=True)
    D.install_sim()
    import datetime as dt

    import puffer6
    puffer6.FIRST_DAY["rp13"], puffer6.KEEP6["rp13"] = dt.date(2023, 12, 1), 6000
    puffer6.SEALED_OK = True
    res: dict[str, Any] = {"windows": list(br), "arms": {}}
    pols = {a: D.build(a) for a in arms_sim}
    rows: dict[str, list[dict[str, Any]]] = {a: [] for a in arms_sim}
    for i, b in br.items():
        w = puffer6.load("rp13", [i])[0]
        assert w.name == b["name"], (w.name, b["name"])
        for a in arms_sim:
            sim = D.play_window(a, w, pols[a])
            row: dict[str, Any] = {"i": i, "sim_dec": sim["decisions"][:NSEG], "sim_played": sim["rungs"][:NSEG],
                                   "sim_stall_s": sim["m"]["stall_s"], "sim_startup_s": sim["m"]["startup_s"],
                                   "sim_abandons": sim["m"]["abandons"], "reasons": sim["reasons"][:NSEG]}
            if a in b["logs"]:
                ba = browser_arm(b["logs"][a])
                row["browser"] = ba
                if ba:
                    n = ba["n"]
                    row["sim_m"] = metrics(sim["rungs"][:n], sum(sim_rebuf(sim, n)), sim["m"]["startup_s"])
                    row["browser_m"] = metrics(ba["played"], ba["stall_s"], ba["startup_s"])
                    row["n"] = n
            rows[a].append(row)
        print(f"window {i} done", flush=True)
    for a in arms_sim:
        rs = [r for r in rows[a] if r.get("browser")]
        summ: dict[str, Any] = {"n_windows": len(rs)}
        if rs:
            summ["first_rung_match"] = sum(1 for r in rs if r["sim_dec"][0] == r["browser"]["decisions"][0]) / len(rs)
            summ["browser_first_rung_all_2"] = all(r["browser"]["decisions"][0] == 2 for r in rs)
            tot = agree = agree_p = 0
            for r in rs:
                n = r["n"]
                for k in range(1, n):
                    tot += 1
                    agree += int(r["sim_dec"][k] == r["browser"]["decisions"][k])
                    agree_p += int(r["sim_played"][k] == r["browser"]["played"][k])
            summ["decision_agreement"] = agree / tot
            summ["played_agreement"] = agree_p / tot
            summ["n_decisions"] = tot
            for key in ("yin_qoe", "rebuffer_ratio", "vmaf_mean", "stall_s", "startup_s"):
                bm, lo, hi = mean_ci([r["browser_m"][key] for r in rs])
                sm = sum(r["sim_m"][key] for r in rs) / len(rs)
                summ[key] = {"browser": bm, "ci_lo": lo, "ci_hi": hi, "sim": sm, "inside": lo <= sm <= hi}
            summ["browser_abandons"] = sum(r["browser"]["abandons"] for r in rs)
            summ["sim_abandons"] = sum(r["sim_abandons"] for r in rs)
        res["arms"][a] = {"summary": summ, "rows": rows[a]}
    outp.write_text(json.dumps(res))
    for a in arms_sim:
        print(a, json.dumps(res["arms"][a]["summary"], indent=1))


def sim_rebuf(sim: dict[str, Any], n: int) -> list[float]:
    return sim["_rebuf"][:n]


if __name__ == "__main__":
    main()
