# Figures and tables of `stattia_r19n_uk.md` (revised after the R19 audit)

The article is assembled from `src/article_src.md` (text with `[@key]` citations and `{{PLACEHOLDERS}}`),
`src/refs.json` (references in two styles) and `src/fills.json` (values that come from the descriptive analysis).

1. `cd paper_uk/figures/scripts && python3 fig_v2.py` writes Fig. 2-8 (PNG 300 dpi and SVG, greyscale) from the files in
   `figures/data/`. Fig. 1 (`fig01_architecture`) is from `fig_blocks.py`.
2. `python3 paper_uk/src/build_article.py` numbers the citations by first appearance, fills the placeholders and
   writes the tables (`make_tables_v2.py`) into `stattia_r19n_uk.md`.
3. `python3 paper_uk/build_docx.py` writes `stattia_r19n_uk.docx`.

| Fig. | File | Data |
|---|---|---|
| 2 | fig02_primary_z | r19_verdict.json, CONF19_SIM.json |
| 3 | fig03_arm_means | gate_ml.json |
| 4 | fig04_natural_mix | natural_mix_arms.json |
| 5 | fig05_strata | natural_mix_arms.json |
| 6 | fig06_tails | gate_ml.json |
| 7 | fig07_heatmap | gate_ml.json |
| 8 | fig08_avg_timeline | avg_timelines.json |

Descriptive files added after the audit (no unsealing, no re-run; computed from the committed R19 browser rows and logs):
`data/descriptive_r19.json` (trigger firing rate by replay, achieved power, tails, fastSwitch replacements, decision
latency; scripts in `scripts/descriptive/`, summary in `src/DESCRIPTIVE_R19.md`), `data/natural_mix_arms.json` (per-arm
means at the natural mix and by stratum; pooled means and natural-mix advantages reproduce gate_ml.json exactly) and
`data/avg_timelines.json` (`scripts/avg_timeline_data.py`). `NUMBERS_TRACE.md` describes the earlier draft and has not
been regenerated for this revision.
