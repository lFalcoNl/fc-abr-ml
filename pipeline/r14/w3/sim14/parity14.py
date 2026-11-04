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
sys.path.insert(0, str(HERE / "vendor"))   # cta2066.py, byte-identical copy of origin/claude/r14-w1 pipeline/r14/metrics/cta2066.py (sha256 50e5a4a7...)
import cta2066  # noqa: E402
import dashjs14 as D  # noqa: E402

NSEG = 50
SEG_S = 2.0
BR_ARMS = ("dashjs_throughput", "dashjs_bola")
KS = (8, 9, 10, 11, 12)


def load_browser(logdir: Path, ks: tuple[int, ...] = KS, positions: set[int] | None = None) -> dict[int, dict[str, Any]]:
    out: dict[int, dict[str, Any]] = {}
    for k in ks:
        rows = [json.loads(x) for x in (logdir / f"pilot_rp13_{k}.jsonl").read_text().splitlines() if x.strip()]
        names = {r["i"]: r["name"] for r in rows}
        with gzip.open(logdir / f"pilot_rp13_{k}.jsonl.logs.jsonl.gz", "rt") as fh:
            try:
                for line in fh:
                    w = json.loads(line)
                    if w["i"] in names and all(a in w["logs"] for a in BR_ARMS) and (positions is None or w["i"] in positions):
                        out[w["i"]] = {"name": names[w["i"]], "logs": w["logs"], "branch": k}
            except EOFError:                       # branch 7's .gz lacks its trailer; every line before it parsed (checked: 8 windows = 8 rows)
                print(f"branch {k}: gzip trailer missing, {sum(1 for v in out.values() if v['branch'] == k)} windows read", flush=True)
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
    import os
    ks = tuple(int(x) for x in os.environ.get("PAR_KS", "8,9,10,11,12").split(","))
    pos = {int(x) for x in os.environ["PAR_POS"].split(",")} if os.environ.get("PAR_POS") else None
    br = load_browser(logdir, ks, pos)
    print(f"{len(br)} windows", flush=True)
    D.install_sim(first_dl=os.environ.get("PAR_FIRSTDL") == "1")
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




# ------------------------------------------------------------------------------------------------------ replay (teacher forcing)
def replay_arm(arm: str, log: dict[str, Any], lad: Any) -> dict[str, Any] | None:
    """Feed the policy the BROWSER's recorded observations (sizes, download and first-byte times, idle time before each request,
    buffer) and compare decision k with the rung of the first browser request of index k, one step at a time with the browser's own
    previous quality: this separates the port's logic from the simulator's network physics. Sessions with an abandonment are skipped
    (the partial transfer is not in the log)."""
    from types import SimpleNamespace
    ev, rq = log["events"], log["extra"]["requests"]
    if log["extra"].get("abandons"):
        return None
    ff = next((e["t"] for e in ev if e["type"] == "first_frame"), None)
    if ff is None:
        return None
    reqs = []
    for q in rq:
        t_end = q["t_end"]
        reqs.append({**q, "p_start": t_end - (q["end"] - q["start"]), "p_end": t_end})
    first: dict[int, dict[str, Any]] = {}
    for q in reqs:
        first.setdefault(q["index"], q)
    pol = D.build(arm, lad)
    pol.reset()
    done = 0
    out = []
    n = 0
    while n < NSEG and n in first:
        n += 1
    ingested = [r for r in reqs if r["index"] < n]
    for k in range(1, n):
        qk = first[k]
        before = [r for r in ingested if r["p_end"] <= qk["p_start"] + 1e-6]
        if not before:
            continue
        prev_all = before[:-1]
        for r in prev_all[done:]:
            pol.th.push_download(r["bytes"] * 8 / 1000.0, (r["end"] - r["start"]) / 1000.0, (r["first_byte"] - r["start"]) / 1000.0)
            pol.appended += 1
        done = max(done, len(prev_all))
        last = before[-1]
        done_after = len(before)
        gap = max(0.0, (qk["p_start"] - last["p_end"]) / 1000.0)
        playing = qk["p_start"] > ff
        is_replacement = any(r["index"] == last["index"] and r["p_end"] < last["p_end"] for r in reqs)     # fast-switch re-download: the buffer does not grow
        b_post = (last["buffer_s"] or 0.0) + (0.0 if is_replacement else SEG_S)
        stt = SimpleNamespace(buffer_s=b_post, last_rung=last["rung"], size_history_kbit=(last["bytes"] * 8 / 1000.0,),
                              download_history_s=((last["end"] - last["start"]) / 1000.0,), rtt_ms=(last["first_byte"] - last["start"]) * 1.0,
                              playing=playing, wait_override=gap if playing else 0.0, force_quality=qk['rung'])
        pol.quality = first[k - 1]["rung"]
        pol.decide(stt)
        done = done_after
        out.append((k, pol.decisions[-1], qk["rung"], pol.reasons[-1]))
    return {"n": len(out), "agree": sum(1 for _, a, b, _ in out if a == b), "rows": out}


def replay_main(logdir: Path, outp: Path) -> None:
    from abr.config import Config
    D.install_sim()
    lad = Config().ladder
    br = load_browser(logdir)
    res: dict[str, Any] = {}
    for a in BR_ARMS:
        tot = ag = used = skipped = 0
        per_win = []
        diffs: dict[int, int] = {}
        for i, b in br.items():
            r = replay_arm(a, b["logs"][a], lad)
            if r is None:
                skipped += 1
                continue
            used += 1
            tot += r["n"]
            ag += r["agree"]
            per_win.append(r["agree"] / max(1, r["n"]))
            for _, s_, b_, _ in r["rows"]:
                diffs[s_ - b_] = diffs.get(s_ - b_, 0) + 1
        res[a] = {"windows_used": used, "windows_skipped_abandon": skipped, "decisions": tot, "agreement": ag / tot if tot else None,
                  "min_window_agreement": min(per_win) if per_win else None, "diff_sim_minus_browser": dict(sorted(diffs.items()))}
        print(a, json.dumps(res[a]))
    outp.write_text(json.dumps(res))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "replay":
        replay_main(Path(sys.argv[2]), Path(sys.argv[3]))
    else:
        main()
