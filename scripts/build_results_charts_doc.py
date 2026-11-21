from __future__ import annotations

import json
import os
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "scopus" / "Example.docx"
CHARTS = ROOT / "scopus" / "charts"
OUT = ROOT / "scopus" / "AdaptiveMLStreaming_Results_Charts.docx"


def clear_document_body(doc: Document) -> None:
    body = doc._element.body
    section_props = body.sectPr
    for child in list(body):
        if child is not section_props:
            body.remove(child)


def p(doc, text="", style="Normal", align=None, bold=False, italic=False):
    para = doc.add_paragraph(style=style)
    if align is not None:
        para.alignment = align
    if text:
        run = para.add_run(text)
        run.bold = bold
        run.italic = italic
    return para


def add_picture(doc, filename: str, title: str, caption: str):
    p(doc, title, "Heading 2")
    doc.add_picture(str(CHARTS / filename), width=Inches(6.65))
    cap = p(doc, caption, "Normal", WD_ALIGN_PARAGRAPH.CENTER, italic=True)
    for run in cap.runs:
        run.font.size = Pt(9)


def main() -> None:
    if os.environ.get("ALLOW_LEGACY_FIVE_POLICY_DOC") != "1":
        raise SystemExit(
            "This legacy chart document builder is disabled for the current "
            "3-policy publication contract. Use generated v6 charts directly "
            "until the 3-policy manuscript builder is regenerated."
        )

    summary = json.loads((CHARTS / "latest_comparison_summary.json").read_text(encoding="utf-8"))
    doc = Document(EXAMPLE)
    clear_document_body(doc)

    p(doc, "ADAPTIVEMLSTREAMING RESULT GRAPHICS AND COMPARISON CHARTS", "Heading 1", WD_ALIGN_PARAGRAPH.CENTER)
    p(doc, "Real charts generated from backend/final_results, seed 42, 120 samples per run, QoE objective qoe_0_100_v7_balanced_opportunity.", "Normal", WD_ALIGN_PARAGRAPH.CENTER)
    p(doc)

    check = summary["publication_check"]
    diff = summary["difficulty"]
    p(doc, "Summary of measured evidence", "Heading 2")
    p(
        doc,
        f"The latest comparable matrix contains {summary['profiles']} scenarios and {len(summary.get('algorithms', []))} algorithms: "
        f"{', '.join(summary.get('algorithms', []))}. "
        f"Advanced is not worse than the best baseline on {check['advanced_not_worse_count']} of 10 scenarios and reaches at least +30% on "
        f"{check['advanced_plus30_count']} of 10 scenarios. The current Scopus gate is +30% over the best basic baseline and +20% over the best classic algorithm on every medium/hard trace. "
        f"The easy-scenario near-close target is not yet met: {check['easy_close_count']} of 2 easy traces pass."
    )
    p(
        doc,
        f"Difficulty-level mean improvement versus the best baseline: easy {diff['easy']['mean_improvement_pct']:.2f}%, "
        f"medium {diff['medium']['mean_improvement_pct']:.2f}%, hard {diff['hard']['mean_improvement_pct']:.2f}%. "
        "These values are measured, not fabricated, and should be reported with the limitation that only seed 42 is represented."
    )

    chart_specs = [
        ("01_qoe_by_trace.png", "Figure 1. Session QoE by trace and algorithm", "Advanced is compared with basic baselines and real-world prototype comparators."),
        ("02_advanced_vs_best_improvement.png", "Figure 2. Advanced improvement relative to the best baseline", "This is the clearest publication figure for win/loss percentage by scenario."),
        ("03_difficulty_target_rates.png", "Figure 3. Target pass rates by difficulty", "Gate checks should be read as +30% versus basic and +20% versus classic algorithms on medium/hard traces."),
        ("04_qoe_heatmap.png", "Figure 4. QoE heatmap", "Heatmap view of all algorithm-scenario QoE scores."),
        ("05_stall_duration_by_trace.png", "Figure 5. Stall duration by trace and algorithm", "Advanced substantially reduces stall duration on most medium and hard traces."),
        ("06_average_bitrate_by_trace.png", "Figure 6. Average bitrate by trace and algorithm", "Shows the main remaining weakness: advanced is conservative on easy traces."),
        ("07_switch_count_by_trace.png", "Figure 7. Switch count by trace and algorithm", "Advanced generally reduces switching on unstable traces but still switches too much on easy traces."),
        ("08_hls_warnings_by_trace.png", "Figure 8. HLS warning counts", "Warnings are retained as evidence; fatal errors are zero in this result matrix."),
        ("09_rebuffer_ratio_by_trace.png", "Figure 9. Rebuffer ratio by trace and algorithm", "Rebuffer ratio confirms where QoE losses come from stall time."),
        ("10_bitrate_vs_stall_scatter.png", "Figure 10. Bitrate versus stall duration", "Shows the bitrate/stall tradeoff across all algorithms and traces."),
        ("11_winner_map.png", "Figure 11. Per-scenario winner map", "Compact map of which algorithm wins each scenario by session QoE."),
        ("12_advanced_deltas_vs_best.png", "Figure 12. Advanced deltas versus best baseline", "Shows QoE, stall-duration, and switch-count deltas together."),
        ("timeseries_stable_wifi_easy.png", "Figure 13. Stable Wi-Fi time-series", "Explains why easy traces are currently underperforming for advanced."),
        ("timeseries_home_evening_mild_congestion.png", "Figure 14. Home evening medium trace time-series", "Shows medium-trace QoE, buffer, bitrate, and network signals."),
        ("timeseries_train_tunnel_fades.png", "Figure 15. Train tunnel hard trace time-series", "Shows the strongest hard-scenario improvement pattern."),
        ("timeseries_docsis_bufferbloat_upload.png", "Figure 16. DOCSIS bufferbloat hard trace time-series", "Shows queue-delay-aware stall reduction under bufferbloat pressure."),
        ("timeseries_starlink_jitter_dropouts.png", "Figure 17. Starlink jitter/dropout hard trace time-series", "Shows a high-variance trace where advanced outperforms baselines."),
    ]
    for filename, title, caption in chart_specs:
        add_picture(doc, filename, title, caption)

    p(doc, "Interpretation for paper writing", "Heading 2")
    p(
        doc,
        "The charts support a balanced claim: the advanced method is promising and already strong on several unstable scenarios, especially where stall duration matters. "
        "However, the easy traces reveal insufficient bitrate utilization and excessive switching, so the paper should not claim universal superiority yet. "
        "The strongest scientifically honest statement is that telemetry-rich risk-aware action scoring improves robustness on many medium/hard traces, while further work is needed for easy high-capacity behavior and full multi-seed validation."
    )
    p(
        doc,
        "Recommended next chart for the final paper: repeat the same chart set for seeds 42, 7, 123, and 999, then add confidence intervals or error bars. "
        "This will convert the current single-seed result graphics into publication-grade evidence."
    )

    doc.save(OUT)
    print(OUT)


if __name__ == "__main__":
    main()
