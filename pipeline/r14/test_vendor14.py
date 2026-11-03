#!/usr/bin/env python3
"""Test: the vendored comparator code is byte-identical to third_party/manifest14.json (owner rule 20:15Z).

    python pipeline/r14/test_vendor14.py            # local: every vendored file's sha256 == manifest; no missing/extra file
    python pipeline/r14/test_vendor14.py --online   # also re-download every file from its upstream and compare
    python -m pytest pipeline/r14/test_vendor14.py

The self-test part copies the vendored tree to a temporary directory and checks that flipping one byte, deleting a
file or adding a file each makes ``verify`` fail (so the test cannot pass vacuously).
"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import vendor14  # noqa: E402

PUFFER = "StanfordSNR/puffer@7694567162669c9067123bcf09c7f1a712f42e7e"
REQUIRED = [f"{PUFFER}/src/abr/{f}" for f in ("abr_algo.hh", "abr_algo.cc", "puffer.hh", "puffer.cc", "puffer_ttp.hh",
                                              "puffer_ttp.cc", "linear_bba.hh", "linear_bba.cc", "mpc.hh", "mpc.cc")] + \
           [f"puffer-models/puffer-ttp/bbr-20220115-1/cpp-{i}.pt" for i in range(5)] + \
           [f"puffer-models/puffer-ttp/bbr-20220115-1/cpp-meta-{i}.json" for i in range(5)]


def test_manifest_matches() -> None:
    probs = vendor14.verify(online=False)
    assert not probs, "\n".join(probs)


def test_required_files_listed() -> None:
    exp = vendor14.expected_files(json.loads(vendor14.MANIFEST.read_text()))
    for r in REQUIRED:
        assert vendor14.TP / r in exp, f"{r} not in manifest"


def test_pins() -> None:
    m = json.loads(vendor14.MANIFEST.read_text())
    git = {s["repo"]: s["commit"] for s in m["sources"] if s["kind"] == "git"}
    assert git == {"Dash-Industry-Forum/dash.js": "a9a8542cd7e6257116be4046ebf16ac49e1cec91",
                   "StanfordSNR/puffer": "7694567162669c9067123bcf09c7f1a712f42e7e",
                   "hongzimao/pensieve": "1120bb173958dc9bc9f2ebff1a8fe688b6f4e93c"}
    for s in m["sources"]:
        if s["kind"] == "git":
            for f in s["files"]:
                assert f["raw_url"] == vendor14.RAW.format(repo=s["repo"], commit=s["commit"], path=f["path"])
                assert len(f["sha256"]) == 64
        if s["kind"] == "gcs":
            assert s["object"] == "puffer-ttp/bbr-20220115-1.tar.gz"
            assert s["sha256"] == "a21361291a2586356357bab3cfffc8dd83c7a88c339f57c8038f2215c7a953b4"
        if s["kind"] == "npm":
            assert (s["package"], s["version"]) == ("dashjs", "5.2.1")


def test_detects_tampering() -> None:
    """verify() against a temporary copy: one flipped byte, one deleted file, one extra file -> three failures."""
    m = json.loads(vendor14.MANIFEST.read_text())
    small = [d for d in vendor14.owned_dirs(m) if "npm" not in str(d)]
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "third_party"
        for d in small:
            shutil.copytree(d, tp / d.relative_to(vendor14.TP))
        shutil.copy(vendor14.MANIFEST, tp / "manifest14.json")
        npm = [s for s in m["sources"] if s["kind"] == "npm"]
        for s in npm:                                   # the 26 MB tarball: symlink instead of copying
            q = tp / s["local"]
            q.parent.mkdir(parents=True, exist_ok=True)
            q.symlink_to(vendor14.TP / s["local"])
        old_tp, old_m, old_repo = vendor14.TP, vendor14.MANIFEST, vendor14.REPO
        vendor14.TP, vendor14.MANIFEST, vendor14.REPO = tp, tp / "manifest14.json", Path(td)
        try:
            assert vendor14.verify() == [], "copy should verify"
            target = tp / PUFFER / "src/abr/linear_bba.cc"
            b = bytearray(target.read_bytes())
            b[100] ^= 1
            target.write_bytes(bytes(b))
            p1 = vendor14.verify()
            assert any(x.startswith("changed:") and "linear_bba.cc" in x for x in p1), p1
            (tp / PUFFER / "src/abr/mpc.hh").unlink()
            p2 = vendor14.verify()
            assert any(x.startswith("missing:") and "mpc.hh" in x for x in p2), p2
            (tp / PUFFER / "src/abr/new_algo.cc").write_text("// not upstream\n")
            p3 = vendor14.verify()
            assert any(x.startswith("extra:") and "new_algo.cc" in x for x in p3), p3
        finally:
            vendor14.TP, vendor14.MANIFEST, vendor14.REPO = old_tp, old_m, old_repo


def test_online() -> None:
    if "--online" not in sys.argv:
        return
    probs = vendor14.verify(online=True)
    assert not probs, "\n".join(probs)


if __name__ == "__main__":
    fails = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"PASS {name}")
            except AssertionError as e:
                fails += 1
                print(f"FAIL {name}: {e}")
    print("OK" if not fails else f"{fails} FAILED")
    sys.exit(1 if fails else 0)
