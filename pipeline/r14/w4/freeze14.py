#!/usr/bin/env python3
"""R14 freeze helpers, called by freeze_draw14.sh (do not call by hand except `hashes`, `check` and `verify-lock`).

    python pipeline/r14/w4/freeze14.py hashes        # W4 author: rewrite HASHES14.json after changing W4 code
    python pipeline/r14/w4/freeze14.py check         # every pre-freeze check; exit 1 on any failure (no writes)
    python pipeline/r14/w4/freeze14.py prereg        # write pipeline/PREREG_R14.md and pipeline/R14.lock
    python pipeline/r14/w4/freeze14.py seed          # write freeze/seed14.json (OS randomness) after the prereg commit
    python pipeline/r14/w4/freeze14.py verify-lock   # exit 1 if any file in R14.lock differs

Config: pipeline/r14/w4/freeze14.json (the coordinator writes and commits it before the freeze; see
freeze14.example.json): {"candidate": {path: sha256}, "pinned": {path: sha256}, "media": {"branch", "commit",
"vmaf_table", "vmaf_table_sha256"}, "power": {"path", "sha256"}, "N": int, "environment": {...}, "commits":
{"score_session": sha, "p1203": sha}}. Every sha256 there is the expected value; any difference refuses the freeze.

Also refused (DECISIONS 02:45Z): git remote origin other than https://github.com/lFalcoNl/fc-abr-ml(.git); a power result
from simulator rows at effect scale 1.0 (or with no recorded source), not computed with the joint criterion, or whose
joint power at N is below its target, or not on the 50/50 slow/normal mix; N not a multiple of 500; an environment block that is incomplete or disagrees
with the pinned browser / buffer settings / this interpreter; pinned files that leave out any tracked file of
realdash14/, realplayer13/harness.py or score_session.py; score_session / itu-p1203 commits whose files differ from the
pinned working-tree files.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import platform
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
W4_CODE = ["analysis14.py", "power14.py", "draw14.py", "draw_devweek14.py", "freeze14.py", "freeze_draw14.sh",
           "PREREG_R14_REALWORLD.md", "tests/test_w4.py"]
OLD_LOCKS = ["lock_rp10.py", "lock_s11.py", "lock_r13.py"]
PLACEHOLDERS = ("CANDIDATE_HASHES", "PINNED_HASHES", "MEDIA_COMMIT", "VMAF_TABLE_SHA256", "ANALYSIS_SHA256", "N",
                "POWER_SUMMARY", "WEEK", "EXCLUDED_MONTHS", "SEED", "ENVIRONMENT", "COMMITS")
MAX_N, STEP = 12000, 500     # DECISIONS 15:00Z: N cap 12000 (was 6000)
ORIGINS = ("https://github.com/lFalcoNl/fc-abr-ml.git", "https://github.com/lFalcoNl/fc-abr-ml")
CHROME_VERSION = "141.0.7390.37"
CHROME_SHA_PREFIX, CHROME_SHA_SUFFIX = "128b0505afab", "669"     # DECISIONS 23:05Z (fetch_chrome.sh)
DASHJS_VERSION = "4.7.4"
DASHJS_REQUIRED = {"stableBufferTime": 12, "bufferTimeAtTopQuality": 30, "fastSwitchEnabled": True}  # 22:45Z, 02:45Z
ENV_KEYS = ("chrome_for_testing_version", "chrome_binary_sha256", "mahimahi_commit", "torch_wheel", "python", "numpy",
            "scipy", "dashjs", "lanes")
PIN_DIRS = ("realdash14",)
PIN_FILES = ("realplayer13/harness.py", "pipeline/r14/metrics/score_session.py")
P1203_DIR = "third_party/itu_p1203"
SCORE_SESSION = "pipeline/r14/metrics/score_session.py"
HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")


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


def check_origin() -> list[str]:
    try:
        url = _git("remote", "get-url", "origin")
    except subprocess.CalledProcessError:
        return ["git remote origin is not set"]
    return [] if url in ORIGINS else [f"git remote origin is {url!r}, not {ORIGINS[0]}"]


def check_power(c: dict[str, Any], pj: dict[str, Any]) -> list[str]:
    errs = []
    if pj.get("N") is None or pj.get("N") != c.get("N"):
        errs.append(f"N: config {c.get('N')} != power14 result {pj.get('N')}")
    if pj.get("criterion") != "joint":
        errs.append(f"power: criterion {pj.get('criterion')!r}, must be 'joint' (DECISIONS 02:45Z)")
    src = pj.get("source")
    if src not in ("browser", "confirm", "simulator"):
        errs.append(f"power: source {src!r} must be browser, confirm or simulator")
    es = pj.get("effect_scale")
    if src == "simulator" and (not isinstance(es, (int, float)) or es >= 1.0):
        errs.append(f"power: effect scale {es} on simulator rows: must be the RP13 sim-vs-browser shrinkage < 1.0")
    if pj.get("mix") != {"slow": 0.5, "normal": 0.5}:
        errs.append(f"power: mix {pj.get('mix')} must be the 50/50 slow/normal composition (DECISIONS 02:35Z)")
    jp, tg = pj.get("all_12_joint_power_at_N"), pj.get("target", 0.9)
    if jp is None or jp < tg or tg < 0.99:
        errs.append(f"power: joint power of all 12 at N is {jp} (target {tg}, must be >= 0.99; DECISIONS 15:00Z)")
    return errs


def check_environment(c: dict[str, Any]) -> list[str]:
    env = c.get("environment") or {}
    errs = [f"environment: {k} missing" for k in ENV_KEYS if env.get(k) in (None, "", {})]
    if errs:
        return errs
    if env["chrome_for_testing_version"] != CHROME_VERSION:
        errs.append(f"environment: Chrome for Testing {env['chrome_for_testing_version']} != {CHROME_VERSION}")
    cs = str(env["chrome_binary_sha256"])
    if not (HEX64.match(cs) and cs.startswith(CHROME_SHA_PREFIX) and cs.endswith(CHROME_SHA_SUFFIX)):
        errs.append("environment: chrome_binary_sha256 is not the approved binary (128b0505afab...669)")
    if not HEX40.match(str(env["mahimahi_commit"])) and not re.match(r"^[0-9a-f]{7,40}$", str(env["mahimahi_commit"])):
        errs.append("environment: mahimahi_commit is not a commit sha")
    if not str(env["torch_wheel"]).startswith("torch"):
        errs.append("environment: torch_wheel must be the wheel tag (torch-<version>+<variant>-<python>-...)")
    if env["python"] != platform.python_version():
        errs.append(f"environment: python {env['python']} != this interpreter {platform.python_version()}")
    try:
        import numpy
        if env["numpy"] != numpy.__version__:
            errs.append(f"environment: numpy {env['numpy']} != installed {numpy.__version__}")
    except ImportError:
        errs.append("environment: numpy not importable")
    if not isinstance(env["lanes"], int) or isinstance(env["lanes"], bool) or env["lanes"] < 1:
        errs.append(f"environment: lanes = {env['lanes']!r}, must be a positive integer (same on every machine)")
    dj = env["dashjs"] if isinstance(env["dashjs"], dict) else {}
    if dj.get("version") != DASHJS_VERSION:
        errs.append(f"environment: dash.js version {dj.get('version')} != {DASHJS_VERSION}")
    st = dj.get("settings") or {}
    for k, v in DASHJS_REQUIRED.items():
        if st.get(k) != v:
            errs.append(f"environment: dash.js setting {k} = {st.get(k)!r}, expected {v!r} (same for all 5 arms)")
    return errs


def check_pins(c: dict[str, Any]) -> list[str]:
    pinned = set(c.get("pinned") or {})
    want = set(PIN_FILES)
    for d in PIN_DIRS:
        fs = [f for f in _git("ls-files", d).splitlines() if f]
        if not fs:
            want.add(f"{d}/ (no tracked files)")
        want |= set(fs)
    errs = [f"pinned: {f} not pinned" for f in sorted(want - pinned)]
    cm = c.get("commits") or {}
    for k in ("score_session", "p1203"):
        if not HEX40.match(str(cm.get(k, ""))):
            errs.append(f"commits: {k} must be a full 40-hex commit sha")
            continue
        if subprocess.run(["git", "-C", str(REPO), "cat-file", "-e", f"{cm[k]}^{{commit}}"]).returncode:
            errs.append(f"commits: {k} {cm[k][:12]} not in this repository")
            continue
        try:
            if k == "score_session":
                blob = subprocess.run(["git", "-C", str(REPO), "show", f"{cm[k]}:{SCORE_SESSION}"], check=True,
                                      capture_output=True).stdout
                if not (REPO / SCORE_SESSION).is_file() or hashlib.sha256(blob).hexdigest() != sha(REPO / SCORE_SESSION):
                    errs.append(f"commits: {SCORE_SESSION} differs from its version at {cm[k][:12]}")
            elif _git("rev-parse", f"{cm[k]}:{P1203_DIR}") != _git("rev-parse", f"HEAD:{P1203_DIR}"):
                errs.append(f"commits: {P1203_DIR} at HEAD differs from {cm[k][:12]}")
        except subprocess.CalledProcessError:
            errs.append(f"commits: {k}: file or tree missing at {cm[k][:12]} or HEAD")
    return errs


def checks(c: dict[str, Any]) -> list[str]:
    errs: list[str] = check_origin()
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
        errs += check_power(c, json.loads(pp.read_text()))
    n = c.get("N")
    if not isinstance(n, int) or n <= 0 or n > MAX_N or n % STEP:
        errs.append(f"N={n}: must be a positive multiple of {STEP}, <= {MAX_N}")
    errs += check_environment(c)
    errs += check_pins(c)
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
            "POWER_SUMMARY": f"`{c['power']['path']}` (sha256 {c['power']['sha256'][:16]}); source "
                             f"{pj.get('source')}; criterion {pj.get('criterion')}; joint power of all 12 at N "
                             f"{pj.get('all_12_joint_power_at_N')}; effect scale {pj.get('effect_scale')}; sd scale "
                             f"{pj.get('sd_scale')}; {pj.get('dev_windows')} rows, {pj.get('dev_recordings')} "
                             f"recordings; N_per_test {json.dumps(pj.get('N_per_test'))}",
            "ENVIRONMENT": "\n".join(f"- {k}: `{json.dumps(c['environment'][k], sort_keys=True)}`" for k in ENV_KEYS),
            "COMMITS": "\n".join(f"- {k}: `{v}`" for k, v in sorted(c["commits"].items())),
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
