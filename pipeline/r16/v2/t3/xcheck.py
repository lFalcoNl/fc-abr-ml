"""cross-check: my rebuffer/vmaf (v2_screen) vs the registered score_rows.score_window on a seeded sample of sessions (separate from the verdict)."""
import json, random, sys
from pathlib import Path
WT = Path(sys.argv[1]); sys.path.insert(0, str(WT / "realdash14"))
import score_rows as SR
sys.path.insert(0, str(Path(__file__).resolve().parent)); import v2_screen as V
vm = json.loads((WT / "pipeline/r14/media/vmaf_table.json").read_text()); ss = json.loads((WT / "pipeline/r14/media/ssim_table.json").read_text())
files = sorted(Path("raw").glob("*/*.logs.jsonl.gz")); random.Random(16).shuffle(files)
n = 0; dr = dv = 0.0
for f in files[:int(sys.argv[2])]:
    recs, _ = V.gz_records(f)
    for x in recs:
        arms, bad = SR.score_window(x, vm, ss); assert not bad
        for slot, a in arms.items():
            ev = x["logs"][slot]["events"]; dr = max(dr, abs(a["rebuffer_ratio"] - V.rebuffer(ev))); dv = max(dv, abs(a["vmaf_mean"] - V.vmaf_primary(ev))); n += 1
print("sessions", n, "max |d rebuffer|", dr, "max |d vmaf|", dv)
