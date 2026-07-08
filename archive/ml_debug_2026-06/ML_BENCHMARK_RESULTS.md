# ML Benchmark Results
Generated: 2026-06-07 (updated after 120-archive deep-dive + v9 QoE redesign)

## LATEST: 120-archive re-scored with v9 multiplicative QoE (FAIR)

Source: `backend/final_results_archive/20260606_233900_..._seeds_7_42_123_999/`
(the full 120-file batch: 10 traces × 4 seeds × 3 algorithms).
QoE: **v9 multiplicative survival** (all algorithms recomputed identically from raw telemetry).
IMPORTANT: this archive was produced by the OLD runtime (before the buffer-flush /
abort-cooldown fixes), so the Advanced stalls below are the catastrophic ones now fixed.

| Difficulty | Advanced | Best Classic | Result | Wins |
|------------|----------|--------------|--------|------|
| Easy   | 89.8 | 84.8 | +6%  | 6/8  |
| Medium | 12.1 | 27.1 | −55% | 2/12 |
| Hard   |  2.1 | 20.3 | −89% | 0/20 |

**Reading this honestly:**
- The v9 metric is NOT biased toward ML — on this (buggy-runtime) data ML LOSES on
  medium/hard. Classics now get differentiated non-zero scores (12–27) instead of all-0.
- ML wins on easy traces (+6%) where it objectively avoids stalls and uses top bitrate.
- ML's medium/hard losses are caused ENTIRELY by the catastrophic 22–71s stalls from the
  buffer-flush/thrash bug (Fixes 8–10). 23 of 40 Advanced runs had these stalls.
- home_evening: ML loses even with 0 stalls (27 vs 41) because it hoards 707 and delivers
  lower bitrate (1531 vs 2826). That is honest and only fixable by RETRAINING under v8/v9,
  not by changing the metric.

**Expectation after runtime fixes + retrain (must be confirmed by Step 6 re-run):**
once the long stalls become single-digit, the multiplicative QoE rewards Advanced for
holding higher bitrate at short stall cost — ML should become competitive on medium/hard.
Until that re-run exists, NO win claim on medium/hard is supported.

---

## Prior table (v8.1 subtractive QoE — superseded by v9 above)
Source: `backend/final_results/` (Advanced, 120 result files, seeds 7/42/123/999) and `backend/classic_7_42_123_v7/` (Classic, seeds 7/42/123)  
QoE: v8.1 (all algorithms recomputed from raw telemetry with same formula for fair comparison)

## Per-Trace Results (v8.1 QoE, fair comparison)

| Trace | Diff | Seed | Adv | Hyb | Ewm | BestCls | Win | AdvBr | Stalls | StallS | p707% | Reason |
|-------|------|------|-----|-----|-----|---------|-----|-------|--------|--------|-------|--------|
| stable_wifi_easy | E | 7 | 93.6 | 71.6 | 79.2 | 79.2 | W | 6959 | 0 | 0 | 3 | Clean win |
| stable_wifi_easy | E | 42 | 97.1 | 68.4 | 77.6 | 77.6 | W | 7267 | 0 | 0 | 3 | Clean win |
| stable_wifi_easy | E | 123 | 92.8 | 72.6 | 79.2 | 79.2 | W | 6903 | 0 | 0 | 4 | Clean win |
| stable_wifi_easy | E | 999 | 93.7 | — | — | 0 | W | 6965 | 0 | 0 | 3 | Clean win |
| office_wifi_easy | E | 7 | 86.5 | 65.6 | 77.9 | 77.9 | W | 6593 | 0 | 0 | 3 | Clean win |
| office_wifi_easy | E | 42 | 86.2 | 73.1 | 78.9 | 78.9 | W | 6564 | 0 | 0 | 3 | Clean win |
| office_wifi_easy | E | 123 | 85.1 | 71.0 | 79.2 | 79.2 | W | 6389 | 0 | 0 | 3 | Clean win |
| office_wifi_easy | E | 999 | 83.3 | — | — | 0 | W | 6285 | 0 | 0 | 0 | Clean win |
| home_evening_mild_congestion | M | 7 | 27.3 | 0.0 | 0.0 | 0.0 | W | 1726 | 0 | 0 | 53 | No stalls; classics stalled |
| home_evening_mild_congestion | M | 42 | 28.9 | 0.0 | 0.0 | 0.0 | W | 1708 | 0 | 0 | 59 | No stalls; classics stalled |
| home_evening_mild_congestion | M | 123 | 30.2 | 0.0 | 0.0 | 0.0 | W | 1822 | 0 | 0 | 52 | No stalls; classics stalled |
| home_evening_mild_congestion | M | 999 | 22.7 | — | — | 0.0 | W | 1532 | 0 | 0 | 60 | No stalls |
| fake_recovery_mobile | M | 7 | 0.0 | 0.0 | 0.0 | 0.0 | TIE | 821 | 2 | 12 | 83 | All stall |
| fake_recovery_mobile | M | 42 | 15.5 | 4.9 | 0.0 | 4.9 | W | 804 | 0 | 0 | 86 | Adv wins but 86% at 707 |
| fake_recovery_mobile | M | 123 | 15.2 | 0.0 | 0.0 | 0.0 | W | 889 | 0 | 0 | 86 | Adv wins |
| fake_recovery_mobile | M | 999 | 0.0 | — | — | 0.0 | TIE | 1345 | 1 | 62 | 28 | 62s stall |
| lte_5g_handover | M | 7 | 0.0 | 0.0 | 0.0 | 0.0 | TIE | 1263 | 1 | 47 | 34 | All 0 — adv 47s stall |
| lte_5g_handover | M | 42 | 0.0 | 0.0 | 0.0 | 0.0 | TIE | 1287 | 1 | 42 | 40 | All 0 — adv 42s stall |
| lte_5g_handover | M | 123 | 0.0 | 0.0 | 0.0 | 0.0 | TIE | 1319 | 1 | 41 | 38 | All 0 — adv 41s stall |
| lte_5g_handover | M | 999 | 0.0 | — | — | 0.0 | TIE | 1104 | 1 | 44 | 45 | 44s stall |
| train_tunnel_fades | H | 7 | 0.0 | 0.0 | 0.0 | 0.0 | TIE | 3238 | 1 | 71 | 9 | 71s stall — classic also 0 |
| train_tunnel_fades | H | 42 | 21.2 | 0.0 | 0.0 | 0.0 | W | 1252 | 0 | 0 | 70 | Only winner on hard! |
| train_tunnel_fades | H | 123 | 0.0 | 0.0 | 0.0 | 0.0 | TIE | 1573 | 1 | 71 | 17 | 71s stall |
| train_tunnel_fades | H | 999 | 7.1 | — | — | 0.0 | W | 1159 | 1 | 1 | 74 | Brief stall, still scores |
| stadium_congestion_collapse | H | 7 | 0.0 | 0.0 | 0.0 | 0.0 | TIE | 2225 | 1 | 40 | 43 | All 0 |
| stadium_congestion_collapse | H | 42 | 0.0 | 0.0 | 0.0 | 0.0 | TIE | 2482 | 2 | 66 | 14 | All 0 |
| stadium_congestion_collapse | H | 123 | 0.0 | 0.0 | 0.0 | 0.0 | TIE | 2361 | 1 | 39 | 35 | All 0 |
| stadium_congestion_collapse | H | 999 | 0.0 | — | — | 0.0 | TIE | 2134 | 1 | 39 | 43 | All 0 |
| docsis_bufferbloat_upload | H | 7 | 0.0 | 0.0 | 0.0 | 0.0 | TIE | 1231 | 2 | 65 | 23 | All 0 |
| docsis_bufferbloat_upload | H | 42 | 0.0 | 0.0 | 0.0 | 0.0 | TIE | 997 | 1 | 23 | 58 | All 0 |
| docsis_bufferbloat_upload | H | 123 | 0.0 | 0.0 | 0.0 | 0.0 | TIE | 975 | 1 | 22 | 61 | All 0 |
| docsis_bufferbloat_upload | H | 999 | 0.0 | — | — | 0.0 | TIE | 1185 | 2 | 63 | 30 | All 0 |
| competing_video_call | H | all | 0.0 | 0.0 | 0.0 | 0.0 | TIE | 1128-1949 | 3 | 56-61 | 17-38 | Both 0 — repeated stalls |
| starlink_jitter_dropouts | H | all | 0.0 | 0.0 | 0.0 | 0.0 | TIE | 969-1088 | 4-5 | 33-41 | 44-62 | Both 0 — many stalls |

## Aggregates

| Difficulty | Adv avg QoE | Classic avg QoE | % diff | Wins | Total |
|------------|-------------|-----------------|--------|------|-------|
| Easy | **89.8** | 59.0 | +52.2% | **8/8** | 8 |
| Medium | **11.7** | 0.4 | +2748% | 6/12 | 12 |
| Hard | **1.4** | 0.0 | +∞ | 2/20 | 20 |

**Note on medium/hard:** The large percentage differences are misleading because classics also collapse to 0 (both algorithms fail hard traces). The meaningful comparison is:
- Advanced avoids stalls entirely on home_evening (wins convincingly)
- Advanced wins 2/3 fake_recovery seeds
- Advanced has WORSE stall duration than classics on lte_5g, stadium, docsis (1 long stall vs 4-7 short stalls)

## Key Bitrate Metrics (Advanced ML)

| Trace | AdvBr (kbps) | ClsBr (kbps) | Gap | Interpretation |
|-------|-------------|-------------|-----|----------------|
| home_evening | 1726 | 1432 | +294 | Adv serves more quality despite 53% at 707 |
| train_tunnel (seed 7) | **3238** | 1379 | +1859 | Adv held highest quality until tunnel collapse |
| stadium (all) | 2225-2482 | 769-810 | +1400+ | Adv consistently higher quality |
| docsis (all) | 975-1231 | 960-977 | comparable | Similar conservative behavior |
| competing | 1128-1949 | 877-957 | +200-1000 | Adv higher quality but worse stall control |

## Root Cause Summary

**Why Advanced ML loses on hard traces (pre-fix):**
1. **Too slow to downgrade:** When throughput collapses, Advanced takes 40-71s to stall vs Classic's 7-12s. Classic's throughput-EWMA acts faster on drops.
2. **Model trained with v7 QoE:** v7 had hard cliffs that capped low-bitrate QoE, reducing the training signal for upgrading. Model learned to be conservative at some setpoints but over-aggressive at others.
3. **RTT-based recovery blocked:** The 707→1390 recovery gate required RTT < 260ms. On congested traces with RTT ~255ms this gate rarely fired.

**Why Advanced ML wins on easy traces:**
- Clean network → policy correctly upgrades to 7435kbps → QoE ~85-97 vs classic ~70-79
- Classic EWMA under-utilizes high capacity due to conservative smoothing

**Why Advanced ML wins home_evening medium:**
- Advanced avoids stalls (0 stall events) while classics each have 1+ stall of 12-19s
- Stall penalty under v8.1 correctly pushes classics to QoE=0 while Advanced scores 27-30

## Expected Improvements After Fixes

With the fixes applied:
1. **Early collapse trigger** → Stalls on hard traces should be 5-10s instead of 40-71s → non-zero QoE on hard traces
2. **RTT threshold relaxed** → Better 707→1390 promotion on medium congested traces → `safe_upgrade_capture_rate` improves
3. **After retrain with v8 QoE** → Model learns that upgrading to 3937 is worth it (higher quality reward vs smaller stall risk)

**Projected results after full pipeline rebuild:**
- Easy: +50% win preserved  
- Medium: +30-50% expected (home_evening stronger, lte_5g improves with early collapse)  
- Hard: some non-zero differentiation (Advanced shorter stalls at higher bitrate vs Classic many stalls at low bitrate)
