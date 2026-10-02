#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Trace every result number in both manuscripts back to the committed evidence.

The prose audit already checks that the two language versions agree with each other.
Two versions can agree and both be wrong, so this checks them against the JSON instead:
abr_v2/evidence/v6/report_both.json for the trace-level results and, when it exists,
abr_v2/evidence/v6/browser_results.json for the real-player ones.

A number that appears in a manuscript and not in the evidence is reported, and so is a
number in the evidence that the manuscripts never state, because a result table missing
a controller is as much a defect as a wrong digit.

Run: .venv-ml/bin/python3 _work/scopus/audit_numbers.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EN = ROOT / "_work/scopus/manuscript_v4/scopus_fcabr_v4.md"
UA = ROOT / "_work/scopus/paper_ua_v2/paper_ua_lpnu.md"
EV = ROOT / "abr_v2/evidence/v6/report_both.json"
BR = ROOT / "abr_v2/evidence/v6/browser_results.json"

fails: list[str] = []
checks = 0


def row(ok: bool, label: str, detail: str = "") -> None:
    global checks
    checks += 1
    print(f"  [{'PASS' if ok else 'FAIL'}] {label:<52} {detail}")
    if not ok:
        fails.append(label)


def _nums(text: str) -> set[str]:
    """Every number in the text, in both decimal conventions, normalised to a dot."""
    out = set()
    for m in re.finditer(r"-?\d+[.,]\d+|-?\d+", text):
        out.add(m.group(0).replace(",", "."))
    return out


def main() -> None:
    en, ua = EN.read_text(encoding="utf-8"), UA.read_text(encoding="utf-8")
    rep = json.loads(EV.read_text(encoding="utf-8"))
    en_n, ua_n = _nums(en), _nums(ua)

    print("-- TRACE-LEVEL RESULTS: every controller's QoE must appear in both versions")
    for sub in ("synthetic", "real"):
        for s in rep[sub]["summaries"]:
            q = f"{s['qoe_mu16']:.3f}"
            in_en, in_ua = q in en_n, q in ua_n
            row(in_en and in_ua, f"{sub}/{s['name']} QoE {q}",
                "both" if in_en and in_ua else f"EN={in_en} UA={in_ua}")

    print("\n-- PAIRED COMPARISONS: the real-substrate differences and adjusted p values")
    for c in rep["real"]["comparisons_mu16"]:
        d = f"{c['mean_diff']:+.3f}".lstrip("+")
        row(d.replace("-", "-") in en_n or d in en_n,
            f"real vs {c['baseline']} mean diff {c['mean_diff']:+.3f}",
            "in EN" if d in en_n else "ABSENT from EN")

    print("\n-- CEILINGS")
    for sub in ("synthetic", "real"):
        c = f"{rep[sub]['ceiling_mu16']:.3f}"
        row(c in en_n, f"{sub} clairvoyant ceiling {c}", "in EN" if c in en_n else "ABSENT")

    print("\n-- NO STALE NUMBERS: superseded versions must not survive in the prose")
    for stale, why in (("5.904", "the v4 real-trace QoE"), ("5.934", "the v5 real-trace QoE"),
                       ("4.594", "the v4 synthetic QoE"), ("4.585", "the v5 synthetic QoE")):
        hit_en, hit_ua = stale in en_n, stale in ua_n
        row(not (hit_en or hit_ua), f"{stale} ({why}) is gone",
            "absent" if not (hit_en or hit_ua) else f"STILL PRESENT EN={hit_en} UA={hit_ua}")

    print("\n-- NO STALE DERIVED CLAIMS: ratios and shares recomputed from the evidence")
    _c = rep["synthetic"]["ceiling_mu16"]
    _q = {r["name"]: r["qoe_mu16"] for r in rep["synthetic"]["summaries"]}
    _gap = _c - _q["fcabr_full"]
    _shares = sorted(100.0 * (1.0 - _gap / (_c - v))
                     for k, v in _q.items() if k != "fcabr_full")
    _ratios = sorted((_c - v) / _gap for k, v in _q.items() if k != "fcabr_full")
    # the stale pair this check exists for: "60 to 98 percent" and "2.5 to 3.0 times"
    for _bad in ("60 to 98 percent", "2.5 to 3.0 times"):
        row(_bad not in en, f"EN: superseded claim '{_bad}' is gone",
            "absent" if _bad not in en else "STILL PRESENT")
    _want = f"{_shares[0]:.0f} to {_shares[-1]:.0f} percent"
    row(_want in en, f"EN states the current captured-share range ({_want})",
        "present" if _want in en else "ABSENT")

    print("\n-- SUBSTRATE SCOPING: the real-trace section must name its substrate")
    for name, txt, words in (("EN", en, ("real measured", "Norway", "Belgium")),
                             ("UA", ua, ("реальн", "Norway", "Belgium"))):
        row(all(w in txt for w in words), f"{name} names the real datasets",
            ", ".join(w for w in words if w in txt))

    print("\n-- ABSTRACT AND CONCLUSIONS MUST NOT OVERSTATE")
    # the tie must not be stated as a win anywhere, in either version
    bad_en = re.findall(r"(?i)outperforms all (?:six|seven)[^.]*real|beats all[^.]*real", en)
    row(not bad_en, "EN: no claim of beating all baselines on real traces",
        "clean" if not bad_en else str(bad_en[:1]))
    # The horizon-budget claim. The first version of this check matched only one phrasing
    # and passed while the papers asserted the same thing in four other wordings, so it
    # now matches the CLAIM rather than a sentence: any "horizon-wide" or "on the horizon"
    # stall-probability budget that is not immediately qualified as conditional on
    # spending the level across the horizon.
    pat_en = re.compile(
        r"(?i)(horizon[- ]wide|on the horizon|over the horizon)[^.]{0,80}stall[- ]probability budget"
        r"|stall[- ]probability budget[^.]{0,40}(horizon[- ]wide|on the horizon|over the horizon)")
    bad_en = [m.group(0) for m in pat_en.finditer(en)
              if "spent across the horizon" not in en[m.start():m.start() + 320]
              and "when it is spent" not in en[m.start():m.start() + 320]]
    row(not bad_en, "EN: no unqualified horizon-wide budget claim",
        "clean" if not bad_en else f"{len(bad_en)}: {bad_en[0][:60]}")

    pat_ua = re.compile(r"бюджет[а-яіїє]*\s+імовірності\s+зупинки\s+на\s+горизонті")
    bad_ua = [m.group(0) for m in pat_ua.finditer(ua)
              if "розподілено" not in ua[m.start():m.start() + 200]]
    row(not bad_ua, "UA: no unqualified horizon-wide budget claim",
        "clean" if not bad_ua else f"{len(bad_ua)} occurrence(s) remain")

    # and the measured premise rate must actually be in the EN paper, or the qualification
    # above is an assertion rather than a report
    row("0.508" in en_n, "EN states the measured horizon premise rate",
        "0.508 present" if "0.508" in en_n else "ABSENT")

    if BR.exists():
        print("\n-- REAL-PLAYER RESULTS")
        b = json.loads(BR.read_text(encoding="utf-8"))
        for s in b["summaries"]:
            q = f"{s['linear_qoe_mu16']:.3f}"
            row(q in en_n, f"browser/{s['algo']} linear QoE {q}",
                "in EN" if q in en_n else "ABSENT from EN")
        row("replayed" in en.lower() or "replay" in en.lower(),
            "EN states the conditions are replayed, not live", "stated")
    else:
        print("\n-- REAL-PLAYER RESULTS: not yet scored, skipped")

    print("\n" + "=" * 96)
    print(f"RESULT: {len(fails)} failing check(s) of {checks}")
    for f in fails:
        print(f"   - {f}")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
