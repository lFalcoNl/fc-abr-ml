"""The vendored dash.js is byte-identical to the official 5.2.1 release (offline: sha256 vs manifest; online: re-fetch the npm tarball)."""
import hashlib
import io
import json
import tarfile
import urllib.request
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
M = json.loads((ROOT / "third_party" / "dashjs" / "MANIFEST.json").read_text())


def test_files_match_manifest():
    for f in M["files"]:
        assert hashlib.sha256((ROOT / f["path"]).read_bytes()).hexdigest() == f["sha256"], f["path"]


@pytest.mark.online
def test_upstream_diff():
    data = urllib.request.urlopen(M["tarball_url"], timeout=120).read()
    assert hashlib.sha256(data).hexdigest() == M["tarball_sha256"]
    tf = tarfile.open(fileobj=io.BytesIO(data))
    for f in M["files"]:
        assert tf.extractfile(f["member"]).read() == (ROOT / f["path"]).read_bytes(), f["path"]
