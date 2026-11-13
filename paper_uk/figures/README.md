# Figures and tables of `stattia_fcabr_uk_final.md` (final text, controller named FC-ABR)

The article is assembled from `src/article_src.md` (text with `[@key]` citations and `{{PLACEHOLDERS}}`),
`src/refs.json` (references in two styles) and `src/fills.json` (values that come from the descriptive analysis).

1. `cd paper_uk/figures/scripts && python3 make_figs_v3.py` writes the figure set v3 used by the final text
   (`figNN_*_v3.png`, 256-colour PNG, 300 dpi, greyscale) from the files in `figures/data/`. The script is adapted from
   `journals/tit/figs/make_figs.py`: every figure is drawn at its final printed width (16 cm; the screenshot 10.5 cm)
   and inserted at that width, so every label is at least 8 pt on the page; line series differ by dash pattern and
   marker; block diagrams are plain engineering boxes. Fig. 3 is the real screenshot of the bench
   (`journals/tit/figs/screenshot/bench_raw.png`, made by `run_shot.sh` there: control session on a constant 3 Mbit/s
   link, ThroughputRule, not from the evaluation data).
2. `python3 paper_uk/src/build_article.py` numbers the citations by first appearance, fills the placeholders and
   writes the tables (`make_tables_v2.py`) into `stattia_fcabr_uk_final.md`.
3. `python3 paper_uk/build_docx.py` writes `stattia_fcabr_uk_final.docx` (A4, Times New Roman 12 pt, single spacing,
   2 cm margins; formulas are Word equations). `soffice --headless --convert-to pdf` gives the PDF used for the page
   count (LibreOffice needs the `libreoffice-math` package, otherwise the formulas come out blank). 20 pages.

| Fig. | File | Script | Data |
|---|---|---|---|
| 1 | fig01_controller_v3 | make_figs_v3.py | – |
| 2 | fig02_bench_v3 | make_figs_v3.py | – |
| 3 | fig03_screenshot_v3 | make_figs_v3.py | journals/tit/figs/screenshot/bench_raw.png |
| 4 | fig04_advantage_v3 | make_figs_v3.py | gate_ml.json |
| 5 | fig05_strata_v3 | make_figs_v3.py | natural_mix_arms.json |
| 6 | fig06_timeline_v3 | make_figs_v3.py | avg_timelines.json |
| 7 | fig07_shares_v3 | make_figs_v3.py | session_shares.json |
| 8 | fig08_heatmap_v3 | make_figs_v3.py | gate_ml.json |

The older figure files (fig01_architecture, fig02_controller, fig04_advantage, fig05_strata, fig07_heatmap,
fig08_avg_timeline, fig08_session_shares from `fig_schemes.py` and `fig_v2.py`; fig03_arm_means, fig04_natural_mix,
fig03_protocol) are no longer used by the base text but are kept, because the journal versions in `journals/` still
include them.

Descriptive files added after the audit (no unsealing, no re-run; computed from the committed R19 browser rows and logs):
`data/descriptive_r19.json` (trigger firing rate by replay, achieved power, tails, fastSwitch replacements, decision
latency; scripts in `scripts/descriptive/`, summary in `src/DESCRIPTIVE_R19.md`), `data/natural_mix_arms.json` (per-arm
means at the natural mix and by stratum; pooled means and natural-mix advantages reproduce gate_ml.json exactly) and
`data/avg_timelines.json` (`scripts/avg_timeline_data.py`). `NUMBERS_TRACE.md` is regenerated for the final text.
