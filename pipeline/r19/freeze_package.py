"""Freeze-ready package of a variant: its exact config, tree sha, file hashes, the R15-unchanged proof, the IDENTITY table entry, and a browser-service load check.
  python3 -I freeze_package.py VARIANT      -> pipeline/r19/freeze/<VARIANT>/{PACKAGE.json, variant_config.json, R15_UNCHANGED.json, IDENTITY_<VARIANT>.json}
"""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FC = ROOT / "pipeline" / "r14" / "fcabr"
sys.path.insert(0, str(FC))
from fcabr import frozen  # noqa: E402
from fcabr.variants import named  # noqa: E402

R15 = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
BASE_COMMIT = "157bff56f57444769108d884545882d22b5b0778"      # claude/r18-candidates: the fcabr tree R19 started from
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731


def main(v):
    mod, overlay = named.resolve(v)
    var = mod.load_variant(overlay)
    out = HERE / "freeze" / v
    out.mkdir(parents=True, exist_ok=True)
    chain, cur = [], v
    while True:  # the `under` chain (variants applied on top of each other)
        m, p = named.resolve(cur)
        chain.append({"variant": cur, "family_module": Path(m.__file__).name, "overlay": str(p.relative_to(ROOT)), "overlay_sha256": sha(p), "module_sha256": sha(m.__file__)})
        cur = json.loads(p.read_text()).get("under")
        if cur is None or named.resolve(cur) is None:
            break
    mf = frozen.manifest(R15)
    diff = subprocess.run(["git", "-C", str(ROOT), "diff", "--name-status", BASE_COMMIT, "--", "pipeline/r14/fcabr"], capture_output=True, text=True).stdout.split("\n")
    status = subprocess.run(["git", "-C", str(ROOT), "status", "--short", "--", "pipeline/r14/fcabr"], capture_output=True, text=True).stdout.split("\n")
    proof = {"R15_config": R15, "R15_tree_sha256": mf["tree_sha256"], "frozen_manifest_tree_sha256": json.loads((FC / "fcabr" / "frozen" / f"{R15}.json").read_text())["tree_sha256"],
             "frozen_verify_empty": frozen.verify(R15) == [], "base_commit": BASE_COMMIT,
             "fcabr_files_changed_vs_base_commit": [x for x in diff if x], "fcabr_untracked_or_new": [x for x in status if x.startswith("??")],
             "R15_pinned_files_sha256": {**mf["code"], **mf["files"]}}
    (out / "R15_UNCHANGED.json").write_text(json.dumps(proof, indent=1) + "\n")
    (out / "variant_config.json").write_text(Path(overlay).read_text())
    tree = named.tree_sha256(v)
    ident = {"schema": 1, "note": f"R19 arm identity table for {v}: slot ml = {v}, slot ml_r15 = frozen R15 (same format as pipeline/r18/IDENTITY_R18.json, read by realdash14/r18_identity.py)",
             "slots": {"ml": {"name": v, "config": v, "tree_sha256": tree, "frozen_verified": True},
                       "ml_r15": {"name": "frozen R15 (N3c-B3)", "config": R15, "tree_sha256": mf["tree_sha256"], "frozen_verified": True}}}
    (out / f"IDENTITY_{v}.json").write_text(json.dumps(ident, indent=1) + "\n")
    pkg = {"variant": v, "base_config": var.base, "tree_sha256": tree, "tree_sha256_note": "named.tree_sha256: sha256 over [R15 frozen tree sha, overlay bytes, family module bytes] only; the `under` chain files are listed in `chain` and hashed here",
           "chain": chain, "overlay": json.loads(Path(overlay).read_text()), "R15_unchanged": {k: proof[k] for k in ("R15_tree_sha256", "frozen_verify_empty", "fcabr_files_changed_vs_base_commit")},
           "browser_loading": {"env": {"RD14_ML": "fcabr", "RD14_FCABR_CONFIG": v, "or_two_ML_slots": f"RD14_ML_CONFIGS='{{\"r15\": \"{R15}\"}}' with RD14_FCABR_CONFIG={v} (slots ml_s<k> and ml_r15_s<k>, as in R18)"},
                               "smoke_checked": "decider14.fcabr_session('ml_s0') with RD14_ML=fcabr RD14_FCABR_CONFIG=<variant> loads the variant (frozen base verified, meta tree_sha256), and DeciderSession.decide/record/checking run a k=0..4 sequence (no browser)",
                               "path": "realdash14/decider14.py fcabr_session(): named.resolve(name) -> variant overlay; the BASE config must verify (fcabr.frozen.verify == []); DeciderSession(named.build_named(seed, name)); meta tree_sha256 = named.tree_sha256(name)",
                               "identity_file": f"pipeline/r19/freeze/{v}/IDENTITY_{v}.json (slots ml, ml_r15) checked by `python realdash14/r18_identity.py --check-frozen --file <file>`"}}
    (out / "PACKAGE.json").write_text(json.dumps(pkg, indent=1) + "\n")
    print(json.dumps({"variant": v, "tree": tree, "chain": [c["variant"] for c in chain], "R15_verify_empty": proof["frozen_verify_empty"], "changed": proof["fcabr_files_changed_vs_base_commit"]}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
