# Paper v2 ("fully defensible") — 8-seed results pack

**Evidence (read-only, frozen):** `_work/eval_ext5_merged/` — 320 result JSONs =
frozen isolated run `backend/heldout_isolated` (seeds 8/29/47/61) + pre-registered
extension `backend/heldout_isolated_ext` (seeds 13/37/71/91, protocol
`_work/ext_seed_protocol.md`); 10 scenarios x 8 seeds x 4 algorithms
(ewma_throughput, robust_mpc, bola_enhanced, advanced_full), 120 s sessions.
**Metric:** committed scorer formula `scripts/score_linear_qoe.py` — linear QoE
(Yin/Pensieve): `QoE = mean q(R_n) − mu·stall_s/N − mean|Δq|`, q = target bitrate
in Mb/s, mu = R_max = 16 (primary) and mu = 4.3 (sensitivity). All derived values
computed at full precision; rounding only at display.

**Regenerate everything:**
```
.venv-ml/bin/python3 scripts/score_linear_qoe.py _work/eval_ext5_merged      # committed-scorer headline check
.venv-ml/bin/python3 _work/v2/stats_8seed.py > _work/v2/stats_8seed.txt     # n=80 statistics
.venv-ml/bin/python3 _work/v2/build_paper_data_8seed.py                      # chart-data layer
.venv-ml/bin/python3 _work/v2/build_paper_charts_8seed.py                    # 12 figures -> _work/v2/charts_8seed/
```
Committed-scorer cross-check on the merged folder: **ML wins 9/10 at mu=R_max |
7/10 at mu=4.3 | rebuffering −95.3% | stall events −89.9%** (identical to the
recomputations below).

---

## Table 2 (v2) — Per-scenario linear QoE, mean over 8 held-out seeds (mu = R_max = 16)

Columns as in the v1 manuscript table. QoE at 2 dp, ML stall at 2 dp, delta at 1 dp
(v1 displayed 1 dp / 0 dp — round further if matching v1 style; all deltas were
computed from full-precision means, never from rounded cells).

| Scenario | Tier | EWMA | RobustMPC | BOLA+tel | Proposed ML | ML stall (s) | ML vs best |
|---|---|---|---|---|---|---|---|
| Stable Wi-Fi | easy | 7.73 | 9.43 | 9.43 | **9.80** | 0.00 | +4.0% |
| Office Wi-Fi | easy | 7.72 | 9.43 | 9.40 | **9.85** | 0.00 | +4.4% |
| Fake-Recovery Mobile | medium | 1.04 | 1.57 | 2.07 | **2.16** | 0.87 | +4.4% |
| Evening Congestion | medium | 3.08 | **6.28** | 6.11 | 6.03 | 0.00 | **−4.0%** |
| LTE/5G Handover | medium | −0.05 | 0.63 | 0.82 | **1.97** | 0.75 | +139.3% |
| Wi-Fi Roam (Cong. AP) | medium | 0.67 | 0.32 | 0.59 | **1.87** | 0.63 | +180.9% |
| DSL Crosstalk | hard | 0.74 | −0.96 | −0.88 | **1.89** | 0.13 | +155.9% |
| Stadium Collapse | hard | 1.37 | 2.16 | 1.83 | **3.54** | 1.00 | +63.4% |
| Starlink Obstruction | hard | 0.70 | −0.28 | −0.34 | **1.72** | 0.38 | +143.7% |
| Train-Tunnel Fades | hard | 0.55 | 1.50 | 1.42 | **2.74** | 0.00 | +83.0% |
| Suite: wins / tier-mean Δ | | | | | **9/10 win** | 3.75 s | E +4.2 M +80.2 H +111.5 |

Notes for the caption/prose:
- **Evening Congestion is the one negative cell** (−4.0% vs RobustMPC) — see the
  honest paragraph below; the v1 "10/10, every scenario" claims must become 9/10.
- The ML stall column is no longer all-zero as in v1: small residual stalls appear
  on Fake-Recovery (0.87 s), LTE/5G (0.75 s), Wi-Fi Roam (0.63 s), Stadium (1.00 s),
  Starlink (0.38 s), DSL (0.13 s) — suite total 3.75 s vs classical mean 80.32 s.
- Best classic per scenario: RobustMPC on Stable/Office/Evening/Stadium/Train-Tunnel;
  BOLA+tel on Fake-Recovery/LTE-5G; EWMA on Wi-Fi Roam/DSL/Starlink.

## Table 3 (v2) — Suite-aggregate metrics (mean of the 10 per-scenario 8-seed means; totals = sums)

| Metric (↑/↓ = better) | EWMA | RobustMPC | BOLA+tel | Proposed ML |
|---|---|---|---|---|
| Mean session linear QoE (Mb/s) ↑ | 2.35 | 3.01 | 3.05 | **4.16** |
| Total rebuffering, s ↓ | 19.0 | 112.7 | 109.2 | **3.8** |
| Total stall events ↓ | 5.0 | 22.0 | 21.3 | **1.6** |
| Time buffer < 2 s, % ↓ | 5.4 | 20.0 | 18.7 | **2.4** |
| Mean delivered bitrate, Mbps | 2.38 | 4.38 | 4.34 | 3.71 |
| Bitrate switches / session | 8.4 | 9.3 | 9.3 | 9.5 |
| QoE per Mbps ↑ | 0.99 | 0.69 | 0.70 | **1.12** |
| Per-decision latency, ms | 0.15 | 0.12 | 0.15 | 4.56 |
| Client CPU, % | 24.5 | 24.6 | 24.6 | 24.7 |

(Exact values behind the display rounding: ML QoE 4.1557 vs 2.3528 / 3.0080 /
3.0452; ML total stall 3.7514 s; ML events 1.625; classic-mean totals 80.3213 s
and 16.0833 events.)

## Headline sentence set (paste-ready, all recomputed at n = 80)

1. **Mean QoE.** "Across the ten-scenario suite the proposed controller attains a
   mean session linear QoE of **4.16 Mb/s**, versus **2.35 (EWMA), 3.01
   (RobustMPC) and 3.05 (BOLA+tel)** — **+36.5%** over the strongest classical
   baseline."
2. **Rebuffering.** "Total rebuffering across the suite falls from a classical
   mean of **80.3 s to 3.8 s** — a **95.3% reduction** (exact 95.33%); stall
   events fall from a classical mean of **16.1 to 1.6** per suite (**−89.9%**,
   exact 89.90%)." *(v1 said 97.6% / 92.3% at 4 seeds — update both.)*
3. **Wins.** "The proposed controller posts the highest mean QoE in **9 of 10
   scenarios** at mu = R_max; the single exception, Evening Congestion, is a
   −4.0% near-parity gap that is not statistically distinguishable at the
   per-scenario sample size (paired Wilcoxon on its 8 seeds, p = 0.38)."
4. **Significance (primary, mu = 16).** "Over the 80 paired (scenario, seed)
   sessions, the proposed controller's linear QoE is significantly higher than
   every baseline (two-sided Wilcoxon signed-rank, Benjamini–Hochberg FDR across
   the three tests): vs EWMA **+1.80 Mb/s** [95% bootstrap CI +1.62, +1.99],
   **p_adj = 2.4x10^-14**, higher in 80/80 sessions; vs RobustMPC **+1.15**
   [+0.90, +1.40], **p_adj = 4.2x10^-11**, 70/80; vs BOLA+tel **+1.11**
   [+0.85, +1.36], **p_adj = 4.2x10^-11**, 70/80."
5. **Stall-seconds tests.** "Paired per-session rebuffering change: **−10.9 s vs
   RobustMPC** (p = 4.3x10^-12), **−10.5 s vs BOLA+tel** (p = 5.7x10^-12),
   **−1.5 s vs EWMA** (p = 3.9x10^-5)."
6. **Sensitivity (mu = 4.3).** "Under the Pensieve weighting the controller wins
   **7 of 10** scenarios (losses: Fake-Recovery −6.9%, Evening Congestion −13.1%,
   Stadium −2.9%) and remains rank-significantly ahead of all three baselines
   (vs EWMA +1.65, p_adj = 2.4x10^-14, 80/80; vs RobustMPC +0.085, p_adj = 0.009,
   54/80; vs BOLA+tel +0.082, p_adj = 0.010, 52/80). Honest caveat for the text:
   vs RobustMPC and BOLA+tel the bootstrap CI of the **mean** paired difference
   straddles zero ([−0.04, +0.20] and [−0.05, +0.20]) — under stall-lenient
   weighting the correct claim is *parity-or-better against the strongest
   classics and a decisive win against EWMA*, not a broad superiority claim.
   Suite-aggregate mean QoE at mu = 4.3 still favours the ML: 4.19 vs 4.11
   (BOLA+tel) / 4.11 (RobustMPC) / 2.54 (EWMA)."
7. **Denominator-inflation note (re-checked at 8 seeds).** "Four scenarios'
   best-classical QoE is below 1 Mb/s — Wi-Fi Roam (0.67), Starlink (0.70),
   DSL Crosstalk (0.74), LTE/5G Handover (0.82) — so their percentage gains
   (+139% to +181%) sit on small denominators; the absolute ML gains there are
   **+1.20, +1.01, +1.15 and +1.15 Mb/s** respectively." *(Change vs the 4-seed
   disclosure: LTE/5G joins the list — its best classic fell from 1.03 to 0.82;
   at 4 seeds the sub-1 Mb/s set was Wi-Fi Roam 0.66 / Starlink 0.70 /
   DSL 0.72.)*

## Honest Evening Congestion paragraph (paste-ready)

> On the four originally frozen seeds, Evening Congestion was a +5.2% win for the
> proposed controller (6.51 vs 6.19 for RobustMPC, the best classic). On the four
> pre-registered extension seeds it is a −14.9% miss (5.55 vs 6.53 for BOLA+tel),
> and the pooled eight-seed result is **−4.0%** (ML 6.03 vs RobustMPC 6.28;
> BOLA+tel 6.11, EWMA 3.08). The per-seed gap to the best classic ranges from
> −1.62 to +1.60 Mb/s with the controller ahead on 2 of 8 seeds, and a paired
> Wilcoxon restricted to this scenario cannot distinguish the two (p = 0.38 vs
> RobustMPC; p = 0.31 vs the per-seed best-of-three) — this is a near-parity
> scenario whose sign flips with the seed draw, not a systematic deficit. The
> mechanism is transparent: mild evening congestion leaves enough headroom that
> RobustMPC and BOLA operate near their optimum (at the cost of 6.8 s and 7.9 s
> of mean rebuffering respectively), while the stall-averse learned policy keeps
> the scenario **stall-free on all eight seeds** but concedes a slightly lower
> quality rung. We therefore report 9 of 10 scenario wins and flag Evening
> Congestion as within-noise parity, and we retain the four-seed→eight-seed
> comparison in the text precisely because it shows why small per-scenario
> margins on few seeds should not be over-claimed.

Supporting facts if the reviewer digs: per-seed ML−best gaps: seed8 −0.55,
seed29 +1.60, seed47 −0.33, seed61 +0.44, seed13 −1.62, seed37 −1.06,
seed71 −0.25, seed91 −1.57. ML per-seed QoE range 4.81–6.98.

## What changed vs the 4-seed v1 numbers (for the diff-edit)

| Claim | v1 (4 seeds) | v2 (8 seeds) |
|---|---|---|
| Scenario wins, mu = 16 | 10/10 | **9/10** (Evening Congestion −4.0%) |
| Scenario wins, mu = 4.3 | 6/10 | **7/10** |
| Rebuffering reduction | 97.6% (2.0 s vs 81.8 s) | **95.3%** (3.8 s vs 80.3 s) |
| Stall-event reduction | 92.7% per v1 data layer (1.2 vs 16.3; the v1 docx prose says "−92.3%" — pre-existing drift, gone once updated) | **89.9%** (1.6 vs 16.1) |
| Mean QoE (ML / best classic) | 4.24 / 3.05 | **4.16 / 3.05** (+36.5%) |
| Wilcoxon n | 40 sessions | **80 sessions** (p_adj <= 4.2x10^-11 at mu=16) |
| Sub-1 Mb/s best-classic list | Wi-Fi Roam, Starlink, DSL | + **LTE/5G Handover** (0.82) |
| ML stall column | all 0.00 except LTE 0.25 / Roam 0.75 / DSL 0.25 / Starlink 0.75 | six scenarios 0.13–1.00 s, suite 3.75 s |

Note: at mu = 4.3 the win count *improved* 6→7 with more seeds (only Starlink
flipped, to a win at +14.2%; Evening Congestion was already a mu=4.3 loss at
4 seeds) — quote the 8-seed 7/10 only.

## Figure titles/labels changed in `_work/v2/charts_8seed/` (vs v1 `charts_v2/`)

1. `fig_qoe.png` — title: "Linear QoE by scenario (held-out seeds, mean)" →
   "**Linear QoE by scenario (mean over 8 held-out seeds)**".
2. `fig_improvement.png` — title: "Per-scenario advantage of the Proposed ML over
   the best classical baseline" → "**Per-scenario QoE delta of the Proposed ML vs
   the best classical baseline (positive in 9 of 10)**"; Evening Congestion now a
   grey **−4%** bar.
3. `fig_stall.png` — title percentage (data-driven) now reads "ML cuts total
   rebuffering **95%**" (was 98%).
4. `fig_aggregate.png` — suptitle: "(10 scenarios, held-out seeds)" →
   "**(10 scenarios × 8 held-out seeds)**".
5. `fig_gap.png` — bars now computed from full-precision (un-pre-rounded) grand
   totals, stall-events bar exact: **+36 / +80 / +68 / +57 / +60%**; the title
   "On every key metric, the Proposed ML outperforms the strongest classical
   baseline" is **retained only after a runtime check that every bar is positive**
   (true at 8 seeds; script falls back to neutral wording otherwise).
6. `fig_frontier.png` — "ideal corner" annotation position now computed from the
   data (was hardcoded to 4-seed coordinates).
7. All other titles/labels unchanged; every plotted value updated to the 8-seed
   data (fig_bitrate, fig_qoe_tier, fig_radar, fig_components, fig_efficiency,
   fig_heatmap, fig_aggregate values).

## Deliverable paths

- `_work/v2/stats_8seed.txt` (+ generator `_work/v2/stats_8seed.py`)
- `_work/v2/paper_data_8seed.json` (+ rich `_work/v2/paper_data_lin_8seed.json`,
  generator `_work/v2/build_paper_data_8seed.py`)
- `_work/v2/charts_8seed/` — 12 figures (generator `_work/v2/build_paper_charts_8seed.py`)
- `_work/v2/v2_results_text.md` — this file
