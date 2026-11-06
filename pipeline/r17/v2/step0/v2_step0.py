"""R16-V2 independent Step 0 recompute (R17 §2, G4 + 19:16Z S1: recording clusters). Own parser/scorer (v2_screen functions), own bootstrap."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "t3")); import v2_screen as V
meta = json.load(open("r17_step0.json"))["windows"]; ids = [w["id"] for w in meta]; rec = {w["id"]: w["name"].split("#")[0] for w in meta}
BASE = ("srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch", "b92fedbae67c7104e1af5d9d061db5de11461ef9659fff5360b2a16de9b2adb1", True)
S = {}; prov = {"rowsha_bad": 0, "ident_bad": 0, "torn": 0, "classes": {}}
for rep in range(5):
    rows = {json.loads(l)["i"]: json.loads(l) for l in open(f"raw/rep{rep}.jsonl") if l.strip()}
    recs, torn = V.gz_records(Path(f"raw/rep{rep}.jsonl.logs.jsonl.gz")); prov["torn"] += torn; logs = {x["i"]: x for x in recs}
    for i in ids:
        r = rows.get(i); x = logs.get(i)
        if r and x and r.get("row_sha256") != hashlib.sha256(json.dumps(x).encode()).hexdigest(): prov["rowsha_bad"] += 1
        for slot in ("ml", "dashjs_throughput"):
            a = (r or {}).get("arms", {}).get(slot)
            if a is None: S[(rep, i, slot)] = ("MISSING", None); continue
            if "error" in a:
                c = V.classify(a["error"]); c = "HARNESS_PERSIST" if c == "HARNESS" and (a.get("attempts") or 0) >= 3 else c
                S[(rep, i, slot)] = (c, None); continue
            lg = (x or {}).get("logs", {}).get(slot)
            if lg is None: S[(rep, i, slot)] = ("MISSING", None); continue
            if slot == "ml":
                c = ((lg.get("extra") or {}).get("meta") or {}).get("candidate") or {}
                if (c.get("config"), c.get("tree_sha256"), c.get("frozen_verified")) != BASE: prov["ident_bad"] += 1
            S[(rep, i, slot)] = ("ok", V.rebuffer(lg["events"]))
for k, (c, _) in S.items(): prov["classes"][c] = prov["classes"].get(c, 0) + 1
ok_input = prov["classes"].get("ok", 0) + prov["classes"].get("ARM", 0) + prov["classes"].get("HARNESS_PERSIST", 0) == 100 and not prov["rowsha_bad"] and not prov["ident_bad"]
d, used = [], []
for i in ids:
    a, b = [], []
    for rep in range(5):
        (c1, v1), (c2, v2) = S[(rep, i, "ml")], S[(rep, i, "dashjs_throughput")]
        if "HARNESS_PERSIST" in (c1, c2): continue
        if c1 == "ARM" and c2 == "ok": v1 = v2
        if c2 == "ARM" and c1 == "ok": v2 = v1
        if v1 is None or v2 is None: continue
        a.append(v1); b.append(v2)
    if a: d.append(float(np.mean(a) - np.mean(b))); used.append(i)
x = np.array(d); R = sorted(set(rec[i] for i in used)); g = np.array([R.index(rec[i]) for i in used])
sums = np.bincount(g, weights=x, minlength=len(R)); cnt = np.bincount(g, minlength=len(R)).astype(float)
rng = np.random.default_rng(17); bs = np.empty(4000)
for k in range(4000): c = np.bincount(rng.integers(0, len(R), len(R)), minlength=len(R)); bs[k] = (c @ sums) / (c @ cnt)
p20 = float(np.percentile(bs, 20)); res = {"input_ok": ok_input, "prov": prov, "clusters": len(R), "windows_used": used, "per_window_R15_minus_Thr": dict(zip(map(str, used), d)),
       "pooled_mean": float(x.mean()), "bootstrap_p20": p20, "bootstrap_sd": float(bs.std()), "REPRODUCES": p20 > 0, "borderline": abs(p20) < 0.1 * float(bs.std())}
json.dump(res, open("v2_step0_result.json", "w"), indent=1); print(json.dumps({k: v for k, v in res.items() if k != "per_window_R15_minus_Thr"}, indent=1)); print({k: round(v, 5) for k, v in res["per_window_R15_minus_Thr"].items()})
