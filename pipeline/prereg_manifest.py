#!/usr/bin/env python3
"""Local integrity manifest of pre-registration files as they stand at one git commit.

Purely local: it runs read-only git commands (rev-parse, cat-file, show, log) against a repository on this machine and
writes one JSON file. It never touches the network, never writes to the repository's history, and never publishes
anything. The owner takes the manifest (or its sha256) to a third party for an independent timestamp (TIMESTAMPS.md).

    python3 pipeline/prereg_manifest.py write <commit> [options] <path> [<path> ...]
        --repo DIR      repository (default: the repository that holds this script; a worktree is fine, it shares
                        the main checkout's objects)
        --out DIR       output directory (default: <repo>/pipeline/p13/timestamps)
        --name MODE     file name <commit>.json with MODE = short (first 7 hex digits, default) or full (40 digits)
        --what TEXT     one sentence on what the commit registers (stored verbatim)
        --tag NAME      the annotated tag the owner is expected to create for this commit (stored, not created)
        --github URL    the public location of the repository (stored verbatim; default lFalcoNl/fc-abr-ml)
        --note P=TEXT   a note attached to path P (repeatable)
        --strict        exit 2 if a path does not exist at the commit (default: record it under absent_at_commit)
    python3 pipeline/prereg_manifest.py verify <manifest.json> [--repo DIR]
        recompute every hash from the repository and compare with the manifest; exit 1 on any difference
    python3 pipeline/prereg_manifest.py recipe <manifest.json>
        print the shell recipe a reviewer follows without this script

Hashing: sha256 of the exact blob bytes (`git cat-file blob <commit>:<path>`), which are the bytes
`git -C <repo> show <commit>:<path>` prints for these text files (no textconv or smudge filter is configured for them;
`verify` checks both commands agree). The git blob id (sha1) is recorded as well so a reviewer can cross-check with
`git rev-parse <commit>:<path>`. A commit id covers its whole tree and history; the per-file hashes let a reviewer
check one document without cloning everything.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import subprocess
import sys
from pathlib import Path

SCHEMA = "fc-abr prereg_manifest v1"
DEFAULT_GITHUB = "https://github.com/lFalcoNl/fc-abr-ml (branch main)"
HERE = Path(__file__).resolve()


def git(repo: Path, *args: str, binary: bool = False) -> bytes | str:
    """Run a read-only git command; raise with git's message on failure."""
    proc = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, check=False)
    if proc.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} failed in {repo}: {proc.stderr.decode(errors='replace').strip()}")
    return proc.stdout if binary else proc.stdout.decode("utf-8", errors="replace")


def default_repo() -> Path:
    try:
        return Path(git(HERE.parent, "rev-parse", "--show-toplevel").strip())
    except SystemExit:
        return HERE.parent.parent


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def commit_metadata(repo: Path, commit: str) -> dict:
    full = git(repo, "rev-parse", "--verify", "--quiet", f"{commit}^{{commit}}").strip()
    fmt = "%H%x00%T%x00%P%x00%an%x00%ae%x00%aI%x00%cn%x00%ce%x00%cI%x00%s"
    fields = git(repo, "show", "-s", f"--format={fmt}", full).rstrip("\n").split("\x00")
    raw = git(repo, "cat-file", "-p", full)
    header = raw.split("\n\n", 1)[0]
    signed = any(line.startswith("gpgsig") for line in header.splitlines())
    return {
        "commit": fields[0],
        "commit_abbrev": fields[0][:7],
        "tree": fields[1],
        "parents": fields[2].split() if fields[2] else [],
        "author": {"name": fields[3], "email": fields[4], "date": fields[5]},
        "committer": {"name": fields[6], "email": fields[7], "date": fields[8]},
        "subject": fields[9],
        "signature_in_commit_object": signed,
        "dates_note": "author and committer dates are written by the committing machine and are not evidence of "
                      "time on their own; the external records listed in TIMESTAMPS.md are",
    }


def blob_exists(repo: Path, commit: str, path: str) -> bool:
    proc = subprocess.run(["git", "-C", str(repo), "cat-file", "-e", f"{commit}:{path}"], capture_output=True)
    return proc.returncode == 0


def file_entry(repo: Path, commit: str, path: str) -> dict:
    kind = git(repo, "cat-file", "-t", f"{commit}:{path}").strip()
    if kind != "blob":
        raise SystemExit(f"{commit}:{path} is a {kind}, not a file")
    blob = git(repo, "rev-parse", f"{commit}:{path}").strip()
    data = git(repo, "cat-file", "blob", f"{commit}:{path}", binary=True)
    return {"path": path, "git_blob_sha1": blob, "bytes": len(data), "sha256": sha256(data)}


def recipe_lines(manifest: dict, repo_hint: str = "<repo>") -> list[str]:
    c = manifest["commit"]
    lines = [
        f"# Verification recipe for commit {c}",
        f"# 1. the commit exists and its tree is the recorded one",
        f"git -C {repo_hint} cat-file -t {c}            # prints: commit",
        f"git -C {repo_hint} rev-parse {c}^{{tree}}       # must print {manifest['tree']}",
        f"git -C {repo_hint} show -s --format='%aI %cI %s' {c}",
        f"# 2. each file at that commit hashes to the recorded sha256",
    ]
    for f in manifest["files"]:
        lines.append(f"git -C {repo_hint} show {c}:{f['path']} | sha256sum   # {f['sha256']}")
    if manifest.get("absent_at_commit"):
        lines.append("# 3. paths recorded as absent at the commit (expected to fail):")
        for a in manifest["absent_at_commit"]:
            lines.append(f"git -C {repo_hint} cat-file -e {c}:{a['path']} || echo absent   # {a['path']}")
    lines += [
        "# 4. the manifest file itself: its sha256 is the value carried into the external record",
        f"sha256sum pipeline/p13/timestamps/{manifest['commit_abbrev']}.json",
        "# or let the script do 1-3:",
        f"python3 pipeline/prereg_manifest.py verify pipeline/p13/timestamps/{manifest['commit_abbrev']}.json",
    ]
    return lines


def cmd_write(args: argparse.Namespace) -> int:
    repo = Path(args.repo).resolve() if args.repo else default_repo()
    meta = commit_metadata(repo, args.commit)
    notes = {}
    for item in args.note or []:
        if "=" not in item:
            raise SystemExit(f"--note expects PATH=TEXT, got {item!r}")
        p, text = item.split("=", 1)
        notes[p] = text
    files, absent = [], []
    for path in args.paths:
        if blob_exists(repo, meta["commit"], path):
            entry = file_entry(repo, meta["commit"], path)
            if path in notes:
                entry["note"] = notes[path]
            files.append(entry)
        elif args.strict:
            raise SystemExit(f"{path} does not exist at {meta['commit']} (--strict)")
        else:
            absent.append({"path": path, "note": notes.get(path, "requested path does not exist at this commit")})
    manifest = {
        "schema": SCHEMA,
        "generated_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "generator": {
            "script": "pipeline/prereg_manifest.py",
            "script_sha256": sha256(HERE.read_bytes()),
            "git_version": git(repo, "version").strip(),
            "local_only": "no network access, no repository writes; the owner publishes",
        },
        "repository": args.github,
        "what": args.what or "",
        "suggested_tag": args.tag or "",
        **meta,
        "files": files,
        "absent_at_commit": absent,
    }
    manifest["verify"] = recipe_lines(manifest)
    out_dir = Path(args.out).resolve() if args.out else repo / "pipeline" / "p13" / "timestamps"
    out_dir.mkdir(parents=True, exist_ok=True)
    name = meta["commit"] if args.name == "full" else meta["commit_abbrev"]
    out = out_dir / f"{name}.json"
    text = json.dumps(manifest, indent=1, ensure_ascii=False) + "\n"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out} ({len(files)} files hashed, {len(absent)} absent); manifest sha256 {sha256(text.encode())}")
    print("\n".join(recipe_lines(manifest, repo_hint=str(repo))))
    return 0


def load(path: str) -> dict:
    manifest = json.loads(Path(path).read_text(encoding="utf-8"))
    if manifest.get("schema") != SCHEMA:
        raise SystemExit(f"{path}: unknown schema {manifest.get('schema')!r}")
    return manifest


def cmd_verify(args: argparse.Namespace) -> int:
    repo = Path(args.repo).resolve() if args.repo else default_repo()
    manifest = load(args.manifest)
    c = manifest["commit"]
    bad = 0
    try:
        tree = git(repo, "rev-parse", f"{c}^{{tree}}").strip()
    except SystemExit as exc:
        print(f"MISSING commit {c}: {exc}")
        return 1
    ok = tree == manifest["tree"]
    bad += not ok
    print(f"{'OK      ' if ok else 'MISMATCH'} tree {tree}")
    for f in manifest["files"]:
        spec = f"{c}:{f['path']}"
        if not blob_exists(repo, c, f["path"]):
            print(f"MISSING  {spec}")
            bad += 1
            continue
        data = git(repo, "cat-file", "blob", spec, binary=True)
        shown = git(repo, "show", spec, binary=True)
        h = sha256(data)
        ok = h == f["sha256"] and sha256(shown) == h and len(data) == f["bytes"]
        bad += not ok
        print(f"{'OK      ' if ok else 'MISMATCH'} {f['path']} sha256 {h}"
              + ("" if sha256(shown) == h else "  (git show and git cat-file blob differ: a filter is configured)"))
    for a in manifest.get("absent_at_commit", []):
        present = blob_exists(repo, c, a["path"])
        bad += present
        print(f"{'OK      ' if not present else 'MISMATCH'} absent {a['path']}" + ("  (now present)" if present else ""))
    print("RESULT", "OK" if not bad else f"{bad} difference(s)")
    return 1 if bad else 0


def cmd_recipe(args: argparse.Namespace) -> int:
    print("\n".join(recipe_lines(load(args.manifest))))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("write", help="hash files at a commit and write <out>/<commit>.json")
    w.add_argument("commit")
    w.add_argument("paths", nargs="+", metavar="path")
    w.add_argument("--repo")
    w.add_argument("--out")
    w.add_argument("--name", choices=("short", "full"), default="short")
    w.add_argument("--what")
    w.add_argument("--tag")
    w.add_argument("--github", default=DEFAULT_GITHUB)
    w.add_argument("--note", action="append")
    w.add_argument("--strict", action="store_true")
    w.set_defaults(func=cmd_write)
    v = sub.add_parser("verify", help="recompute a manifest's hashes from the repository")
    v.add_argument("manifest")
    v.add_argument("--repo")
    v.set_defaults(func=cmd_verify)
    r = sub.add_parser("recipe", help="print the reviewer's shell recipe for a manifest")
    r.add_argument("manifest")
    r.set_defaults(func=cmd_recipe)
    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
