"""R20 unseal control: the single look of prereg V4.1 section 11 (and audit item C2, section 12), called by realdash14/r20_verdict.py --mode unseal.
Port of pipeline/r19/r19_unseal.py guard() (R19 M5), one marker per run so the browser and the simulator verdicts never block each other.

`guard(run, root, out_dir, command)` (run = "browser" | "simulator") is called BEFORE any outcome value is read or computed.  It refuses unless ALL hold:
  1. origin/main DECISIONS.md has a header line "## ... R20 <run> verdict unblocked ..." (e.g. "## 2026-12-01 10:00 (UTC+1) R20 browser verdict unblocked"),
     written by the coordinator after the run is complete (R19 wording pattern: "## <time> R19 verdict unblocked");
  2. no output of this run exists in `out_dir`, anywhere under pipeline/r20, or as the home marker:
     r20_verdict_<run>.json / R20_UNSEAL_ONCE_MARKER_<run>.json (and ~/.r20_unsealed_<run>, or $R20_HOME_MARKER_DIR/.r20_unsealed_<run>);
  3. the branch claude/r20-unsealed-<run> does NOT exist on origin (no re-arm: a second unseal of the same run is refused for good);
  4. origin is the project remote.
Then it writes the marker pipeline/r20/unseal/R20_UNSEAL_ONCE_MARKER_<run>.json, COMMITS only that file and PUSHES the commit to origin
claude/r20-unsealed-<run> (a plain push, never forced).  If the push fails the unseal is refused.  Only after the push it writes the same marker to
`out_dir` and to the home marker.  Every earlier, aborted or test marker it can see (any origin branch claude/r20-unsealed-*, any commit touching
pipeline/r20/unseal/) is listed with its sha in the returned record, which r20_verdict.py copies into its output (audit C2).
Nothing here reads a row or an outcome.

Testing: `git` is injectable (a callable (root, *args, check=True) -> CompletedProcess-like with returncode/stdout/stderr), and dry_run=True
(or R20_UNSEAL_DRY_RUN=1) runs checks 1-4 and then refuses with "dry run" BEFORE anything is written, committed or pushed."""
import json
import os
import re
import subprocess
import time
from pathlib import Path

RUNS = ("browser", "simulator")
SKIP = {".git", "node_modules", "__pycache__"}
SEARCH = ("pipeline/r20",)                                   # plus the --out dir (checked separately)
PROJECT_REMOTE_RE = r"(^|[/:])lfalconl/fc-abr-ml(\.git)?/?$"
MARKER_DIR = "pipeline/r20/unseal"


def marker_name(run: str) -> str:
    return f"R20_UNSEAL_ONCE_MARKER_{run}.json"


def verdict_name(run: str) -> str:
    return f"r20_verdict_{run}.json"


def branch_of(run: str) -> str:
    return f"claude/r20-unsealed-{run}"


def unblock_phrase(run: str) -> str:
    return f"R20 {run} verdict unblocked"


def home_marker(run: str) -> Path:
    return Path(os.environ.get("R20_HOME_MARKER_DIR") or Path.home()) / f".r20_unsealed_{run}"


def _git(root, *a, check=True):
    return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True, check=check)


def unblocked_line(root, run, git=_git):
    """The first DECISIONS header ('## ...') on origin/main containing 'R20 <run> verdict unblocked', else None."""
    git(root, "fetch", "-q", "origin", "main", check=False)
    txt = git(root, "show", "origin/main:DECISIONS.md", check=False).stdout or ""
    return next((ln for ln in txt.splitlines() if ln.startswith("## ") and unblock_phrase(run) in ln), None)


def existing_outputs(run, root, out_dir) -> list:
    names = {marker_name(run), verdict_name(run)}
    found = [str(Path(out_dir) / n) for n in names if (Path(out_dir) / n).exists()]
    for sub in SEARCH:
        for dp, dns, fns in os.walk(Path(root) / sub):
            dns[:] = [d for d in dns if d not in SKIP]
            found += [str(Path(dp) / n) for n in fns if n in names]
    if home_marker(run).exists():
        found.append(str(home_marker(run)))
    return sorted(set(found))


def remote_tip(root, branch, git=_git):
    r = git(root, "ls-remote", "--heads", "origin", branch, check=False)
    if r.returncode != 0:
        raise SystemExit(f"UNSEAL REFUSED: cannot read origin to check {branch}: {(r.stderr or '').strip()[-200:]}")
    return ((r.stdout or "").split() or [None])[0]


def earlier_markers(root, git=_git) -> list:
    """Every unseal marker visible: origin branches claude/r20-unsealed-* (both runs) and commits touching pipeline/r20/unseal/ (audit C2)."""
    out = []
    r = git(root, "ls-remote", "--heads", "origin", "refs/heads/claude/r20-unsealed-*", check=False)
    for ln in (r.stdout or "").splitlines():
        p = ln.split()
        if len(p) == 2:
            out.append({"where": "origin branch", "ref": p[1].replace("refs/heads/", ""), "sha": p[0]})
    r = git(root, "log", "--all", "--format=%H %s", "--", MARKER_DIR, check=False)
    for ln in (r.stdout or "").splitlines():
        sha, _, subj = ln.partition(" ")
        if sha:
            out.append({"where": "commit", "ref": subj, "sha": sha})
    return out


def project_remote_ok(root, git=_git) -> bool:
    """origin must be the project remote. R20_PROJECT_REMOTE_RE overrides the pattern (tests with a local origin only)."""
    url = (git(root, "remote", "get-url", "origin", check=False).stdout or "").strip()
    return bool(re.search(os.environ.get("R20_PROJECT_REMOTE_RE") or PROJECT_REMOTE_RE, url, re.I))


def guard(run, root, out_dir, command="", *, git=_git, dry_run=False) -> dict:
    if run not in RUNS:
        raise SystemExit(f"UNSEAL REFUSED: run {run!r} not in {RUNS}")
    root, out_dir = Path(root), Path(out_dir)
    line = unblocked_line(root, run, git)
    if line is None:
        raise SystemExit(f"UNSEAL REFUSED: no DECISIONS header '## ... {unblock_phrase(run)} ...' on origin/main (the coordinator writes it after the run is complete)")
    ex = existing_outputs(run, root, out_dir)
    if ex:
        raise SystemExit(f"UNSEAL REFUSED: {run} verdict output or marker already exists (single look): {ex[:3]}")
    branch = branch_of(run)
    tip = remote_tip(root, branch, git)
    if tip:
        raise SystemExit(f"UNSEAL REFUSED: origin already has {branch} at {tip[:12]} (the {run} unseal was started before: single look)")
    if not project_remote_ok(root, git):
        raise SystemExit("UNSEAL REFUSED: origin is not the project remote (no marker written, nothing pushed)")
    earlier = earlier_markers(root, git)
    if dry_run or os.environ.get("R20_UNSEAL_DRY_RUN") == "1":
        raise SystemExit(f"UNSEAL REFUSED: dry run (guard checks passed for {branch}; earlier markers {len(earlier)}; no marker written, nothing pushed, not proceeding)")
    rec = {"run": run, "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "command": command, "unblocked_line": line,
           "head": (git(root, "rev-parse", "HEAD", check=False).stdout or "").strip(), "branch": branch, "earlier_markers": earlier}
    marker = root / MARKER_DIR / marker_name(run)
    marker.parent.mkdir(parents=True, exist_ok=True)
    marker.write_text(json.dumps(rec, indent=1) + "\n")
    git(root, "add", "-f", "--", str(marker), check=False)
    c = git(root, "-c", "user.name=r20-unseal", "-c", "user.email=r20-unseal@localhost", "-c", "commit.gpgsign=false",
            "commit", "-q", "--only", "-m", f"R20 unseal started: {run}", "--", str(marker), check=False)
    if c.returncode != 0:
        marker.unlink(missing_ok=True)
        raise SystemExit(f"UNSEAL REFUSED: cannot commit the marker: {(c.stderr or '').strip()[-200:]}")
    sha = (git(root, "rev-parse", "HEAD", check=False).stdout or "").strip()
    p = git(root, "push", "origin", f"HEAD:refs/heads/{branch}", check=False)
    if p.returncode != 0:
        raise SystemExit(f"UNSEAL REFUSED: marker push to origin {branch} failed (no unseal without a recorded marker): {(p.stderr or '').strip()[-200:]}")
    rec.update(marker_commit=sha, committed_marker=str(marker))
    om, hm = out_dir / marker_name(run), home_marker(run)
    for m in (om, hm):
        m.parent.mkdir(parents=True, exist_ok=True)
        m.write_text(json.dumps(rec, indent=1) + "\n")
    rec.update(out_marker=str(om), home_marker=str(hm))
    return rec
