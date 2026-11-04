"""Empirical check of the fastSwitch replacement rule on W1's browser logs (precheck 240 + pilot 240, 5 arms; burned data).
  python3 -I emp_check15.py W1_RESULTS_DIR OUT.json
Per request n>=1 of a session (requests sorted by start): the decision instant = completion of request n-1, or, when the buffer is above
its target then (12 s, 30 s if the last rung is the top one), the instant the buffer falls below it (ScheduleController._shouldBuffer).
playback position p(t) from the playing/waiting events, buffer = contiguous loaded media end - p (completed requests).
Rule: q = rung of request n > rung of request n-1  AND  the completed request covering p+3 s has a lower rung  AND  buffer >= 3 s
  => request n must be the segment floor((p+3)/2) (a replacement); otherwise request n must be the segment after request n-1."""
import collections
import glob
import json
import sys
import zlib
from pathlib import Path


def iter_windows(path):
    data = Path(path).read_bytes()
    pos = 0
    while pos < len(data):
        d = zlib.decompressobj(31)
        out, ok = b"", False
        try:
            for c in range(pos, len(data), 4096):
                out += d.decompress(data[c:c + 4096])
                if d.eof:
                    ok = True
                    break
        except zlib.error:
            pass
        lines = out.split(b"\n")
        if not ok:
            lines = lines[:-1]
        for l in lines:
            if l.strip():
                try:
                    yield json.loads(l)
                except ValueError:
                    pass
        if ok:
            pos = min(len(data), c + 4096) - len(d.unused_data)
            continue
        n = data.find(b"\x1f\x8b\x08", pos + 1)
        pos = n if n > 0 else len(data)


def posfun(ev):
    st, mt = [], 0.0
    for e in ev:
        if e["type"] == "playing":
            if e.get("media_time_s") is not None:
                mt = e["media_time_s"]
            st.append((e["t"], True, mt))
        elif e["type"] == "waiting":
            mt = e.get("media_time_s", mt)
            st.append((e["t"], False, mt))
    st.sort(key=lambda x: x[0])

    def p(t):
        cur = None
        for s in st:
            if s[0] <= t:
                cur = s
            else:
                break
        return 0.0 if cur is None else cur[2] + ((t - cur[0]) / 1000 if cur[1] else 0.0)
    return p


def main(rdir, outp):
    SEG, SAFE = 2.0, 3.0
    C = collections.Counter()
    first_off = collections.Counter()
    blmin_rep, bl_up_norep = [], []
    ep_len = collections.Counter()
    bydata = collections.defaultdict(collections.Counter)
    for ds, pat in (("precheck", "precheck/precheck_*.jsonl.logs.jsonl.gz"), ("pilot", "pilot/pilot_*.jsonl.logs.jsonl.gz")):
        for f in sorted(glob.glob(f"{rdir}/{pat}")):
            for w in iter_windows(f):
                for slot, L in w["logs"].items():
                    rq = L["extra"]["requests"]
                    if len(rq) < 2:
                        continue
                    C["sessions"] += 1
                    p = posfun(L["events"])
                    R = sorted([dict(idx=r["index"], rung=r["rung"], ts=r["t_end"] - (r["end"] - r["start"]), te=r["t_end"]) for r in rq],
                               key=lambda x: x["ts"])
                    ab = L["extra"].get("abandons") or []
                    for a in ab:                                   # ABANDON_LOAD: no up-switch in the 10 s after an abandonment
                        later = [r for r in R if r["te"] > a["t"]]
                        if not later:
                            continue
                        q, up = later[0]["rung"], 0
                        for r in later[1:]:
                            if r["te"] - a["t"] >= 10000:
                                break
                            up += r["rung"] > q
                            q = r["rung"]
                        C["abandons_checked"] += 1
                        C["abandons_with_upswitch_in_10s"] += bool(up)
                    mx = R[0]["idx"]
                    cur_len = 0
                    for n in range(1, len(R)):
                        r, prev = R[n], R[n - 1]
                        lo = {q["idx"]: q["rung"] for q in R[:n]}

                        def bl_at(pp):
                            j = int(pp // SEG)
                            if j not in lo:
                                return 0.0
                            e = j
                            while e in lo:
                                e += 1
                            return e * SEG - pp
                        T = 30.0 if prev["rung"] == 7 else 12.0
                        dt_ = prev["te"]
                        pp = p(dt_)
                        bl = bl_at(pp)
                        if bl >= T:
                            dt_ += (bl - T) * 1000 + 1
                            pp = p(dt_)
                            bl = bl_at(pp)
                        cov = int((pp + SAFE) // SEG)
                        covr = lo.get(cov)
                        up = r["rung"] > prev["rung"]
                        pred = up and covr is not None and covr < r["rung"] and bl >= SAFE
                        pidx = cov if pred else prev["idx"] + 1
                        ok = pidx == r["idx"]
                        obs_redo = r["idx"] <= mx
                        k = ("rule_predicts_replacement" if pred else ("upswitch_rule_says_no_replacement" if up else "no_upswitch"),
                             "agree" if ok else "disagree")
                        C[k] += 1
                        bydata[ds][k] += 1
                        if up and obs_redo and r["idx"] <= prev["idx"]:
                            C["observed_replacement_starts"] += 1
                            blmin_rep.append(bl)
                            first_off[r["idx"] - cov] += 1
                            if bl < SAFE - 0.05:
                                C["observed_start_with_buffer_below_3s"] += 1
                        if up and not pred and not obs_redo:
                            bl_up_norep.append(bl)
                        if obs_redo:
                            cur_len += 1
                        elif cur_len:
                            ep_len[min(cur_len, 8)] += 1
                            C["episodes_ended_by_new_segment"] += 1
                            cur_len = 0
                        mx = max(mx, r["idx"])
                    if cur_len:
                        C["episodes_open_at_session_end"] += 1
                    C["server_requests"] += len(L["server"])
                    C["server_hung_up"] += sum(bool(s["hung_up"]) for s in L["server"])
    sgood = sum(v for k, v in C.items() if isinstance(k, tuple) and k[1] == "agree")
    res = {"counts": {(f"{k[0]}|{k[1]}" if isinstance(k, tuple) else k): v for k, v in C.items()},
           "by_dataset": {d: {f"{k[0]}|{k[1]}": v for k, v in c.items()} for d, c in bydata.items()},
           "first_replaced_index_minus_floor((p+3)/2)": dict(first_off), "episode_length_requests": dict(sorted(ep_len.items())),
           "min_buffer_at_observed_replacement_start": round(min(blmin_rep), 3) if blmin_rep else None,
           "min_buffer_up_switch_without_replacement_not_predicted": None,
           "buffer_below_3s_among_upswitches_predicted_no_replacement": sum(1 for b in bl_up_norep if b < SAFE)}
    Path(outp).write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
