# A — Evidence & Claims Chain Audit (hostile referee), 2026-07-15

**Papers audited**
- **P1 (v2, 8-seed):** `scopus/final_versions/Makohon_ABR_HeraldKhNU_v2_20260715.docx`
- **P2 (twins, 4-seed):** `scopus/final_versions/Makohon_ABR_Scopus-style_FINAL_20260617.docx` (last edited 2026-07-11; git `c279c28`)

**Method.** Full text extracted from both docx via python3+zipfile+regex (373 / 483 paragraphs). Every numeric claim traced to raw evidence and **recomputed independently from the raw result JSONs** (own re-implementation of the linear-QoE formula from the papers' Eq. 7–8 text; scipy Wilcoxon; own BH-FDR; own 10k-bootstrap with fixed RNG) — not by trusting `scripts/score_linear_qoe.py`, `_work/v2/stats_8seed.txt`, or `scopus/heldout_scores.json`, which were then compared against. Evidence dirs treated **read-only** throughout. Recompute script + output: session scratchpad (`audit_recompute.py`, `recompute_out.txt`).

**Evidence chain (as declared and as found)**
- P1: `_work/eval_ext5_merged/` (320 JSONs) = `backend/heldout_isolated` (seeds 8/29/47/61) ∪ `backend/heldout_isolated_ext` (seeds 13/37/71/91); stats `_work/v2/stats_8seed.txt` (`stats_8seed.py`); data layer `_work/v2/paper_data_8seed.json`; charts `_work/v2/charts_8seed/`.
- P2: `backend/heldout_isolated` (160 JSONs); committed score snapshot `scopus/heldout_scores.json`; statistics `_work/paper_isolated_stats.txt` (`_work/scripts/isolated_paper_stats.py`). Note: `_work/paper_stats.txt` (2026-06-27) is a **different era** (model_7of10_regimeaware, 7-algo + synthetic suite) and is *not* a source of any number in either paper — confirmed by inspection.
- Model: `paper_artifacts/isolated_image_snapshot/models_v1/` (model 968f1aa80453458e, trained 2026-06-23T20:50:36Z); policy `paper_artifacts/isolated_image_snapshot/abr/advancedPolicy.js`; provenance `backend/heldout_isolated/PROVENANCE.md`, `backend/heldout_isolated_ext/PROVENANCE.md`, `_work/ext_seed_protocol.md`, `REPRODUCE.md`.

**VERDICTS (details in §8):**
- **P1 (v2 8-seed): PASS — every numeric claim reproduces from frozen evidence; disclosures are the strongest I have seen in this project; MINOR/NOTE items only (one abstract "≤" bound off in the 2nd significant digit, one figure-caption comparator gloss, missing clustering caveat, missing artifact link).**
- **P2 (twins 4-seed): PASS-WITH-RESERVATIONS — every numeric claim reproduces under its pre-declared 4-seed protocol and Section 9 discloses the 8-seed robustness result accurately; but the "10 of 10" headline appears ~12 times (incl. abstract and conclusion) with no local pointer to the Section-9 caveat, and the dev-familiarity of the four headline seeds is not disclosed. Fixable with 2–3 sentences.**

---

## 1. Integrity of the evidence chain — every check and result

| # | Check | Result |
|---|---|---|
| I-1 | `shasum -a 256 -c _work/logs/heldout_isolated_frozen.sha256` against `backend/heldout_isolated/` | **PASS — 161/161 OK** (160 JSONs + PROVENANCE.md), 0 mismatches, exit 0 |
| I-2 | Merged = union: md5 of every JSON in `_work/eval_ext5_merged` (320) vs `heldout_isolated` (160) + `heldout_isolated_ext` (160) | **PASS** — 320 = 160+160; 0 filename overlap between the two source dirs; 0 files missing from merged; 0 extra files in merged; **0 md5 mismatches** |
| I-3 | Ext dir provenance | **PASS** — `backend/heldout_isolated_ext/PROVENANCE.md` present; declares pre-registration commit `46c8ad2`, frozen image id `01fa487ab9ba`, run window, and the commitment to report regardless of outcome |
| I-4 | Ext dir tamper-evidence | **NOTE** — no standalone sha256 manifest for the ext dir (the frozen-dir manifest covers only `heldout_isolated`); mitigation: all 161 ext files are **git-tracked** (`git ls-files` = 161) and the working tree is clean; merged-dir md5 identity (I-2) provides a second fixture |
| I-5 | Git status of both evidence dirs | **PASS** — both fully tracked (161 files each), `git status --porcelain` empty |
| I-6 | Session sanity across all 320 JSONs | **PASS** — 10 profiles × 8 seeds × 4 algos exactly; every session `duration_sec=120` with 120 ticks; `metadata.algo` = filename algo; `summary.mean_bitrate` present in 320/320 |
| I-7 | Model provenance | **PASS** — model card `model_metadata.json`: model_version `968f1aa80453458e`, onnx sha256 `968f1aa8…eae797` (= PROVENANCE), trained 2026-06-23T20:50:36Z, i.e. before the 21:00–22:29 ML pass; ext PROVENANCE pins the same image id and states image-id guard before every cell |
| I-8 | Training/eval seed disjointness | **PASS** — model card: 840 training runs, distinct seeds exactly **{7, 42, 123, 999}**; zero overlap with eval seeds {8,29,47,61,13,37,71,91}. (The 2026-07-15 data-legitimacy audit additionally verified training-vs-eval `trace_hash` intersection = ∅ — a renumbering-proof check.) |
| I-9 | Pre-registration of the extension | **PASS (documentary)** — `_work/ext_seed_protocol.md` committed `46c8ad2` (2026-07-09 03:32) ~2 min before the first run (03:34); seed rule {13,37,71,91} = `HELDOUT_GUARD` FROZEN-TEST reserve present since the repo's initial commit (2026-06-25). Caveat: git history starts 2026-06-25 (squashed), so the *original* Jun-23 freeze is reconstructed by the Jul-2 audit, not contemporaneously committed; frozen image id verified documentarily (Docker daemon down), corroborated by zero guard-failures in the runner log |
| I-10 | Scorer determinism / independence | **PASS** — my independent implementation of Eq. 7–8 reproduces every printed cell of both papers' Tables 2–3 at displayed precision (see §2–§3); the committed scorer and `stats_8seed.py` use the identical formula (`q = target_bitrate/1000`, per-second normalisation, μ ∈ {16, 4.3}) |

---

## 2. Paper P1 (v2, 8-seed) — claim → evidence → verdict

Evidence: independent recompute over `_work/eval_ext5_merged` (n = 80 sessions/algorithm). "Recomputed" column is my value at full precision; verdict compares to the printed claim.

### 2.1 Abstract (UA + EN — numerically identical) and Conclusions

| Claim | Recomputed | Verdict |
|---|---|---|
| Highest mean QoE in **9 of 10** scenarios | 9/10 at μ=16 | ✅ |
| Mean QoE **4.16** vs **2.35** (EWMA), **3.01** (RobustMPC), **3.05** (BOLA) | 4.1557 / 2.3528 / 3.0080 / 3.0452 | ✅ |
| Paired Wilcoxon over 80 sessions, **all adjusted p ≤ 4.2×10⁻¹¹** | max adjusted p = **4.2488×10⁻¹¹** | ⚠️ NOTE N-1: bound is off in the 2nd significant digit (4.2488 > 4.2); built from the stats file's 2-sig-fig display. Should read ≤ 4.3×10⁻¹¹ (or ≤ 5×10⁻¹¹) |
| Total stall −**95.3%** (**3.75 s** vs classical mean **80.3 s**) | 95.33% (3.7514 vs 80.3213) | ✅ |
| Stall events −**89.9%** | 89.90% (1.625 vs 16.0833) | ✅ |
| **4.56 ms** per decision, client-side | 4.558 ms (mean of per-tick `inference_latency_ms`, ML sessions) | ✅ |
| Evening congestion: −**4.0%** vs best classic, **p = 0.38**, ML only stall-free method on all 8 seeds | −3.96%; Wilcoxon n=8 vs RobustMPC p = 0.3828; ML stall = 0.0 on 8/8 seeds (MPC 6.77 s, BOLA 7.87 s mean) | ✅ |
| n = **80** paired (scenario, seed) sessions; 8 held-out seeds/scenario | 10×8×4 = 320 files, 80 pairs/baseline | ✅ |
| Conclusions: "+36.5% over the strongest classic" | +36.47% (4.1557/3.0452) | ✅ |

### 2.2 Architecture / training claims vs artifacts

| Claim | Evidence | Verdict |
|---|---|---|
| 44 causal features; groups (9/8/4/5/4/4/3/3/4)=44 | model card `feature_order` (44 names) maps **1:1** onto the nine groups — checked name-by-name (throughput ×9 incl. harmonic/median/cv/margin/safe-capacity/delivered-bitrate; buffer ×8; RTT ×4; queue/jitter/loss/xtraffic/queue-pressure ×5; stall ×4; switch/HLS ×4; pressure/headroom/fake-recovery ×3; QoE ×3; cpu/ram/download-time/inference-latency ×4) | ✅ |
| Input [1,10,44]; ten-step window | `feature_schema.window = 10` | ✅ |
| 2-layer LSTM, hidden 128; additive attention; dropout 0.18 | `training_config.hidden=128`; trainer `LSTM_DOPOUT` default "0.18"; attention = Linear(128,128)→tanh→Linear(128,1)+softmax (train_models.py 615–719) | ✅ |
| "Five linear heads" | heads are small 2-layer MLPs (Linear(128,96)→Linear(96,·)) on a shared trunk | ⚠️ NOTE N-2 (simplification; twins §5.1 has the same phrase) |
| Predictor = 8-s-ahead throughput/buffer/RTT/queue-pressure | `future_offset = 8`; `future_targets` = those 4 + 2 drop/recovery flags (v2 omits the 2 flags; twins §5.1 mentions them) | ✅ / NOTE |
| Scale constants 18000 kb/s, 1200 ms, 15 s, 4 s, ratio 6; fixed train=serve | `normalization.feature_scale`: 18000.0, 1200.0, 15.0, 4.0, 6.0 all present; deployment-fixed | ✅ |
| Loss: clip 0.16; coefficients critic 0.28 / predictor 0.26 / action-value 4.60 / stall-risk 2.50; actor = supervised 2.55 + PPO 0.12; BCE pos-weight 3.0; GAE γ=0.99, λ=0.97; entropy annealed | model card: clip 0.16, γ 0.99, λ 0.97, action_value_coef 4.6, supervised 2.55, ppo 0.12 ✅. CRITIC_COEF 0.28, PREDICTOR_COEF 0.26, STALL_RISK_COEF 2.50, POS_WEIGHT 3.0, entropy-anneal — verified in **current** `ml/train_models.py` (not stamped in the era model card) | ✅ with NOTE N-3: current trainer post-dates the frozen model (adds a predictor-flag BCE term, coef 2.00, from the Jun-25 foresight fix, absent from Eq. 13); the coefficient set is consistent everywhere it *is* recorded, but the era trainer is not byte-recoverable (git starts Jun-25) |
| AdamW lr 8×10⁻⁵, wd 2×10⁻⁵, batch 1024, ≤70 epochs, patience 35, best checkpoint kept | model card lr 8e-05, minibatch 1024, epochs 70; trainer `weight_decay=2e-5`, `PATIENCE` default 35, AdamW; best epoch = 66 (< 70, consistent with early-stop regime) | ✅ |
| Stall-risk AUC **0.9989** | model card `best_metrics.stall_risk_auc = 0.998892…` | ✅ (validation-split AUC; NOTE N-4: not re-measured on the held-out eval — papers do not claim otherwise) |
| Ladder 0.2/0.4/0.8/1.5/3/6/10/16 Mb/s, 8 rungs | `feature_schema.bitrates = [200,…,16000]`; scorer LADDER identical | ✅ |
| Decision rule 0.80·π + 0.20·Q | frozen `advancedPolicy.js:2205` `0.80 * p + 0.20 * a` | ✅ |
| Over-commit cap: collapseRate>0.2, b<10, stallRisk>0.15, rung>L[5] → L[5] | frozen policy 2133–2136, exact constants | ✅ (code also fires when stallRisk is unavailable — `null ||` — an abstraction gap) |
| Capture climb: a*≤held, capCap≥2×held, b≥0.5·bufMax, Δcong<0.10, ≥2 ticks → +1 rung | frozen policy 1256–1266: identical gates, `_stretchTicks >= 2` | ✅ with NOTE N-5: code additionally has a **multi-rung fast capture** (capCap ≥ 4×held & b ≥ 0.6·ceiling jumps to the highest rung within 0.85·cap) not described in Eq. 12/Algorithm 1; and "bufMax" in code is the *session-measured* buffer ceiling, not the player's forward-buffer target |
| μ = R_max primary; μ = 4.3 sensitivity; identical metric for all | scorer/stats: MU = 16.0 / 4.3, one formula for all algos | ✅ |
| Seeds 8/29/47/61 first-frozen + pre-registered ext 13/37/71/91 in identical frozen container | PROVENANCE ×2 + ext protocol + image-id guard | ✅ (see finding F-2 on dev-familiarity wording) |

### 2.3 Table 2 (per-scenario linear QoE, μ = R_max, 8-seed means) — all 70 cells

Recomputed (full precision) vs printed (2 dp). **Every cell matches at displayed precision.**

| Scenario | EWMA | RobustMPC | BOLA+tel | ML | ML stall | ML vs best |
|---|---|---|---|---|---|---|
| Stable Wi-Fi | 7.726→**7.73** | 9.430→**9.43** | 9.429→**9.43** | 9.804→**9.80** | 0.000→**0.00** | +4.0% ✅ |
| Office Wi-Fi | 7.717→**7.72** | 9.428→**9.43** | 9.399→**9.40** | 9.847→**9.85** | 0.000→**0.00** | +4.4% ✅ |
| Fake-Recovery | 1.036→**1.04** | 1.571→**1.57** | 2.070→**2.07** | 2.162→**2.16** | 0.874→**0.87** | +4.4% ✅ |
| Evening Cong. | 3.075→**3.08** | 6.280→**6.28** | 6.108→**6.11** | 6.031→**6.03** | 0.000→**0.00** | −4.0% ✅ |
| LTE/5G | −0.049→**−0.05** | 0.629→**0.63** | 0.822→**0.82** | 1.967→**1.97** | 0.751→**0.75** | +139.3% ✅ |
| Wi-Fi Roam | 0.665→**0.67** | 0.320→**0.32** | 0.586→**0.59** | 1.869→**1.87** | 0.626→**0.63** | +180.9% ✅ |
| DSL Crosstalk | 0.737→**0.74** | −0.959→**−0.96** | −0.875→**−0.88** | 1.887→**1.89** | 0.125→**0.13** | +155.9% ✅ |
| Stadium | 1.367→**1.37** | 2.164→**2.16** | 1.829→**1.83** | 3.536→**3.54** | 1.001→**1.00** | +63.4% ✅ |
| Starlink | 0.704→**0.70** | −0.281→**−0.28** | −0.339→**−0.34** | 1.715→**1.72** | 0.375→**0.38** | +143.7% ✅ |
| Train-Tunnel | 0.549→**0.55** | 1.497→**1.50** | 1.423→**1.42** | 2.739→**2.74** | 0.000→**0.00** | +83.0% ✅ |
| Suite row | — | — | — | **9/10 win** ✅ | 3.7514→**3.75 s** ✅ | E +4.20 / M +80.16 / H +111.50 → **+4.2/+80.2/+111.5** ✅ |

- Tier-mean Δ definition = mean of per-scenario delta% within tier (matches builder). ✅
- Table-2/3 footnote "percentages computed on unrounded per-seed means" present. ✅ (closes the earlier F-03 rounding audit item)
- dsl ML stall prints 0.13 for exact 0.125 — half-up display; immaterial. NOTE.
- Results ¶1 denominator disclosure: best-classic < 1 Mb/s in exactly 4 scenarios — Roam 0.665→**0.67**, Starlink 0.704→**0.70**, DSL 0.737→**0.74**, LTE 0.822→**0.82** ✅; absolute gains +1.204→**+1.20**, +1.012→**+1.01**, +1.149→**+1.15**, +1.145→**+1.15** ✅; "+139% to +181%" = observed 139.3–180.9 ✅.

### 2.4 Table 3 (suite aggregates) — all 36 cells

| Metric | EWMA | RobustMPC | BOLA+tel | ML |
|---|---|---|---|---|
| Mean QoE | 2.3528→**2.35** ✅ | 3.0080→**3.01** ✅ | 3.0452→**3.05** ✅ | 4.1557→**4.16** ✅ |
| Total rebuffering (s) | 19.048→**19.0** ✅ | 112.709→**112.7** ✅ | 109.207→**109.2** ✅ | 3.7514→**3.75** ✅ |
| Total stall events | 5.00→**5.0** ✅ | 22.00→**22.0** ✅ | 21.25→**21.3** ✅ | 1.625→**1.6** ✅ |
| Time buffer <2 s (%) | 5.437→**5.4** ✅ | 20.031→**20.0** ✅ | 18.740→**18.7** ✅ | 2.353→**2.4** ✅ |
| Mean bitrate (Mb/s) | 2.3825→**2.38** ✅ | 4.3829→**4.38** ✅ | 4.3453→**4.35** ✅ (prior 4.34 slip fixed) | 3.7057→**3.71** ✅ |
| Switches / session | 8.375→**8.4** ✅ | 9.300→**9.3** ✅ | 9.338→**9.3** ✅ | 9.469→**9.5** ✅ |
| QoE per Mb/s | 0.9875→**0.99** ✅ | 0.6863→**0.69** ✅ | 0.7008→**0.70** ✅ | 1.1214→**1.12** ✅ |
| Latency (ms) | 0.1531→**0.15** ✅ | 0.1230→**0.12** ✅ | 0.1451→**0.15** ✅ | 4.558→**4.56** ✅ |
| Client CPU (%) | 24.483→**24.5** ✅ | 24.614→**24.6** ✅ | 24.583→**24.6** ✅ | 24.737→**24.7** ✅ |

Prose around Table 3: "36.5% advantage" ✅ (36.47); "95.3% vs classical mean 80.3" ✅; "1.6 vs 16.1, 89.9%" ✅ (16.083); "2.4% vs 20.0/18.7" ✅; "3.71 vs 4.38/4.35" ✅; "1.12 vs 0.69–0.70" ✅; "six scenarios retain 0.13–1.00 s" ✅ (exactly six non-zero: 0.125, 0.874, 0.751, 0.626, 1.001, 0.375). Quality-stability ¶: EWMA **5.1×** (5.078), MPC **30×** (30.04), BOLA **29×** (29.11) more rebuffering than ML ✅.

### 2.5 Statistics paragraph (μ = R_max), n = 80

| Test | Claimed | Recomputed | Verdict |
|---|---|---|---|
| vs EWMA | +1.80 [+1.62, +1.99], adj p = 2.4×10⁻¹⁴, 80/80 | +1.8030 [+1.6202, +1.9936], BH p = 2.3538×10⁻¹⁴, 80/80 | ✅ |
| vs RobustMPC | +1.15 [+0.90, +1.40], adj p = 4.2×10⁻¹¹, 70/80 | +1.1477 [+0.8978, +1.4023], BH p = 4.2488×10⁻¹¹, 70/80 | ✅ (see N-1) |
| vs BOLA+tel | +1.11 [+0.85, +1.36], adj p = 4.2×10⁻¹¹, 70/80 | +1.1105 [+0.8530, +1.3615], BH p = 4.2488×10⁻¹¹, 70/80 | ✅ |
| Stall vs RobustMPC | −10.9 s, p = 4.3×10⁻¹² | −10.8957, p = 4.26×10⁻¹² | ✅ (raw, uncorrected — see M-5) |
| Stall vs BOLA+tel | −10.5 s, p = 5.7×10⁻¹² | −10.5456, p = 5.69×10⁻¹² | ✅ |
| Stall vs EWMA | −1.5 s, p = 3.9×10⁻⁵ | −1.5296, p = 3.94×10⁻⁵ | ✅ |

### 2.6 μ = 4.3 sensitivity

| Claim | Recomputed | Verdict |
|---|---|---|
| Wins **7 of 10**; losses Fake-Recovery −6.9%, Evening −13.1%, Stadium −2.9% | 7/10; −6.86%, −13.10%, −2.86% | ✅ |
| vs EWMA +1.65, adj p = 2.4×10⁻¹⁴, 80/80 | +1.6538, 2.3538×10⁻¹⁴, 80/80 | ✅ |
| vs RobustMPC +0.085, adj p = 0.009, 54/80 | +0.0854, BH 0.00898, 54/80 | ✅ |
| vs BOLA+tel +0.082, adj p = 0.010, 52/80 | +0.0823, BH 0.0101, 52/80 | ✅ |
| CIs straddle zero: (−0.04, +0.20) and (−0.05, +0.20) → "parity-or-better" claim | [−0.0432, +0.2014] (MPC), [−0.0507, +0.2018] (BOLA) | ✅ — exemplary honesty: paper downgrades its own claim |
| Aggregate μ=4.3 QoE: 4.19 vs 4.11 / 4.11 / 2.54 | 4.1924 vs 4.1100 (BOLA) / 4.1069 (MPC) / 2.5385 (EWMA) | ✅ |
| Rebuffering reduction holds at both weights | stall metric is μ-independent | ✅ (trivially true) |

### 2.7 Table 4, Figs 7–10

- Table 4 rows QoE/stall/latency = Table 3 values ✅. Worst-case scenario QoE: **−0.05 / −0.96 / −0.88 / 1.72** = min per-scenario means −0.049 (EWMA, LTE), −0.959 (MPC, DSL), −0.875 (BOLA, DSL), 1.715 (ML, Starlink) ✅. "Scenarios won 0/1/0/9" ✅ (MPC wins Evening). "O(rungs^H)" / "O(1)" qualitative ✅. "two orders of magnitude inside the one-second budget" = 1000/4.56 ≈ 219× ✅. "about 25% client CPU" = 24.74 ✅.
- Fig. 8 caption: **+36% / +80% / +68% / +57% / +60%** — recomputed from full-precision grand values: +36.5 (QoE vs best-QoE classic), −80.3 (stall vs best-stall classic EWMA), −67.5 (events vs EWMA), −56.7 (buffer<2s vs EWMA), +60.0 (QoE/Mb/s **vs MPC/BOLA**). All five numbers correct as computed by the chart builder, and the in-figure bar label says "QoE per Mbps vs MPC/BOLA". ⚠️ MINOR M-4: the caption's blanket phrase "over the strongest classical baseline on each key metric" fits bars 1–4 (per-metric best classic) but not bar 5 — the per-metric best classic on efficiency is EWMA (0.988), against which the gap is +13.6%, not +60%.

### 2.8 Mechanism & hardest cases

- Mechanism %: LTE +139.3 / DSL +155.9 / Train +83.0 / Roam +180.9 / Starlink +143.7 / Stadium +63.4 — all = Table 2 ✅.
- Fake-Recovery: ML 2.162 vs BOLA 2.070 (**2.16 vs 2.07, +4.4%**) with **0.87 s** residual ✅ (recomputed 2.1619/2.0704/+4.42%/0.874). "one of its narrowest wins" — accurate (narrowest positive is Stable Wi-Fi +4.0, then Fake/Office +4.4) ✅.
- Evening Congestion paragraph: 4-seed **+5.2%** (6.51 vs 6.19 MPC) ✅ (6.5103/6.1881/+5.21); ext **−14.9%** (5.55 vs 6.53 BOLA) ✅ (5.5518/6.5275/−14.95); pooled **−4.0%** (6.03 vs 6.28; BOLA 6.11, EWMA 3.08) ✅; per-seed gap **−1.62 … +1.60**, ahead **2/8** ✅ (gaps −0.547, +1.596, −0.326, +0.436, −1.624, −1.056, −0.247, −1.569); **p = 0.38** vs MPC ✅ (0.3828, n=8), **p = 0.31** vs per-seed best-of-3 ✅ (0.3125); MPC **6.8 s** / BOLA **7.9 s** mean rebuffering ✅ (6.769/7.867); ML stall-free 8/8 ✅.
- Scope & limitations (i)–(iv): 95.3% ✅; 9/10 and 7/10 ✅; 3.75 s residual on six scenarios at 0.13–1.00 s ✅.

**P1 numeric-claim summary: 100% of enumerated claims reproduce from the frozen evidence; the only deviations are display-convention nits (N-1, 0.125→0.13).**

---

## 3. Paper P2 (twins, 4-seed) — claim → evidence → verdict

Evidence: independent recompute over `backend/heldout_isolated` (n = 40); cross-checked against the committed snapshot `scopus/heldout_scores.json` (byte-stable since 2026-06-23, re-verified 2026-07-02) and `_work/paper_isolated_stats.txt`. My recompute matches the snapshot everywhere (snapshot's delta% differ in the 1st decimal on 4 scenarios because it derives them from 3-dp rounded means — e.g. 149.3 vs my unrounded 149.36; no printed claim is affected).

### 3.1 Abstract

| Claim | Recomputed | Verdict |
|---|---|---|
| Highest mean QoE **4.2 vs 2.3, 3.0, 3.0** | 4.2399 / 2.2635 / 2.9866 / 3.0464 | ✅ |
| **Wins 10 of 10** scenarios | 10/10 at μ=16 on seeds 8/29/47/61 | ✅ under its protocol — ⚠️ see MAJOR F-1 (no robustness caveat anywhere near the claim) |
| Wilcoxon over **forty** sessions, **all p ≤ 3.3×10⁻⁷** FDR-corrected | max BH p = 3.2528×10⁻⁷ | ✅ (bound holds, unlike P1's N-1) |
| Stall −**97.6%** (**2.0 s** vs classical mean **81.8 s**) | 97.55% (2.0038 vs 81.7998) | ✅ |
| Stall events −**92.3%** | 92.35% (1.25 vs 16.333) | ✅ |
| **4.2 ms** per decision | 4.241 ms | ✅ |

### 3.2 Table 2 (μ = R_max, 4-seed means) — all cells

Every printed 1-dp cell matches recompute: EWMA 7.6/7.8/0.8/2.7/0.0/0.7/0.7/1.1/0.7/0.6; MPC 9.4/9.4/1.5/6.2/0.6/0.2/−1.3/2.6/−0.1/1.4; BOLA 9.4/9.4/2.3/5.7/1.0/0.6/−1.2/2.1/−0.4/1.5; ML 9.8/9.9/2.3/6.5/2.0/1.9/1.8/3.8/1.5/2.9. ML stall column 0.00/0.00/0.00/0.00/0.25/0.75/0.25/0.00/0.75/0.00 ✅ (exact 0.252/0.752/0.250/0.750). Delta column +4/+5/+0/+5/+93/+184/+149/+48/+111/+98 ✅ (exact 3.8/5.1/0.54/5.2/93.1/184.6/149.4/47.9/111.1/97.9). Suite row "10/10 win", "2 s" (2.0038), tier means **E+4 M+71 H+102** (4.46/70.88/101.56) ✅. Footnote "+0% denotes a positive margin smaller than the rounding step" — honest display of the +0.54% fake-recovery margin ✅.

### 3.3 Table 3 (suite aggregates) — all cells

| Metric | EWMA | RobustMPC | BOLA+tel | ML |
|---|---|---|---|---|
| Mean QoE | 2.2635→**2.26** ✅ | 2.9866→**2.99** ✅ | 3.0464→**3.05** ✅ | 4.2399→**4.24** ✅ |
| Rebuffering (s) | 22.510→**22.5** ✅ | 113.920→**113.9** ✅ | 108.969→**109.0** ✅ | 2.0038→**2.0** ✅ |
| Stall events | 5.25→**5.2** ✅ | 22.0→**22.0** ✅ | 21.75→**21.8** ✅ | 1.25→**1.2** ✅ |
| Buffer <2 s (%) | 5.63→**5.6** ✅ | 21.04→**21.0** ✅ | 18.04→**18.0** ✅ | 2.02→**2.0** ✅ |
| Bitrate (Mbps) | 2.341→**2.34** ✅ | 4.398→**4.40** ✅ | 4.317→**4.32** ✅ | 3.741→**3.74** ✅ |
| Switches | 8.35→**8.3** ✅ | 9.35→**9.3** ✅ | 9.32→**9.3** ✅ | 9.28→**9.3** ✅ |
| QoE/Mbps | 0.967→**1.0** ✅ | 0.679→**0.7** ✅ | 0.706→**0.7** ✅ | 1.133→**1.1** ✅ |
| Latency (ms) | 0.153→**0.2** ✅ | 0.127→**0.1** ✅ | 0.204→**0.2** ✅ | 4.241→**4.2** ✅ |
| CPU (%) | 24.33→**24.3** ✅ | 24.42→**24.4** ✅ | 24.40→**24.4** ✅ | 24.69→**24.7** ✅ |

§6.2 prose: 97.6% / 81.8 s ✅; "1.2, −92.3%" ✅; "2.0% vs 21.0–18.0%" ✅; "3.74 vs 4.40–4.32" ✅; §2 "least rebuffering of the three classics (**23 s**)" vs Table 3's 22.5 — same number at different roundings (NOTE N-6).

### 3.4 §6.5 statistics — all values

| Claim | Recomputed | Verdict |
|---|---|---|
| Per-scenario improvement mean & median **both near +70%**, positive 10/10, range **+0% to +184%** | mean 69.87, median 70.49, min +0.54 (displayed +0%), max +184.6 | ✅ |
| **11.2×** less rebuffering than EWMA, **56.9×** than RobustMPC | 22.510/2.0038 = **11.23×** ✅; 113.920/2.0038 = **56.85×** → 56.8×; 56.9 arises from rounded 113.9/2.0 | ✅ / NOTE N-7 |
| +1.98 EWMA / +1.25 MPC / +1.19 BOLA, all p ≤ 3.3×10⁻⁷ BH, CIs exclude zero, ahead 36–40/40 | +1.9766 (BH 1.07×10⁻⁷, 40/40, CI [+1.70,+2.27]); +1.2532 (BH 3.25×10⁻⁷, 36/40, [+0.91,+1.61]); +1.1936 (BH 2.37×10⁻⁷, 36/40, [+0.87,+1.53]) | ✅ |
| Stall: −2.1 s EWMA p = 5.1×10⁻⁴; −10.7 BOLA p = 1.2×10⁻⁶; −11.2 MPC p = 7.9×10⁻⁷ | −2.0506 (5.15×10⁻⁴); −10.6965 (1.17×10⁻⁶); −11.1916 (7.94×10⁻⁷) | ✅ (raw p, uncorrected — M-5) |
| μ = 4.3: significant vs all three, **FDR p ≤ 0.021**; win count **6 of 10** | BH p: 0.0208 / 1.07×10⁻⁷ / 0.0208; 6/10 (losses fake −6.4, home −5.6, stadium −1.1, starlink −1.9) | ✅ — and at 4 seeds the μ=4.3 CIs *do* exclude zero ([+0.019,+0.275], [+0.021,+0.295]), so P2 needed no CI-straddle caveat; the straddle only appears at 8 seeds and P1 discloses it there. Consistent. |
| "every percentage above +100% occurs where the best classical score is below 1 Mb/s" | >100%: DSL(0.722), Starlink(0.703), Roam(0.660) — all < 1; LTE is +93% | ✅ |
| absolute differences "+0.8 to +1.2 Mb/s" on those traps | 0.780 / 1.078 / 1.217 | ✅ |

### 3.5 Table 4 / Table 5 / §7

Table 4: QoE & stall rows = Table 3 ✅; worst-case QoE **0.05 / −1.30 / −1.24 / 1.48** = 0.047 (EWMA, LTE) / −1.305 (MPC, DSL) / −1.242 (BOLA, DSL) / 1.483 (ML, Starlink) ✅; compute row 0.15/0.13/0.20/4.2 ms = 0.153/0.127/0.204/4.241 ✅; "Scenarios won – / – / – / 10" ✅. Table 5: "AUC 0.9989; 10/10" ✅; "QoE 4.24 vs 3.05, +39%" ✅ (+39.18); "1.13 QoE/Mbps vs 0.68–0.71, +60%" ✅ (1.133 vs 0.679/0.706, +60.5 vs BOLA); "stall −98%; worst QoE 1.48 vs −1.30; ~41× less rebuffering" ✅ (97.55→98; 81.80/2.0038 = 40.8×). §7.3 "4.2 ms at ~25% CPU" ✅; §7.6 "18–21% below two seconds", "worst falls to −1.3" ✅; §3 "2.0% vs 21.0–18.0%" ✅.

### 3.6 §8.1 hardest case

"2.31 vs BOLA 2.30, EWMA 0.76, MPC 1.49" ✅ (2.3100/2.2976/0.7641/1.4910); "zero rebuffering against BOLA's 1.75 s" ✅ (0.000/1.7495); explicitly scoped "on the four-seed mean" ✅.

### 3.7 §9 robustness disclosure (the 8-seed extension)

Every number checks against the merged recompute: "confirms **nine of the ten** scenario wins at eight seeds per scenario" ✅ (9/10); "fake-recovery margin widening to **+4%**" ✅ (+4.42); "μ=4.3 count rising to **7 of 10**" ✅; "evening-congestion, a **+5%** near-parity win at four seeds, **reverses to −4%**" ✅ (+5.21 → −3.96); "rebuffering remains **−95.3%**" ✅ (95.33). Ext-only cross-check (seeds 13/37/71/91 alone): 9/10 at μ=R_max, rebuffering −93.0% — matches ext PROVENANCE ✅.
⚠️ MINOR M-6: "reverses to −4% **on the extended set**" is ambiguous — −4.0% is the *pooled 8-seed* figure; on the extension seeds alone it is **−14.9%**. A reader taking "extended set" = the new seeds only would understate the reversal.

**P2 numeric-claim summary: 100% of enumerated claims reproduce under the pre-declared 4-seed protocol; §9's robustness numbers are accurate against the 8-seed evidence.**

---

## 4. Cross-paper consistency

| # | Check | Result |
|---|---|---|
| C-1 | Protocol scoping: P2 = pre-declared 4-seed primary + §9 8-seed robustness; P1 = 8-seed primary + 4-vs-8 contrast where it changes the verdict | **CONSISTENT.** P1's evidence-protocol ¶ names both seed sets, the freeze order, and the pooling; P2's §9 names the extension, the seeds, and every changed verdict. The two papers describe the same evidence chain from two vantage points, and neither's numbers contradict the other's anywhere |
| C-2 | 10/10 (P2) vs 9/10 (P1) | Not a contradiction — different pre-declared seed pools; P2 §9 itself reports the 9/10. **But** see F-1: P2 states 10/10 in ~12 locations (abstract; §1 contribution list; §3 ×2 ["wins 10 of 10 scenarios", "winning 10 of 10"]; §6 intro; Table 2 suite row; Fig. 5 caption; §6.5; §7.2; §7.4; Table 4; Table 5; §10 conclusion) and only §9 carries the caveat. Abstract and conclusion have no pointer |
| C-3 | Fake-recovery: P2 "+0%" (2.31 vs 2.30, 0 stall, four-seed mean) vs P1 "+4.4%" (2.16 vs 2.07, 0.87 s stall) | **CONSISTENT** — P2 §8.1 explicitly scopes to "the four-seed mean"; P2 §9 pre-announces the widening to +4% |
| C-4 | Rebuffering −97.6% (P2) vs −95.3% (P1) | Consistent; each scoped to its pool; P2 §9 quotes the −95.3% for the 8-seed view |
| C-5 | Latency 4.2 ms (P2) vs 4.56 ms (P1); CPU 24.7 both | Consistent — different session pools, both measured from per-tick `inference_latency_ms` |
| C-6 | Same model/AUC/architecture/hyperparameters in both | Identical (one model 968f1aa8; ext run image-guarded to the same baked artifact) ✅ |
| C-7 | μ=4.3 win count 6/10 (P2) vs 7/10 (P1) | Consistent (4-seed vs 8-seed pools; P2 §9 states the rise to 7/10) |
| C-8 | Sentences in one paper contradicting the other's disclosure | **None found.** The only asymmetry is emphasis (F-1), not fact |
| C-9 | Does P2 still overclaim given 8-seed knowledge? | Abstract "wins 10 of 10 scenarios" + conclusion "the policy wins 10 of 10 scenarios" with no nearby robustness clause: **yes, by omission** — §9's disclosure is complete and quantitatively accurate but is a single paragraph 5 sections away from the headline claims. Severity MAJOR (F-1), trivially fixable |

---

## 5. Disclosure completeness — the six known caveats

| Caveat | P1 (v2) | P2 (twins) |
|---|---|---|
| **Metric dependence (μ=4.3 → 7/10 or 6/10)** | ✅ DISCLOSED, prominently: Results — "Under the stall-lenient Pensieve weighting (μ = 4.3) the controller wins 7 of 10 scenarios (the losses are …) … the correct claim is parity-or-better against the strongest classics and a decisive win against EWMA, not a broad superiority claim"; repeated in Scope (ii) | ✅ DISCLOSED: §6.5 — "the per-scenario win count against the best classic is 6 of 10; the scenario-count claim is therefore specific to the primary weight"; repeated §9 (ii). Not in the abstract (the abstract's win claim is silently μ-specific) — acceptable given §6.5/§9, but one qualifier would harden it |
| **Denominator inflation (<1 Mb/s baselines)** | ✅ DISCLOSED with the exact four scenarios, their values, and the absolute gains (Results ¶1); Table-2 footnote on unrounded means | ✅ DISCLOSED: §6 intro ("the percentage is inflated by the small denominator … absolute QoE differences (+0.8 to +1.2 Mb/s) … are the meaningful quantities" — correctly three scenarios at 4 seeds since LTE's best classic is 1.033) + §6.5 restatement |
| **home_evening reversal** | ✅ DISCLOSED in full: dedicated Results paragraph (+5.2% → −14.9% → pooled −4.0%, per-seed gaps, p=0.38/0.31, mechanism) + abstract + conclusion | ✅ DISCLOSED: §9 ("a +5% near-parity win at four seeds, reverses to −4% … illustrating the seed sensitivity of near-parity margins") — accurate; but M-6 ambiguity ("extended set") and no abstract/§6 pointer (Table 2 shows Evening +5% WIN with no flag) |
| **Dev-familiar original seeds (8/29/47/61)** | ⚠️ **NOT DISCLOSED as such** — the paper says the seeds are "held-out … disjoint from every seed used to generate training data" (true) and calls 13/37/71/91 "reserved", but never states that the original four were visible during June development/model iteration. Materially mitigated: 8-seed pooled primary, the 4-vs-8 contrast sentence, the honest reversal paragraph ("why small margins on few seeds should not be over-claimed"). → MINOR (F-2a) | ⚠️ **NOT DISCLOSED** — §5.8 claims only training-data disjointness (true). The entire 10/10 headline rests on the four dev-visible seeds; §9's clean-seed robustness run (which the data-legitimacy audit showed independently reproduces 9/10, −93%) partially compensates but the familiarity fact itself is absent. → MAJOR (F-2) |
| **Testbed drift / pinned-artifact reproducibility** | ⚠️ PARTIAL: "container image built from the committed source tree … a third party can repeat" — per `REPRODUCE.md` and PROVENANCE, the tree HEAD now carries a newer model + extended policy; reproducing the paper requires the `paper_artifacts/` snapshot or the saved image tarball (not committed), and the frozen image pre-dates the git history. Neither the pinned-artifact requirement **nor any repo/artifact URL** appears in the paper ("the released evaluation artifact" is referenced but never linked). → MAJOR (F-3, shared) | ⚠️ Same wording, same gap (§5.8). → MAJOR (F-3, shared) |
| **Browser/closed-loop timing variance** | ✅ DISCLOSED: measurement-validity ¶ ("reported values are treated as the central tendency of the closed-loop system … conclusions drawn only from differences large relative to run-to-run variation") | ✅ DISCLOSED: §5.6 (full factor list: TCP, browser scheduling, caching, player eviction, local load) + §5.8 ("within the small closed-loop variation") |

---

## 6. Statistical methodology check

| # | Item | Assessment |
|---|---|---|
| S-1 | Paired two-sided Wilcoxon signed-rank on (scenario, seed)-matched sessions | **Appropriate.** Pairing is genuine (identical `trace_hash` per cell, verified 80/80 by the data-legitimacy audit); differences non-normal (heavy-tailed QoE), so rank test is the right default; `zero_method="wilcox"` (drop exact zeros) is standard |
| S-2 | BH-FDR family definition | Family = the **3 QoE tests per μ** (per stats scripts). P1 states it ("correction across the three tests"); **P2 does not define the family** ("after Benjamini–Hochberg false-discovery-rate correction") → NOTE N-8. Sensitivity: correcting across all 6 QoE tests jointly leaves every conclusion intact (worst case μ=4.3 BOLA p ≈ 0.012) |
| S-3 | Stall-seconds p-values | Reported **raw/uncorrected** in both papers while QoE p-values are FDR-adjusted — inconsistent multiplicity handling; immaterial at these magnitudes (max 5.1×10⁻⁴) → MINOR M-5 |
| S-4 | CI method | 10k-resample percentile bootstrap of the *mean* paired difference, fixed RNG seed (deterministic). Mixing a rank-based test with a mean-based CI is a mild mismatch but both are reported as what they are; CIs reproduce exactly |
| S-5 | **Clustering / pairing structure (n = 80 = 10 scenarios × 8 seeds)** | **The real methodological weak point, worth a limitations sentence in both papers.** The 80 paired differences are not independent draws: within a scenario the 8 per-seed differences share the scenario's mechanism (signs/magnitudes strongly clustered — e.g. all 8 DSL diffs large-positive, all 8 Evening diffs near-zero). The Wilcoxon assumes exchangeable independent pairs, so nominal p-values (10⁻¹¹–10⁻¹⁴) overstate the evidence; the effective number of independent units is closer to 10 scenarios × the within-scenario information. **Robustness recompute (cluster-level):** collapsing to the 10 per-scenario mean differences and testing at n=10 still rejects for every baseline — P1: p = 0.0020 (EWMA, 10/10 positive), 0.0039 (MPC, 9/10), 0.0039 (BOLA, 9/10); P2: p = 0.0020 for all three (10/10 positive). **Conclusions survive; the stated p-magnitudes should not be read at face value.** Neither paper carries this caveat → MINOR M-3. Seeds within a scenario are legitimately treated as distinct realizations (80 distinct trace hashes); scenarios are fixed effects — the papers correctly claim superiority *over this suite*, not over a scenario population |
| S-6 | Sign counts (80/80, 70/80, 36–40/40) | Reproduce exactly; the 80/80 vs EWMA is itself a distribution-free p ≈ 2×10⁻²⁴ under independence, ≈ 0.002 under scenario-clustering — either way significant |
| S-7 | P1 abstract "all adjusted p ≤ 4.2×10⁻¹¹" | Exact max BH p = **4.2488×10⁻¹¹** — strictly violates the stated bound in the 2nd significant digit (display-value promoted to a bound). Fix to ≤ 4.3×10⁻¹¹ → NOTE N-1. P2's analogous bound (≤ 3.3×10⁻⁷ vs exact 3.2528×10⁻⁷) is valid |
| S-8 | Multiple-outcome multiplicity (QoE, stalls, events, buffer, etc.) | Only QoE is inference-tested per family; other metrics are descriptive aggregates. Acceptable; no correction claimed where none done |

---

## 7. Findings, severity-ranked

### BLOCKER
None. No fabricated, unreproducible, or evidence-contradicting number was found in either paper. (I attempted to break every table cell, every p-value, every ratio, and every disclosure; the numeric layer is fully reproducible from the frozen, hash-verified evidence.)

### MAJOR
- **F-1 (P2).** "Wins 10 of 10" appears in ~12 locations — abstract, §1, §3 (×2), §6, Table 2, Fig. 5 caption, §6.5, §7.2, §7.4, Tables 4–5, §10 conclusion — while the (author-known, quantitatively material) 8-seed robustness result (9/10; Evening reverses) lives only in §9. The §9 disclosure is complete and accurate, but abstract + conclusion carry no pointer; a reviewer holding both papers will read the P2 abstract as overclaiming by omission. **Fix:** one clause in abstract and conclusion, e.g. "…wins 10 of 10 scenarios under the pre-declared four-seed protocol (a pre-registered eight-seed robustness extension confirms 9 of 10; Section 9)."
- **F-2 (P2).** Dev-familiarity of the four headline seeds not disclosed: seeds 8/29/47/61 are training-disjoint (verified) but were visible during June development and model iteration; the never-touched reserve is 13/37/71/91. P2's headline rests entirely on the dev-visible four. Mitigation exists in-§9 (clean-seed run independently gives 9/10, rebuffering −93.0%) but the selection-pressure risk itself is unstated. **Fix:** one sentence in §5.8 or §9. **F-2a (P1): same fact undisclosed, but MINOR** — P1's primary result already pools the clean seeds, reports the one flipped verdict, and draws the "don't overclaim small margins on few seeds" lesson explicitly.
- **F-3 (both).** Reproducibility claims ("container image built from the committed source tree", "a third party can rerun") are not actionable from the papers: no repository/artifact URL or DOI anywhere; and per `REPRODUCE.md`/PROVENANCE the current tree HEAD carries a newer model + policy, so exact reproduction requires the `paper_artifacts/` pinned snapshot (or the uncommitted 8 GB image tarball) — a nuance neither paper mentions. The in-repo documentation (REPRODUCE.md, PROVENANCE ×2, MANIFEST) is exemplary; the papers just don't point at it. **Fix:** add the artifact link + one sentence ("results were produced by pinned artifacts `model 968f1aa8…` / policy sha `e35300af…`, preserved in the released archive").

### MINOR
- **M-3 (both).** No clustering caveat for the n=80 / n=40 Wilcoxon (10 scenarios × seeds; within-scenario correlation). Cluster-robust scenario-level test still rejects everywhere (p ≤ 0.0039) — add one limitations sentence rather than change any conclusion.
- **M-4 (P1).** Fig. 8 caption "over the strongest classical baseline on each key metric": correct for bars 1–4 (per-metric best classic), but bar 5 (+60% bandwidth efficiency) is vs MPC/BOLA — vs the per-metric best classic (EWMA, 0.988 QoE/Mb/s) it is +13.6%. The in-figure axis label discloses "vs MPC/BOLA"; align the caption.
- **M-5 (both).** Stall-seconds p-values uncorrected while QoE p-values are FDR-adjusted (S-3).
- **M-6 (P2).** §9 "reverses to −4% on the extended set" — ambiguous between the pooled 8-seed set (−4.0%, the quoted number) and the extension seeds alone (−14.9%).

### NOTE
- **N-1 (P1).** Abstract/conclusion bound "all adjusted p ≤ 4.2×10⁻¹¹" vs exact 4.2488×10⁻¹¹ (S-7).
- **N-2 (both).** "Five linear heads" — heads are 2-layer MLPs (Linear(128,96)→Linear(96,·)) on a shared trunk; attention description itself is exact.
- **N-3 (both).** Loss-coefficient set (0.28/0.26/2.50, pos-weight 3.0, dropout 0.18, patience 35, wd 2×10⁻⁵) verified against the *current* trainer + partially against the era model card (lr/clip/batch/epochs/γ/λ/4.6/2.55/0.12 all stamped and matching); the era trainer itself pre-dates git history and is not byte-recoverable. Current trainer also carries a Jun-25 predictor-flag BCE term (coef 2.00) absent from Eq. 13 — post-dates the paper model, so Eq. 13 is presumptively faithful to the era loss.
- **N-4 (both).** AUC 0.9989 is the training-time validation-split AUC (0.998892, model card); not re-measured on held-out eval traffic (papers don't claim it was).
- **N-5 (both).** Algorithm 1 / Eq. 12 omit the multi-rung fast capture (≥4× surplus) present in the frozen policy; "b_max" is described as the player's forward-buffer target but implemented as the session-measured ceiling; the over-commit cap also fires when stall-risk output is unavailable. Abstraction gaps in the formal description, not in the measured outcomes.
- **N-6 (P2).** §2 "(23 s)" vs Table 3 "22.5" for EWMA rebuffering — same value, two roundings.
- **N-7 (P2).** "56.9×" vs unrounded 56.85× (rounded-inputs artifact; 11.2× and ~41× are exact).
- **N-8 (P2).** BH family (3 tests per μ) not defined in text; P1 defines it.
- **N-9 (P2).** File is named FINAL_20260617 but was materially edited through 2026-07-11 (denominator disclosure `12c4e03`, §9 extension `366773d`, supervisor pass `c279c28`) — versioning hygiene only; all edits added disclosure.
- **N-10.** Pre-registration and freeze provable back to 2026-06-25 (squashed initial commit); the Jun-23 freeze rests on the Jul-2 forensic reconstruction (internally consistent, hash-pinned since).
- **N-11 (P1).** Table 2 prints 0.13 s for exact 0.125 (half-up display); residual-stall range "0.13–1.00 s" = exact 0.125–1.001.

### Positive findings (explicitly verified, worth stating)
- Both papers' every printed table cell, percentage, ratio, CI, p-value, sign count, tier mean, worst-case value, denominator list, absolute-gain list, per-seed annex, and residual-stall list reproduces from the raw JSONs at displayed precision (≈230 distinct numeric claims across the two papers; zero substantive mismatches).
- The evidence chain is unusually strong for a systems paper: hash-manifested frozen dir (161/161 OK today), git-tracked evidence, dual PROVENANCE with reconstructed-then-verified timeline, genuinely pre-registered rule-based extension (commit 2 min before first run), byte-verified merge, deterministic committed scorer, and honest reporting of an unfavorable extension outcome (Evening reversal, CI straddle at μ=4.3).
- The single strongest scientific behavior on display: P1 downgrades its own μ=4.3 claim to "parity-or-better" because the bootstrap CI straddles zero — most papers would have printed "significant, p = 0.009" and moved on.

---

## 8. Verdict per paper

**P1 — Makohon_ABR_HeraldKhNU_v2 (8-seed): SOUND. Publish-ready from the evidence-and-claims standpoint after four one-line edits:** (1) abstract/conclusion p-bound → ≤ 4.3×10⁻¹¹ (N-1); (2) Fig. 8 caption comparator for the efficiency bar (M-4); (3) one clustering-caveat sentence in Scope/limitations (M-3); (4) artifact/repo link + pinned-artifact sentence (F-3). Nothing in the paper misstates the evidence; the disclosures (metric dependence, denominators, reversal, seed sensitivity, timing variance) are complete and in places exemplary.

**P2 — Makohon_ABR_Scopus-style_FINAL (4-seed): NUMERICALLY SOUND, DISCLOSURE-INCOMPLETE AT THE HEADLINE. Do not circulate further without:** (1) a robustness clause next to "10 of 10" in the abstract and conclusion pointing to §9 (F-1); (2) a dev-familiarity sentence for seeds 8/29/47/61 (F-2); (3) the artifact link (F-3); recommended: disambiguate "extended set" (M-6), define the BH family (N-8), clustering sentence (M-3). Its §9, as written, is accurate and quantitatively complete — the problem is placement and reach, not content. If only one of the two papers is submitted, P1 is the defensible one; if both circulate, P2's headline must carry the caveat inline.
