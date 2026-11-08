#!/usr/bin/env python3
"""R19 kit: proof that the harness is byte-identical to R18's. Compares the sha256 of every harness file in the working tree with the same file at the R18 kit commit (default 68a550b0, git show) and
writes/prints the table. Exit 1 on any difference or missing file.
    python3 -I realdash14/r19_harness_check.py [--r18 68a550b0] [--out pipeline/r19/HARNESS_IDENTITY.json]
Scope = everything that decides what a session does or measures: the page, the arm rules, the decision service and session proxy, the driver, the scorer path, window loader, setup scripts, pinned dash.js / Chrome fetch,
the realplayer13 controller code the service imports. The ML arm's code (pipeline/r14/fcabr) is NOT in this list: its identity is the frozen-manifest and tree-sha check (r19_identity.py --check-frozen)."""
import argparse, hashlib, json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
FILES = ["realdash14/arms.js", "realdash14/player.html", "realdash14/play14.py", "realdash14/harness14.py", "realdash14/decider14.py", "realdash14/session.py", "realdash14/server14.py", "realdash14/mpd.py",
         "realdash14/onscreen.py", "realdash14/score_rows.py", "realdash14/selwin.py", "realdash14/sealed_guard.py", "realdash14/screen_report.py", "realdash14/media14/media_spec.json",
         "realplayer13/control.py", "realplayer13/decider.py", "realplayer13/harness.py",
         "pipeline/realdash14/runner_setup.sh", "pipeline/realdash14/fcabr_setup.sh", "pipeline/realdash14/ml_env.sh", "pipeline/realdash14/materialize_r17.sh", "pipeline/r14/browser/fetch_chrome.sh",
         "third_party/dashjs/dash.all.min.js", "third_party/dashjs/MANIFEST.json", "pipeline/r14/metrics/MANIFEST.sha256", "pipeline/r14/media/vmaf_table.json", "pipeline/r14/media/ssim_table.json"]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--r18", default="68a550b0"); ap.add_argument("--out", default=None); a = ap.parse_args()
    tab, bad = {}, []
    for f in FILES:
        p = ROOT / f
        w = hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
        g = subprocess.run(["git", "show", f"{a.r18}:{f}"], cwd=ROOT, capture_output=True)
        r = hashlib.sha256(g.stdout).hexdigest() if g.returncode == 0 else None
        tab[f] = {"r19_kit": w, "r18_kit": r, "equal": w is not None and w == r}
        if not tab[f]["equal"]: bad.append(f)
    res = {"r18_commit": subprocess.run(["git", "rev-parse", a.r18], cwd=ROOT, capture_output=True, text=True).stdout.strip(), "all_equal": not bad, "n_files": len(FILES), "different": bad, "files": tab}
    if a.out: Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    print(("HARNESS IDENTICAL" if not bad else f"HARNESS DIFFERS {bad}"), len(FILES), "files vs", res["r18_commit"][:8])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
