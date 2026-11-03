#!/usr/bin/env python3
"""Zero-difference comparison of ``gate_r14.py dry`` rows against development rows (PIPELINE_R14 2.4, checklist 14).

    python3 dry_compare_r14.py DRY DEV [--tol 0] [--allow-partial] [--json OUT] [--show N]
    python3 dry_compare_r14.py --self-test
    cd abr_v2 && python ../pipeline/gate_r14.py dry [N] --compare DEV      # runs the dry look, then this comparison

DRY: the gate's ``rows.jsonl`` (``{"i", "name", "m": {label: {metric: value}}}``, ``gate_r14._sim_play``) or a directory
holding it. DEV: either the same format (a ``rows.jsonl``, e.g. R13's ``p13_runs/s13_dry/rows.jsonl``) or a directory of
per-controller files ``<label>.jsonl`` with rows ``{"i", "name", "m": {metric: value}}`` (``r13.play``;
``p13_runs/<split>/``). A development label may carry the candidate prefix (``r11c_ml_s0`` for the gate's ``ml_s0``):
the longest-prefix-stripped match is used, and every mapping is printed.

Compared values: every (window i, label, metric) present on BOTH sides, as exact floats (``--tol 0``; NaN equals NaN).
The window name must also match. Reported: labels, windows, number of values compared, differences (first ``--show``),
and what exists on one side only. Exit 0 only if values were compared, there are 0 differences, 0 name mismatches and
(unless ``--allow-partial``) nothing on the DRY side lacks a development counterpart. Reading is the only I/O besides the
optional JSON; it reads only the two paths it is given (pass development rows, never sealed ones).
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Any

Rows = dict[tuple[int, str], dict[str, Any]]      # (i, label) -> {"name": str, "m": {metric: value}}


def _lines(p: Path) -> list[dict[str, Any]]:
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()]


def load(path: Path, cand: str = "") -> Rows:
    """Rows of either format as {(i, label): {"name", "m"}}; a directory of ``<label>.jsonl`` files is per-controller."""
    out: Rows = {}
    if path.is_dir() and (path / "rows.jsonl").is_file():
        path = path / "rows.jsonl"
    if path.is_dir():
        for f in sorted(path.glob("*.jsonl")):
            for e in _lines(f):
                out[(e["i"], f.stem)] = {"name": e["name"], "m": e["m"]}
        return out
    for e in _lines(path):
        if "row" in e and "m" not in e:                       # development format {"i", "row": {"name", "m"}} (t15_rp9/rp9.jsonl)
            e = {"i": e["i"], **e["row"]}
        for lab, m in e["m"].items():
            out[(e["i"], lab)] = {"name": e["name"], "m": m}
    return out


def label_map(dry_labels: set[str], dev_labels: set[str]) -> dict[str, str]:
    """gate label -> development label: equal, else the development label ending in ``_<gate label>``, unique only."""
    out: dict[str, str] = {}
    for g in sorted(dry_labels):
        if g in dev_labels:
            out[g] = g
            continue
        hits = sorted(d for d in dev_labels if d.endswith("_" + g))
        if len(hits) == 1:
            out[g] = hits[0]
    return out


def same(a: Any, b: Any, tol: float) -> bool:
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
        if math.isnan(a) and math.isnan(b):
            return True
        return a == b if tol == 0 else abs(a - b) <= tol
    return bool(a == b)


def compare(dry: Rows, dev: Rows, tol: float = 0.0, show: int = 20) -> dict[str, Any]:
    lm = label_map({lab for _, lab in dry}, {lab for _, lab in dev})
    compared = 0
    diffs: list[dict[str, Any]] = []
    name_bad: list[dict[str, Any]] = []
    only_dry: list[str] = []          # (i, label) rows of DRY without a development row
    only_dev_metric: list[str] = []   # metrics present on one side only within a matched row
    new_in_dry: list[str] = []        # the subset present in the DRY row only (metrics added after the development rows)
    n_diff = 0
    for (i, lab), d in sorted(dry.items()):
        dl = lm.get(lab)
        v = dev.get((i, dl)) if dl else None
        if v is None:
            only_dry.append(f"{i}:{lab}")
            continue
        if d["name"] != v["name"]:
            name_bad.append({"i": i, "label": lab, "dry": d["name"], "dev": v["name"]})
        for k in sorted(set(d["m"]) | set(v["m"])):
            if k not in d["m"] or k not in v["m"]:
                only_dev_metric.append(f"{i}:{lab}:{k}")
                if k in d["m"]:
                    new_in_dry.append(f"{i}:{lab}:{k}")
                continue
            compared += 1
            if not same(d["m"][k], v["m"][k], tol):
                n_diff += 1
                if len(diffs) < show:
                    diffs.append({"i": i, "label": lab, "metric": k, "dry": d["m"][k], "dev": v["m"][k]})
    used = {(i, lm[lab]) for (i, lab) in dry if lab in lm}
    only_dev = sorted(f"{i}:{lab}" for (i, lab) in dev if (i, lab) not in used)
    return {"labels_compared": sorted(lm), "label_map": {g: d for g, d in lm.items() if g != d},
            "labels_without_dev": sorted({lab for _, lab in dry} - set(lm)),
            "windows": sorted({i for (i, lab) in dry if lab in lm and (i, lm[lab]) in dev}),
            "values_compared": compared, "differences": n_diff, "first_differences": diffs,
            "name_mismatches": name_bad, "dry_rows_without_dev": only_dry,
            "dev_rows_not_in_dry": only_dev, "metrics_on_one_side": only_dev_metric,
            "metrics_new_in_dry": new_in_dry, "tol": tol}


def verdict(r: dict[str, Any], allow_partial: bool = False, allow_new_metrics: bool = False) -> list[str]:
    """Reasons the comparison fails (empty list = pass). ``allow_new_metrics``: metrics that only the DRY row has (added
    after the development rows were made, e.g. the SSIM columns of rp9.jsonl) are listed, not failures; a metric that only
    the development row has still fails."""
    bad = []
    if r["values_compared"] == 0:
        bad.append("no value was compared")
    if r["differences"]:
        bad.append(f"{r['differences']} differences")
    if r["name_mismatches"]:
        bad.append(f"{len(r['name_mismatches'])} window-name mismatches")
    one_side = len(r["metrics_on_one_side"]) - (len(r.get("metrics_new_in_dry", [])) if allow_new_metrics else 0)
    if one_side:
        bad.append(f"{one_side} metrics on one side only")
    if not allow_partial and r["dry_rows_without_dev"]:
        bad.append(f"{len(r['dry_rows_without_dev'])} dry rows have no development row")
    return bad


def report(r: dict[str, Any], bad: list[str]) -> str:
    L = [f"dry_compare: {r['values_compared']} values compared over {len(r['windows'])} windows and "
         f"{len(r['labels_compared'])} labels, {r['differences']} differences (tol {r['tol']})",
         f"  labels compared: {', '.join(r['labels_compared'])}"]
    if r["label_map"]:
        L.append("  label map (gate -> development): " + ", ".join(f"{g}->{d}" for g, d in r["label_map"].items()))
    if r["labels_without_dev"]:
        L.append("  gate labels with no development file/rows (NOT compared): " + ", ".join(r["labels_without_dev"]))
    if r["dev_rows_not_in_dry"]:
        L.append(f"  development rows not in the dry output (not compared): {len(r['dev_rows_not_in_dry'])}")
    for d in r["first_differences"]:
        L.append(f"  DIFF window {d['i']} {d['label']} {d['metric']}: dry {d['dry']!r} dev {d['dev']!r}")
    for d in r["name_mismatches"][:20]:
        L.append(f"  NAME window {d['i']} {d['label']}: dry {d['dry']!r} dev {d['dev']!r}")
    L.append("dry_compare " + ("OK: 0 differences" if not bad else "FAIL: " + "; ".join(bad)))
    return "\n".join(L)


def run(dry_path: Path, dev_path: Path, tol: float = 0.0, allow_partial: bool = False, out: str = "",
        show: int = 20, allow_new_metrics: bool = False) -> int:
    for p in (dry_path, dev_path):
        if not p.exists():
            print(f"dry_compare: {p} does not exist", file=sys.stderr)
            return 2
    r = compare(load(dry_path), load(dev_path), tol, show)
    bad = verdict(r, allow_partial, allow_new_metrics)
    print(report(r, bad))
    if out:
        Path(out).write_text(json.dumps({**r, "failures": bad, "dry": str(dry_path), "dev": str(dev_path)}, indent=1))
    return 1 if bad else 0


# ------------------------------------------------------------------------------------------------ self-test
def self_test() -> int:
    import contextlib
    import io
    import tempfile
    n = 0

    def ok(c: bool, msg: str) -> None:
        nonlocal n
        if not c:
            raise SystemExit(f"dry_compare self-test FAILED: {msg}")
        n += 1
        print(f"ok {n}: {msg}")

    def mk(vals: dict[tuple[int, str], dict[str, float]]) -> Rows:
        return {k: {"name": f"w{k[0]}", "m": dict(v)} for k, v in vals.items()}

    base = {(i, lab): {"qoe_lin": i + 0.1 * j, "rebuffer_s": 0.0, "x": 1 / 3 + i}
            for i in range(4) for j, lab in enumerate(["ml_s0", "bba"])}
    r = compare(mk(base), mk(base))
    ok(r["values_compared"] == 24 and r["differences"] == 0 and not verdict(r), "identical rows: 24 values, 0 differences, pass")
    ch = {k: dict(v) for k, v in base.items()}
    ch[(2, "bba")]["qoe_lin"] += 1e-12
    r = compare(mk(base), mk(ch))
    ok(r["differences"] == 1 and r["first_differences"][0]["metric"] == "qoe_lin" and verdict(r),
       "one value changed by 1e-12: exactly 1 difference found, fail")
    ok(not verdict(compare(mk(base), mk(ch), tol=1e-9)), "the same change passes only under an explicit tol 1e-9")
    nan = {(0, "a"): {"m1": float("nan")}}
    ok(not verdict(compare(mk(nan), mk(nan))), "NaN equals NaN")
    ok(compare(mk({(0, "a"): {"m1": 1.0}}), mk({(0, "a"): {"m1": float("nan")}}))["differences"] == 1, "1.0 vs NaN differs")
    r = compare(mk(base), mk({k: v for k, v in base.items() if k[1] == "bba"}))
    ok(r["labels_without_dev"] == ["ml_s0"] and len(r["dry_rows_without_dev"]) == 4 and verdict(r)
       and not verdict(r, allow_partial=True), "dry label with no development rows: listed, fails unless --allow-partial")
    r = compare(mk(base), mk({**base, (9, "bba"): {"qoe_lin": 0.0}}))
    ok(r["dev_rows_not_in_dry"] == ["9:bba"] and not verdict(r), "extra development row is reported, not a failure")
    r = compare(mk({(0, "a"): {"m": 1.0}}), {(0, "a"): {"name": "other", "m": {"m": 1.0}}})
    ok(len(r["name_mismatches"]) == 1 and verdict(r), "window name mismatch fails")
    r = compare(mk({(0, "a"): {"m": 1.0, "k": 2.0}}), mk({(0, "a"): {"m": 1.0}}))
    ok(r["metrics_on_one_side"] == ["0:a:k"] and verdict(r), "a metric on one side only fails")
    r = compare(mk({(0, "a"): {"m": 1.0, "k": 2.0}}), mk({(0, "a"): {"m": 1.0}}))
    ok(r["metrics_new_in_dry"] == ["0:a:k"] and not verdict(r, allow_new_metrics=True), "a metric only the dry row has passes with --allow-new-metrics")
    r = compare(mk({(0, "a"): {"m": 1.0}}), mk({(0, "a"): {"m": 1.0, "k": 2.0}}))
    ok(bool(verdict(r, allow_new_metrics=True)), "a metric only the development row has still fails")
    with tempfile.TemporaryDirectory() as td0:
        pr = Path(td0) / "rp9.jsonl"
        pr.write_text(json.dumps({"i": 3, "row": {"name": "w3", "m": {"ml_s0": {"q": 1.0}}}}) + "\n")
        ok(load(pr) == {(3, "ml_s0"): {"name": "w3", "m": {"q": 1.0}}}, "development format {i, row: {name, m}} (t15_rp9/rp9.jsonl) loads")
    ok(verdict(compare({}, {}))[0] == "no value was compared", "empty input fails (nothing compared)")
    ok(label_map({"ml_s0", "bba"}, {"r11c_ml_s0", "bba"}) == {"ml_s0": "r11c_ml_s0", "bba": "bba"}, "candidate-prefixed label maps")
    ok(label_map({"ml_s0"}, {"r11c_ml_s0", "r14_ml_s0"}) == {}, "ambiguous prefixed label is not mapped")
    with tempfile.TemporaryDirectory() as td:
        t = Path(td)
        gate = t / "gate"
        gate.mkdir()
        with (gate / "rows.jsonl").open("w") as fh:
            for i in range(4):
                fh.write(json.dumps({"i": i, "name": f"w{i}", "m": {lab: base[(i, lab)] for lab in ("ml_s0", "bba")}}) + "\n")
        dev = t / "dev"
        dev.mkdir()
        for lab, fl in (("ml_s0", "r11c_ml_s0"), ("bba", "bba")):
            with (dev / f"{fl}.jsonl").open("w") as fh:
                for i in range(4):
                    fh.write(json.dumps({"i": i, "name": f"w{i}", "m": base[(i, lab)]}) + "\n")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = run(gate, dev, out=str(t / "o.json"))
        ok(rc == 0 and "24 values compared" in buf.getvalue() and json.loads((t / "o.json").read_text())["differences"] == 0,
           "files: gate rows.jsonl directory vs per-controller directory, exit 0, JSON written")
        lines = (dev / "bba.jsonl").read_text().splitlines()
        e = json.loads(lines[1])
        e["m"]["qoe_lin"] += 0.5
        lines[1] = json.dumps(e)
        (dev / "bba.jsonl").write_text("\n".join(lines) + "\n")
        with contextlib.redirect_stdout(buf):
            rc = run(gate / "rows.jsonl", dev)
        ok(rc == 1, "files: a planted difference gives exit 1")
        with contextlib.redirect_stdout(buf):
            rc = run(gate / "rows.jsonl", gate / "rows.jsonl")
        ok(rc == 0, "files: the same rows.jsonl file on both sides, exit 0")
        with contextlib.redirect_stderr(io.StringIO()):
            ok(run(gate, t / "missing") == 2, "a missing path exits 2")
    print(f"dry_compare self-test OK ({n} checks)")
    return 0


def main(argv: list[str]) -> int:
    if "--self-test" in argv:
        return self_test()
    pos = [a for a in argv if not a.startswith("--")]
    opt = {k: argv[argv.index(k) + 1] for k in ("--tol", "--json", "--show") if k in argv}
    pos = [a for a in pos if a not in opt.values()]
    if len(pos) != 2:
        raise SystemExit(__doc__)
    return run(Path(pos[0]), Path(pos[1]), float(opt.get("--tol", 0)), "--allow-partial" in argv, opt.get("--json", ""),
               int(opt.get("--show", 20)), "--allow-new-metrics" in argv)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
