"""R19 unseal control (M5, DECISIONS 2026-11-08 14:20), shared by realdash14/r19_verdict.py (kind "verdict") and pipeline/r14/w3/r19/score_r19_sim.py (kind "sim").
`guard(kind, root, out_dir, command)` is called BEFORE any outcome value is read or computed.  It refuses unless ALL hold:
  1. origin/main DECISIONS.md has a header line "## ... R19 verdict unblocked ..." (written by the coordinator after BOTH runs are complete);
  2. no output of this kind exists in `out_dir` or anywhere in the repo tree (r19_verdict.json / UNSEAL_ONCE_MARKER.json | CONF19_SIM.json / CONF19_SIM.md);
  3. the branch claude/r19-unsealed-<kind> does NOT exist on origin.
Then it writes the marker pipeline/r19/unseal/<kind>.json, COMMITS only that file and PUSHES the commit to origin claude/r19-unsealed-<kind> (a plain push, never forced).
If the push fails the unseal is refused.  A second unseal (any container, any --out) therefore stops at 3.  Nothing here reads a row or an outcome."""
import json
import os
import re
import subprocess
import time
from pathlib import Path

OUTPUTS = {"verdict": ("r19_verdict.json", "UNSEAL_ONCE_MARKER.json"), "sim": ("CONF19_SIM.json", "CONF19_SIM.md")}
SKIP = {".git", "node_modules", "__pycache__"}
SEARCH = ("pipeline/r19", "pipeline/r14/w3/r19")      # plus the --out dir (checked separately)


REARM_RE = re.compile(r"R19 unseal re-armed: ([0-9a-f]{7,40})")      # post-freeze guard fix 2 (DECISIONS 2026-11-09 16:35): one documented re-arm of the aborted verdict unseal
LAST = {"rearm": None}


def branch_of(kind: str, suffix: str = "") -> str:
    return f"claude/r19-unsealed-{kind}{suffix}"


def _git(root, *a, check=True):
    return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True, check=check)


def unblocked_line(root) -> str | None:
    """The first DECISIONS header on origin/main containing 'R19 verdict unblocked', else None."""
    _git(root, "fetch", "-q", "origin", "main", check=False)
    txt = _git(root, "show", "origin/main:DECISIONS.md", check=False).stdout
    return next((ln for ln in txt.splitlines() if ln.startswith("## ") and "R19 verdict unblocked" in ln), None)


def existing_outputs(kind: str, root, out_dir) -> list[str]:
    names = set(OUTPUTS[kind])
    found = [str(Path(out_dir) / n) for n in names if (Path(out_dir) / n).exists()]
    for sub in SEARCH:                                       # post-freeze guard fix (DECISIONS 2026-11-09 16:20): R19 paths only; R18's committed marker etc. are ignored
        for dp, dns, fns in os.walk(Path(root) / sub):
            dns[:] = [d for d in dns if d not in SKIP]
            found += [str(Path(dp) / n) for n in fns if n in names]
    return sorted(set(found))


def rearmed_shas(root) -> set:
    """Shas listed in DECISIONS on origin/main as 'R19 unseal re-armed: <sha>' (already fetched by unblocked_line)."""
    txt = _git(root, "show", "origin/main:DECISIONS.md", check=False).stdout
    return set(REARM_RE.findall(txt))


def remote_tip(root, branch: str):
    r = _git(root, "ls-remote", "--heads", "origin", branch, check=False)
    if r.returncode != 0:
        raise SystemExit(f"UNSEAL REFUSED: cannot read origin to check {branch}: {r.stderr.strip()[-200:]}")
    return (r.stdout.split() or [None])[0]


def home_marker_ok(root, hm: Path) -> bool:
    """The home marker is accepted only when this run was re-armed (guard just accepted a listed sha) and the home marker is the one written by that aborted attempt (same utc as the marker file at that sha)."""
    rs = LAST["rearm"]
    if rs is None:
        return False
    old = _git(root, "show", f"{rs}:pipeline/r19/unseal/verdict.json", check=False).stdout
    try:
        return json.loads(Path(hm).read_text())["utc"] == json.loads(old)["utc"]
    except Exception:
        return False


def remote_marker_exists(kind: str, root) -> bool:
    r = _git(root, "ls-remote", "--heads", "origin", branch_of(kind), check=False)
    if r.returncode != 0:
        raise SystemExit(f"UNSEAL REFUSED: cannot read origin to check {branch_of(kind)}: {r.stderr.strip()[-200:]}")
    return bool(r.stdout.strip())


def guard(kind: str, root, out_dir, command: str = "") -> Path:
    root = Path(root)
    line = unblocked_line(root)
    if line is None:
        raise SystemExit("UNSEAL REFUSED: no DECISIONS header 'R19 verdict unblocked' on origin/main (the coordinator writes it after both runs are complete)")
    ex = existing_outputs(kind, root, out_dir)
    if ex:
        raise SystemExit(f"UNSEAL REFUSED: {kind} output already exists (single look): {ex[:3]}")
    LAST["rearm"] = None; branch = branch_of(kind); tip = remote_tip(root, branch)
    if tip:
        listed = [x for x in rearmed_shas(root) if kind == "verdict" and tip.startswith(x)]
        if not listed:
            raise SystemExit(f"UNSEAL REFUSED: origin already has {branch_of(kind)} (the unseal was started before: single look)")
        if remote_tip(root, branch_of(kind, "-2")):
            raise SystemExit(f"UNSEAL REFUSED: origin already has {branch_of(kind, '-2')} (the one documented re-arm of {tip[:8]} is used)")
        branch = branch_of(kind, "-2"); LAST["rearm"] = tip
    marker = root / "pipeline" / "r19" / "unseal" / f"{kind}.json"
    marker.parent.mkdir(parents=True, exist_ok=True)
    marker.write_text(json.dumps({"kind": kind, "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "command": command, "unblocked_line": line,
                                  "head": _git(root, "rev-parse", "HEAD").stdout.strip(), "rearm_of": LAST["rearm"]}, indent=1) + "\n")
    _git(root, "add", "-f", "--", str(marker))
    c = _git(root, "-c", "user.name=r19-unseal", "-c", "user.email=r19-unseal@localhost", "commit", "-q", "--only", "-m", f"R19 unseal started: {kind}", "--", str(marker), check=False)
    if c.returncode != 0:
        marker.unlink(missing_ok=True)
        raise SystemExit(f"UNSEAL REFUSED: cannot commit the marker: {c.stderr.strip()[-200:]}")
    p = _git(root, "push", "origin", f"HEAD:refs/heads/{branch}", check=False)
    if p.returncode != 0:
        raise SystemExit(f"UNSEAL REFUSED: marker push to origin {branch} failed (no unseal without a recorded marker): {p.stderr.strip()[-200:]}")
    return marker
