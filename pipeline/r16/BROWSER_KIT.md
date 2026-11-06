# R16 browser-screen kit (one fcabr tree, three off-by-default variant families)

Base = frozen R15 configuration `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch` (frozen tree `b92fedbae67c7104`, `fcabr.frozen.verify` = []; unchanged).
Every variant is an overlay; the screen's `--config` takes any name below (resolver: `fcabr/variants/named.py`).

| arm | config name | family / overlay | source |
|---|---|---|---|
| R15 (base) | `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch` | plain | frozen |
| C1 δ0.3 | `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch_bm0.3` | buffer_margin, `configs/margin/c1_bm0.3.json` | W3 srch_bm (cand15 c09) |
| C1 δ0.6 | `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch_bm0.6` | buffer_margin, `configs/margin/c1_bm0.6.json` | W3 srch_bm (cand15 c10) |
| C2a | `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch_bro0.0188` | browser_risk, `configs/srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch_bro0.0188.json` | claude/r16-c2 cbeea939 (unchanged) |
| C2b | `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch_bro0.0188_lrs0.96` | browser_risk | claude/r16-c2 (unchanged) |
| C4 c15 | `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch_rfB4_m0.2` | refill, `configs/refill/c4_c15_rfB4_m0.2.json` | claude/r16-c4 b381c3b2 |
| C4 c16 (ablation) | `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch_rfB4_m0` | refill, `configs/refill/c4_c16_rfB4_m0.json` | claude/r16-c4 |

Changes vs claude/r16-c2: C4's refill.py/test/configs added (its overlays moved to `configs/refill/`, `VARIANTS` path
the only edit in refill.py); new `variants/buffer_margin.py` (C1) + test; new `variants/named.py`; screen.py and
manifest.py import build_named / tree_sha256 from `named` (browser_risk names keep browser_risk's own hashes).

Checks (this commit): `python3 -m pytest tests/` = 75 passed, 5 skipped; the 8 failed + 40 errors are the same set as on
claude/r16-c2 itself (missing `forecaster_f100_*.npz`, not shipped in this tree). Variant tests: test_buffer_margin.py
(off bit-identical incl. wrapped, on changes only the planner buffer, shipped files, resolver over all 6 variants),
test_refill.py, test_browser_risk.py: 17 passed. C1 parity: fcabr `_bm0.3` vs W3 run_screen2 c09_R15_bm0.3 on SEL
windows i < 8 (sim15, no fidelity profile): 8/8 rows identical (m, st); the margin changes 6/8 rows vs plain R15.
