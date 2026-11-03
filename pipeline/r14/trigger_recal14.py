#!/usr/bin/env python3
"""T1 (R14 Fable resume): the per-chunk table of the BURNED RP13 browser look, for recalibrating the ML's trigger.

    nice -n 19 python3 -I pipeline/r14/trigger_recal14.py build     # -> results_trigger_recal/rp13_chunks.npz (+ schema)
    nice -n 19 python3 -I pipeline/r14/trigger_recal14.py report    # descriptive numbers of T1_trigger_analysis.md

Data preparation only: no training, no simulator, no policy is run. Reads only the RP13 files the owner burned on
2026-11-03 20:10Z (LEDGER "burn"): pipeline/p13_runs/sealed_rp13/shards/m*.jsonl, m*.logs.jsonl.gz and rows_final.jsonl,
plus the media manifest (realplayer/media/manifest.json). RP13's result files (final.json) are not opened; nothing is
written outside pipeline/r14/results_trigger_recal/. The RP13 week's traces are NOT read (no windows6_rp13.npz exists in
this checkout, and building one would read the raw Puffer week): the link is estimated from the seven sessions that
played each window (all start at trace second 0, realplayer13/player.html:141-146, harness.py:208).

What the logs contain (writers, realplayer13 = RP13's harness, gate_r13.py:25,274):
- per chunk k (player.html:157-160): decided, rung (delivered), bytes, fetch_s, final_s, ttfb_s (of the delivered
  request), abandoned, abandoned_info {from, at_s} (player.html:151), buffer_before_s, decide_s, request_t, end_t;
- stalls (player.html:119-128,164) {seg, start, end, buffer_s[, open]}; startup_s, t_end, dropped;
- server (server.py:139-157): one record per media request at its ARRIVAL: rung, seg, arrival (epoch), bytes (0 unless
  the whole response was handed to the kernel), hung_up, tcp = TCP_INFO read at arrival (tcpinfo.py:14-27);
- link (harness.py:223) {delay_ms, queue_bytes}.
NOT in the logs: the per-second progress the ML's rule saw (/progress calls go to the decider; decider.py logs them only
with RP13_CHECKLOG set, decider.py:59-66, which gate_r13 never sets), the bytes received before an abandonment, the
trigger's probability, and the simulator's per-chunk log (rows carry only the sim METRICS, play.py:55).

Link estimate ("cap"): for every delivered request of every slot of a window, its data phase
[end_t - final_s + ttfb_s, end_t] and goodput bytes*8/1000/(final_s - ttfb_s); trace second s gets the max goodput of
the requests covering at least half of it, from all slots except the one being predicted (leave-one-slot-out). A
download is then replayed on that profile from its request time plus the path RTT. Its quality is measured by
predicting every delivered download the same way (``report`` section C).
"""
from __future__ import annotations

import gzip
import json
import math
import os
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
RP13 = ROOT / "pipeline" / "p13_runs" / "sealed_rp13"
OUT = HERE / "results_trigger_recal"
NPZ = OUT / "rp13_chunks.npz"
SLOTS = ("ml", "robustmpc", "fugu", "bba", "mpc", "pensieve_puffer", "bola")
SEG_S = 4.004                      # realplayer/media/manifest.json segment_duration_s
STALL_BUFFER_S = 0.2               # realplayer13/harness.py:66
STARTUP_S = 6.0                    # Config().ladder.startup_buffer_s (harness.py:139)
TCP = ("cwnd", "in_flight", "min_rtt_us", "rtt_us", "delivery_rate_Bps", "bytes_acked")
HORIZON_S = 200.0

COLS = {  # name: description (the schema note written next to the npz)
    "win": "RP13 window index i (rows_final 'i')",
    "rec": "recording id (index into 'recordings'; the window name before '#')",
    "slot": "index into SLOTS: ml, robustmpc, fugu, bba, mpc, pensieve_puffer, bola",
    "seed": "ML seed (i mod 5 per the row's 'order') for slot ml, else -1",
    "k": "chunk index 0..48",
    "decided": "rung the controller chose (player.html:159 d.rung)",
    "rung": "rung delivered (after any abandonment)",
    "abandoned": "1 if the first request was abandoned",
    "from_rung": "abandoned_info.from (= decided) or -1",
    "at_s": "abandoned_info.at_s: the whole second of the request at which the rule fired, or -1",
    "lost_s": "fetch_s - final_s: time spent on the abandoned request (incl. the abort), 0 if none",
    "bytes": "bytes delivered (delivered request; padding included)",
    "size_dec_kbit": "size of chunk k at the decided rung (manifest bytes x 8 / 1000)",
    "size0_kbit": "size of chunk k at rung 0",
    "fetch_s": "first request sent -> last byte of the delivered response",
    "final_s": "delivered request sent -> last byte",
    "ttfb_s": "time to first byte of the delivered request",
    "buffer_before_s": "buffer (s) when the decision was made (before the full-buffer wait)",
    "decide_s": "decision round-trip (s)",
    "request_t": "first request sent, seconds since the session's first request (= trace second)",
    "end_t": "last byte of the delivered response, same clock",
    "playing": "1 if playback had started before this chunk's decision (inferred: an earlier chunk's buffer reached "
               "the startup buffer); the ML's rule is consulted only when rung > 0 and playing (control.py:195-201)",
    "checked": "ML only: 1 if the ML's rule was consulted for this download (decided > 0 and playing); 0 otherwise",
    "stall_s": "rebuffering attributed to chunk k (stalls with buffer < 0.2 s that began while k was in flight, "
               "harness.py:239-240)",
    "stall_n": "number of such stall events",
    "prev_tput": "goodput of the previous delivered chunk, kbit/s (bytes*8/1000/final_s, control.py:171), nan at k=0",
    "exp_s": "size_dec_kbit / prev_tput: the download time the last goodput predicts",
    "o_*": "TCP_INFO at the server's arrival of the FIRST request of chunk k (server.py:142): cwnd, in_flight, "
           "min_rtt_us, rtt_us, delivery_rate_Bps, bytes_acked (connection totals: the PREVIOUS response's state)",
    "o_hung_up": "1 if the server saw the first request's client hang up (abandoned requests)",
    "o_found": "1 if a server record was matched",
    "d_*": "TCP_INFO at arrival of the delivered request (= o_* when not abandoned)",
    "delay_ms": "mahimahi one-way delay (harness.py:104-108)",
    "queue_bytes": "mahimahi drop-tail queue",
    "pred_dec_s": "estimated time to download chunk k at the DECIDED rung from request_t on the leave-this-slot-out "
                  "link estimate (for an abandoned chunk: the counterfactual 'continue' time); nan if not estimable",
    "pred_cov": "share of the predicted interval's seconds with a direct link estimate (others interpolated)",
    "pred_cons_s": "abandoned chunks only: a conservative 'continue' time, at_s + RTT + the full decided size replayed "
                   "from request_t + at_s (as if nothing had arrived by the fire second); nan otherwise",
    "pred_del_s": "the same estimate for the DELIVERED request (start end_t - final_s, delivered bytes): validation "
                  "against final_s",
}


def _recording(name: str) -> str:
    return name.split("#", 1)[0]


def _sizes() -> np.ndarray:
    m = json.loads((ROOT / "realplayer" / "media" / "manifest.json").read_text())
    return np.asarray(m["sizes_bytes"], dtype=float) * 8.0 / 1000.0          # [rung, k] kbit


def _rows() -> dict[int, dict]:
    out = {}
    with (RP13 / "rows_final.jsonl").open() as fh:
        for line in fh:
            if line.strip():
                r = json.loads(line)
                out[int(r["i"])] = r
    return out


def _logs():
    for p in sorted(RP13.glob("shards/m*.logs.jsonl.gz"), key=lambda q: int(q.name[1:].split(".")[0])):
        with gzip.open(p, "rt") as fh:
            for line in fh:
                if line.strip():
                    yield json.loads(line)


# ------------------------------------------------------------------------------------------------ link estimate
def intervals(log: list[dict]) -> list[tuple[float, float, float]]:
    """(a, b, kbit/s) data phases of the delivered requests of one session."""
    out = []
    for e in log:
        a = float(e["end_t"]) - float(e["final_s"]) + float(e["ttfb_s"] or 0.0)
        b = float(e["end_t"])
        if b - a > 0.05:
            out.append((a, b, float(e["bytes"]) * 8 / 1000.0 / (b - a)))
    return out


def cap_profile(ivs: list[tuple[float, float, float]], n: int) -> np.ndarray:
    """Per trace second, the max goodput of the requests covering at least half of it (nan if none)."""
    cap = np.full(n, np.nan)
    for a, b, r in ivs:
        s0, s1 = int(math.floor(a)), int(math.ceil(b))
        for s in range(max(0, s0), min(n, s1)):
            if min(b, s + 1) - max(a, s) >= 0.5 and not (cap[s] >= r):
                cap[s] = r
    return cap


def fill(cap: np.ndarray) -> np.ndarray:
    """Seconds without an estimate take the mean of the known seconds within +-3 s, else stay nan."""
    out = cap.copy()
    for s in np.where(np.isnan(cap))[0]:
        w = cap[max(0, s - 3):s + 4]
        w = w[~np.isnan(w)]
        if len(w):
            out[s] = float(w.mean())
    return out


def replay(cap: np.ndarray, known: np.ndarray, t0: float, kbit: float) -> tuple[float, float]:
    """(seconds to deliver ``kbit`` from ``t0`` on the profile, share of seconds with a direct estimate)."""
    t, left, used, direct = t0, kbit, 0, 0
    while left > 1e-9:
        s = int(math.floor(t))
        if s >= len(cap) or t - t0 > HORIZON_S or math.isnan(cap[s]):
            return math.nan, (direct / used if used else 0.0)
        dt = (s + 1) - t
        used += 1
        direct += int(known[s])
        got = cap[s] * dt
        if got >= left:
            return t + left / max(cap[s], 1e-9) - t0, direct / used
        left -= got
        t = s + 1.0
    return t - t0, (direct / used if used else 1.0)


# ------------------------------------------------------------------------------------------------ build
def build() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    sizes = _sizes()
    rows = _rows()
    recs: dict[str, int] = {}
    cols: dict[str, list] = {c: [] for c in COLS if not c.endswith("*")}
    for pre in ("o_", "d_"):
        for t in TCP:
            cols[pre + t] = []
    n_win = 0
    for entry in _logs():
        i = int(entry["i"])
        row = rows[i]
        rec = recs.setdefault(_recording(row["name"]), len(recs))
        seed = int(dict(map(tuple, row["order"]))["ml"].rsplit("_s", 1)[1])
        logs = entry["logs"]
        n = int(max(max((float(e["end_t"]) for e in logs[s]["log"]), default=0) for s in SLOTS)) + 2
        ivs = {s: intervals(logs[s]["log"]) for s in SLOTS}
        for si, slot in enumerate(SLOTS):
            L = logs[slot]
            log = L["log"]
            others = [x for s in SLOTS if s != slot for x in ivs[s]]
            cap0 = cap_profile(others, n)
            known, cap = ~np.isnan(cap0), fill(cap0)
            rtt0 = 2.0 * float(L["link"]["delay_ms"]) / 1000.0
            stall_s = [0.0] * len(log)
            stall_n = [0] * len(log)
            for st in L["stalls"]:
                if float(st["buffer_s"]) < STALL_BUFFER_S:
                    j = min(int(st["seg"]), len(log) - 1)
                    stall_s[j] += float(st["end"]) - float(st["start"])
                    stall_n[j] += 1
            by_seg: dict[int, list] = {}
            for rr in L["server"]:
                by_seg.setdefault(int(rr["seg"]), []).append(rr)
            playing = False
            prev = math.nan
            for e in log:
                k = int(e["k"])
                if not playing and float(e["buffer_before_s"]) >= STARTUP_S - 0.1:
                    playing = True               # player.html:161: set after the append that reached the startup buffer
                ai = e.get("abandoned_info") or {}
                dec = int(e["decided"])
                srv = by_seg.get(k, [])
                first = srv[0] if srv else None
                last = srv[-1] if srv else None
                cols["win"].append(i)
                cols["rec"].append(rec)
                cols["slot"].append(si)
                cols["seed"].append(seed if slot == "ml" else -1)
                cols["k"].append(k)
                cols["decided"].append(dec)
                cols["rung"].append(int(e["rung"]))
                cols["abandoned"].append(int(bool(e["abandoned"])))
                cols["from_rung"].append(int(ai.get("from", -1)) if ai else -1)
                cols["at_s"].append(float(ai.get("at_s", -1)) if ai else -1.0)
                cols["lost_s"].append(float(e["fetch_s"]) - float(e["final_s"]))
                cols["bytes"].append(float(e["bytes"]))
                cols["size_dec_kbit"].append(float(sizes[dec, k]))
                cols["size0_kbit"].append(float(sizes[0, k]))
                for c in ("fetch_s", "final_s", "buffer_before_s", "decide_s", "request_t", "end_t"):
                    cols[c].append(float(e[c]))
                cols["ttfb_s"].append(float(e["ttfb_s"]) if e["ttfb_s"] is not None else math.nan)
                cols["playing"].append(int(playing))
                cols["checked"].append(int(slot == "ml" and dec > 0 and playing))
                cols["stall_s"].append(stall_s[k])
                cols["stall_n"].append(stall_n[k])
                cols["prev_tput"].append(prev)
                cols["exp_s"].append(float(sizes[dec, k]) / prev if prev > 0 else math.nan)
                for pre, rr in (("o_", first), ("d_", last)):
                    tcp = (rr or {}).get("tcp") or {}
                    for t in TCP:
                        cols[pre + t].append(float(tcp.get(t, math.nan)))
                cols["o_hung_up"].append(int(bool(first and first["hung_up"])))
                cols["o_found"].append(int(first is not None and int(first["rung"]) == dec))
                cols["delay_ms"].append(float(L["link"]["delay_ms"]))
                cols["queue_bytes"].append(float(L["link"]["queue_bytes"]))
                p, cov = replay(cap, known, float(e["request_t"]) + rtt0, float(sizes[dec, k]))
                cols["pred_dec_s"].append(p + rtt0 if not math.isnan(p) else math.nan)
                cols["pred_cov"].append(cov)
                if ai:
                    a_s = float(ai.get("at_s", 0))
                    pc, _ = replay(cap, known, float(e["request_t"]) + a_s + rtt0, float(sizes[dec, k]))
                    cols["pred_cons_s"].append(a_s + rtt0 + pc if not math.isnan(pc) else math.nan)
                else:
                    cols["pred_cons_s"].append(math.nan)
                start = float(e["end_t"]) - float(e["final_s"])
                p2, _ = replay(cap, known, start + rtt0, float(e["bytes"]) * 8 / 1000.0)
                cols["pred_del_s"].append(p2 + rtt0 if not math.isnan(p2) else math.nan)
                fs = float(e["final_s"])
                prev = float(e["bytes"]) * 8 / 1000.0 / fs if fs > 1e-9 else 0.0
        n_win += 1
    arrays = {c: np.asarray(v, dtype=np.float32 if isinstance(v[0], float) else np.int32) for c, v in cols.items()}
    for c in ("request_t", "end_t", "o_bytes_acked", "d_bytes_acked", "bytes"):
        arrays[c] = np.asarray(cols[c], dtype=np.float64)
    arrays["recordings"] = np.asarray(sorted(recs, key=recs.get))
    arrays["slots"] = np.asarray(SLOTS)
    np.savez_compressed(NPZ, **arrays)
    schema = {"file": str(NPZ.relative_to(ROOT)), "rows": int(len(cols["win"])), "windows": n_win,
              "recordings": len(recs), "slots": list(SLOTS), "columns": COLS,
              "source": "pipeline/p13_runs/sealed_rp13/shards/m*.logs.jsonl.gz + rows_final.jsonl (burned 2026-11-03 20:10Z)",
              "builder": "pipeline/r14/trigger_recal14.py build"}
    (OUT / "rp13_chunks.schema.json").write_text(json.dumps(schema, indent=1) + "\n")
    print(f"wrote {NPZ} ({schema['rows']} chunk rows, {n_win} windows, {len(recs)} recordings)")


# ------------------------------------------------------------------------------------------------ report
def _boot(units: np.ndarray, vals: np.ndarray, B: int = 4000, seed: int = 14160) -> tuple[float, float, float]:
    """Mean of ``vals`` and a recording-clustered percentile 95% interval."""
    u, inv = np.unique(units, return_inverse=True)
    s = np.bincount(inv, weights=vals, minlength=len(u))
    c = np.bincount(inv, minlength=len(u)).astype(float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(u), size=(B, len(u)))
    m = s[idx].sum(1) / c[idx].sum(1)
    return float(vals.mean()), float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))


def report() -> None:
    sys.path[:0] = [str(ROOT / "abr_v2" / "src"), str(ROOT / "pipeline"), str(ROOT / "realplayer13")]
    import logging
    logging.disable(logging.WARNING)
    z = dict(np.load(NPZ, allow_pickle=False))
    rows = _rows()
    out: dict = {}
    W = np.array(sorted(rows))
    rec_of = {r: n for n, r in enumerate(sorted({_recording(rows[i]["name"]) for i in W}))}
    units = np.array([rec_of[_recording(rows[i]["name"])] for i in W])
    P = ("p1203", "qoe_lin", "bitrate_mbps", "rebuffer_s", "stall_count", "stalled", "abandons", "ssim_db")

    # A. real vs sim per slot, and the ML's shrinkage relative to each comparator (paired by window)
    A = {}
    for slot in SLOTS:
        A[slot] = {}
        for m in P:
            re = np.array([rows[i]["real"][slot][m] for i in W])
            si = np.array([rows[i]["sim"][slot][m] for i in W])
            A[slot][m] = {"real": float(re.mean()), "sim": float(si.mean()), "real_minus_sim": _boot(units, re - si)}
    DID = {}
    for c in SLOTS[1:]:
        DID[c] = {}
        for m in P:
            d = np.array([(rows[i]["real"]["ml"][m] - rows[i]["sim"]["ml"][m]) - (rows[i]["real"][c][m] - rows[i]["sim"][c][m])
                          for i in W])
            real = np.array([rows[i]["real"]["ml"][m] - rows[i]["real"][c][m] for i in W])
            sim = np.array([rows[i]["sim"]["ml"][m] - rows[i]["sim"][c][m] for i in W])
            DID[c][m] = {"ml_minus_c_sim": float(sim.mean()), "ml_minus_c_real": float(real.mean()),
                         "shrinkage_did": _boot(units, d)}
    out["A_real_vs_sim"], out["A_did"] = A, DID

    # B. where the ML's real abandons happen
    ml = z["slot"] == 0
    ab = ml & (z["abandoned"] == 1)
    chk = ml & (z["checked"] == 1)
    ab_win = np.array([rows[i]["real"]["ml"]["abandons"] for i in W])
    sim_ab = np.array([rows[i]["sim"]["ml"]["abandons"] for i in W])
    B = {"ml_real_abandons": int(ab.sum()), "ml_checked_downloads": int(chk.sum()),
         "ml_real_abandons_per_window": float(ab_win.mean()), "ml_sim_abandons_per_window": float(sim_ab.mean()),
         "windows_real_gt_sim": int((ab_win > sim_ab).sum()), "windows_real_lt_sim": int((ab_win < sim_ab).sum()),
         "windows_any_real_abandon": int((ab_win > 0).sum()), "windows_any_sim_abandon": int((sim_ab > 0).sum()),
         "at_s_hist": {str(int(a)): int(((z["at_s"] == a) & ab).sum()) for a in np.unique(z["at_s"][ab])},
         "from_rung_hist": {str(int(a)): int(((z["from_rung"] == a) & ab).sum()) for a in np.unique(z["from_rung"][ab])},
         "k_bins": {f"{a}-{a + 9}": int((ab & (z["k"] >= a) & (z["k"] <= a + 9)).sum()) for a in range(0, 49, 10)}}

    def q(x: np.ndarray) -> list[float]:
        x = x[np.isfinite(x)]
        return [float(v) for v in np.percentile(x, [10, 25, 50, 75, 90])] if len(x) else []
    feats = {"buffer_before_s": z["buffer_before_s"], "ttfb_s": z["ttfb_s"], "lost_s": z["lost_s"],
             "exp_s_over_seg": z["exp_s"] / SEG_S, "prev_tput_kbps": z["prev_tput"],
             "o_rtt_over_minrtt": z["o_rtt_us"] / np.maximum(z["o_min_rtt_us"], 1),
             "o_delivery_rate_kbps": z["o_delivery_rate_Bps"] * 8 / 1000, "o_cwnd": z["o_cwnd"],
             "pred_dec_over_buffer": z["pred_dec_s"] / np.maximum(z["buffer_before_s"], 1e-3)}
    B["quantiles_abandoned_vs_checked_not_abandoned"] = {
        f: {"abandoned": q(v[ab]), "checked_kept": q(v[chk & (z["abandoned"] == 0)])} for f, v in feats.items()}
    # comparators' A1 abandons, for scale
    B["a1_abandons_per_window"] = {s: float(np.mean([rows[i]["real"][s]["abandons"] for i in W])) for s in SLOTS[1:]}
    out["B_where"] = B

    # C. the link estimate's quality on delivered downloads (all slots, rung > 0, after playback started)
    v = (z["rung"] > 0) & (z["playing"] == 1) & np.isfinite(z["pred_del_s"]) & (z["final_s"] > 0.5)
    lr = np.log(z["pred_del_s"][v] / z["final_s"][v])
    C = {"n": int(v.sum()), "log_ratio_pred_over_actual_q": q(lr), "within_25pct": float(np.mean(np.abs(lr) < math.log(1.25))),
         "median_ratio": float(math.exp(np.median(lr)))}
    # stall prediction on NON-abandoned downloads: predicted slack vs real stall at the chunk
    na = (z["abandoned"] == 0) & (z["rung"] > 0) & (z["playing"] == 1) & np.isfinite(z["pred_dec_s"])
    slack = z["buffer_before_s"] - z["pred_dec_s"]
    st = z["stall_s"] > 0
    C["nonabandoned_stall_rate_by_pred_slack"] = {}
    for lo, hi in ((-1e9, -2), (-2, -0.5), (-0.5, 0.5), (0.5, 1), (1, 2), (2, 4), (4, 1e9)):
        sel = na & (slack >= lo) & (slack < hi)
        C["nonabandoned_stall_rate_by_pred_slack"][f"[{lo},{hi})"] = [int(sel.sum()), int((sel & st).sum())]
    out["C_link_estimate"] = C

    # D. classify the ML's real abandons
    sl = slack[ab]
    obs = z["stall_s"][ab]
    pred_stall = np.maximum(0.0, z["pred_dec_s"][ab] - z["buffer_before_s"][ab])
    cov = z["pred_cov"][ab]
    unk = ~np.isfinite(sl)
    D = {"n": int(ab.sum()), "undetermined_no_estimate": int(unk.sum()), "low_coverage_lt_0.5": int((cov < 0.5).sum())}
    for margin in (0.5, 1.0, 2.0):
        fa = ~unk & (sl >= margin)
        useful = ~unk & (sl <= -0.5) & (pred_stall > obs + 0.25)
        D[f"margin_{margin}"] = {"false_alarm": int(fa.sum()), "useful": int(useful.sum()),
                                 "ambiguous": int((~unk & ~fa & ~useful).sum()),
                                 "false_alarm_share_of_determined": float(fa.sum() / max(1, (~unk).sum()))}
    cons = z["buffer_before_s"][ab] - z["pred_cons_s"][ab]
    D["estimate_contradicted_pred_lt_at_s"] = int((z["pred_dec_s"][ab] < z["at_s"][ab]).sum())
    D["conservative_false_alarm_slack_ge_1"] = int((np.isfinite(cons) & (cons >= 1.0)).sum())
    useful1 = ~unk & (sl <= -0.5) & (pred_stall > obs + 0.25)
    D["useful_pred_stall_s_averted"] = float((pred_stall - obs)[useful1].sum())
    D["useful_observed_stall_s"] = float(obs[useful1].sum())
    D["observed_stall_after_abandon"] = {"n_chunks": int((obs > 0).sum()), "stall_s": float(obs.sum())}
    out["D_classify"] = D

    # E. cost of the false alarms (margin 1.0): rung loss, and the ML's real P.1203 / QoE recomputed with each false
    #    alarm's chunk at its decided rung (stalls and every other chunk unchanged; first-order)
    from harness import to_session
    from p4 import metrics4
    import dataclasses
    fa_mask = ab & np.isfinite(slack) & (slack >= 1.0)
    D["fa_rung_loss_mean"] = float((z["from_rung"][fa_mask] - z["rung"][fa_mask]).mean()) if fa_mask.any() else 0.0
    fa_by_win: dict[int, list[int]] = {}
    for w, k in zip(z["win"][fa_mask], z["k"][fa_mask]):
        fa_by_win.setdefault(int(w), []).append(int(k))
    fro = {(int(w), int(k)): int(f) for w, k, f in zip(z["win"][ab], z["k"][ab], z["from_rung"][ab])}
    all_by_win: dict[int, list[int]] = {}
    for w, k in zip(z["win"][ab], z["k"][ab]):
        all_by_win.setdefault(int(w), []).append(int(k))
    gain = {"p1203": np.zeros(len(W)), "qoe_lin": np.zeros(len(W)), "bitrate_mbps": np.zeros(len(W))}
    gain_all = {"p1203": np.zeros(len(W)), "qoe_lin": np.zeros(len(W))}
    pos = {int(i): n for n, i in enumerate(W)}
    check_diff = 0.0
    for entry in _logs():
        i = int(entry["i"])
        if i not in all_by_win:
            continue
        res = entry["logs"]["ml"]
        s = to_session(res, rows[i]["name"])
        base = metrics4(s)
        check_diff = max(check_diff, abs(base["p1203"] - rows[i]["real"]["ml"]["p1203"]))
        for ks, tgt in ((fa_by_win.get(i, []), gain), (all_by_win[i], gain_all)):
            if not ks:
                continue
            rr = list(s.rungs)
            for k in ks:
                rr[k] = fro[(i, k)]
            m2 = metrics4(dataclasses.replace(s, rungs=tuple(rr), abandons=s.abandons))
            for key in tgt:
                tgt[key][pos[i]] = m2[key] - base[key]
    E = {"recompute_max_abs_p1203_diff_vs_rows": check_diff,
         "fa_free": {k: _boot(units, v) for k, v in gain.items()},
         "all_abandons_kept_rung_upper_bound": {k: _boot(units, v) for k, v in gain_all.items()}}
    ml_bba = np.array([rows[i]["real"]["ml"]["p1203"] - rows[i]["real"]["bba"]["p1203"] for i in W])
    E["p1203_ml_minus_bba_real"] = _boot(units, ml_bba)
    E["p1203_ml_minus_bba_real_if_fa_free"] = _boot(units, ml_bba + gain["p1203"])
    out["E_cost"] = E

    # F. the ML's real stalls: where they come from (stall_count vs RobustMPC)
    mls = ml & (z["stall_n"] > 0)
    F = {"ml_stall_events": int(z["stall_n"][mls].sum()), "ml_stall_s": float(z["stall_s"][mls].sum()),
         "on_abandoned_chunk": int(z["stall_n"][mls & (z["abandoned"] == 1)].sum()),
         "on_checked_not_abandoned": int(z["stall_n"][mls & (z["abandoned"] == 0) & (z["checked"] == 1)].sum()),
         "on_unchecked_rung0_or_startup": int(z["stall_n"][mls & (z["checked"] == 0)].sum()),
         "buffer_before_q_stalled_chunks": q(z["buffer_before_s"][mls]),
         "per_slot_stall_events": {s: int(z["stall_n"][z["slot"] == n].sum()) for n, s in enumerate(SLOTS)},
         "per_slot_buffer_before_q_all_playing": {s: q(z["buffer_before_s"][(z["slot"] == n) & (z["playing"] == 1)])
                                                   for n, s in enumerate(SLOTS)}}
    out["F_stalls"] = F

    # G. request-time vetoes of a fire (evaluable first-order here: they only remove fires). Family: veto when
    #    buffer_before_s - exp_s / c >= G. 5-fold CV by recording: on 4 folds pick (c, G) with the most false alarms
    #    removed subject to useful abandons lost <= 5% of the folds' useful ones; count on the fifth.
    fa1 = ab & np.isfinite(slack) & (slack >= 1.0)
    us1 = ab & np.isfinite(slack) & (slack <= -0.5) & (np.maximum(0, z["pred_dec_s"] - z["buffer_before_s"]) > z["stall_s"] + 0.25)
    grid = [(c, g) for c in (0.5, 0.7, 1.0) for g in range(0, 11)]
    def veto(c: float, g: float) -> np.ndarray:
        return ab & np.isfinite(z["exp_s"]) & (z["buffer_before_s"] - z["exp_s"] / c >= g)
    V = {f"c{c}_G{g}": veto(c, g) for c, g in grid}
    G = {"grid": {key: [int((v & fa1).sum()), int((v & us1).sum())] for key, v in V.items()}, "cv": []}
    fold = z["rec"] % 5
    for f in range(5):
        tr, te = fold != f, fold == f
        best, bk = -1, None
        for key, v in V.items():
            if (v & us1 & tr).sum() <= 0.05 * (us1 & tr).sum() and (v & fa1 & tr).sum() > best:
                best, bk = int((v & fa1 & tr).sum()), key
        G["cv"].append({"fold": f, "chosen": bk, "test_fa_removed": int((V[bk] & fa1 & te).sum()),
                        "test_fa": int((fa1 & te).sum()), "test_useful_lost": int((V[bk] & us1 & te).sum()),
                        "test_useful": int((us1 & te).sum())})
    def auc(score: np.ndarray, pos: np.ndarray, neg: np.ndarray) -> float:
        a, b = score[pos & np.isfinite(score)], score[neg & np.isfinite(score)]
        r = np.argsort(np.argsort(np.concatenate([a, b]))) + 1
        return float((r[:len(a)].sum() - len(a) * (len(a) + 1) / 2) / (len(a) * len(b)))
    G["auc_fa_vs_useful"] = {"buffer_before_s": auc(z["buffer_before_s"], fa1, us1),
                             "slack_last_goodput": auc(z["buffer_before_s"] - z["exp_s"], fa1, us1),
                             "slack_tcp_delivery_rate": auc(z["buffer_before_s"] - z["size_dec_kbit"] / np.maximum(
                                 z["o_delivery_rate_Bps"] * 8 / 1000, 1e-6), fa1, us1),
                             "at_s": auc(z["at_s"], fa1, us1)}
    out["G_vetoes"] = G
    (OUT / "report.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "build":
        build()
    elif cmd == "report":
        report()
    else:
        raise SystemExit(__doc__)
