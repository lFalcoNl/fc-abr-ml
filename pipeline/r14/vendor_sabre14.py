#!/usr/bin/env python3
"""R14: vendoring of Sabre (UMass-LIDS/sabre), the BOLA authors' ABR simulator, UNMODIFIED, at a pinned commit.

    python pipeline/r14/vendor_sabre14.py fetch     # download every file from raw.githubusercontent.com at the pin, write
                                                    # third_party/sabre@<commit>/..., and (re)write third_party/manifest_sabre14.json
    python pipeline/r14/vendor_sabre14.py verify    # recompute sha256 of every vendored file; fail on missing / extra / changed
    python pipeline/r14/vendor_sabre14.py verify --online   # also re-download and compare bytes

Own manifest (the other T2 agent owns third_party/manifest14.json / vendor14.py). Nothing is edited after download.
Sabre's code is only read by sabre14.py (exec'd into a private module; no bytecode is written under third_party/).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
TP = REPO / "third_party"
MANIFEST = TP / "manifest_sabre14.json"
UPSTREAM = "UMass-LIDS/sabre"
COMMIT = "09b03bb0f4f90660a2504a6b2fb48d2f06333706"        # master HEAD at 2026-11-03 (git ls-remote)
FILES = ["src/sabre.py", "LICENSE", "README.md"]
RAW = "https://raw.githubusercontent.com/{repo}/{commit}/{path}"
DIR = TP / f"sabre@{COMMIT}"


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def get(url: str, tries: int = 4) -> bytes:
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return r.read()
        except Exception:                                   # noqa: BLE001
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))
    raise RuntimeError("unreachable")


def cmd_fetch(_: argparse.Namespace) -> None:
    files = []
    for p in FILES:
        url = RAW.format(repo=UPSTREAM, commit=COMMIT, path=p)
        b = get(url)
        dst = DIR / p
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(b)
        files.append({"path": p, "raw_url": url, "sha256": sha256(b), "bytes": len(b)})
        print(f"{p}  {len(b)} bytes  {sha256(b)}")
    m = {"purpose": "Sabre (BOLA / BOLA-E authors' simulator) as the released-code BOLA comparator, unmodified",
         "repo": UPSTREAM, "url": f"https://github.com/{UPSTREAM}", "commit": COMMIT, "dir": f"third_party/sabre@{COMMIT}",
         "licence": "BSD-2-Clause (LICENSE)", "files": files}
    MANIFEST.write_text(json.dumps(m, indent=1) + "\n")


def verify(online: bool = False, root: Path | None = None, manifest: Path | None = None) -> list[str]:
    """Problems found (empty list: every vendored byte equals the manifest). ``root``/``manifest`` for the self-test."""
    root = root or TP
    m = json.loads((manifest or MANIFEST).read_text())
    base = root / f"sabre@{m['commit']}"
    probs: list[str] = []
    want = {f["path"]: f for f in m["files"]}
    for p, f in want.items():
        fp = base / p
        if not fp.is_file():
            probs.append(f"missing {fp}")
            continue
        b = fp.read_bytes()
        if sha256(b) != f["sha256"]:
            probs.append(f"changed {p}: sha256 {sha256(b)} != manifest {f['sha256']}")
        if online:
            up = get(f["raw_url"])
            if up != b:
                probs.append(f"differs from upstream {f['raw_url']}")
    if base.is_dir():
        have = {str(x.relative_to(base)) for x in base.rglob("*") if x.is_file()}
        for x in sorted(have - set(want)):
            probs.append(f"extra file {base / x}")
    if m["repo"] != UPSTREAM or m["commit"] != COMMIT:
        probs.append(f"manifest pin {m['repo']}@{m['commit']} != script pin {UPSTREAM}@{COMMIT}")
    return probs


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("fetch").set_defaults(fn=cmd_fetch)
    v = sp.add_parser("verify")
    v.add_argument("--online", action="store_true")

    def run_verify(a: argparse.Namespace) -> None:
        probs = verify(a.online)
        print("\n".join(probs) if probs else "OK")
        sys.exit(1 if probs else 0)
    v.set_defaults(fn=run_verify)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
