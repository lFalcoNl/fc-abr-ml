"""Compare two run_variant row files window by window on (m, st, alt).  python3 tools2/cmp2.py NEW.jsonl REF.jsonl"""
import json, sys
def L(f): return {json.loads(l)["i"]: json.loads(l) for l in open(f)}
a, b = L(sys.argv[1]), L(sys.argv[2])
n = sum(1 for i in a if i in b); bad = [i for i in a if i in b and (a[i]["m"], a[i]["st"], a[i]["alt"]) != (b[i]["m"], b[i]["st"], b[i]["alt"])]
print(f"{len(bad)} of {n} rows differ", bad[:10])
