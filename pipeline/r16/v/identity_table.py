"""R16-V A8: expected identity per screen label, computed with fcabr.variants.named (as decider14 logs it).  Args: FCABR_DIR OUT_JSON SOURCE_LABEL"""
import json, sys
sys.path.insert(0, sys.argv[1])
from fcabr.frozen import verify, manifest
from fcabr.variants import named as N
B = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
LABELS = {"r15": B, "c1a": B + "_bm0.3", "c1b": B + "_bm0.6", "c2a": B + "_bro0.0188", "c4": B + "_rfB4_m0.2"}
assert verify(B) == [], verify(B)
out = {"source": sys.argv[3], "base": B, "base_tree_sha256": manifest(B)["tree_sha256"], "labels": {}}
for L, n in LABELS.items():
    r = N.resolve(n)
    if L == "r15": assert r is None
    else: assert r is not None, n
    out["labels"][L] = {"config": n, "tree_sha256": N.tree_sha256(n) if r is not None else manifest(n)["tree_sha256"],
                        "variant": r is not None, "base": B, "frozen_verified_required": True}
json.dump(out, open(sys.argv[2], "w"), indent=1); print(json.dumps(out, indent=1))
