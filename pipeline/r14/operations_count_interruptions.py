import re, glob, collections, datetime as dt
R="/home/user/fc-abr/pipeline"
def classify(line):
    if "lane failure" in line: return "lane failure (keeper rule)"
    if "shard not running" in line: return "shard not running (exit " + re.search(r"exit (\d+)", line).group(1) + ")"
    if "no new window" in line: return "no new window (stall rule)"
    if "(keeper start)" in line: return "keeper start"
    if "container restart" in line: return "container restart (coordinator note)"
    if "stopped" in line: return "stopped"
    if "finished" in line: return "finished"
    return "other note"
for label, pat in (("RP10", f"{R}/p11_runs/rp10_ops/m*/interruptions.log"), ("RP13", f"{R}/p13_runs/rp13_ops/m*/interruptions.log"), ("RP13-coord", f"{R}/p13_runs/rp13_ops/coordinator.log")):
    tot=collections.Counter(); per={}
    for f in sorted(glob.glob(pat), key=lambda s:(len(s),s)):
        m=re.search(r"/(m\d+)/", f); k=m.group(1) if m else "coord"
        c=collections.Counter(classify(l) for l in open(f) if l.strip())
        per[k]=c; tot.update(c)
    print(f"== {label}: {sum(tot.values())} lines")
    for cls,n in tot.most_common(): print(f"  {n:3d}  {cls}")
    print("  per machine:", {k:dict(v) for k,v in per.items()})
# RP10 machine 0: time lost per 'keeper start' block that produced 0 windows (gate_run.log)
log=open(f"{R}/p11_runs/rp10_ops/m0/gate_run.log",errors="replace").read().split("\n")
blocks=[];cur=None
for l in log:
    if l.startswith("=== start"):
        t=dt.datetime.fromisoformat(l.split()[2].replace("Z","+00:00")); cur={"t":t,"why":l[l.find("("):],"win":0,"ftf":0,"to":0}; blocks.append(cur)
    elif cur is not None:
        if l.startswith("window "): cur["win"]+=1
        if "Failed to fetch" in l: cur["ftf"]+=1
        if "subprocess.TimeoutExpired" in l: cur["to"]+=1
print("== RP10 m0 gate_run.log blocks")
for i,b in enumerate(blocks):
    dur=(blocks[i+1]["t"]-b["t"]).total_seconds()/60 if i+1<len(blocks) else None
    print(f"  {b['t']:%m-%d %H:%M} {b['why']:<45} windows={b['win']:3d} ftf={b['ftf']} timeouts={b['to']} next_start_in_min={dur if dur is None else round(dur)}")
