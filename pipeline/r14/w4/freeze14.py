#!/usr/bin/env python3
"""R14 freeze helpers, called by freeze_draw14.sh (do not call by hand except `hashes`, `check` and `verify-lock`).

    python pipeline/r14/w4/freeze14.py hashes        # W4 author: rewrite HASHES14.json after changing W4 code
    python pipeline/r14/w4/freeze14.py check         # every pre-freeze check; exit 1 on any failure (no writes)
    python pipeline/r14/w4/freeze14.py prereg        # write pipeline/PREREG_R14.md and pipeline/R14.lock
    python pipeline/r14/w4/freeze14.py seed          # write freeze/seed14.json (OS randomness) after the prereg commit
    python pipeline/r14/w4/freeze14.py verify-lock   # exit 1 if any file in R14.lock differs

Config: pipeline/r14/w4/freeze14.json (the coordinator writes and commits it before the freeze; see
freeze14.example.json): {"candidate": {path: sha256}, "pinned": {path: sha256}, "media": {"branch", "commit",
"vmaf_table", "vmaf_table_sha256"}, "power": {"path", "sha256"}, "N": int}. Every sha256 there is the expected value;
any difference refuses the freeze.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import re
import secrets
import subprocess
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE))
import draw14  # noqa: E402

CONF = Path(os.environ.get("FREEZE14_CONF", HERE / "freeze14.json"))
HASHES = HERE / "HASHES14.json"
TEMPLATE = HERE / "PREREG_R14_REALWORLD.md"
PREREG = REPO / "pipeline" / "PREREG_R14.md"
LOCK = REPO / "pipeline" / "R14.lock"
W4_CODE = ["analysis14.py", "power14.py", "draw14.py", "freeze14.py", "freeze_draw14.sh", "PREREG_R14_REALWORLD.md",
           "tests/test_w4.py"]
OLD_LOCKS = ["lock_rp10.py", "lock_s11.py", "lock_r13.py"]
PLACEHOLDERS = ("CANDIDATE_HASHES", "PINNED_HASHES", "MEDIA_COMMIT", "VMAF_TABLE_SHA256", "ANALYSIS_SHA256", "N",
                "POWER_SUMMARY", "WEEK", "EXCLUDED_MONTHS", "SEED")
MAX_N, STEP = 6000, 100


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _git(*a: str) -> str:
    return subprocess.run(["git", "-C", str(REPO), *a], check=True, capture_output=True, text=True).stdout.strip()


def conf() -> dict[str, Any]:
    if not CONF.exists():
        raise SystemExit(f"{CONF} missing: the coordinator writes it (see freeze14.example.json)")
    return json.loads(CONF.read_text())


def cmd_hashes() -> None:
    HASHES.write_text(json.dumps({f: sha(HERE / f) for f in W4_CODE}, indent=1) + "\n")
    print(HASHES.read_text())


def _old_locks() -> list[str]:
    """The earlier locks must check clean. Only exception: their entry for RP9's old media, `realplayer/media/*`,
    when that directory is absent (never committed, restorable from realplayer/media_rp9_archive; R14 does not use
    it). Any other mismatch fails."""
    errs = []
    for lk in OLD_LOCKS:
        r = subprocess.run([sys.executable, str(REPO / "pipeline" / lk), "check"], capture_output=True, text=True,
                           cwd=REPO / "pipeline")
        if r.returncode == 0:
            continue
        out = (r.stdout + r.stderr).strip()
        m = re.search(r"MISMATCH: (\[.*\])", out)
        if m and m.group(1) == "['realplayer/media/*']" and not (REPO / "realplayer" / "media").exists():
            continue
        errs.append(f"{lk}: {out[-300:]}")
    return errs


def checks(c: dict[str, Any]) -> list[str]:
    errs: list[str] = []
    want = json.loads(HASHES.read_text())
    for f in W4_CODE:
        if want.get(f) != sha(HERE / f):
            errs.append(f"W4 file {f} differs from HASHES14.json")
    for group in ("candidate", "pinned"):
        if not c.get(group):
            errs.append(f"config: no {group} files")
        for p, h in (c.get(group) or {}).items():
            fp = REPO / p
            if not fp.is_file():
                errs.append(f"{group} {p}: missing")
            elif sha(fp) != h:
                errs.append(f"{group} {p}: sha256 {sha(fp)[:12]} != expected {h[:12]}")
            elif _git("ls-files", p) != p:
                errs.append(f"{group} {p}: not tracked by git")
    med = c.get("media", {})
    try:
        head = _git("rev-parse", f"origin/{med.get('branch', 'r14-media')}")
        if head != med.get("commit"):
            errs.append(f"media: origin/{med.get('branch')} is {head[:12]}, expected {str(med.get('commit'))[:12]}")
    except subprocess.CalledProcessError:
        errs.append("media: branch not fetched")
    vt = REPO / med.get("vmaf_table", "pipeline/r14/media/vmaf_table.json")
    if not vt.is_file() or sha(vt) != med.get("vmaf_table_sha256"):
        errs.append("media: vmaf_table.json missing or sha256 mismatch")
    pw = c.get("power", {})
    pp = REPO / pw.get("path", "")
    if not pp.is_file() or sha(pp) != pw.get("sha256"):
        errs.append("power: result file missing or sha256 mismatch")
    else:
        pj = json.loads(pp.read_text())
        if pj.get("N") != c.get("N"):
            errs.append(f"N: config {c.get('N')} != power14 result {pj.get('N')}")
        if pj.get("unreachable_at_cap"):
            errs.append(f"power: tests below target at the cap: {[u['test'] for u in pj['unreachable_at_cap']]}")
    n = c.get("N")
    if not isinstance(n, int) or n <= 0 or n > MAX_N or n % STEP:
        errs.append(f"N={n}: must be a positive multiple of {STEP}, <= {MAX_N}")
    errs += _old_locks()
    for p in (PREREG, LOCK, draw14.SEED_FILE, draw14.DRAW_FILE):
        if p.exists():
            errs.append(f"{p.relative_to(REPO)} exists: the freeze runs once")
    left = set(re.findall(r"\{([A-Z_0-9]+)\}", TEMPLATE.read_text())) - set(PLACEHOLDERS)
    if left:
        errs.append(f"template has unknown placeholders {sorted(left)}")
    return errs


def cmd_check() -> None:
    errs = checks(conf())
    for e in errs:
        print("REFUSE:", e)
    if errs:
        raise SystemExit(1)
    print("freeze14 check: all clean")


def _table(d: dict[str, str]) -> str:
    return "\n".join(f"- `{p}`: `{h}`" for p, h in sorted(d.items()))


def lock_files(c: dict[str, Any]) -> list[str]:
    fs = [str(PREREG.relative_to(REPO)), *(f"pipeline/r14/w4/{f}" for f in W4_CODE),
          "pipeline/r14/w4/HASHES14.json", str(CONF.relative_to(REPO)), c["power"]["path"], c["media"]["vmaf_table"],
          *c["candidate"], *c["pinned"]]
    return list(dict.fromkeys(fs))


def cmd_prereg() -> None:
    c = conf()
    errs = checks(c)
    if errs:
        raise SystemExit("REFUSE: " + "; ".join(errs))
    pj = json.loads((REPO / c["power"]["path"]).read_text())
    fill = {"CANDIDATE_HASHES": _table(c["candidate"]), "PINNED_HASHES": _table(c["pinned"]),
            "MEDIA_COMMIT": c["media"]["commit"], "VMAF_TABLE_SHA256": c["media"]["vmaf_table_sha256"],
            "ANALYSIS_SHA256": sha(HERE / "analysis14.py"), "N": str(c["N"]),
            "POWER_SUMMARY": f"`{c['power']['path']}` (sha256 {c['power']['sha256'][:16]}); N_per_test "
                             f"{json.dumps(pj.get('N_per_test'))}; joint power of all 12 at N "
                             f"{pj.get('all_12_joint_power_at_N')}; effect scale {pj.get('effect_scale')}",
            "WEEK": "the week in `pipeline/r14/w4/freeze/draw14.json`, drawn by `draw14.py draw` after the seed commit",
            "EXCLUDED_MONTHS": "\n".join(f"  - {m}: {r}" for m, r in sorted(draw14.EXCLUDED.items())),
            "SEED": "the integer in `pipeline/r14/w4/freeze/seed14.json`, from the OS random generator "
                    "(`secrets.randbits(31)`), generated and committed after this file and before the draw"}
    txt = TEMPLATE.read_text().replace("TEMPLATE. `freeze_draw14.sh` fills every placeholder in braces and writes the result "
                                       "to `pipeline/PREREG_R14.md`; that file\nis binding",
                                       f"Frozen {dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')} by "
                                       "`freeze_draw14.sh`. This file\nis binding")
    for k, v in fill.items():
        txt = txt.replace("{" + k + "}", v)
    left = re.findall(r"\{([A-Z_0-9]+)\}", txt)
    if left:
        raise SystemExit(f"REFUSE: unfilled placeholders {left}")
    if txt.startswith("# ") and "\nTEMPLATE." in txt:
        raise SystemExit("REFUSE: template header not replaced")
    PREREG.write_text(txt)
    LOCK.write_text(json.dumps({"files": {f: sha(REPO / f) for f in lock_files(c)},
                                "media_commit": c["media"]["commit"]}, indent=1) + "\n")
    print(f"wrote {PREREG.relative_to(REPO)} and {LOCK.relative_to(REPO)}")


def cmd_verify_lock() -> None:
    lk = json.loads(LOCK.read_text())
    bad = [f for f, h in lk["files"].items() if not (REPO / f).is_file() or sha(REPO / f) != h]
    if bad:
        raise SystemExit(f"R14.lock MISMATCH: {bad}")
    print(f"R14.lock ok ({len(lk['files'])} files)")


def cmd_seed() -> None:
    if draw14.SEED_FILE.exists():
        raise SystemExit("seed14.json exists: the seed is generated once")
    cmd_verify_lock()
    rel = str(PREREG.relative_to(REPO))
    pc = _git("log", "-1", "--format=%H", "--", rel)
    if not pc or _git("status", "--porcelain"):
        raise SystemExit("REFUSE: the prereg is not committed or the tree is dirty")
    n = json.loads(CONF.read_text())["N"]
    draw14.FREEZE.mkdir(parents=True, exist_ok=True)
    draw14.SEED_FILE.write_text(json.dumps({"seed": secrets.randbits(31), "N": n, "prereg_commit": pc,
                                            "r14_lock_sha256": sha(LOCK),
                                            "utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")},
                                           indent=1) + "\n")
    print(draw14.SEED_FILE.read_text())


def main() -> None:
    cmds = {"hashes": cmd_hashes, "check": cmd_check, "prereg": cmd_prereg, "seed": cmd_seed,
            "verify-lock": cmd_verify_lock}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        raise SystemExit(__doc__)
    cmds[sys.argv[1]]()


if __name__ == "__main__":
    main()
