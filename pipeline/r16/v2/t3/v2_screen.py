#!/usr/bin/env python3
"""R16-V2 T3: independent screen calculator (own code; does not import W1's report/verdict or the realdash14 scorers).
Inputs: raw/<prefix>-<k>/screen_<L>_<week>_<k>.jsonl(+.logs.jsonl.gz) copied by extract3.py (own-slice files only, A3/Q3), kit lists/groups/A8 table/vmaf
table at claude/r14-w1 931be120. Applies DECISIONS 14:40Z (a)-(d), 14:50Z, 17:50Z A1-A4, A8, A9 and the 17:59Z / 18:02Z / 18:03Z / 18:06Z / 18:25Z clarifications.
Metric definitions re-implemented from their registered specs:
  rebuffer_ratio = S / (S + media_time_s(session_end)); S = sum of stalls: a 'waiting' at t >= first_frame opens a stall, the next 'playing' or 'session_end'
                   closes it, 'pause'/'seek' cancels an open one, an open stall ends at session_end (events in time order)   [cta2066.metrics]
  vmaf_mean      = mean over segments i with i*D < media_time_s of vmaf[rung][i] of the PRIMARY on-screen copy: the latest copy of index i that landed at least
                   0.33 s before the playhead reached i*D, else the first copy (playhead from first_frame and waiting->playing intervals, 'waiting' strictly after
                   first_frame, an open stall closed at session_end)   [onscreen.py LEAD_S rule, score_rows.onscreen/rule_metrics]
  first_rung     = rung of the first segment_loaded with index 0.
python3 -I v2_screen.py OUTDIR [--B 4000]"""
import collections, gzip, hashlib, json, sys, zlib
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; RAW = HERE / "raw"; KIT = HERE / "kit"
OFF = {"rp13": 0, "rp9": 100000, "dev4": 200000}
LABELS = ["r15", "c1a", "c1b", "c2a", "c4"]; THR, BOLA = "dashjs_throughput", "dashjs_bola"; ARMS = LABELS + [THR, BOLA]
LIVE = ["c1a", "c2a"]; DESC = ["c1b", "c4"]; ALLC = ["c1a", "c1b", "c2a", "c4"]
HARNESS_EXACT = ("late start", "did not start", "Address already in use", "init.mp4 is not available")
LEAD = 0.33
VM = json.loads((KIT / "vmaf_table.json").read_text())
A8 = json.loads((KIT / "A8_IDENTITY_51de5ef0.json").read_text())["labels"]


def gz_records(p):
    """concatenated gzip JSON-lines; a torn member is resynchronised at the next gzip header and counted."""
    data = p.read_bytes(); pos = 0; out = []; torn = 0
    while pos < len(data):
        d = zlib.decompressobj(31)
        try:
            buf = d.decompress(data[pos:])
            ok = d.eof
        except zlib.error:
            ok = False; buf = b""
        if ok:
            for l in buf.decode().splitlines():
                if l.strip(): out.append(json.loads(l))
            pos = len(data) - len(d.unused_data)
        else:
            torn += 1; nxt = data.find(b"\x1f\x8b\x08", pos + 1)
            pos = nxt if nxt > 0 else len(data)
    return out, torn


def one(ev, typ):
    x = [e for e in ev if e["type"] == typ]
    if len(x) != 1: raise ValueError(f"{typ} x{len(x)}")
    return x[0]


def rebuffer(ev):
    ff = one(ev, "first_frame")["t"]; end = one(ev, "session_end")
    S, st = 0.0, None
    for e in sorted(ev, key=lambda e: e["t"]):
        if e["type"] == "waiting" and e["t"] >= ff and st is None: st = e["t"]
        elif e["type"] in ("playing", "session_end") and st is not None: S += (e["t"] - st) / 1000.0; st = None
        elif e["type"] in ("pause", "seek") and st is not None: st = None
    if st is not None: S += (end["t"] - st) / 1000.0
    mt = end["media_time_s"]
    return S / (S + mt) if S + mt > 0 else 0.0


def vmaf_primary(ev):
    ff = one(ev, "first_frame")["t"]; end = one(ev, "session_end"); mt = end["media_time_s"]
    stalls, w = [], None
    for e in ev:                                               # log order, as the registered _playhead
        if e["type"] == "waiting" and w is None and e["t"] > ff: w = e["t"]
        elif e["type"] == "playing" and w is not None: stalls.append((w, e["t"])); w = None
    if w is not None: stalls.append((w, end["t"]))
    stalls.sort()
    def wall(m):
        t = ff + m * 1000.0
        for a, b in stalls:
            if t > a: t += b - a
        return t
    copies = collections.OrderedDict()
    for e in ev:
        if e["type"] == "segment_loaded": copies.setdefault(int(e["index"]), []).append(e)
    D = next(iter(copies.values()))[0]["media_duration_s"]
    vals = []
    for i in sorted(copies):
        lo = i * D
        if lo >= mt - 1e-9: continue
        cs = sorted(copies[i], key=lambda c: c["t"])
        lead = [c for c in cs if c["t"] <= wall(lo) - LEAD * 1000.0 + 1e-6] or cs[:1]
        c = lead[-1]; vals.append(VM["per_segment"][str(c["rung"])][int(c["index"])])
    return sum(vals) / len(vals)


def classify(err):
    if any(x in err for x in HARNESS_EXACT): return "HARNESS"
    el = err.lower()
    if "player error" in el or "produced no result" in el or "did not finish" in el: return "ARM"
    return "UNCLASSIFIED"


def lists(kind):
    if kind == "primary": return {w: json.loads((KIT / f"screen_primary_{w}.json").read_text()) for w in ("rp13", "rp9", "dev4")}, 45, ("screen", "screenR"), 610
    return {w: json.loads((KIT / f"screen200_{w}.json").read_text()) for w in ("rp13", "rp9")}, 30, ("screen2",), 200


def assemble(kind):
    L_, N, prefixes, expect = lists(kind)
    exp = [(w, j, v) for w in L_ for j, v in enumerate(L_[w])]; assert len(exp) == expect
    sess = {}                                                    # (pf,k) -> {(label, week, i, slot): rec}
    names = {}; prov = {"files_read": 0, "torn_members": 0, "duplicate_sessions": 0, "row_log_disagreements": 0}
    for pf in prefixes:
        for k in range(N):
            d = RAW / f"{pf}-{k}"
            if not d.exists(): continue
            S = {}
            for L in LABELS:
                for w in L_:
                    rp = d / f"screen_{L}_{w}_{k}.jsonl"; lp = d / f"screen_{L}_{w}_{k}.jsonl.logs.jsonl.gz"
                    if not rp.exists(): continue
                    prov["files_read"] += 1
                    rows = {}
                    for l in rp.read_text().splitlines():
                        if l.strip():
                            r = json.loads(l)
                            if r["i"] in rows: prov["duplicate_sessions"] += 1
                            rows[r["i"]] = r; names[(w, r["i"])] = r["name"]
                    logs = {}
                    if lp.exists():
                        prov["files_read"] += 1; recs, torn = gz_records(lp); prov["torn_members"] += torn
                        for x in recs:
                            if x["i"] in logs: prov["duplicate_sessions"] += 1
                            logs[x["i"]] = x
                            r = rows.get(x["i"])
                            if r is not None and "row_sha256" in r and r["row_sha256"] != hashlib.sha256(json.dumps(x).encode()).hexdigest(): prov["row_log_disagreements"] += 1
                    for i, r in rows.items():
                        for slot, arm in r["arms"].items():
                            key = (L, w, i, slot)
                            if "error" in arm:
                                S[key] = {"st": "ERR", "err": arm["error"], "attempts": arm.get("attempts"), "cpu": None}; continue
                            lg = (logs.get(i) or {}).get("logs", {}).get(slot)
                            if lg is None:
                                S[key] = {"st": "NOLOG"}; continue
                            ev = lg["events"]; started = any(e["type"] == "segment_loaded" for e in ev)
                            try:
                                rb, vm = rebuffer(ev), vmaf_primary(ev)
                            except Exception as ex:
                                reqs = ((lg.get("extra") or {}).get("requests")) or []
                                S[key] = {"st": "UNSCORABLE", "started": started, "zero_media": (not started and not reqs), "why": f"{type(ex).__name__}: {ex}"}; continue
                            cand = (((lg.get("extra") or {}).get("meta")) or {}).get("candidate") or {}
                            fr = next((e["rung"] for e in ev if e["type"] == "segment_loaded" and e["index"] == 0), None)
                            reqs = ((lg.get("extra") or {}).get("requests")) or []
                            S[key] = {"st": "ok", "reb": rb, "vmaf": vm, "fr": fr, "ident": (cand.get("config"), cand.get("tree_sha256"), cand.get("frozen_verified")),
                                      "ts": reqs[0].get("start") if reqs else None, "cpu": arm.get("cpu_busy")}
            sess[(pf, k)] = S
    W = []; cls = collections.Counter(); per_arm = collections.defaultdict(collections.Counter); unclass = []; ident_bad = []; replay = []
    for w, j, v in exp:
        k = j % N; i = v
        def complete(src):
            S = sess[src]
            for L in LABELS:
                for slot in (["ml", THR, BOLA] if L == "r15" else ["ml"]):
                    e = S.get((L, w, i, slot))
                    if not e or e["st"] != "ok": return False
                    if slot == "ml" and e["ident"] != (A8[L]["config"], A8[L]["tree_sha256"], True): return False
            return True
        cands = [(pf, k) for pf in prefixes if (pf, k) in sess]
        full = [c for c in cands if complete(c)]; src = full[0] if full else (cands[0] if cands else None)
        rec = {"id": i + OFF[w], "week": w, "slice": k, "name": names.get((w, i)), "src": f"{src[0]}-{src[1]}" if src else None,
               "reassigned": bool(src and src[0] not in ("screen", "screen2")), "arms": {}}
        rec["rec"] = str(rec["name"]).split("#")[0]
        for L in LABELS:
            for slot in (["ml", THR, BOLA] if L == "r15" else ["ml"]):
                a = L if slot == "ml" else slot
                e = sess[src].get((L, w, i, slot)) if src else None
                if e is None: st = "UNCLASSIFIED"; unclass.append((rec["id"], a))
                elif e["st"] == "ok":
                    if slot == "ml" and e["ident"] != (A8[L]["config"], A8[L]["tree_sha256"], True): st = "IDENTITY_FAIL"; ident_bad.append((rec["id"], a))
                    else: st = "ok"
                elif e["st"] == "ERR":
                    c = classify(e["err"]); st = c + "_FAIL" if c != "UNCLASSIFIED" else "UNCLASSIFIED"
                    if c == "HARNESS" and (e.get("attempts") or 0) >= 3: st = "HARNESS_PERSIST"
                    if st == "UNCLASSIFIED": unclass.append((rec["id"], a))
                    if st == "HARNESS_FAIL": replay.append((rec["id"], a))
                elif e["st"] == "UNSCORABLE":
                    st = "ARM_FAIL" if e["started"] else ("HARNESS_FAIL" if e["zero_media"] else "UNCLASSIFIED")
                    if st == "UNCLASSIFIED": unclass.append((rec["id"], a))
                    if st == "HARNESS_FAIL": replay.append((rec["id"], a))
                else: st = "UNCLASSIFIED"; unclass.append((rec["id"], a))
                cls[st] += 1; per_arm[a][st] += 1
                rec["arms"][a] = {"st": st, **({"reb": e["reb"], "vmaf": e["vmaf"], "fr": e["fr"], "ts": e["ts"], "cpu": e["cpu"]} if st == "ok" else {}),
                                  **({"err": e.get("err", e.get("why"))[:160]} if st != "ok" and e else {})}
        frs = {rec["arms"][L].get("fr") for L in LABELS if rec["arms"][L]["st"] == "ok" and rec["arms"][L].get("fr") is not None}
        rec["ml_fr_mismatch"] = len(frs) > 1
        W.append(rec)
    nores = collections.Counter(a for r in W for a, v in r["arms"].items() if "produced no result" in v.get("err", ""))
    fr_arm = collections.Counter(L for r in W for L in ALLC if r["arms"][L]["st"] == "ok" and r["arms"]["r15"]["st"] == "ok" and r["arms"][L]["fr"] != r["arms"]["r15"]["fr"])
    status = "REFUSED" if (unclass or ident_bad or len(W) != expect or prov["row_log_disagreements"]) else ("PENDING_REPLAY" if replay else "OK")
    nm = sum(r["ml_fr_mismatch"] for r in W)
    if status == "OK" and nm > 0.02 * len(W): status = "REFUSED_FIRST_RUNG"
    prov.update({"kind": kind, "n_windows": len(W), "status": status, "classes": dict(cls), "per_arm": {a: dict(c) for a, c in per_arm.items()}, "unclassified": unclass[:50],
                 "n_unclassified": len(unclass), "identity_failures": ident_bad[:50], "n_identity_failures": len(ident_bad), "replay": replay, "no_result_per_arm": dict(nores),
                 "ml_first_rung_mismatch_windows": nm, "ml_first_rung_mismatch_per_cand_vs_r15": dict(fr_arm),
                 "windows_by_source_kind": dict(collections.Counter(("reassigned" if r["reassigned"] else "original") for r in W))})
    return W, prov


def values(W, impute, keep_mm=False):
    out = {}
    for r in W:
        if r["ml_fr_mismatch"] and not keep_mm: continue
        ok = {a: v for a, v in r["arms"].items() if v["st"] == "ok"}
        wr = max(v["reb"] for v in ok.values()) if ok else None; wv = min(v["vmaf"] for v in ok.values()) if ok else None
        e = {}
        for a, v in r["arms"].items():
            if v["st"] == "ok": e[a] = (v["reb"], v["vmaf"])
            elif v["st"] == "ARM_FAIL" and impute and ok: e[a] = (wr, wv)
            else: e[a] = None
        out[r["id"]] = e
    return out


def cboot(x, recs, B=4000, seed=16):
    """recording-clustered bootstrap of the mean: draw n recordings with replacement (sorted recording order, rng.integers(0, n, n)), mean of all their windows."""
    x = np.asarray(x, float); R = sorted(set(recs)); ix = {r: k for k, r in enumerate(R)}; g = np.array([ix[r] for r in recs])
    sums = np.bincount(g, weights=x, minlength=len(R)); cnts = np.bincount(g, minlength=len(R)).astype(float)
    rng = np.random.default_rng(seed); n = len(R); bs = np.empty(B)
    for b in range(B):
        c = np.bincount(rng.integers(0, n, n), minlength=n); bs[b] = (c @ sums) / (c @ cnts)
    se = float(bs.std()); m = float(x.mean())
    return {"n": int(len(x)), "recordings": n, "mean": m, "ci95": [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], "z": m / se if se > 0 else None,
            "se_boot": se, "ub80": float(np.percentile(bs, 80)), "sd_window": float(x.std(ddof=1)) if len(x) > 1 else None}


def pair(V, rec, ids, a, b, m, B):
    sel = [i for i in ids if i in V and V[i].get(a) and V[i].get(b)]
    if len(sel) < 3: return {"n": len(sel)}
    return cboot([V[i][a][m] - V[i][b][m] for i in sel], [rec[i] for i in sel], B)


def rules(W, ids, Vi, Vc, rec, sec, B):
    S = set(ids); af = {a: sum(1 for r in W if r["id"] in S and r["arms"][a]["st"] == "ARM_FAIL") for a in ARMS}; res = {}
    for L in ALLC:
        a = pair(Vi, rec, ids, L, "r15", 0, B); b = pair(Vi, rec, ids, L, "r15", 1, B)
        tri = [i for i in ids if i in Vi and all(Vi[i].get(x) for x in (L, "r15", THR))]
        c = float(np.mean([(Vi[i][L][0] - Vi[i][THR][0]) - (Vi[i]["r15"][0] - Vi[i][THR][0]) for i in tri])) if tri else None
        d = None if sec is None else sec.get(L)
        ok = {"a": bool(a.get("ci95") and a["ci95"][1] < 0), "b": bool(b.get("mean") is not None and b["mean"] >= -0.1), "c": bool(c is not None and c <= 0),
              "d": None if d is None else bool(d <= 0), "arm_fail_le_r15": af[L] <= af["r15"]}
        res[L] = {"a": a, "b_vmaf": b, "c": c, "c_n": len(tri), "d": d, "arm_fail": af[L], "arm_fail_r15": af["r15"], "rules": ok,
                  "pass": ok["d"] is not None and all(v is not False for v in ok.values())}
    return res


def main():
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); B = int(sys.argv[sys.argv.index("--B") + 1]) if "--B" in sys.argv else 4000
    Wp, pp = assemble("primary"); Ws, ps = assemble("secondary")
    (out / "windows_primary.json").write_text(json.dumps(Wp)); (out / "windows_secondary.json").write_text(json.dumps(Ws))
    R = {"provenance": {"primary": pp, "secondary": ps, "tips": json.loads((RAW / "tips.json").read_text()), "B": B, "seed": 16}}
    if pp["status"] != "OK" or ps["status"] != "OK":
        R["verdict"] = "INPUT NOT OK"; (out / "v2_result.json").write_text(json.dumps(R, indent=1)); print(json.dumps(R["provenance"], indent=1)[:3000]); return
    Gp = json.loads((KIT / "screen_primary_groups.json").read_text()); Gs = json.loads((KIT / "screen200_groups.json").read_text()); hb = Gs["halfB"]; assert len(hb) == 99
    rec = {r["id"]: r["rec"] for r in Wp}; ids = [r["id"] for r in Wp]; recs = {r["id"]: r["rec"] for r in Ws}
    Vs = values(Ws, True); sec = {L: pair(Vs, recs, [i for i in hb if i in Vs], L, "r15", 0, B).get("mean") for L in ALLC}
    if any(v is None for v in sec.values()): sec = None
    Vi, Vc = values(Wp, True), values(Wp, False)
    main_r = rules(Wp, ids, Vi, Vc, rec, sec, B)
    sens = {"complete_case": rules(Wp, ids, Vc, Vc, rec, sec, B),
            "excluding_reassigned": rules(Wp, [r["id"] for r in Wp if not r["reassigned"]], Vi, Vc, rec, sec, B),
            "keep_ml_first_rung_mismatch": rules(Wp, ids, values(Wp, True, True), values(Wp, False, True), rec, sec, B)}
    fragile = [L for L in LIVE if main_r[L]["pass"] != sens["excluding_reassigned"][L]["pass"]]
    by_src = {g: {L: pair(Vi, rec, [r["id"] for r in Wp if (r["week"] != "dev4") == (g == "rp_218")], L, "r15", 0, B) for L in ALLC} for g in ("rp_218", "w4dev_392")}
    strict = [i for i in Gp["strict_slow_all"] if i in Vi]
    adv = {}
    for L in LABELS:
        e = pair(Vi, rec, strict, L, THR, 0, B); nreq = ndesc = None
        if e.get("mean") is not None and e["mean"] < 0 and e["ub80"] < 0 and e["se_boot"] > 0:
            nreq = e["n"] * ((2.5 + 1.2816) * e["se_boot"] / abs(e["ub80"])) ** 2; ndesc = ((2.5 + 1.2816) * e["sd_window"] / abs(e["ub80"])) ** 2
        adv[L] = {"ml_minus_thr_strict": e, "N_req_binding": nreq, "N_req_per_window_sd_descriptive": ndesc, "advance_ok": bool(nreq is not None and nreq <= 1200)}
    passers = [L for L in LIVE if main_r[L]["pass"]]
    winner = min(passers, key=lambda L: main_r[L]["a"]["mean"]) if passers else None
    R.update({"secondary_halfB_cand_minus_r15": sec, "main": main_r, "sensitivities": {k: {L: v[L]["pass"] for L in ALLC} for k, v in sens.items()},
              "sensitivity_detail": sens, "fragile": fragile, "by_source": by_src, "advancement": adv, "live": LIVE, "desc": DESC,
              "winner": winner, "advance": bool(winner and adv[winner]["advance_ok"])})
    (out / "v2_result.json").write_text(json.dumps(R, indent=1))
    print("primary", {k: pp[k] for k in ("status", "classes", "ml_first_rung_mismatch_windows", "ml_first_rung_mismatch_per_cand_vs_r15", "no_result_per_arm", "torn_members", "duplicate_sessions", "row_log_disagreements", "windows_by_source_kind")})
    print("secondary", {k: ps[k] for k in ("status", "classes", "ml_first_rung_mismatch_windows", "torn_members", "duplicate_sessions")})
    for L in ALLC:
        r = main_r[L]; tag = "DESCRIPTIVE ONLY" if L in DESC else ("PASS" if r["pass"] else "FAIL")
        print(L, tag, "a %.6f [%.6f, %.6f] n %d" % (r["a"]["mean"], *r["a"]["ci95"], r["a"]["n"]), "| b vmaf %.4f" % r["b_vmaf"]["mean"], "| c %.6f (n %d)" % (r["c"], r["c_n"]),
              "| d %s" % (None if r["d"] is None else round(r["d"], 6)), "| armfail %d vs r15 %d" % (r["arm_fail"], r["arm_fail_r15"]), r["rules"])
    print("sensitivities", R["sensitivities"], "fragile", fragile)
    for L in LABELS:
        e = adv[L]["ml_minus_thr_strict"]; print("strict ML-Thr", L, "n %d mean %.6f z %.3f ub80 %.6f se %.6f" % (e["n"], e["mean"], e["z"], e["ub80"], e["se_boot"]), "Nreq", adv[L]["N_req_binding"], "desc", adv[L]["N_req_per_window_sd_descriptive"])
    print("WINNER", winner, "ADVANCE", R["advance"])


if __name__ == "__main__":
    main()
