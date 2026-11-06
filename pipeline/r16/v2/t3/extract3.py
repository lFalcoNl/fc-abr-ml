"""R16-V2 T3 step 1: copy ONLY own-slice screen files (screen_<L>_<week>_<k>.jsonl and .logs.jsonl.gz) from each screen/screenR/screen2 branch k. Records tips."""
import json, subprocess, hashlib
from pathlib import Path
REPO = "/home/user/fc-abr-ml"; OUT = Path(__file__).resolve().parent / "raw"
def git(*a, text=True): return subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=text)
LABELS = ["r15", "c1a", "c1b", "c2a", "c4"]; WEEKS = ["rp13", "rp9", "dev4"]
tips = {}; n = 0
for pf, N in (("screen", 45), ("screenR", 45), ("screen2", 30)):
    for k in range(N):
        ref = f"origin/claude/r14-w1-{pf}-{k}"
        r = git("rev-parse", "-q", "--verify", ref)
        if r.returncode: continue
        tips[f"{pf}-{k}"] = r.stdout.strip()
        for L in LABELS:
            for w in WEEKS:
                for suf in (".jsonl", ".jsonl.logs.jsonl.gz"):
                    rel = f"realdash14/runs/screen/screen_{L}_{w}_{k}{suf}"
                    b = git("show", f"{ref}:{rel}", text=False)
                    if b.returncode: continue
                    d = OUT / f"{pf}-{k}"; d.mkdir(parents=True, exist_ok=True); (d / Path(rel).name).write_bytes(b.stdout); n += 1
json.dump(tips, open(OUT / "tips.json", "w"), indent=1); print(len(tips), "branches", n, "files")
