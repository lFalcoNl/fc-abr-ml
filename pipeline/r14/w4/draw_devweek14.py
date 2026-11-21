#!/usr/bin/env python3
"""R14 dev week (DECISIONS 2026-11-04 02:40Z): draw ONE never-read Puffer week for the dev-holdout + confirm set +
stage B, before the final test week, which is drawn later by draw14.py from the months that remain.

    python pipeline/r14/w4/draw_devweek14.py run        # once; commits and pushes twice
    DEVWEEK14_NO_PUSH=1 DRAW14_FAKE_COMPLETE=2023-04,2024-09 python ... run     # tests only (no push, no network)

Order (each step refuses on any failure):
  1. refuse unless: HEAD is a branch, the tree is clean, git remote origin is https://github.com/lFalcoNl/fc-abr-ml(.git),
     HEAD == origin/<branch> (unless DEVWEEK14_NO_PUSH), and no dev-week seed or draw exists yet;
  2. seed = secrets.randbits(31) (OS randomness) -> devweek/devweek_seed14.json + a LEDGER line "devweek seed";
     commit; push;
  3. only then: the never-read months (complement of draw14.EXCLUDED in 2022-2024) shuffled with random.Random(seed);
     the week = days 1-7 of the first month in that order whose days 1-7 all have non-empty video_sent and video_acked
     files (HTTP HEAD, file metadata only, 404 = missing, other errors refuse; no trace data of any week is read). Every never-read
     month has the same chance of coming first, so the choice is uniform over the complete never-read months;
  4. devweek/draw_devweek14.json + a LEDGER line "devweek draw" + the month added to draw14.EXCLUDED (and draw14.py's
     sha256 in HASHES14.json), all in ONE commit; push.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import random
import re
import secrets
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True        # no __pycache__ in the tree (the tree must stay clean)
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE))
import draw14  # noqa: E402

OUT = HERE / "devweek"
SEED_FILE = OUT / "devweek_seed14.json"
DRAW_FILE = OUT / "draw_devweek14.json"
LEDGER = REPO / "pipeline" / "LEDGER.jsonl"
DRAW14 = HERE / "draw14.py"
HASHES = HERE / "HASHES14.json"
ORIGINS = ("https://github.com/lFalcoNl/fc-abr-ml.git", "https://github.com/lFalcoNl/fc-abr-ml")
SESSION = os.environ.get("DEVWEEK14_SESSION", "W4b session_01DiwyE4JpWX4LZe41YxgdmS")
TRAILER = ("\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
           "Claude-Session: https://claude.ai/code/session_01DiwyE4JpWX4LZe41YxgdmS")


def _git(*a: str, check: bool = True) -> str:
    return subprocess.run(["git", "-C", str(REPO), *a], check=check, capture_output=True, text=True).stdout.strip()


def _utc() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def refuse(msg: str) -> None:
    raise SystemExit(f"draw_devweek14: REFUSE: {msg}")


def branch() -> str:
    b = _git("rev-parse", "--abbrev-ref", "HEAD")
    if b == "HEAD":
        refuse("detached HEAD")
    return b


def preflight() -> str:
    b = branch()
    url = _git("remote", "get-url", "origin", check=False)
    if url not in ORIGINS:
        refuse(f"git remote origin is {url!r}, not {ORIGINS[0]}")
    if _git("status", "--porcelain"):
        refuse("working tree dirty")
    if not os.environ.get("DEVWEEK14_NO_PUSH"):
        _git("fetch", "-q", "origin", b)
        if _git("rev-parse", "HEAD") != _git("rev-parse", f"origin/{b}"):
            refuse(f"HEAD is not origin/{b}")
    for p in (SEED_FILE, DRAW_FILE):
        if p.exists():
            refuse(f"{p.relative_to(REPO)} exists: the dev week is drawn once")
    if not LEDGER.is_file():
        refuse("pipeline/LEDGER.jsonl missing")
    return b


def push(b: str) -> None:
    if os.environ.get("DEVWEEK14_NO_PUSH"):
        return
    d = 2
    for _ in range(5):
        if subprocess.run(["git", "-C", str(REPO), "push", "-u", "origin", b]).returncode == 0:
            return
        time.sleep(d)
        d *= 2
    refuse("push failed (the commit is local; push it before going on)")


def ledger(rec: dict) -> None:
    with LEDGER.open("a") as fh:
        fh.write(json.dumps(rec) + "\n")


def add_excluded(month: str, reason: str) -> None:
    """Insert `"month": reason,` into draw14.EXCLUDED in sorted position (source edit, checked by re-import)."""
    src = DRAW14.read_text()
    start = src.index("EXCLUDED = {\n") + len("EXCLUDED = {\n")
    end = src.index("\n}\n", start)
    lines = src[start:end].split("\n")
    keys = [re.match(r'\s*"(\d{4}-\d{2})"', ln).group(1) for ln in lines]
    if month in keys:
        refuse(f"{month} already excluded")
    pos = sum(k < month for k in keys)
    lines.insert(pos, f'    "{month}": {json.dumps(reason)},')
    DRAW14.write_text(src[:start] + "\n".join(lines) + src[end:])
    if HASHES.is_file():
        h = json.loads(HASHES.read_text())
        h["draw14.py"] = hashlib.sha256(DRAW14.read_bytes()).hexdigest()
        HASHES.write_text(json.dumps(h, indent=1) + "\n")
    r = subprocess.run([sys.executable, "-B", "-c", f"import sys; sys.path.insert(0, {str(HERE)!r}); import draw14; "
                        f"assert {month!r} in draw14.EXCLUDED and {month!r} not in draw14.never_read()"])
    if r.returncode:
        refuse("draw14.py edit did not take effect")


def _size_strict(day: str, kind: str) -> int:
    """Stored size of one file (HTTP HEAD, metadata only). 404 = missing (0); any other error is retried and then
    refuses, so a network fault never passes for an incomplete month."""
    import urllib.error
    import urllib.request
    url = f"{draw14.BUCKET}/{day}/{kind}_{day}.csv"
    last = None
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=60) as r:
                return int(r.headers.get("x-goog-stored-content-length") or r.headers.get("Content-Length") or 0)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 0
            last = e
        except Exception as e:                                  # noqa: BLE001
            last = e
        time.sleep(2 ** (k + 1))
    refuse(f"HEAD {url} failed: {last!r} (network; nothing was drawn, the seed commit stands)")
    return 0


def complete(month: str) -> bool:
    if os.environ.get("DRAW14_FAKE_COMPLETE") is not None:
        return draw14.complete(month)
    first = dt.date.fromisoformat(f"{month}-01")
    for d in range(7):
        a, b = first + dt.timedelta(days=d), first + dt.timedelta(days=d + 1)
        day = f"{a.isoformat()}T11_{b.isoformat()}T11"
        if not all(_size_strict(day, k) > 0 for k in ("video_sent", "video_acked")):
            return False
    return True


def run() -> dict:
    b = preflight()
    # 2. seed first, committed and pushed before anything is drawn
    seed = secrets.randbits(31)
    OUT.mkdir(parents=True, exist_ok=True)
    srec = {"seed": seed, "utc": _utc(), "head_before": _git("rev-parse", "HEAD"),
            "never_read_at_seed": draw14.never_read(),
            "rule": "random.Random(seed).shuffle(never_read); first month whose days 1-7 are complete (metadata only)"}
    SEED_FILE.write_text(json.dumps(srec, indent=1) + "\n")
    ledger({"event": "devweek seed", "prereg": "R14 stage 0 (development)", "utc": srec["utc"], "session": SESSION,
            "decision": "DECISIONS 2026-11-04 02:40Z", "seed": seed, "file": str(SEED_FILE.relative_to(REPO)),
            "never_read": srec["never_read_at_seed"], "rule": srec["rule"]})
    _git("add", str(SEED_FILE), str(LEDGER))
    _git("commit", "-q", "-m", "R14 devweek seed: committed before the dev week is drawn" + TRAILER)
    push(b)
    seed_commit = _git("rev-parse", "HEAD")
    # 3. draw
    order = list(srec["never_read_at_seed"])
    random.Random(seed).shuffle(order)
    skipped = []
    for m in order:
        if complete(m):
            break
        skipped.append(m)
    else:
        refuse("no complete never-read month")
    rec = {"seed": seed, "seed_commit": seed_commit, "order": order, "skipped_incomplete": skipped,
           "devweek14": f"{m}-01", "week_days": f"{m}-01..{m}-07",
           "use": "R14 dev-holdout (50/50 slow/normal) + confirm set + stage B; burned for registered looks",
           "utc": _utc()}
    # 4. one commit: the draw, the LEDGER line and the exclusion
    DRAW_FILE.write_text(json.dumps(rec, indent=1) + "\n")
    add_excluded(m, "devweek14 (draw_devweek14.json; R14 dev-holdout + confirm + stage B; BURNED for registered looks)")
    ledger({"event": "devweek draw", "prereg": "R14 stage 0 (development)", "utc": rec["utc"], "session": SESSION,
            "decision": "DECISIONS 2026-11-04 02:40Z", "seed": seed, "seed_commit": seed_commit,
            "week": rec["devweek14"], "skipped_incomplete": skipped, "file": str(DRAW_FILE.relative_to(REPO)),
            "excluded_added": m, "never_read_left": len(draw14.never_read()) - 1})
    _git("add", str(DRAW_FILE), str(LEDGER), str(DRAW14), *([str(HASHES)] if HASHES.is_file() else []))
    _git("commit", "-q", "-m", f"R14 devweek draw: {rec['devweek14']} (dev-holdout/confirm/stage-B week), added to "
         "EXCLUDED" + TRAILER)
    push(b)
    print(json.dumps({"devweek14": rec["devweek14"], "seed": seed, "seed_commit": seed_commit,
                      "skipped_incomplete": skipped, "commit": _git("rev-parse", "HEAD")}))
    return rec


if __name__ == "__main__":
    if sys.argv[1:] != ["run"]:
        raise SystemExit(__doc__)
    run()
