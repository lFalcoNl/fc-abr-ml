#!/usr/bin/env python3
"""Test: pipeline/comparator_defaults14.json is complete and its published defaults are where it says they are.

    python pipeline/r14/test_defaults14.py      (or python -m pytest pipeline/r14/test_defaults14.py)

* every parameter (harness and per comparator) has ``value``, ``source`` and ``class`` in the declared classes;
* every ``published_default`` has a ``check`` {file, lines, tokens}: the file is a VENDORED file listed in
  third_party/manifest14.json (hash-checked by test_vendor14), each token occurs in the cited line range, every
  ``absent_tokens`` entry does not, and a numeric value appears textually in the cited lines unless the entry
  says how it is ``derived``;
* the registered comparators are exactly the four Puffer arms with no startup wrapper and no fetch rule.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(HERE))
import vendor14  # noqa: E402

TABLE = REPO / "pipeline" / "comparator_defaults14.json"


def _table() -> dict:
    return json.loads(TABLE.read_text())


def _params(t: dict):
    for k, v in t["harness"].items():
        yield f"harness.{k}", v
    for c, cv in t["comparators"].items():
        for k, v in cv.get("params", {}).items():
            yield f"{c}.{k}", v


def _num_variants(v: float) -> list[str]:
    out = {repr(v), str(v)}
    if isinstance(v, float) and v.is_integer():
        out.add(str(int(v)))
    if isinstance(v, float):
        out.add(f"{v:g}")
        m = re.match(r"^(\d)e-0*(\d+)$", f"{v:g}")
        if m:
            out.add(f"{m.group(1)}e-{m.group(2)}")
    return sorted(out)


def test_every_param_has_value_source_class() -> None:
    t = _table()
    classes = set(t["classes"])
    n = 0
    for name, p in _params(t):
        n += 1
        assert {"value", "source", "class"} <= set(p), f"{name}: missing value/source/class"
        assert p["class"] in classes, f"{name}: class {p['class']!r}"
        assert isinstance(p["source"], str) and p["source"], f"{name}: empty source"
    assert n > 40, n


def test_published_defaults_at_cited_lines() -> None:
    t = _table()
    vendored = set(vendor14.expected_files(json.loads(vendor14.MANIFEST.read_text())))
    checked = 0
    for name, p in _params(t):
        if p["class"] != "published_default":
            continue
        c = p.get("check")
        assert c, f"{name}: published_default without a check"
        f = vendor14.TP / c["file"]
        assert f in vendored, f"{name}: {c['file']} is not a vendored file of manifest14.json"
        a, b = c["lines"]
        assert p["source"].endswith(f":{a}" if a == b else f":{a}-{b}") or f":{a}" in p["source"], \
            f"{name}: check lines {a}-{b} not the cited source {p['source']}"
        lines = f.read_text().splitlines()[a - 1:b]
        text = "\n".join(lines)
        assert c.get("tokens") or c.get("absent_tokens"), f"{name}: nothing to check"
        for tok in c.get("tokens", []):
            assert tok in text, f"{name}: token {tok!r} not in {c['file']}:{a}-{b}"
        for tok in c.get("absent_tokens", []):
            assert tok.lower() not in text.lower(), f"{name}: {tok!r} found in {c['file']}:{a}-{b}"
        v = p["value"]
        if isinstance(v, (int, float)) and not isinstance(v, bool) and "derived" not in p:
            assert any(s in text for s in _num_variants(v)), f"{name}: value {v} not in {c['file']}:{a}-{b}"
        if isinstance(v, dict) and "derived" not in p:
            for kk, vv in v.items():
                if isinstance(vv, bool):
                    assert f"{kk}: {str(vv).lower()}" in text or f"{'active'}: {str(vv).lower()}" in text, (name, kk)
                elif isinstance(vv, (int, float)):
                    assert any(f"{kk}: {s}" in text for s in _num_variants(vv)), f"{name}: {kk}={vv} not cited"
        checked += 1
    assert checked >= 40, checked


def test_registered_pool() -> None:
    t = _table()
    reg = sorted(k for k, v in t["comparators"].items() if v.get("registered") is True)
    assert reg == sorted(t["registered"]) == ["bba", "fugu", "mpc", "robustmpc"], reg
    for k in reg:
        c = t["comparators"][k]
        assert c["startup_wrapper"] is None and c["fetch_rule"].startswith("none"), k
        assert c["params"]["abandonment"]["value"] == "none", k
        assert c["commit"] == "7694567162669c9067123bcf09c7f1a712f42e7e", k
        for f in c["files"]:
            assert (vendor14.TP / f"StanfordSNR/puffer@{c['commit']}" / f).is_file(), (k, f)
    assert t["comparators"]["fugu"]["abr_config"] == {"model_dir": t["comparators"]["fugu"]["params"]["model_dir"]["value"]}
    assert all(t["comparators"][k]["abr_config"] == {} for k in ("bba", "mpc", "robustmpc"))
    assert t["comparators"]["dashjs"]["registered"] is False and t["comparators"]["pensieve"]["registered"] is False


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
