# Figures and tables of `stattia_r19n_uk.md`

Run from the repository root, in this order (matplotlib, numpy, python-docx, pandoc; DejaVu Sans):

1. `python3 paper_uk/figures/scripts/extract_data.py` — copies the committed R19 result files from
   `claude/r19-results` d95e2a76 and extracts the simulator per-window rows (`r19-sim` ba313d26) and three
   browser sessions of slice 0 (`claude/r19-0` d2f77902) into `data/`. Refuses any sealed/protected path.
2. `cd paper_uk/figures/scripts && python3 fig_blocks.py && python3 fig_history.py && python3 fig_results.py && python3 fig_behaviour.py`
   — Fig. 1–16 as PNG (300 dpi) and SVG in `paper_uk/figures/`.
3. `python3 make_tables.py` — Tables 3–7 written into the article between the `BEGIN/END Tn` markers.
4. `python3 trace_numbers.py` — `paper_uk/NUMBERS_TRACE.md`.
5. `python3 paper_uk/build_docx.py` — `paper_uk/stattia_r19n_uk.docx`.

| Fig. | File | Script |
|---|---|---|
| 1, 2, 3, 16 | fig01_architecture, fig02_controller, fig03_pipeline, fig16_data_roles | fig_blocks.py |
| 4 | fig04_timeline | fig_history.py |
| 5–12 | fig05…fig12 | fig_results.py |
| 13–15 | fig13_timeline_slow, fig14_timeline_normal, fig15_timeline_drop | fig_behaviour.py |
