import json,glob,sys
from collections import defaultdict
ML="advanced_full"
cache=json.load(open("_work/classic_cache/classic_means_seed42.json"))
folder=sys.argv[1] if len(sys.argv)>1 else "backend/ml_only_iter"
mlr=defaultdict(list)
for f in glob.glob(f"{folder}/*advanced_full*.json"):
    s=json.load(open(f)).get("summary",{}); p=json.load(open(f)).get("metadata",{}).get("profile")
    if p: mlr[p].append(s.get("session_qoe",0)or 0)
print(f"{'trace':<30}{'ML(mean)':>9}{'bestcl(cache)':>14}{'Δ%':>7}{'n':>3}")
for p in sorted(mlr):
    ml=sum(mlr[p])/len(mlr[p]); best=max(v[0] for v in cache.get(p,{}).values()) if p in cache else 0
    d=(ml-best)/abs(best)*100 if best else 0
    print(f"{p:<30}{ml:>9.1f}{best:>14.1f}{d:>+6.0f}%{len(mlr[p]):>3}")
