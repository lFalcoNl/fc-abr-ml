#!/usr/bin/env python3
"""Writes pipeline/r20/FREEZE_MANIFEST.json: sha256 of every file of the R20 kit (groups below; directory groups = every git-tracked file under the
directory). Deterministic (sorted). Run at the freeze commit; the checker (draw20.py --go, r20_run.sh, workers) recomputes and compares.
    python3 -I pipeline/r20/make_freeze_manifest.py [--W 45] [--check | --status]
--check: exit 1 unless the recomputed manifest equals the committed file AND nothing is missing (prints FREEZE_MANIFEST MATCH / DIFFERS).
--status: print the missing files and the count, write nothing (work in progress).
Files that exist only after the freeze (the draw outputs, REGISTERED) are listed as pending_after_freeze and are not hashed."""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "pipeline" / "r20" / "FREEZE_MANIFEST.json"
HARNESS = [f for f in json.loads((ROOT / "pipeline/r19/HARNESS_IDENTITY.json").read_text())["files"]]
GROUPS = {
    "harness_r19_files_current": HARNESS,
    "kit_scripts": ["pipeline/realdash14/r20_run.sh", "pipeline/realdash14/materialize_r20.sh", "realdash14/r20_kit_identity.py", "realdash14/r20_slices.py",
                    "realdash14/r20_complete.py", "realdash14/play20.py", "realdash14/r19_tier_convert.py", "realdash14/selwin.py", "realdash14/sealed_guard.py",
                    "realdash14/r19_sealed_check.py", "realdash14/r20_sealed_check.py", "realdash14/r20_harness_check.py", "realdash14/r20_identity.py", "pipeline/r20/make_freeze_manifest.py", "realdash14/pensieve_parity.py", "realdash14/fcabr_accel.py", "pipeline/realdash14/r20_accel_setup.sh",
                    "realdash14/r20_report.py", "realdash14/score_rows.py", "pipeline/r20/r20_unseal.py"],
    "docs_and_ops": ["pipeline/r20/KIT_README.md", "pipeline/r20/ops/RUN_WORKER.md", "pipeline/r20/ops/SIM_SHARD_R20.md", "pipeline/r20/ops/sim_env.sh", "pipeline/r20/HARNESS_R20.json"],
    "identity": ["pipeline/r20/IDENTITY_R20.json", "pipeline/r20/IDENTITY_R20_SIM.json", "pipeline/r20/IDENTITY_R20P.json",
                 "pipeline/r19/freeze/r19n/IDENTITY_r19n.json", "pipeline/r19/freeze/r19n/PACKAGE.json", "pipeline/r19/freeze/r19n/variant_config.json",
                 "pipeline/r19/freeze/r19n/R15_UNCHANGED.json"],
    "released_comparators": ["pipeline/r14/released14.py"],
    "decider_imports": ["pipeline/p4.py", "pipeline/r19/W3_COPY_MANIFEST.json"],
    "draw": ["pipeline/r20/draw/draw20.py", "pipeline/r20/draw/test_draw20.py", "pipeline/r20/draw/DRAW20_PARAMS.json", "pipeline/r20/draw/EXCLUDED_MONTHS_R20.json",
             "pipeline/r20/draw/LISTING20.json", "pipeline/r20/draw/FEASIBILITY20.json"],
    "draw_inputs_pinned": ["pipeline/r14/w3/r19/LISTING19.json", "pipeline/r14/w3/r19/draw19.py", "pipeline/r19/draw/DRAW19.json", "pipeline/r19/draw/draw19.json", "pipeline/r14/w3/r19/EXCLUDED_MONTHS.json",
                           "pipeline/r14/w3/r18/draw/draw18.json", "pipeline/r14/w4/draw14.py", "pipeline/r14/w4/HASHES14.json", "pipeline/puffer.py", "pipeline/puffer4.py"],
    "simulator_inputs": ["pipeline/r14/w3/r16/run_fcabr_fid.py", "pipeline/r14/w3/r16/run_fugu_c.py", "pipeline/r14/w3/r16/comparators_fugu.json",
                         "pipeline/r14/w3/cand15/run_screen2.py", "pipeline/r14/w3/cand15/comparators_thr_rmpc.json", "pipeline/r14/w3/cand15/comparators_bola.json",
                         "pipeline/r14/w3/cand15/lists/sel_windows.npz", "pipeline/r14/w3/cand15/lists/sel.json", "pipeline/r14/w3/cand15/lists/draw18.json",
                         "pipeline/r14/w3/r18/draw/draw18_windows.npz", "pipeline/r14/x1/simtcp_clock.py", "pipeline/r14/x1/simtcp_r1.py"],
    "tests": ["realdash14/tests/test_r20_warmup.py", "pipeline/r14/w3/r20/test_conf_r20.py", "realdash14/tests/test_fcabr_accel.py",
              "realdash14/tests/test_r20_report.py", "realdash14/tests/test_r20_complete.py"],
    "pilot2": ["pipeline/r20/pilot2/draw_r20p2.py", "pipeline/r20/pilot2/R20P2_DRAW.json", "pipeline/realdash14/r20p2_run.sh", "pipeline/r20/ops/PILOT_WORKER_R20.md",
               "pipeline/r20/ops/pilot2_analyze.py"],
    "preregistration": ["pipeline/r20/R20_PREREG.md", "realdash14/r20_verdict.py", "pipeline/r20/verdict_selftest.txt"],
}
DIR_GROUPS = {                                       # every tracked file under these directories
    "arm_code_fcabr": "pipeline/r14/fcabr/fcabr",
    "released_shim": "third_party/puffer_shim",
    "dashjs_pinned": "third_party/dashjs",
    "simulator_r20": "pipeline/r14/w3/r20",
    "pensieve": "pipeline/r20/pensieve",
    "pensieve_arm": "pipeline/r14/pensieve20",
    "power": "pipeline/r20/power",
    # review R12: the three committed dev-row directories only (R20 simulator rows land in cand15/runs/m/conf_r20_none_j0 and must not break --check)
    "sim_preflight_dev_rows_r18": "pipeline/r14/w3/cand15/runs/m/conf_r18_none_j0",
    "sim_preflight_dev_rows_r19n": "pipeline/r14/w3/cand15/runs/m/conf_r19_r19n",
    "sim_preflight_dev_rows_sel": "pipeline/r14/w3/cand15/runs/m/sel_s2d_r150k76",
    # review R2: the simulator engine and models (R19 pinned them as w3_copied_from_r18_draw; W3_COPY_MANIFEST.json is also checked file by file below)
    "w3_sim14": "pipeline/r14/w3/sim14",
    "w3_sim15": "pipeline/r14/w3/sim15",
    "w3_cand15_code_lists": "pipeline/r14/w3/cand15",            # without runs/ (EXCLUDE)
    "w3_models_r150": "pipeline/r14/w3/progF/lc/models/r150",
    "w3_progF_f1": "pipeline/r14/w3/progF/f1",
    "w3_r16": "pipeline/r14/w3/r16",
    "w3_recal15": "pipeline/r14/w3/recal15",
    "w3_released_l14": "pipeline/r14/w3/released_l14",
    "w3_ladder14": "pipeline/r14/w3/ladder14",
    "w3_round1": "pipeline/r14/w3/round1",
    "w3_x1": "pipeline/r14/x1",
    # review R3: code the browser decider and the scorer import (abr state / ladder / LCB, p4 config, realplayer13 control, vendored P.1203)
    "abr_v2_src": "abr_v2/src",
    "realplayer13": "realplayer13",
    "itu_p1203": "third_party/itu_p1203",
}
EXCLUDE = ("pipeline/r14/w3/cand15/runs/",)
PENDING = ["pipeline/r20/REGISTERED", "pipeline/r20/draw/DRAW20.json", "pipeline/r20/draw/draw20.json", "pipeline/r20/draw/draw20.json.sha256",
           "pipeline/r20/draw/draw20_windows.npz", "pipeline/r20/draw/draw20_windows.sha256"]


def sha(p):
    f = ROOT / p
    return hashlib.sha256(f.read_bytes()).hexdigest() if f.is_file() else None


def tracked(d):
    p = subprocess.run(["git", "ls-files", "-z", "--", d], cwd=ROOT, capture_output=True, text=True)
    return sorted(x for x in p.stdout.split("\0") if x and "__pycache__" not in x and not x.endswith(".pyc")
                  and (not x.startswith(EXCLUDE) or d.startswith(EXCLUDE)))


def build(W):
    files, missing = {}, []
    for g, lst in GROUPS.items():
        for f in sorted(lst):
            if f in files:
                continue
            h = sha(f)
            if h is None:
                missing.append(f)
            else:
                files[f] = {"group": g, "sha256": h}
    for g, d in DIR_GROUPS.items():
        lst = tracked(d)
        if not lst and g != "pensieve":
            missing.append(f"{d}/ (no tracked files)")
        for f in lst:
            if f not in files and sha(f) is not None:
                files[f] = {"group": g, "sha256": sha(f)}
    w3 = json.loads((ROOT / "pipeline/r19/W3_COPY_MANIFEST.json").read_text())       # the R19 simulator engine copy: every file must still be byte-identical
    for f, h in w3["files"].items():
        got = sha(f)
        if got is None:
            missing.append(f"{f} (missing; listed in W3_COPY_MANIFEST)")
        elif got != h:
            missing.append(f"{f} (differs from W3_COPY_MANIFEST)")
        elif f not in files:
            files[f] = {"group": "w3_copy_manifest", "sha256": got}
    ident = json.loads((ROOT / "pipeline/r20/IDENTITY_R20.json").read_text())["slots"]
    pend_arms = [s for s, v in ident.items() if v.get("status") == "pending"]
    if pend_arms:
        missing.append(f"arms pending in IDENTITY_R20.json: {pend_arms}")
    from importlib.machinery import SourceFileLoader
    bad = SourceFileLoader("r19_sealed_check", str(ROOT / "realdash14/r20_sealed_check.py")).load_module().offending(ROOT)
    missing += [f"SEALED NAME in tree: {x}" for x in bad]
    return {"schema": 1, "kit_branch": "claude/r20-kit", "n_files": len(files), "missing_or_changed": missing, "files": files, "pending_after_freeze": PENDING,
            "worker_map": {"W": W, "rule": "browser windows of draw20 (browser: true) split into W slices by realdash14/r20_slices.py (expected-duration greedy, "
                           "deterministic); slice K -> worker K, rows to claude/r20-K (re-plays claude/r20H-K, reassigned claude/r20R-K)",
                           "command": f"R20_DRAW20_JSON_SHA256=<jsonsha> R20_DRAW20_NPZ_SHA256=<npzsha> RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r20_run.sh K {W}"}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--W", type=int, default=44)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    m = build(a.W)
    txt = json.dumps(m, indent=1, sort_keys=True) + "\n"
    if a.status:
        print(f"{m['n_files']} files; missing/changed ({len(m['missing_or_changed'])}): {m['missing_or_changed']}")
        return
    if a.check:
        ok = OUT.exists() and OUT.read_text() == txt and not m["missing_or_changed"]
        if not ok and OUT.exists():
            old = json.loads(OUT.read_text())["files"]
            diff = sorted(k for k in set(old) | set(m["files"]) if old.get(k) != m["files"].get(k))
            print(f"differing files: {diff[:10]}; missing: {m['missing_or_changed'][:10]}")
        print("FREEZE_MANIFEST MATCH" if ok else "FREEZE_MANIFEST DIFFERS")
        sys.exit(0 if ok else 1)
    OUT.write_text(txt)
    print(f"{m['n_files']} files, missing/changed {m['missing_or_changed']}")


if __name__ == "__main__":
    main()
