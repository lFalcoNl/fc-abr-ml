#!/usr/bin/env python3
"""Writes pipeline/r19/FREEZE_MANIFEST.json: sha256 of every registered file of the R19 kit tree + the 60-slice worker map. Deterministic (sorted); run at the freeze commit, again by the checker.
    python3 -I pipeline/r19/make_freeze_manifest.py [--slices 60] [--windows 6000] [--check]
--check recomputes and compares with the committed file (exit 1 on any difference). The draw files do not exist yet: they are listed as pending and added by a data-only commit after FROZEN (R19_PREREG §7.4)."""
import argparse, hashlib, json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "pipeline" / "r19" / "FREEZE_MANIFEST.json"
GROUPS = {
    "harness_byte_identical_to_r18": [f for f in json.loads((ROOT / "pipeline/r19/HARNESS_IDENTITY.json").read_text())["files"]],
    "kit_scripts": ["pipeline/realdash14/r19_run.sh", "pipeline/realdash14/materialize_r19.sh", "realdash14/r19_identity.py", "realdash14/r19_report.py", "realdash14/r19_tier_convert.py",
                    "realdash14/r19_verdict.py", "realdash14/r19_harness_check.py", "realdash14/r19_sealed_check.py", "pipeline/r19/r19_bar.py", "pipeline/r19/r19_unseal.py",
                    "pipeline/r19/make_freeze_manifest.py", "README_R19.md"],
    "identity": ["pipeline/r19/IDENTITY_R19.json", "pipeline/r19/IDENTITY_R19_SIM.json", "pipeline/r19/HARNESS_IDENTITY.json", "pipeline/r19/freeze/r19n/IDENTITY_r19n.json", "pipeline/r19/freeze/r19n/PACKAGE.json",
                 "pipeline/r19/freeze/r19n/variant_config.json", "pipeline/r19/freeze/r19n/R15_UNCHANGED.json"],
    "arm_code_r19n": ["pipeline/r14/fcabr/fcabr/variants/startup_capacity_k2.py", "pipeline/r14/fcabr/fcabr/variants/configs/startcapk2/r19n.json", "pipeline/r14/fcabr/fcabr/variants/named.py", "pipeline/r14/fcabr/fcabr/controller.py",
                      "pipeline/r14/fcabr/fcabr/adapters.py"],
    "analysis_and_bar": ["pipeline/r14/w4/analysis14.py", "pipeline/r19/r19_bar.py"],
    "draw_and_simulator": ["pipeline/r14/w3/r19/draw19.py", "pipeline/r14/w3/r19/test_draw19.py", "pipeline/r14/w3/r19/LISTING19.json", "pipeline/r14/w3/r19/conf_r19.py", "pipeline/r14/w3/r19/score_r19_sim.py",
                           "pipeline/r14/w3/r19/test_score_r19_sim.py", "pipeline/r14/w3/r19/none_profile.json", "pipeline/r14/w3/r19/EXCLUDED_MONTHS.json", "pipeline/r19/W3_COPY_MANIFEST.json"],
    "draw_inputs_pinned": ["pipeline/puffer.py", "pipeline/puffer4.py", "pipeline/r14/w4/draw14.py", "pipeline/r14/w4/HASHES14.json", "pipeline/r14/w3/r18/draw/draw18.json"],
    "sim_preflight_inputs": ["pipeline/r14/w3/cand15/lists/draw18.json", "pipeline/r14/w3/cand15/lists/draw18_windows.sha256", "pipeline/r14/w3/cand15/lists/sel_windows.npz", "pipeline/r14/w3/r18/draw/draw18_windows.npz",
                             "pipeline/r14/w3/r18/draw/draw18_windows.sha256"],
    "tests": ["realdash14/tests/test_r19_e2e.py", "realdash14/tests/test_r19_tier_convert.py", "realdash14/tests/test_r19_verdict.py", "realdash14/tests/make_synth_draw19.py"],
    "preregistration": ["pipeline/r19/R19_PREREG.md", "pipeline/r19/FRESH_DATA.md", "pipeline/r19/BROWSER_NI_R15.md"],
}
PENDING = ["pipeline/r19/draw/draw19.json", "pipeline/r19/draw/draw19_windows.npz", "pipeline/r19/draw/draw19_windows.sha256", "pipeline/r19/draw/DRAW19.json"]


def sha(p):
    f = ROOT / p
    return hashlib.sha256(f.read_bytes()).hexdigest() if f.is_file() else None            # M1: a missing file is REPORTED (missing_or_changed), never a crash


def build(slices, windows):
    files, missing = {}, []
    for g, lst in GROUPS.items():
        for f in sorted(lst):
            if (ROOT / f).is_file(): files[f] = {"group": g, "sha256": sha(f)}
            else: missing.append(f)
    w3 = json.loads((ROOT / "pipeline/r19/W3_COPY_MANIFEST.json").read_text())
    for f, h in w3["files"].items():
        got = sha(f)
        if got is None: missing.append(f"{f} (missing; listed in W3_COPY_MANIFEST)"); continue
        files[f] = {"group": "w3_copied_from_r18_draw", "sha256": got}
        if got != h: missing.append(f"{f} (differs from W3_COPY_MANIFEST)")
    for d in sorted((ROOT / "pipeline/r14/w3/cand15/runs/m").glob("*/*")):              # committed dev rows of the simulator preflight (M7), pinned file by file
        rel = d.relative_to(ROOT).as_posix()
        files[rel] = {"group": "sim_preflight_dev_rows", "sha256": sha(rel)}
    from importlib.machinery import SourceFileLoader                                    # B1: the manifest itself refuses a tree with a sealed name
    bad = SourceFileLoader("r19_sealed_check", str(ROOT / "realdash14/r19_sealed_check.py")).load_module().offending(ROOT)
    missing += [f"SEALED NAME in tree: {x}" for x in bad]
    per = windows // slices
    wm = {str(k): {"worker": f"w{k:02d}", "branch": f"claude/r19-{k}", "replay_branch": f"claude/r19H-{k}", "reassign_branch": f"claude/r19R-{k}", "list_ids": f"i % {slices} == {k}", "n_windows": per,
                   "first_ids": [k + j * slices for j in range(3)], "command": f"RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r19_run.sh {k} {slices} pipeline/r19/draw"} for k in range(slices)}
    assert per * slices == windows and all(sum(1 for i in range(windows) if i % slices == k) == per for k in (0, slices - 1))
    return {"schema": 1, "kit_branch": "claude/r19-kit", "n_files": len(files), "missing_or_changed": missing, "files": files, "pending_after_draw": PENDING,
            "worker_map": {"slices": slices, "windows": windows, "windows_per_slice": per, "sessions_per_slice": per * 5, "rule": "slice K = list ids with i % N == K (strided, as R18); one worker per slice; a worker's rows go to claude/r19-K (play14 RowSync, every 4 windows)", "slices": wm}}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--slices", type=int, default=60); ap.add_argument("--windows", type=int, default=6000); ap.add_argument("--check", action="store_true"); a = ap.parse_args()
    m = build(a.slices, a.windows); txt = json.dumps(m, indent=1, sort_keys=True) + "\n"
    if a.check:
        ok = OUT.exists() and OUT.read_text() == txt and not m["missing_or_changed"]; print("FREEZE_MANIFEST MATCH" if ok else "FREEZE_MANIFEST DIFFERS"); sys.exit(0 if ok else 1)
    OUT.write_text(txt); print(f"{m['n_files']} files, missing/changed {m['missing_or_changed']}, {a.slices} slices x {m['worker_map']['windows_per_slice']} windows")


if __name__ == "__main__":
    main()
