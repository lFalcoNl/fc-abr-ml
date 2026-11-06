"""R16-V2 T1: copy ONLY named row directories from named refs (no tree globbing). Writes data/<tag>.jsonl (+ manifest list), prints counts and sha256 per copy."""
import hashlib, json, subprocess, sys
REPO = "/home/user/fc-abr-ml"; P = "pipeline/r14/w3/cand15/"
def git(*a): return subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True, check=True).stdout
JOBS = []
for cell, subs in (("c01_R15_n3cb3", ("j0", "j2")), ("c15_rfB4_m0.2", ("final_j0", "final_j2", "none_j0")), ("c16_rfB4_m0", ("final_j0", "final_j2", "none_j0"))):
    for s in subs:
        brs = [b for b in git("branch", "-r").split() if b.startswith(f"origin/r16-w3-sel-{cell}-")]
        for b in brs:
            JOBS.append((f"{cell}_{s}@{b.split('/')[-1]}", b, f"{P}runs/m/r16sel_{cell}_{s}", None))
W3 = "origin/claude/r14-w3"
JOBS += [(f"comps_j{m}@w3", W3, f"{P}runs/m/r16sel_comps_j{m}", None) for m in (0, 2)]
JOBS += [("c01_none@w3", W3, f"{P}runs/m/sel_s2d_r150k76", "tbk0.000126.s"), ("nonecomp_v2k76imod@w3", W3, f"{P}runs/sel_v2k76imod", None),
         ("nonecomp_x1ck76@w3", W3, f"{P}runs/sel_v2_x1ck76", "released_fugu.s")]
for tag, ref, rel, filt in JOBS:
    fs = [f for f in git("ls-tree", "-r", "--name-only", ref, rel + "/").split() if f.endswith(".jsonl") and (filt is None or filt in f)]
    mans = [f for f in git("ls-tree", "-r", "--name-only", ref, rel + "/").split() if f.endswith(".manifest.json")]
    if not fs: continue
    out = []
    for f in fs:
        arm = f.split("/")[-1].split(".s")[0]
        for l in git("show", f"{ref}:{f}").splitlines():
            if l.strip(): out.append(json.dumps({"arm": arm, "file": f.split("/")[-1], "row": json.loads(l)}))
    blob = "\n".join(out)
    open(f"data/{tag}.jsonl", "w").write(blob + "\n")
    json.dump({f.split("/")[-1]: json.loads(git("show", f"{ref}:{f}")) for f in mans}, open(f"data/{tag}.manifests.json", "w"))
    print(tag, len(fs), "files", len(out), "rows", hashlib.sha256(blob.encode()).hexdigest()[:12])
