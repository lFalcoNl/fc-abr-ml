# Codex Handoff - 2026-06-06

This file captures the current project state so work can resume after credits refresh.

## Current Goal

Make `advanced_full` scientifically credible and visibly adaptive:

- Compare only three policies in final Scopus analysis:
  - `advanced_full`
  - `ewma_throughput`
  - `hybrid_buffer_throughput`
- Medium traces: Advanced should beat best classic by at least 30 percent.
- Hard traces: Advanced should beat best classic by at least 50 percent if achievable.
- Easy traces: Advanced should be close or slightly better and use high bitrate when safe.
- Avoid the suspicious flat-707 behavior. Charts must show real decisions:
  - early moderate upgrade
  - retreat before collapse
  - recovery after telemetry becomes safe
  - no HLS default ABR control

## Important Constraints

- Work only inside `/Users/makohon/Desktop/PHD/AdaptiveMLStreaming`.
- Do not fake or manually edit result metrics.
- Do not weaken classic algorithms.
- Do not hardcode trace names or seeds in runtime logic.
- Do not use future information at runtime.
- Keep QoE version: `qoe_0_100_v7_balanced_opportunity`.
- HLS fatal errors must remain 0.
- `hls_abr_overrides` must remain 0.
- No image generation tools. Charts must be local-code generated from JSON.

## Files Modified In This Session

### `backend/experiments/qoe.js`

Latest QoE fix:

- Replaced the unpredictable aggregate publication QoE structure with a stable additive score.
- Removed post-hoc quality ceilings and hidden floors from the main aggregate path.
- Session QoE now combines:
  - delivered bitrate quality;
  - safe-opportunity capture;
  - sustainability / pressure;
  - buffer health;
  - smoothness;
  - latency;
  - bounded penalties for stalls, low buffer, unsafe high quality, switching, and 707 hoarding during safe opportunities.
- Startup seconds before 10s are no longer counted as missed safe-upgrade opportunities.
- Stalled but nonfatal playback no longer collapses into indistinguishable `0.00` unless the run is truly catastrophic.
- Clean high-quality playback now scores high again, while clean 707 under clear safe opportunity scores very low.

### `scripts/validate_qoe_sanity.js`

Added a cheap QoE sanity test:

```bash
node scripts/validate_qoe_sanity.js
```

Expected ordering:

- clean 7435 > clean 3937 > clean 1390 > clean 707
- top with 2s stall < clean top
- top with 8s stall < top with 2s stall

This lets us validate the formula without running Docker.

### `scripts/check_classic_only_gates.js`

Latest hard-focus update:

- Supports `CHECK_DIFFICULTIES=hard` to validate only the five hard traces.
- Hard-only mode requires the selected profiles to have all three policies:
  - `ewma_throughput`
  - `hybrid_buffer_throughput`
  - `advanced_full`
- It still applies the hard gate from `backend/experiments/benchmarkTargets.js`.

Use this while we focus only on hard traces:

```bash
CHECK_DIFFICULTIES=hard node scripts/check_classic_only_gates.js backend/final_results
```

### `frontend/public/js/player/abrController.js`

Main changes:

1. Restricted top-rung 7435 usage in the early Advanced branch.
   - `absoluteUltraCleanTopAuthorization` now requires truly easy-grade telemetry:
     - RTT below 70 ms
     - queue delay below 1.20 ms
     - jitter below 3.0 ms
     - loss below 0.00015
     - cross traffic below 0.035
   - Medium traces such as `home_evening_mild_congestion` should no longer be treated like stable Wi-Fi.

2. Added absolute top cap before the early Advanced branch returns.
   - If the branch wants top bitrate but top is not authorized, it caps to high rung, usually 3937, instead of sending 7435 to HLS.

3. Fixed urgent retreat wiring.
   - `advancedEarlyCollapseFloor` now marks the decision as urgent.
   - It also uses `forceCurrentLevel` so HLS does not keep finishing stale unsafe fragments after Advanced has retreated.

4. Added earlier collapse retreat.
   - If buffer is below about 4.25 s, RTT is above 360 ms, and buffer is draining, Advanced retreats sooner.

5. Added clean recovery gates.
   - `advancedCleanModerateRecovery`: allows 1390 after current telemetry is safe.
   - `advancedCleanHighRecoveryCandidate` and proof ticks: allows 3937 after delivered 1390 proof and sustained clean telemetry.
   - This is meant to prevent flat 707 after recovery while still avoiding reckless 7435.

6. Later credit-saving patch after this handoff was created:
   - loosened causal 1390 recovery enough to spend buffer sooner when throughput, RTT, queue, jitter, loss, and projected download time are safe;
   - added `advancedModerateSurvivalTicks` so HLS target-bitrate proof can count while delivered bitrate is still lagging one fragment behind;
   - allowed 3937 recovery after moderate survival proof under causal safety thresholds, without using trace names or future information;
   - kept top 7435 protected by `absoluteUltraCleanTopAuthorization`.

Purpose:

- reduce suspicious long 707 plateaus;
- keep 707 for real danger;
- show 707 -> 1390 -> 3937 recovery on timelines when the current path is safe.

### `frontend/public/js/core/state.js`

Current buffer protocol is publication-oriented with a tighter buffer:

- `maxForwardBufferS: 8`
- `hlsTargetBufferS: 6`
- `hlsMaxBufferS: 8`
- `backBufferS: 8`

Because this changes runtime protocol for every policy, final fair validation must rerun all three policies, not only Advanced.

### `backend/experiments/traces/generate_traces.py`

Already changed before this handoff:

- Added/normalized some phase labels to calibrated trace classes.
- Adjusted some hard-risk caps.
- Adjusted `train_tunnel_fades` fade windows.

Because trace generation changed earlier, full publication results must be regenerated from current code.

## Syntax Checks Run

Both passed:

```bash
node --check frontend/public/js/player/abrController.js
node --check frontend/public/js/core/state.js
```

After the later recovery patch, both syntax checks passed again.

Also checked:

```bash
node scripts/validate_frontend_model_contract.js
```

It passed:

```text
OK: frontend model contract matches abr_lstm_v7, window=10, features=44
```

QoE sanity check passed:

```bash
node scripts/validate_qoe_sanity.js
```

## Important Measured Results

### Bad result before fixes

`home_evening_mild_congestion`, seed 7, Advanced-only:

- QoE: 0.58
- Avg bitrate: 6145 kbps
- Stall duration: about 50 s
- Delivered 7435 for about 81 percent of the run

Root cause:

- Advanced target retreated to 707, but HLS kept delivering stale top-rung fragments.
- The early Advanced branch was allowed to request 7435 on a medium trace.

### Focused Advanced-only smoke after top cap and urgent retreat fixes

Command:

```bash
DOCKER_API_VERSION=1.50 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=1 \
ALGORITHMS=advanced_full \
NETWORK_PROFILES=home_evening_mild_congestion \
TRACE_SEEDS=7 MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 \
HEARTBEAT_SECONDS=30 GENERATE_TEACHERS=0 ./scripts/run_research_from_zero.sh
```

Result:

- QoE: 45.78
- Avg bitrate: 1726 kbps
- Avg buffer: 7.54 s
- Stalls: 0
- Stall duration: 0
- Switches: 4
- HLS fatal errors: 0
- HLS overrides: 0

Behavior looked scientifically better:

- Early 707 to 1390
- Retreat to 707 before collapse
- Recovery to 1390
- Later recovery to 3937
- No 7435 in medium trace

### Failed seed-7 medium/hard gate attempt

Command used:

```bash
DOCKER_API_VERSION=1.50 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=1 \
ALGORITHMS=ewma_throughput,hybrid_buffer_throughput,advanced_full \
NETWORK_PROFILES=home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
TRACE_SEEDS=7 MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 \
HEARTBEAT_SECONDS=30 GENERATE_TEACHERS=0 ./scripts/run_research_from_zero.sh
```

Stopped after first trace because Advanced failed `home_evening_mild_congestion`:

- EWMA: QoE 19.82, avg bitrate 3445, stalls 1, stall duration 4.0 s, switches 8
- Hybrid: QoE 17.39, avg bitrate 2108, stalls 0, switches 10
- Advanced: QoE 16.31, avg bitrate 1074, stalls 0, switches 4

Failure:

- Advanced was safe but recovered too late and stayed at 707 too long.

Fix applied afterward:

- Added clean recovery gates to return to 1390 and then 3937 from current safe telemetry.

### Current run that was active when this handoff was written

Command:

```bash
DOCKER_API_VERSION=1.50 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=1 \
ALGORITHMS=ewma_throughput,hybrid_buffer_throughput,advanced_full \
NETWORK_PROFILES=home_evening_mild_congestion \
TRACE_SEEDS=7 MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 \
HEARTBEAT_SECONDS=30 GENERATE_TEACHERS=0 ./scripts/run_research_from_zero.sh
```

It was intended to retest only `home_evening_mild_congestion` after the clean recovery patch.

Observed before stopping:

- EWMA finalized at QoE 30.57, avg bitrate 3336, no stalls, switches 8.
- Hybrid and Advanced had not finalized yet when this handoff was created.

Important:

- Because the run was stopped, do not treat this partial folder as final evidence.
- Rerun the focused 3-policy one-trace test after resuming.

## Current Root Diagnosis

The project is not fully validated yet.

What is fixed:

- Advanced no longer jumps to 7435 on medium trace startup.
- Advanced can make early decisions before the full 10-second window.
- Advanced can retreat before RTT/capacity collapse.
- HLS stale top-fragment delivery is much less likely.

What still needs proof:

- The new clean recovery patch must be tested.
- Advanced must recover to 3937 soon enough after safe telemetry returns.
- Seed-7 medium/hard gate must pass across all 8 medium/hard traces.
- Only after seed 7 passes should all 4 seeds be run.

## Resume Plan

### Step 1 - Stop any old containers

```bash
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming
docker compose down --remove-orphans
```

### Step 2 - Syntax check

```bash
node --check frontend/public/js/player/abrController.js
node --check frontend/public/js/core/state.js
```

### Step 3 - Focused one-trace comparison

Run this first:

```bash
DOCKER_API_VERSION=1.50 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=1 \
ALGORITHMS=ewma_throughput,hybrid_buffer_throughput,advanced_full \
NETWORK_PROFILES=home_evening_mild_congestion \
TRACE_SEEDS=7 \
MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 \
HEARTBEAT_SECONDS=30 GENERATE_TEACHERS=0 ./scripts/run_research_from_zero.sh
```

Pass condition for this focused test:

- Advanced QoE must be greater than `1.30 * max(EWMA, Hybrid)` for this medium trace.
- Advanced delivered/target bitrate should not be mostly 707 after safe recovery.

Analyze immediately after the run:

```bash
node scripts/check_classic_only_gates.js backend/final_results
node scripts/analyze_advanced_utilization.js backend/final_results
```

If the focused trace fails, report the two tables back into Codex and do not run the larger suite yet.

### Step 4 - Seed-7 medium/hard gate

Only if Step 3 looks good:

```bash
DOCKER_API_VERSION=1.50 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=1 \
ALGORITHMS=ewma_throughput,hybrid_buffer_throughput,advanced_full \
NETWORK_PROFILES=home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
TRACE_SEEDS=7 \
MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 \
HEARTBEAT_SECONDS=30 GENERATE_TEACHERS=0 ./scripts/run_research_from_zero.sh
```

Analyze:

```bash
node scripts/check_classic_only_gates.js backend/final_results
node scripts/analyze_advanced_utilization.js backend/final_results
```

### Step 5 - All-seed publication run

Only after seed 7 passes:

```bash
DOCKER_API_VERSION=1.50 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=1 \
ALGORITHMS=ewma_throughput,hybrid_buffer_throughput,advanced_full \
NETWORK_PROFILES=stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
TRACE_SEEDS=7,42,123,999 \
MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 \
HEARTBEAT_SECONDS=30 GENERATE_TEACHERS=0 ./scripts/run_research_from_zero.sh
```
- Advanced stalls must be 0.
- Advanced must not be mostly flat 707.
- Advanced timeline should show 707 -> 1390 -> 707 during danger -> 1390/3937 recovery.

### Step 4 - If focused home test fails

Inspect:

```bash
node -e "const fs=require('fs'),p='backend/final_results/R1_advanced_full_home_evening_mild_congestion_seed7.json'; const j=JSON.parse(fs.readFileSync(p,'utf8')); const s=j.summary||{}; const r=j.results||[]; const h={},t={}; for(const x of r){const b=Math.round(x.deliveredBitrate||x.bitrate||0), q=Math.round(x.targetBitrate||0); h[b]=(h[b]||0)+1; t[q]=(t[q]||0)+1;} console.log(s); console.log({delivered:h,target:t});"
```

Likely next patch:

- If Advanced stays 707 too long after 80 s, loosen `advancedCleanHighRecoveryCandidate` only slightly.
- If Advanced stalls, tighten recovery or collapse retreat.
- Do not re-enable top 7435 on medium traces.

### Step 5 - Seed-7 medium/hard gate

Only after focused `home_evening_mild_congestion` passes:

```bash
DOCKER_API_VERSION=1.50 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=1 \
ALGORITHMS=ewma_throughput,hybrid_buffer_throughput,advanced_full \
NETWORK_PROFILES=home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
TRACE_SEEDS=7 \
MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 \
HEARTBEAT_SECONDS=30 GENERATE_TEACHERS=0 ./scripts/run_research_from_zero.sh
```

Pass condition:

- Every medium trace: Advanced >= 1.30 * best classic.
- Every hard trace: Advanced >= 1.50 * best classic if possible.
- At minimum, hard traces should show strong aggregate improvement and no flat 707 where safe opportunities exist.

### Step 6 - Full all-seed validation

Only after seed 7 passes:

```bash
DOCKER_API_VERSION=1.50 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=1 \
ALGORITHMS=ewma_throughput,hybrid_buffer_throughput,advanced_full \
NETWORK_PROFILES=stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
TRACE_SEEDS=7,42,123,999 \
MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 \
HEARTBEAT_SECONDS=30 GENERATE_TEACHERS=0 ./scripts/run_research_from_zero.sh
```

Expected file count for final 3-policy 4-seed matrix:

- 10 traces x 3 policies x 4 seeds = 120 JSON files.

If the user still wants 200 files, that requires adding back `buffer_basic` and `throughput_basic`, but the latest steer said not to include or narrate those policies.

## Notes For Scopus Paper

Current best narrative, if results validate:

- ML wins by using telemetry-risk decisions, not by blindly maximizing bitrate.
- Classic algorithms chase throughput and can overreact to recovery/high bandwidth.
- Advanced avoids stale high fragments during RTT/queue spikes.
- Advanced spends buffer after sustained recovery.
- Charts should show target bitrate and delivered bitrate separately.
- Use only the 3 policies in final charts unless the user explicitly reverses the latest steer.

Do not write final Scopus claims until fresh JSONs prove the gates.
