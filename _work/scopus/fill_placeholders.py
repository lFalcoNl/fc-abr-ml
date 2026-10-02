#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fill the papers' [[PLACEHOLDER]] markers from a run's report_both.json.

Only the mechanical markers are filled here: counts, table rows, ceilings. The
narrative markers are deliberately NOT generated, because a sentence that reads
a result and decides what it means is the one place a number can be made to say
something it does not. Those are listed at the end for a human to write under
the rules in PAPER_FILL_IN.md.

Run: .venv-ml/bin/python3 _work/scopus/fill_placeholders.py <artifacts-dir> [--write]
Without --write it prints what it would substitute and changes nothing.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EN = ROOT / "_work/scopus/manuscript_v4/scopus_fcabr_v4.md"
UA = ROOT / "_work/scopus/paper_ua_v2/paper_ua_lpnu.md"

_NAME = {
    "fcabr_full": "FC-ABR (proposed)", "fcabr_safe": "certificate-only (ablation)",
    "pensieve": "Pensieve (trained)", "comyco": "Comyco-style imitation",
    "robustmpc": "RobustMPC", "bola": "BOLA", "ewma": "EWMA rate",
}
_NAME_UA = {
    "fcabr_full": "FC-ABR (запропонований)", "fcabr_safe": "лише сертифікат (абляція)",
    "pensieve": "Pensieve (навчений)", "comyco": "імітаційний у парадигмі Comyco",
    "robustmpc": "RobustMPC", "bola": "BOLA", "ewma": "EWMA (швидкісний)",
}


def _num(x: float, nd: int = 3, comma: bool = False) -> str:
    s = f"{x:.{nd}f}"
    return s.replace(".", ",") if comma else s


def rows(real: dict, ua: bool) -> dict[str, str]:
    out: dict[str, str] = {}
    names = _NAME_UA if ua else _NAME
    for i, r in enumerate(sorted(real["summaries"], key=lambda x: -x["qoe_mu16"]), 1):
        cells = [names.get(r["name"], r["name"]),
                 _num(r["qoe_mu16"], 3, ua), _num(r["qoe_mu4_3"], 3, ua),
                 _num(r["mean_bitrate_mbps"], 2, ua), _num(r["total_rebuffer_s"], 1, ua),
                 str(r["stall_sessions"])]
        if not ua:
            cells.append(_num(100 * r["rebuffer_ratio"], 2) + "%")
        out[f"R_ROW_{i}"] = " | ".join(cells)
    for i, c in enumerate(real.get("comparisons_mu16", []), 1):
        out[f"R_CMP_{i}"] = " | ".join([
            names.get(c["baseline"], c["baseline"]),
            f"{c['mean_diff']:+.3f}",
            f"[{c['ci_low']:+.2f}, {c['ci_high']:+.2f}]",
            f"{c['p_adjusted']:.4f}",
            f"{c['rank_biserial']:+.2f}",
            f"{c['wins']}/{c['n']}",
        ])
    return out


def main() -> None:
    """Substitute the mechanical markers; report the narrative ones as outstanding."""
    ap = argparse.ArgumentParser()
    ap.add_argument("artifacts")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    rep = json.loads((Path(args.artifacts) / "report_both.json").read_text(encoding="utf-8"))
    real = rep["real"]
    method = real["method"]
    ours = next(r for r in real["summaries"] if r["name"] == method)

    sys.path.insert(0, str(ROOT / "abr_v2/src"))
    from abr.data.real_traces import eval_suite, train_suite
    tr, ev = train_suite(ROOT), eval_suite(ROOT)

    common = {
        "N_TRAIN_WINDOWS": str(len(tr)), "N_EVAL_WINDOWS": str(len(ev)),
        "N_TRAIN_REC": str(len({t.name.split('#')[0] for t in tr})),
        "N_EVAL_REC": str(len({t.name.split('#')[0] for t in ev})),
        "N_REAL_EPISODES": str(real["n_sessions"]),
        "REAL_CEILING": _num(real["ceiling_mu16"]),
        "REAL_OURS": _num(ours["qoe_mu16"]),
        "RUN": Path(args.artifacts).name,
        # numbers verified not to collide: EN had 34 refs, UA had 16
        "REF_NORWAY": "[35]", "REF_BELGIUM": "[36]",
    }
    narrative = ("REAL_RESULT_NARRATIVE", "REAL_VS_SYNTH", "REAL_RESULT_NARRATIVE_UA",
                 "NORWAY_BELOW_FLOOR")

    for path, is_ua in ((UA, True), (EN, False)):
        text = path.read_text(encoding="utf-8")
        subs = dict(common)
        subs.update(rows(real, is_ua))
        if is_ua:
            subs["REF_NORWAY"], subs["REF_BELGIUM"] = "[17]", "[18]"
        filled = 0
        for key, val in subs.items():
            marker = f"[[{key}]]"
            if marker not in text:
                continue
            if key.startswith(("R_ROW_", "R_CMP_")):
                # A table row marker owns its whole LINE. The template writes it as
                # `| [[R_ROW_1]] | | | | | | |`, with the marker in the first cell and
                # the remaining cells empty, so substituting the marker alone left the
                # trailing pipes behind and every filled row rendered with six empty
                # columns glued to its end. Rewriting the line puts exactly the cells
                # the data has in it, and a template whose empty-cell count drifts from
                # the data can no longer corrupt the table.
                text = re.sub(rf"^\|\s*{re.escape(marker)}\s*\|.*$",
                              f"| {val} |", text, count=1, flags=re.M)
            else:
                text = text.replace(marker, val)
            filled += 1
        left = [k for k in narrative if f"[[{k}]]" in text]
        print(f"{path.name}: filled {filled}, outstanding narrative markers {left}")
        if args.write:
            path.write_text(text, encoding="utf-8")
    if not args.write:
        print("\n(dry run; pass --write to apply)")


if __name__ == "__main__":
    main()
