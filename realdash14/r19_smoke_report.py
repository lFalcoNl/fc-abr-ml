#!/usr/bin/env python3
"""R19 browser smoke report (development windows; descriptive only: no gate, no test, no significance claim).

    python3 -I realdash14/r19_smoke_report.py ROWS.jsonl GROUPS.json OUT_PREFIX [--sim-rows SIM.jsonl ...]

ROWS.jsonl (+ ROWS.jsonl.logs.jsonl.gz) is play14's output; GROUPS.json maps the window ids to the groups abandon_slow / other_slow / normal.
Per slot (ml = R19f, ml_c3 = R19m_c3, ml_r15 optional, dashjs_throughput, dashjs_bola, robustmpc, fugu) and group: median / mean startup (first_frame - play_request, the harness definition),
the same measured to the frame metadata's presentationTime (B0), segment-0-loaded to first-frame and to presentation, the k=1 synchronous /decide time, B1 state;
segment-0 abandon and first-rung agreement of the ML arm with the dash.js arms; whether fix A fires in the same windows as dash.js; harness errors.
"""
from __future__ import annotations

import argparse
import gzip
import json
import statistics as st
import sys
from pathlib import Path
from typing import Any

SLOTS = ("ml", "ml_c3", "ml_r15", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu")
ML = ("ml", "ml_c3", "ml_r15")
DASH = ("dashjs_throughput", "dashjs_bola")


def load(rows_path: Path) -> tuple[dict[int, dict], dict[int, dict]]:
    rows = {}
    for line in rows_path.read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            rows[r["i"]] = r
    logs = {}
    lp = Path(str(rows_path) + ".logs.jsonl.gz")
    if lp.exists():
        with gzip.open(lp, "rt") as fh:
            for line in fh:
                if line.strip():
                    try:
                        d = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    logs[d["i"]] = d["logs"]
    return rows, logs


def first(ev: list[dict], typ: str, **kw: Any) -> dict | None:
    return next((e for e in ev if e["type"] == typ and all(e.get(k) == v for k, v in kw.items())), None)


def session_metrics(slot: str, lg: dict) -> dict[str, Any]:
    ev, ex = lg["events"], lg.get("extra") or {}
    req = first(ev, "play_request")
    ff = first(ev, "first_frame")
    seg0 = [e for e in ev if e["type"] == "segment_loaded" and e["index"] == 0]
    md = ex.get("first_frame_md") or {}
    out: dict[str, Any] = {"ok": bool(req and ff and seg0)}
    if not out["ok"]:
        return out
    t_req, t_ff, t_seg0 = req["t"], ff["t"], seg0[-1]["t"]            # delivered copy of segment 0 (the refetch when abandoned)
    out["startup_s"] = (t_ff - t_req) / 1000
    out["seg0_to_ff_ms"] = t_ff - t_seg0
    pt = md.get("presentationTime")
    if isinstance(pt, (int, float)):
        out["startup_pres_s"] = (pt - t_req) / 1000
        out["seg0_to_pres_ms"] = pt - t_seg0
        out["ff_cb_minus_pres_ms"] = t_ff - pt
    ab = [a for a in ex.get("abandons", []) if a.get("index") == 0]
    out["abandoned0"] = bool(ab)
    out["rung0_delivered"] = seg0[-1]["rung"]
    out["rung0_requested"] = ab[0]["rung"] if ab else seg0[-1]["rung"]
    dec = ex.get("decisions") or []
    d1 = next((d for d in dec if d["k"] == 1), None)
    sync = [s for s in ex.get("sync") or [] if s["p"] == "/decide" and s.get("k") == 1]
    if sync:
        out["sync_k1_ms"] = sync[0]["ms"]
        out["k1_after_first_frame"] = sync[0]["t"] >= t_ff                        # the blocking call started after the first-frame callback
        out["k1_start_minus_seg0_ms"] = sync[0]["t"] - t_seg0
    if d1:
        out["k1_playing"] = d1.get("playing")
        out["k1_buffer_s"] = d1.get("buffer_s")
        out["fix_c_fired"] = bool((d1.get("dbg") or {}).get("fix_c"))
    b1 = ex.get("b1")
    if b1:
        out["b1"] = {k: b1.get(k) for k in ("on", "captured", "armed", "held", "leak", "release_reason", "error")}
        if b1.get("cleared_t") is not None and b1.get("released_t") is not None:
            out["b1_hold_ms"] = b1["released_t"] - b1["cleared_t"]
    fa = ex.get("fixa")
    if fa:
        out["fixa_impl"] = fa.get("impl")
        out["fixa_fired"] = bool(fa.get("fired"))
        out["fixa_params"] = fa.get("params")
    r0 = next((r for r in ex.get("requests", []) if r["index"] == 0), None)
    if r0 and r0["end"] > r0["start"]:
        out["goodput0_kbps"] = r0["bytes"] * 8 / 1000 / ((r0["end"] - r0["start"]) / 1000)       # first-download goodput as BrowserSession.record gives it (size / final_s)
    out["errors"] = ex.get("errors")
    out["n_seg_loaded"] = len([e for e in ev if e["type"] == "segment_loaded"])
    return out


def med(x: list[float]) -> float | None:
    return round(st.median(x), 4) if x else None


def mean(x: list[float]) -> float | None:
    return round(st.fmean(x), 4) if x else None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("rows")
    ap.add_argument("groups")
    ap.add_argument("out_prefix")
    a = ap.parse_args()
    rows, logs = load(Path(a.rows))
    groups = json.loads(Path(a.groups).read_text())
    gid = {i: g for g in ("abandon_slow", "other_slow", "normal") for i in groups[g]}
    M: dict[int, dict[str, dict]] = {}
    errs: list[dict] = []
    for i, r in sorted(rows.items()):
        M[i] = {}
        for slot, arm in r["arms"].items():
            if "error" in arm:
                errs.append({"window": i, "slot": slot, "error": arm["error"][:300], "attempts": arm.get("attempts")})
                continue
            if arm.get("attempts", 1) > 1:
                errs.append({"window": i, "slot": slot, "error": "retried", "attempts": arm["attempts"]})
            if i in logs and slot in logs[i]:
                M[i][slot] = session_metrics(slot, logs[i][slot])
                if M[i][slot].get("errors"):
                    errs.append({"window": i, "slot": slot, "error": "page errors: " + str(M[i][slot]["errors"])[:300]})
        if r.get("first_rung_mismatch"):
            errs.append({"window": i, "slot": "*", "error": "FIRST RUNG MISMATCH " + json.dumps(r.get("first_rung"))})
    res: dict[str, Any] = {"n_windows": len(rows), "groups": {g: len(v) for g, v in groups.items() if isinstance(v, list)}, "per_slot": {}, "agreement": {}, "errors": errs}
    for grp in ("all", "abandon_slow", "other_slow", "normal"):
        ids = [i for i in M if grp == "all" or gid.get(i) == grp]
        for slot in SLOTS:
            ms = [M[i][slot] for i in ids if slot in M[i] and M[i][slot].get("ok")]
            d: dict[str, Any] = {"n": len(ms)}
            for key in ("startup_s", "startup_pres_s", "seg0_to_ff_ms", "seg0_to_pres_ms", "ff_cb_minus_pres_ms", "sync_k1_ms", "b1_hold_ms"):
                v = [m[key] for m in ms if key in m]
                if v:
                    d[key] = {"median": med(v), "mean": mean(v), "n": len(v)}
            d["abandoned0"] = sum(1 for m in ms if m.get("abandoned0"))
            if slot in ("ml", "ml_r15", "robustmpc", "fugu"):
                d["k1_after_first_frame"] = [sum(1 for m in ms if m.get("k1_after_first_frame")), sum(1 for m in ms if "k1_after_first_frame" in m)]
                d["b1"] = {"held": sum(1 for m in ms if (m.get("b1") or {}).get("held")), "captured": sum(1 for m in ms if (m.get("b1") or {}).get("captured")),
                           "leak": sum(1 for m in ms if (m.get("b1") or {}).get("leak")), "release_first_frame": sum(1 for m in ms if (m.get("b1") or {}).get("release_reason") == "first_frame"),
                           "release_safety": sum(1 for m in ms if (m.get("b1") or {}).get("release_reason") == "safety"), "error": sum(1 for m in ms if (m.get("b1") or {}).get("error"))}
                d["k1_playing_true"] = [sum(1 for m in ms if m.get("k1_playing")), sum(1 for m in ms if "k1_playing" in m)]
            res["per_slot"].setdefault(grp, {})[slot] = d
    # agreement of the R19 ML arm (and the R15 slot) with the dash.js arms, per window
    ag = {"windows_with_ml_and_both_dash": 0, "abandon_equal_thr": 0, "abandon_equal_bola": 0, "first_rung_equal_thr": 0, "first_rung_equal_bola": 0,
          "requested_rung_equal_thr": 0, "requested_rung_equal_bola": 0, "dash_arms_disagree_with_each_other": 0, "fixa_fired_when_dash_abandoned": 0, "fixa_fired_when_dash_not": 0,
          "dash_abandoned_fixa_not": 0, "fix_c_fired": 0, "fix_c_fired_without_abandon": 0, "r15_abandoned0": 0, "windows": []}
    for i, m in M.items():
        if all(s in m and m[s].get("ok") for s in ("ml", "dashjs_throughput", "dashjs_bola")):
            ml, t, b = m["ml"], m["dashjs_throughput"], m["dashjs_bola"]
            ag["windows_with_ml_and_both_dash"] += 1
            ag["abandon_equal_thr"] += ml["abandoned0"] == t["abandoned0"]
            ag["abandon_equal_bola"] += ml["abandoned0"] == b["abandoned0"]
            ag["first_rung_equal_thr"] += ml["rung0_delivered"] == t["rung0_delivered"]
            ag["first_rung_equal_bola"] += ml["rung0_delivered"] == b["rung0_delivered"]
            ag["requested_rung_equal_thr"] += ml["rung0_requested"] == t["rung0_requested"]
            ag["requested_rung_equal_bola"] += ml["rung0_requested"] == b["rung0_requested"]
            ag["dash_arms_disagree_with_each_other"] += t["abandoned0"] != b["abandoned0"]
            dash_ab = t["abandoned0"] or b["abandoned0"]
            ag["fixa_fired_when_dash_abandoned"] += bool(ml.get("fixa_fired")) and dash_ab
            ag["fixa_fired_when_dash_not"] += bool(ml.get("fixa_fired")) and not dash_ab
            ag["dash_abandoned_fixa_not"] += dash_ab and not ml.get("fixa_fired")
            ag["fix_c_fired"] += bool(ml.get("fix_c_fired"))
            ag["fix_c_fired_without_abandon"] += bool(ml.get("fix_c_fired")) and not ml["abandoned0"]
            ag["windows"].append({"i": i, "group": gid.get(i), "ml_ab": ml["abandoned0"], "thr_ab": t["abandoned0"], "bola_ab": b["abandoned0"], "ml_fixa": bool(ml.get("fixa_fired")), "ml_fixc": bool(ml.get("fix_c_fired")),
                                  "ml_rung0": ml["rung0_delivered"], "thr_rung0": t["rung0_delivered"], "bola_rung0": b["rung0_delivered"],
                                  "ml_req_rung0": ml["rung0_requested"], "thr_req_rung0": t["rung0_requested"], "r15_ab": (m.get("ml_r15") or {}).get("abandoned0"), "r15_rung0": (m.get("ml_r15") or {}).get("rung0_delivered")})
        if "ml_r15" in m and m["ml_r15"].get("ok"):
            ag["r15_abandoned0"] += bool(m["ml_r15"]["abandoned0"])
    res["agreement"] = ag
    res["tree_sha256"] = {slot: sorted({str(r["arms"][slot].get("tree_sha256")) for r in rows.values() if slot in r["arms"] and "tree_sha256" in r["arms"][slot]}) for slot in ("ml", "ml_c3", "ml_r15")}
    import os
    spec = json.loads((Path(os.environ.get("RD14_MEDIA", "/home/user/r14media")) / "media_spec.json").read_text())
    top = sum(spec["sizes_bytes"][-1]) * 8 / 1000 / (len(spec["sizes_bytes"][-1]) * spec["segment_duration_s"])
    res["top_kbps"] = top
    res["ramp_trigger"] = {}
    for slot in SLOTS:
        cnt = {g: [0, 0] for g in ("all", "abandon_slow", "other_slow", "normal")}
        for i, m in M.items():
            if slot in m and "goodput0_kbps" in m[slot]:
                for g in ("all", gid.get(i)):
                    cnt[g][1] += 1
                    cnt[g][0] += m[slot]["goodput0_kbps"] > 1.5 * top
        res["ramp_trigger"][slot] = {g: f"{a}/{b}" for g, (a, b) in cnt.items()}
    res["fixa_impl"] = sorted({str(m[s].get("fixa_impl")) for m in M.values() for s in m if m[s].get("fixa_impl")})
    res["fixa_params"] = next((m[s]["fixa_params"] for m in M.values() for s in m if m[s].get("fixa_params")), None)
    Path(a.out_prefix + ".json").write_text(json.dumps(res, indent=1) + "\n")
    # markdown
    L = [f"# R19 browser smoke: results ({res['n_windows']} windows; development data; descriptive, no gate, no significance claim)", ""]
    for grp in ("all", "abandon_slow", "other_slow", "normal"):
        ps = res["per_slot"].get(grp)
        if not ps:
            continue
        L += [f"## Group `{grp}`", "", "| slot | n | startup med / mean (s) | startup to presentationTime med / mean (s) | seg0 loaded -> first-frame cb med / mean (ms) | seg0 loaded -> presentationTime med (ms) | k=1 sync /decide med (ms) | seg0 abandoned |", "|---|---|---|---|---|---|---|---|"]
        for slot in SLOTS:
            d = ps[slot]
            f = lambda k, w="median": (f"{d[k]['median']}" if w == "median" else f"{d[k]['median']} / {d[k]['mean']}") if k in d else "-"
            L.append(f"| {slot} | {d['n']} | {f('startup_s','b')} | {f('startup_pres_s','b')} | {f('seg0_to_ff_ms','b')} | {f('seg0_to_pres_ms')} | {f('sync_k1_ms')} | {d['abandoned0']} |")
        L.append("")
    n = ag["windows_with_ml_and_both_dash"]
    L += ["", "## Segment-0 agreement of the R19 ML arm with the dash.js arms", "",
          f"Windows with the ML arm and both dash.js arms: {n}. Abandon status equal to ThroughputRule / BOLA: {ag['abandon_equal_thr']}/{n} / {ag['abandon_equal_bola']}/{n}. "
          f"Delivered segment-0 rung equal: {ag['first_rung_equal_thr']}/{n} / {ag['first_rung_equal_bola']}/{n}. Requested (first-attempt) rung equal: {ag['requested_rung_equal_thr']}/{n} / {ag['requested_rung_equal_bola']}/{n}. "
          f"The two dash.js arms disagree with each other on abandonment in {ag['dash_arms_disagree_with_each_other']} windows.", "",
          f"ML identity: {json.dumps(res['tree_sha256'])}", "",
          "## Ramp trigger in the browser (first-download goodput > 1.5 x top-rung mean bitrate; R19f's whole trigger, and the first-download part of R19m_c3's)", "",
          f"top-rung mean bitrate {res['top_kbps']:.0f} kbps; per slot the windows with the trigger true (all / abandon_slow / other_slow / normal): " + "; ".join(f"{k}: {v}" for k, v in res['ramp_trigger'].items()), "",
          f"## Harness errors ({len(errs)})", ""]
    L += [f"- window {e['window']} {e['slot']}: {e['error']} (attempts {e.get('attempts')})" for e in errs] or ["none"]
    Path(a.out_prefix + ".md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
