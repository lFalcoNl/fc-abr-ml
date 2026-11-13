#!/usr/bin/env python3
"""Browser before/after table of the R20 harness warm-up on ALREADY-USED R19 windows (development data; never the R20 draw).
For each row file (before = R20_WARMUP=0, after = R20_WARMUP=1) and each arm: first /decide latency (ms, decider-side, from the row's per-decision log),
the warm-up timings (after only), and start-up (first_frame - play_request, s, from the session event log) for context.
    python3 -I pipeline/r20/selfcheck/warmup_browser_report.py BEFORE.jsonl AFTER.jsonl > BROWSER_WARMUP.md"""
import gzip
import json
import sys


def load(path):
    rows = [json.loads(x) for x in open(path) if x.strip()]
    logs = {}
    try:
        for x in gzip.open(path + ".logs.jsonl.gz", "rt"):
            if x.strip():
                r = json.loads(x)
                logs[(r["i"], r.get("rep", 0))] = r["logs"]
    except OSError:
        pass
    out = {}
    for r in rows:
        lg = logs.get((r["i"], r.get("rep", 0)), {})
        for s, a in r["arms"].items():
            first = None
            dec = a.get("dec") or []
            if dec:
                first = dec[0][a["dec_cols"].index("decide_ms")] if "dec_cols" in a else None
            ev = (lg.get(s) or {}).get("events") or []
            pr = next((e["t"] for e in ev if e["type"] == "play_request"), None)
            ff = next((e["t"] for e in ev if e["type"] == "first_frame"), None)
            out[(r["i"], s)] = {"first_decide_ms": first, "warmup_ms": (a.get("warmup") or {}).get("total_ms"), "error": a.get("error", "")[:60],
                                "startup_s": round((ff - pr) / 1000, 3) if pr is not None and ff is not None else None}
    return out


def main():
    b, a = load(sys.argv[1]), load(sys.argv[2])
    print("| window | arm | first decision ms, before | first decision ms, after | warm-up ms (after) | start-up s, before | start-up s, after |")
    print("|---|---|---|---|---|---|---|")
    for k in sorted(set(b) | set(a)):
        x, y = b.get(k, {}), a.get(k, {})
        f = lambda v: "" if v is None else v  # noqa: E731
        print(f"| {k[0]} | {k[1]} | {f(x.get('first_decide_ms'))} | {f(y.get('first_decide_ms'))} | {f(y.get('warmup_ms'))} | {f(x.get('startup_s'))} | {f(y.get('startup_s'))} |"
              + (f" errors: {x.get('error')} {y.get('error')}" if x.get("error") or y.get("error") else ""))


if __name__ == "__main__":
    main()
