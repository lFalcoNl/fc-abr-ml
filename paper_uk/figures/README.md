# Figures and tables of `stattia_fcabr_uk_final.md` (final text, controller named FC-ABR)

The article is assembled from `src/article_src.md` (text with `[@key]` citations and `{{PLACEHOLDERS}}`),
`src/refs.json` (references in two styles) and `src/fills.json` (values that come from the descriptive analysis).

1. `cd paper_uk/figures/scripts && python3 fig_schemes.py && python3 fig_v2.py` writes the figures (PNG 300 dpi and SVG,
   greyscale) from the files in `figures/data/`.
2. `python3 paper_uk/src/build_article.py` numbers the citations by first appearance, fills the placeholders and
   writes the tables (`make_tables_v2.py`) into `stattia_fcabr_uk_final.md`.
3. `python3 paper_uk/build_docx.py` writes `stattia_fcabr_uk_final.docx` (A4, Times New Roman 12 pt, single spacing,
   2 cm margins; formulas are Word equations). `soffice --headless --convert-to pdf` gives the PDF used for the page
   count (LibreOffice needs the `libreoffice-math` package, otherwise the formulas come out blank).

| Fig. | File | Script | Data |
|---|---|---|---|
| 1 | fig01_architecture | fig_schemes.py | – |
| 2 | fig02_controller | fig_schemes.py | – |
| 3 | fig04_advantage | fig_v2.py | gate_ml.json |
| 4 | fig05_strata | fig_v2.py | natural_mix_arms.json |
| 5 | fig08_avg_timeline | fig_v2.py | avg_timelines.json |
| 6 | fig08_session_shares | fig_v2.py | session_shares.json |
| 7 | fig07_heatmap | fig_v2.py | gate_ml.json |

Not used in the final text (kept): fig03_arm_means, fig04_natural_mix, fig03_protocol.

Descriptive files added after the audit (no unsealing, no re-run; computed from the committed R19 browser rows and logs):
`data/descriptive_r19.json` (trigger firing rate by replay, achieved power, tails, fastSwitch replacements, decision
latency; scripts in `scripts/descriptive/`, summary in `src/DESCRIPTIVE_R19.md`), `data/natural_mix_arms.json` (per-arm
means at the natural mix and by stratum; pooled means and natural-mix advantages reproduce gate_ml.json exactly) and
`data/avg_timelines.json` (`scripts/avg_timeline_data.py`). `NUMBERS_TRACE.md` is regenerated for the final text.
