#!/usr/bin/env python3
"""R14: vendoring of the comparators' ORIGINAL released source code (owner rule, DECISIONS 2026-11-03 16:35Z/16:40Z/20:15Z).

    python pipeline/r14/vendor14.py init      # build third_party/manifest14.json from pipeline/r14f/comparator_defaults14.draft.json
    python pipeline/r14/vendor14.py fetch     # download every manifest entry from its upstream, check, write under third_party/
    python pipeline/r14/vendor14.py verify    # recompute sha256 of every vendored file; fail on missing / extra / changed
    python pipeline/r14/vendor14.py verify --online   # also re-download from upstream and compare bytes

Sources (all the official upstreams, pinned):
  git   raw.githubusercontent.com/<repo>/<commit>/<path>   ->  third_party/<repo>@<commit>/<path>
  npm   registry.npmjs.org tarball, checked against the registry's dist.integrity (sha512)
                                                           ->  third_party/npm/<package>@<version>/<file>.tgz
  gcs   storage.googleapis.com/puffer-models/<object> (Puffer's released TTP models), the tarball and its members
                                                           ->  third_party/puffer-models/<object> and <object minus .tar.gz>/<member>
Nothing is ever edited after download: ``verify`` compares every byte (sha256) with the manifest, and
``pipeline/r14/test_vendor14.py`` runs it as a test. Downloaded data are written, never executed or imported here.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import io
import json
import sys
import tarfile
import time
import urllib.request
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
TP = REPO / "third_party"
MANIFEST = TP / "manifest14.json"
DRAFT = REPO / "pipeline" / "r14f" / "comparator_defaults14.draft.json"
GCS = "https://storage.googleapis.com/puffer-models/"
RAW = "https://raw.githubusercontent.com/{repo}/{commit}/{path}"
# Directories under third_party/ that this manifest owns entirely (an unlisted file there is an "extra" file).
# third_party/puffer_shim/ is OUR adapter code (I/O only) and is not vendored upstream content.

# Puffer headers/sources the ABR files include that live outside src/abr (design_default_pool.md section 2.1 and the
# draft's vendor note): media_formats.{hh,cc}, yaml.hh, filesystem.hh at the same commit. json.hpp is nlohmann/json
# (a Puffer git submodule, third_party/json.upstream), taken from apt nlohmann-json3-dev; channel.hh / ws_client.hh
# are vendored for reference only and replaced at build time by I/O-only stand-in headers (owner Q12 default).
PUFFER_EXTRA = ["src/util/media_formats.hh", "src/util/media_formats.cc", "src/util/yaml.hh", "src/util/filesystem.hh",
                "src/media-server/channel.hh", "src/net/socket.hh", "src/media-server/ws_media_server.cc"]


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def get(url: str, tries: int = 4) -> bytes:
    last: Exception | None = None
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "fc-abr-ml vendor14"}),
                                        timeout=120) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retried, then raised
            last = e
            time.sleep(1.5 * (i + 1))
    raise RuntimeError(f"download failed: {url}: {last}")


def git_local(repo: str, commit: str, path: str) -> Path:
    return TP / f"{repo}@{commit}" / path


def owned_dirs(m: dict[str, Any]) -> list[Path]:
    out = []
    for s in m["sources"]:
        if s["kind"] == "git":
            out.append(TP / f"{s['repo']}@{s['commit']}")
        elif s["kind"] == "npm":
            out.append((TP / s["local"]).parent)
        elif s["kind"] == "gcs":
            out.append((TP / s["local"]).parent)
    return sorted(set(out))


def expected_files(m: dict[str, Any]) -> dict[Path, str]:
    """local path -> sha256 for every vendored file (tarball members included)."""
    out: dict[Path, str] = {}
    for s in m["sources"]:
        if s["kind"] == "git":
            for f in s["files"]:
                out[git_local(s["repo"], s["commit"], f["path"])] = f["sha256"]
        else:
            out[TP / s["local"]] = s["sha256"]
            for f in s.get("members", []):
                out[TP / s["extract_to"] / f["path"]] = f["sha256"]
    return out


# ---------------------------------------------------------------------------------------------------------- init
def cmd_init(_: argparse.Namespace) -> None:
    d = json.loads(DRAFT.read_text())["vendor"]
    sources: list[dict[str, Any]] = []
    for repo, v in d.items():
        files = [{"path": f["path"], "raw_url": f["raw_url"], "sha256": f["sha256"], "bytes": f["bytes"]} for f in v["files"]]
        if repo == "StanfordSNR/puffer":
            for p in PUFFER_EXTRA:
                files.append({"path": p, "raw_url": RAW.format(repo=repo, commit=v["commit"], path=p), "sha256": None,
                              "bytes": None, "why": "included by the vendored ABR files / reference for the stand-in headers"})
        sources.append({"kind": "git", "repo": repo, "upstream": v["upstream"], "commit": v["commit"],
                        **({"tag": v["tag"]} if "tag" in v else {}), "files": files})
        if "npm" in v:
            n = v["npm"]
            pkg, ver = n["package"].rsplit("@", 1)
            sources.append({"kind": "npm", "package": pkg, "version": ver, "tarball": n["tarball"],
                            "integrity": n["integrity"], "shasum": n["shasum"],
                            "local": f"npm/{pkg}@{ver}/{n['tarball'].rsplit('/', 1)[1]}", "sha256": None, "bytes": None,
                            "note": "registry tarball, checked against dist.integrity; for the dash.js browser page and a later Node shim"})
        if "models" in v:
            o = v["models"]["proposed"]
            obj = o["object"]
            sources.append({"kind": "gcs", "url": GCS + obj, "object": obj, "local": f"puffer-models/{obj}",
                            "extract_to": f"puffer-models/{obj[:-len('.tar.gz')]}", "sha256": o["sha256"],
                            "bytes": o["bytes"], "members": None,
                            "note": "Puffer's released daily TTP (Fugu) model, owner Q3 default bbr-20220115-1"})
    m = {"schema": "manifest14 v1",
         "rule": "owner DECISIONS 2026-11-03 16:35Z/16:40Z/20:15Z: comparators are the authors' original released code, "
                 "unmodified, vendored from the official upstream at a pinned commit; this manifest lists URL, commit and "
                 "sha256 of every vendored file; pipeline/r14/test_vendor14.py fails on any difference",
         "draft": "pipeline/r14f/comparator_defaults14.draft.json (vendor section)",
         "created_utc": None, "sources": sources}
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(json.dumps(m, indent=1) + "\n")
    print(f"[init] {MANIFEST.relative_to(REPO)}: {sum(len(s.get('files', [])) for s in sources)} git files, "
          f"{sum(s['kind'] != 'git' for s in sources)} archives")


# --------------------------------------------------------------------------------------------------------- fetch
def _check(label: str, want: str | None, got: str, problems: list[str]) -> str:
    if want is not None and want != got:
        problems.append(f"{label}: sha256 {got} != manifest {want}")
    return got


def _safe_members(tf: tarfile.TarFile) -> list[tarfile.TarInfo]:
    out = []
    for mi in tf.getmembers():
        name = mi.name
        if name.startswith("/") or ".." in Path(name).parts:
            raise RuntimeError(f"unsafe tar member {name!r}")
        if mi.issym() or mi.islnk() or mi.isdev():
            raise RuntimeError(f"tar member {name!r} is a link/device")
        if mi.isfile():
            out.append(mi)
    return out


def cmd_fetch(_: argparse.Namespace) -> None:
    m = json.loads(MANIFEST.read_text())
    problems: list[str] = []
    for s in m["sources"]:
        if s["kind"] == "git":
            for f in s["files"]:
                url = RAW.format(repo=s["repo"], commit=s["commit"], path=f["path"])
                assert f["raw_url"] == url, f"raw_url mismatch for {f['path']}"
                b = get(url)
                f["sha256"] = _check(f"{s['repo']}:{f['path']}", f["sha256"], sha256(b), problems)
                if f["bytes"] is not None and f["bytes"] != len(b):
                    problems.append(f"{s['repo']}:{f['path']}: {len(b)} bytes != manifest {f['bytes']}")
                f["bytes"] = len(b)
                p = git_local(s["repo"], s["commit"], f["path"])
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(b)
                print(f"[fetch] {p.relative_to(REPO)} {len(b)} B {f['sha256'][:12]}")
        elif s["kind"] == "npm":
            meta = json.loads(get(f"https://registry.npmjs.org/{s['package']}/{s['version']}"))
            dist = meta["dist"]
            if dist["integrity"] != s["integrity"] or dist["tarball"] != s["tarball"]:
                problems.append(f"npm {s['package']}@{s['version']}: registry dist {dist['integrity']} / {dist['tarball']} "
                                f"!= manifest")
            b = get(s["tarball"])
            algo, want = s["integrity"].split("-", 1)
            got = base64.b64encode(hashlib.new(algo, b).digest()).decode()
            if got != want:
                problems.append(f"npm tarball {algo} {got} != dist.integrity {want}")
            if hashlib.sha1(b).hexdigest() != s["shasum"]:
                problems.append("npm tarball sha1 != dist.shasum")
            s["sha256"] = _check(f"npm {s['package']}", s["sha256"], sha256(b), problems)
            s["bytes"] = len(b)
            p = TP / s["local"]
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b)
            print(f"[fetch] {p.relative_to(REPO)} {len(b)} B integrity OK")
        elif s["kind"] == "gcs":
            b = get(s["url"])
            s["sha256"] = _check(f"gcs {s['object']}", s["sha256"], sha256(b), problems)
            if s["bytes"] is not None and s["bytes"] != len(b):
                problems.append(f"gcs {s['object']}: {len(b)} bytes != manifest {s['bytes']}")
            s["bytes"] = len(b)
            p = TP / s["local"]
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b)
            members = []
            with tarfile.open(fileobj=io.BytesIO(b), mode="r:gz") as tf:
                for mi in _safe_members(tf):
                    data = tf.extractfile(mi).read()  # type: ignore[union-attr]
                    rel = mi.name[2:] if mi.name.startswith("./") else mi.name
                    rel = "/".join(Path(rel).parts[1:]) if Path(rel).parts[0] == Path(s["extract_to"]).name else rel
                    q = TP / s["extract_to"] / rel
                    q.parent.mkdir(parents=True, exist_ok=True)
                    q.write_bytes(data)
                    members.append({"path": rel, "tar_name": mi.name, "sha256": sha256(data), "bytes": len(data)})
            members.sort(key=lambda x: x["path"])
            if s.get("members") is not None:
                old = {x["path"]: x["sha256"] for x in s["members"]}
                new = {x["path"]: x["sha256"] for x in members}
                if old != new:
                    problems.append(f"gcs {s['object']}: members differ from the manifest")
            s["members"] = members
            print(f"[fetch] {p.relative_to(REPO)} {len(b)} B, {len(members)} members -> {s['extract_to']}/")
    if problems:
        print("\n".join("[fetch] MISMATCH " + x for x in problems))
        raise SystemExit(1)
    m["created_utc"] = m["created_utc"] or time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    MANIFEST.write_text(json.dumps(m, indent=1) + "\n")
    print(f"[fetch] OK; manifest pinned: {MANIFEST.relative_to(REPO)}")


# -------------------------------------------------------------------------------------------------------- verify
def verify(online: bool = False) -> list[str]:
    """Problems found (empty = OK): missing, changed or extra files; with ``online`` also upstream byte differences."""
    m = json.loads(MANIFEST.read_text())
    exp = expected_files(m)
    problems = []
    for p, h in sorted(exp.items()):
        if h is None:
            problems.append(f"unpinned (no sha256): {p.relative_to(REPO)}")
        elif not p.is_file():
            problems.append(f"missing: {p.relative_to(REPO)}")
        elif sha256(p.read_bytes()) != h:
            problems.append(f"changed: {p.relative_to(REPO)}")
    for d in owned_dirs(m):
        if d.exists():
            for q in d.rglob("*"):
                if q.is_file() and q not in exp:
                    problems.append(f"extra: {q.relative_to(REPO)}")
    for s in m["sources"]:                       # tar members must equal the vendored tarball's content
        if s["kind"] == "gcs" and (TP / s["local"]).is_file():
            with tarfile.open(TP / s["local"], "r:gz") as tf:
                inside = {}
                for mi in _safe_members(tf):
                    rel = mi.name[2:] if mi.name.startswith("./") else mi.name
                    rel = "/".join(Path(rel).parts[1:]) if Path(rel).parts[0] == Path(s["extract_to"]).name else rel
                    inside[rel] = sha256(tf.extractfile(mi).read())  # type: ignore[union-attr]
            if inside != {x["path"]: x["sha256"] for x in s.get("members") or []}:
                problems.append(f"tar members != manifest members: {s['local']}")
    if online:
        for s in m["sources"]:
            if s["kind"] == "git":
                for f in s["files"]:
                    if sha256(get(RAW.format(repo=s["repo"], commit=s["commit"], path=f["path"]))) != f["sha256"]:
                        problems.append(f"upstream differs: {s['repo']}@{s['commit']}:{f['path']}")
            elif s["kind"] == "npm":
                if sha256(get(s["tarball"])) != s["sha256"]:
                    problems.append(f"upstream differs: {s['tarball']}")
            elif s["kind"] == "gcs":
                if sha256(get(s["url"])) != s["sha256"]:
                    problems.append(f"upstream differs: {s['url']}")
    return problems


def cmd_verify(a: argparse.Namespace) -> None:
    probs = verify(a.online)
    n = len(expected_files(json.loads(MANIFEST.read_text())))
    if probs:
        print("\n".join("[verify] FAIL " + x for x in probs))
        raise SystemExit(1)
    print(f"[verify] OK: {n} vendored files match manifest14.json" + (" and upstream" if a.online else ""))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init").set_defaults(fn=cmd_init)
    sub.add_parser("fetch").set_defaults(fn=cmd_fetch)
    v = sub.add_parser("verify")
    v.add_argument("--online", action="store_true")
    v.set_defaults(fn=cmd_verify)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
