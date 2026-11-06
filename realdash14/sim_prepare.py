#!/usr/bin/env python3
"""W3's sim twin rows of the R16 screen -> one file for the descriptive rho: python realdash14/sim_prepare.py --profile final --out sim_final.json
Reads branches r16-w3-twin-{R15,bm0.3,bm0.6,bro0.0188,rfB4_m0.2,comps}[-dev4] (rows {"i","m"} in runs/m/r16twin_<list>_<tag>_<profile>_j<seed>/*.jsonl; lists w1scr (218), dev4 (392),
calib_slow (200); window id i = pos, rp9 +100000, dev4 +200000), averages rebuffer_ratio over the seeds j0..j4 and writes {label: {window id: sim rebuffer_ratio}}."""
import argparse, json, re, subprocess
from collections import defaultdict
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
TAGS = {"R15": "r15", "bm0.3": "c1a", "bm0.6": "c1b", "bro0.0188": "c2a", "rfB4_m0.2": "c4"}


def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--profile", default="final"); ap.add_argument("--out", required=True); a = ap.parse_args()
    acc = defaultdict(lambda: defaultdict(list)); used = []
    for suffix in ("", "-dev4"):
        for tag in list(TAGS) + ["comps"]:
            br = f"r16-w3-twin-{tag}{suffix}"
            if git("fetch", "-q", "origin", f"+refs/heads/{br}:refs/remotes/origin/{br}").returncode != 0: continue
            for f in git("ls-tree", "-r", "--name-only", f"origin/{br}").stdout.split():
                m = re.search(r"runs/m/r16twin_(w1scr|dev4|calib_slow)_(.+?)_" + re.escape(a.profile) + r"_j(\d)/(.+)\.s\d+of\d+\.jsonl$", f)
                if not m: continue
                lst, t, seed, arm = m.groups()[0], m.group(2), m.group(3), m.group(4)
                label = TAGS.get(t) if t != "comps" else {"dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola"}.get(arm)
                if label is None: continue
                used.append(br)
                for l in git("show", f"origin/{br}:{f}").stdout.splitlines():
                    if l.strip():
                        r = json.loads(l); acc[(label, lst)][r["i"]].append(r["m"]["rebuffer_ratio"])
    out = defaultdict(dict)
    for (label, lst), d in acc.items():
        for i, v in d.items(): out[f"{label}|{lst}"][i] = sum(v) / len(v)
    Path(a.out).write_text(json.dumps({"profile": a.profile, "branches": sorted(set(used)), "rows": {k: v for k, v in out.items()}}))
    print({k: len(v) for k, v in out.items()})


if __name__ == "__main__":
    main()
