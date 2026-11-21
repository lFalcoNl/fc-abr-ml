#!/usr/bin/env python3
"""R14 freeze helpers, called by freeze_draw14.sh (do not call by hand except `hashes`, `check` and `verify-lock`).

    python pipeline/r14/w4/freeze14.py hashes        # W4 author: rewrite HASHES14.json after changing W4 code
    python pipeline/r14/w4/freeze14.py check         # every pre-freeze check; exit 1 on any failure (no writes)
    python pipeline/r14/w4/freeze14.py prereg        # write pipeline/PREREG_R14.md and pipeline/R14.lock
    python pipeline/r14/w4/freeze14.py seed BEACON   # write freeze/seed14.json from the pre-named drand round's beacon
    python pipeline/r14/w4/freeze14.py drand-round   # print "<chain_hash> <round> <round_time_unix>" of freeze14.json
    python pipeline/r14/w4/freeze14.py verify-lock   # exit 1 if any file in R14.lock differs

Config: pipeline/r14/w4/freeze14.json (the coordinator writes and commits it before the freeze; see
freeze14.example.json): {"candidate": {path: sha256}, "pinned": {path: sha256}, "media": {"branch", "commit",
"vmaf_table", "vmaf_table_sha256"}, "power": {"path", "sha256"}, "N": int, "time_cap": {...}, "environment": {...},
"commits": {"score_session": sha, "p1203": sha}}. Every sha256 there is the expected value; any difference refuses the
freeze.

N rule (DECISIONS 2026-11-05 14:09Z; owner deadline: R14 done by 00:05Z on 2026-11-06): N = min(3000, P, T).
P = power14's N_joint on the grid 500, 1000, ..., 3000 (step 500, cap 3000 required): the smallest N with joint power
over the 10 >= 0.99 (none: P is ignored). T = "time_cap"."n", the largest multiple of 500 that fits the measured worker
throughput times the time remaining before the run deadline: "time_cap" = {"n": T, "windows_per_hour": measured
complete windows (all arms) per hour over the whole fleet, "measured_utc": ISO time of the measurement,
"deadline_utc": "2026-11-05T23:30:00Z", "reserved_windows": windows that must also finish before the deadline (e.g. the
500-window replicate block; default 0), "basis": free text}; `check` recomputes T = 500 * floor((windows_per_hour *
hours from measured_utc to deadline_utc - reserved_windows) / 500) and refuses another value or T < 500. The achieved
joint power at the frozen N (from the power curve) is recorded in the prereg and seed14.json; there is no refusal on
power (the 14:10Z cap: "achieved power reported").

Also refused (DECISIONS 02:45Z, 15:00Z, 17:20Z item 5): git remote origin other than
https://github.com/lFalcoNl/fc-abr-ml(.git); a power result from simulator rows (any effect scale) or with no recorded
source; a power result of ANY source whose effect scale is missing or >= 1 (the RP13-style browser shrinkage < 1 is
applied to browser / confirm rows too); not computed with the joint criterion, or with a target below 0.99, or not on
the grid 500..3000, or not on the 50/50 slow/normal mix; N other than min(3000, P, T) or not a multiple of 500; an environment block that is incomplete or disagrees
with the pinned browser / buffer settings / this interpreter; pinned files that leave out any tracked file of
realdash14/, realplayer13/harness.py or score_session.py; score_session / itu-p1203 commits whose files differ from the
pinned working-tree files.

Seed source (freeze14.json "seed_source", required, fixed in the prereg): "drand" (DECISIONS 17:20Z item 10, preferred)
or "os" (fallback while api.drand.sh is unreachable from the coordinator, coordinator 17:38Z: secrets.randbits(31),
generated after the prereg commit and committed + pushed before the draw).
drand: the seed is derived from a PRE-NAMED FUTURE drand round. freeze14.json "drand" = {"chain_hash",
"round"}: a League of Entropy chain in DRAND_CHAINS and a round whose publication time (genesis + (round - 1) * period)
is later than the moment `check` runs (so later than the prereg commit, which follows the check). Nothing is fetched at
check or prereg time. After the prereg commit, freeze_draw14.sh waits for that round and fetches its beacon
(https://api.drand.sh/<chain_hash>/public/<round>; mirrors api2.drand.sh, api3.drand.sh, drand.cloudflare.com) unless
FREEZE14_DRAND_BEACON names a file holding it. `seed` refuses a beacon of another round, one whose randomness is not
sha256(signature) (drand's definition), or a round published before the prereg commit; seed = first 31 bits of
sha256("R14|<chain_hash>|<round>|<randomness>"). The BLS signature is recorded so anyone can verify the beacon against
the chain's public key (drand client / https://api.drand.sh/<chain_hash>/info); the beacon file is committed with the
seed.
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
MAX_N, STEP = 3000, 500      # DECISIONS 2026-11-05 14:10Z / 14:09Z: N cap 3000 (was 12000); N a multiple of 500 (was 3000)
RUN_DEADLINE_UTC = "2026-11-05T23:30:00Z"   # DECISIONS 2026-11-05 14:09Z (owner: R14 done by 00:05Z 2026-11-06)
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
DRAND_CHAINS = {   # League of Entropy mainnet chains: chain hash -> (genesis_time unix s, period s)
    "52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971": (1692803367, 3),    # quicknet
    "8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce": (1595431050, 30),   # default (chained)
}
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


def _utc(s: Any) -> dt.datetime | None:
    try:
        t = dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else None


def time_cap(c: dict[str, Any]) -> tuple[int | None, list[str]]:
    """T of the N rule (DECISIONS 2026-11-05 14:09Z), recomputed from the recorded throughput measurement."""
    tc = c.get("time_cap")
    if not isinstance(tc, dict):
        return None, ["time_cap: missing (DECISIONS 2026-11-05 14:09Z: N = min(3000, P, T))"]
    wph, res, n = tc.get("windows_per_hour"), tc.get("reserved_windows", 0), tc.get("n")
    t0, t1 = _utc(tc.get("measured_utc")), _utc(tc.get("deadline_utc"))
    if tc.get("deadline_utc") != RUN_DEADLINE_UTC or t1 is None:
        return None, [f"time_cap: deadline_utc {tc.get('deadline_utc')!r} must be {RUN_DEADLINE_UTC}"]
    if t0 is None or t0 > dt.datetime.now(dt.timezone.utc):
        return None, [f"time_cap: measured_utc {tc.get('measured_utc')!r} must be a past ISO time with a zone"]
    if not isinstance(wph, (int, float)) or isinstance(wph, bool) or wph <= 0 or not isinstance(res, int) or res < 0:
        return None, [f"time_cap: windows_per_hour {wph!r} must be > 0, reserved_windows {res!r} an int >= 0"]
    want = int(max(0.0, wph * (t1 - t0).total_seconds() / 3600.0 - res) // STEP) * STEP
    if n != want:
        return None, [f"time_cap: n {n!r} != {want} = 500 * floor(({wph} windows/h x hours to {RUN_DEADLINE_UTC} - "
                      f"{res}) / 500)"]
    if n < STEP:
        return None, [f"time_cap: T = {n} < {STEP}: no N fits before {RUN_DEADLINE_UTC}"]
    return n, []


def frozen_n(c: dict[str, Any], pj: dict[str, Any]) -> tuple[int | None, list[str]]:
    """N = min(3000, P, T) (DECISIONS 2026-11-05 14:09Z); P = power14's N_joint (None: ignored)."""
    T, errs = time_cap(c)
    if pj.get("step") != STEP or pj.get("cap") != MAX_N:
        errs.append(f"power: grid step {pj.get('step')} / cap {pj.get('cap')} must be {STEP} / {MAX_N}")
    if errs:
        return None, errs
    P = pj.get("N_joint")
    return min(MAX_N, MAX_N if P is None else int(P), T), []


def check_power(c: dict[str, Any], pj: dict[str, Any]) -> list[str]:
    n, errs = frozen_n(c, pj)
    if n is not None and c.get("N") != n:
        errs.append(f"N: config {c.get('N')} != min(3000, P = {pj.get('N_joint')}, T = {c['time_cap']['n']}) = {n} "
                    "(DECISIONS 2026-11-05 14:09Z)")
    if n is not None and not isinstance((pj.get("curve") or {}).get(str(n), {}).get("all"), (int, float)):
        errs.append(f"power: no joint power at N = {n} in the power curve")
    if pj.get("criterion") != "joint":
        errs.append(f"power: criterion {pj.get('criterion')!r}, must be 'joint' (DECISIONS 02:45Z)")
    src = pj.get("source")
    if src == "simulator":
        errs.append("power: simulator power rows are refused (DECISIONS 17:20Z item 5): browser or confirm rows only")
    elif src not in ("browser", "confirm"):
        errs.append(f"power: source {src!r} must be browser or confirm")
    es = pj.get("effect_scale")
    if not isinstance(es, (int, float)) or isinstance(es, bool) or not 0.0 < es < 1.0:
        errs.append(f"power: effect scale {es!r} must be the RP13-style browser shrinkage, 0 < s < 1, for any source "
                    "(DECISIONS 15:00Z rule 1, 17:20Z item 5)")
    if pj.get("mix") != {"slow": 0.5, "normal": 0.5}:
        errs.append(f"power: mix {pj.get('mix')} must be the 50/50 slow/normal composition (DECISIONS 02:35Z)")
    # DECISIONS 2026-11-05 14:10Z / 14:09Z: no refusal on achieved power; the power result must be self-consistent.
    jp, tg, below = pj.get("joint_power_at_N"), pj.get("target", 0.9), pj.get("power_below_target")
    if not isinstance(tg, (int, float)) or tg < 0.99:
        errs.append(f"power: target {tg} must be >= 0.99 (DECISIONS 15:00Z)")
    if not isinstance(jp, (int, float)) or isinstance(jp, bool) or not isinstance(below, bool):
        errs.append(f"power: joint_power_at_N {jp!r} / power_below_target {below!r} missing (power14 too old?)")
    elif below != (pj.get("N_joint") is None) or (not below and jp < tg):
        errs.append(f"power: inconsistent result (power_below_target {below}, N_joint {pj.get('N_joint')}, "
                    f"joint power at N {jp}, target {tg})")
    elif below and pj.get("N") != pj.get("cap"):
        errs.append(f"power: below target but N {pj.get('N')} != cap {pj.get('cap')} (power14 result)")
    return errs


def achieved_power(c: dict[str, Any], pj: dict[str, Any]) -> float | None:
    """Joint power over the 10 at the frozen N, from the power curve (recorded, never a refusal)."""
    v = (pj.get("curve") or {}).get(str(c.get("N")), {}).get("all")
    return float(v) if isinstance(v, (int, float)) else None


def n_record(c: dict[str, Any]) -> dict[str, Any]:
    """The N rule's inputs and the achieved power, for seed14.json (the freeze record)."""
    pj = json.loads((REPO / c["power"]["path"]).read_text())
    return {"n_rule": "min(3000, P, T) (DECISIONS 2026-11-05 14:09Z)", "P_power_N_joint": pj.get("N_joint"),
            "T_time_cap": c.get("time_cap"), "joint_power_at_N": achieved_power(c, pj),
            "power_target": pj.get("target")}


def drand_round_time(chain: str, rnd: int) -> int:
    g, per = DRAND_CHAINS[chain]
    return g + (rnd - 1) * per


def check_drand(c: dict[str, Any], now: float | None = None) -> list[str]:
    d = c.get("drand") or {}
    ch, rnd = d.get("chain_hash"), d.get("round")
    if ch not in DRAND_CHAINS:
        return [f"drand: chain_hash {ch!r} is not a known League of Entropy chain ({sorted(DRAND_CHAINS)})"]
    if not isinstance(rnd, int) or isinstance(rnd, bool) or rnd < 1:
        return [f"drand: round {rnd!r} must be a positive integer"]
    t = drand_round_time(ch, rnd)
    now = dt.datetime.now(dt.timezone.utc).timestamp() if now is None else now
    if t <= now:
        return [f"drand: round {rnd} was published at {t} (unix), not in the future: name a later round "
                "(the seed must come from randomness unknown when the prereg is committed)"]
    return []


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
    if c.get("seed_source") not in ("drand", "os"):
        errs.append(f"seed_source {c.get('seed_source')!r} must be 'drand' or 'os' (named before the freeze)")
    elif c["seed_source"] == "drand":
        errs += check_drand(c)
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
                             f"{pj.get('source')}; criterion {pj.get('criterion')}; joint power of all "
                             f"{pj.get('n_tests')} at the frozen N = min(3000, P = {pj.get('N_joint')}, T = "
                             f"{c['time_cap']['n']}): {achieved_power(c, pj)} (target {pj.get('target')}; "
                             f"time cap {json.dumps(c['time_cap'], sort_keys=True)}); effect scale {pj.get('effect_scale')}; sd scale "
                             f"{pj.get('sd_scale')}; {pj.get('dev_windows')} rows, {pj.get('dev_recordings')} "
                             f"recordings; N_per_test {json.dumps(pj.get('N_per_test'))}",
            "ENVIRONMENT": "\n".join(f"- {k}: `{json.dumps(c['environment'][k], sort_keys=True)}`" for k in ENV_KEYS),
            "COMMITS": "\n".join(f"- {k}: `{v}`" for k, v in sorted(c["commits"].items())),
            "WEEK": "the week in `pipeline/r14/w4/freeze/draw14.json`, drawn by `draw14.py draw` after the seed commit",
            "EXCLUDED_MONTHS": "\n".join(f"  - {m}: {r}" for m, r in sorted(draw14.EXCLUDED.items())),
            "SEED": ("the integer in `pipeline/r14/w4/freeze/seed14.json`, from the OS random generator "
                     "(`secrets.randbits(31)`), generated after this file is committed and committed and pushed before "
                     "the draw (seed source 'os': the fallback while the drand beacon API is unreachable; coordinator "
                     "17:38Z)") if c["seed_source"] == "os" else ("the integer in `pipeline/r14/w4/freeze/seed14.json` = the first 31 bits of "
                    f"sha256(\"R14|<chain_hash>|<round>|<randomness>\") of drand round **{c['drand']['round']}** of chain "
                    f"`{c['drand']['chain_hash']}` (published at unix "
                    f"{drand_round_time(c['drand']['chain_hash'], c['drand']['round'])}, after this file is committed), "
                    "fetched and committed with its beacon (round, randomness, BLS signature) after this file and "
                    "before the draw (DECISIONS 17:20Z item 10)")}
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


def drand_seed(chain: str, rnd: int, randomness: str) -> int:
    h = hashlib.sha256(f"R14|{chain}|{rnd}|{randomness}".encode()).digest()
    return int.from_bytes(h[:4], "big") >> 1


def check_beacon(c: dict[str, Any], beacon: dict[str, Any], prereg_commit_time: int) -> list[str]:
    d = c["drand"]
    errs = []
    if beacon.get("round") != d["round"]:
        errs.append(f"drand: beacon round {beacon.get('round')} != pre-named round {d['round']}")
    sig, rnd_hex = str(beacon.get("signature", "")), str(beacon.get("randomness", ""))
    try:
        ok = hashlib.sha256(bytes.fromhex(sig)).hexdigest() == rnd_hex and len(sig) >= 96
    except ValueError:
        ok = False
    if not ok:
        errs.append("drand: beacon randomness is not sha256(signature) (not a drand beacon)")
    t = drand_round_time(d["chain_hash"], d["round"])
    if t <= prereg_commit_time:
        errs.append(f"drand: round {d['round']} (unix {t}) was published before the prereg commit "
                    f"(unix {prereg_commit_time}): the seed must come from a later round")
    return errs


def cmd_seed(beacon_path: str | None = None) -> None:
    if draw14.SEED_FILE.exists():
        raise SystemExit("seed14.json exists: the seed is generated once")
    cmd_verify_lock()
    rel = str(PREREG.relative_to(REPO))
    pc = _git("log", "-1", "--format=%H", "--", rel)
    if not pc or _git("status", "--porcelain"):
        raise SystemExit("REFUSE: the prereg is not committed or the tree is dirty")
    c = json.loads(CONF.read_text())
    if c.get("seed_source") == "os":
        draw14.FREEZE.mkdir(parents=True, exist_ok=True)
        draw14.SEED_FILE.write_text(json.dumps({"seed": secrets.randbits(31), "N": c["N"], **n_record(c),
                                                "prereg_commit": pc,
                                                "r14_lock_sha256": sha(LOCK), "seed_source": "os",
                                                "utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")},
                                               indent=1) + "\n")
        print(draw14.SEED_FILE.read_text())
        return
    if c.get("seed_source") != "drand":
        raise SystemExit(f"REFUSE: seed_source {c.get('seed_source')!r}")
    if check_drand(c, now=0.0):
        raise SystemExit("REFUSE: " + "; ".join(check_drand(c, now=0.0)))
    if not beacon_path:
        raise SystemExit("REFUSE: seed needs the drand beacon file of the pre-named round")
    beacon = json.loads(Path(beacon_path).read_text())
    errs = check_beacon(c, beacon, int(_git("log", "-1", "--format=%ct", pc)))
    if errs:
        raise SystemExit("REFUSE: " + "; ".join(errs))
    d = c["drand"]
    draw14.FREEZE.mkdir(parents=True, exist_ok=True)
    (draw14.FREEZE / "drand_beacon14.json").write_text(json.dumps(beacon, indent=1, sort_keys=True) + "\n")
    draw14.SEED_FILE.write_text(json.dumps({"seed": drand_seed(d["chain_hash"], d["round"], beacon["randomness"]),
                                            "N": c["N"], **n_record(c), "prereg_commit": pc, "r14_lock_sha256": sha(LOCK),
                                            "seed_source": "drand", "drand": {"chain_hash": d["chain_hash"], "round": d["round"],
                                                      "round_time_unix": drand_round_time(d["chain_hash"], d["round"]),
                                                      "randomness": beacon["randomness"],
                                                      "signature": beacon["signature"],
                                                      "derivation": "first 31 bits of sha256('R14|chain|round|randomness')"},
                                            "utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")},
                                           indent=1) + "\n")
    print(draw14.SEED_FILE.read_text())


def cmd_drand_round() -> None:
    c = conf()
    if c.get("seed_source") != "drand":
        print("os")
        return
    d = c["drand"]
    print(d["chain_hash"], d["round"], drand_round_time(d["chain_hash"], d["round"]))


def main() -> None:
    cmds = {"hashes": cmd_hashes, "check": cmd_check, "prereg": cmd_prereg,
            "seed": lambda: cmd_seed(sys.argv[2] if len(sys.argv) > 2 else None),
            "verify-lock": cmd_verify_lock, "drand-round": cmd_drand_round}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        raise SystemExit(__doc__)
    cmds[sys.argv[1]]()


if __name__ == "__main__":
    main()
