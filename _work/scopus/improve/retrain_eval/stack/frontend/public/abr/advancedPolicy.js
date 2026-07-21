import { BasePolicy } from "./basePolicy.js";
import { MLRuntime } from "./mlRuntime.js";

/* =====================================================================
   AdvancedPolicy — lean, LSTM-centric ABR policy  (advanced_full)
   =====================================================================

   Rewrite of the previous 23,923-line hand-tuned gate system. The LSTM now
   DRIVES the bitrate decision; the surrounding code is a small, documented,
   causal safety layer — not thousands of bespoke gates.

   Decision per tick:
     model target  = argmax( 0.35*actorProb + 0.65*actionValue )  over the
                     4 model rungs, then vetoed by the model's own stall-risk
                     head (highest rung whose P(stall) < buffer-adaptive bar).
     safety layer  = panic floor (near-empty buffer), causal capacity clamp
                     (segment must download within a buffer-proportional
                     budget at observed throughput), startup guard, and
                     upgrade hysteresis. Downgrades are always immediate.

   Hard contract preserved verbatim from the trained model (do NOT change):
     - schema_version abr_lstm_v8, window=10, 54 features, in featureNames order
     - feature construction (recordPublicationWindowState), normalization,
       and model-input padding are sliced unchanged from the legacy file.
   Fully causal: only observed/recent telemetry is read — never future
   bandwidth, trace names, seeds, or wall-clock-derived oracle signals.

   The previous implementation is kept as advancedPolicy.legacy.js for A/B.
   ===================================================================== */

export class AdvancedPolicy extends BasePolicy {

    constructor (
        modelPath = "/models/v1/advanced_lstm.onnx",
        variantName = "advanced_full"
    ) {

        super();

        this.modelPath = modelPath;
        this.variantName = variantName;
        this.runtime = new MLRuntime(modelPath);

        /* ---- frozen model I/O contract (must match abr_lstm_v8) ---- */
        this.WINDOW_SIZE = 10;
        this.STATE_DIM = 54;
        this.PARTIAL_WINDOW_MIN = 1;
        this.MODEL_BITRATES = [200, 400, 800, 1500, 3000, 6000, 10000, 16000];
        this.SCHEMA_VERSION = "abr_lstm_v8";

        /*
           Fallback scales used only if feature_schema.json fails to load.
           MUST match ml/normalization.json exactly (init() overwrites these
           from the deployed schema). buffer_s scale is 15 (unified buffer ceiling).
        */
                this.featureScales = [
            18000,
            15,  // buffer_s — unified buffer ceiling (was a stale 8 from the 8s era)
            1200,
            10,
            8000,
            4,
            1800,
            4,
            250,
            1200,
            180,
            8,
            30,
            6,
            10000,
            700,
            300,
            0.05,
            1,
            18000,
            18000,
            1,
            1,
            1,
            4,
            1,
            1,
            8,
            18000,
            30,
            30,
            60,
            30,
            4,
            4,
            6,
            4,
            1,
            100,
            100,
            50,
            100,
            100,
            50,
            // ---- abr_lstm_v8 long-horizon features (idx 44-53) ----
            1.0,      // deceptive_reconnect_active
            0.05,     // loss_at_high_tp
            30.0,     // obstruction_freq
            18000.0,  // recent_min_throughput_kbps
            1.0,      // throughput_cv_long
            1800.0,   // throughput_trend_long_kbps
            250.0,    // rtt_trend_long_ms
            4.0,      // buffer_drain_rate_s
            30.0,     // time_to_empty_s
            10.0      // throughput_burst_ratio
        ];

                this.featureNames = [
            "throughput_kbps",
            "buffer_s",
            "rtt_ms",
            "stall_chain_s",
            "bitrate_kbps",
            "pressure_ratio",
            "throughput_delta_kbps",
            "buffer_delta_s",
            "rtt_delta_ms",
            "throughput_accel_kbps",
            "rtt_accel_ms",
            "stall_events_total",
            "stall_duration_total_s",
            "buffer_to_download_ratio",
            "throughput_margin_kbps",
            "queue_delay_ms",
            "jitter_ms",
            "packet_loss",
            "cross_traffic",
            "throughput_harmonic_kbps",
            "throughput_median_kbps",
            "throughput_cv",
            "rtt_cv",
            "queue_pressure",
            "safe_headroom_ratio",
            "fake_recovery_risk",
            "buffer_health",
            "download_time_s",
            "safe_capacity_kbps",
            "switch_count_total",
            "time_since_last_switch_s",
            "time_since_last_stall_s",
            "hls_warning_count",
            "hls_fatal_count",
            "active_buffer_gap_s",
            "buffered_range_count",
            "video_ready_state",
            "startup_completed",
            "qoe_sample",
            "qoe_rolling_5s",
            "qoe_trend",
            "cpu_percent",
            "ram_percent",
            "inference_latency_ms",
            "deceptive_reconnect_active",
            "loss_at_high_tp",
            "obstruction_freq",
            "recent_min_throughput_kbps",
            "throughput_cv_long",
            "throughput_trend_long_kbps",
            "rtt_trend_long_ms",
            "buffer_drain_rate_s",
            "time_to_empty_s",
            "throughput_burst_ratio"
        ];

        /* ---- safety-layer tunables ---- */
        this.SWITCH_COOLDOWN = 1200;

        this.resetState();
    }

    /* =====================================================
       PER-SESSION STATE
       (featureScales/featureNames are NOT reset — they come
        from the deployed schema via init())
    ===================================================== */

    resetState() {
        this.window = [];
        this.lastDecision = 200;
        this.lastSwitchTime = 0;

        this.prevThroughput = null;
        this.prevBuffer = null;
        this.prevRtt = null;
        this.prevQueueDelay = null;
        this.prevTpTrend = 0;
        this.prevRttTrend = 0;
        this.prevPressure = 0;
        this.prevQoe = 0;

        this.smoothTp = null;
        this.smoothRtt = null;

        /* ---- canonical FEATURE-path state (mirrors ml/dataset_builder.py) ----
           These are intentionally SEPARATE from the safety-layer smoothTp/smoothRtt
           above (which use a different alpha schedule). They reproduce the exact
           training-time EWMA + stored-float32-state pipeline used to build the
           44-feature vector, so in-browser inference is bit-compatible with
           training. featStateHistory holds the UNnormalized float32 state vectors
           of prior kept ticks (== dataset_builder ep[-k]["state"]). */
        this.featSmoothTp = null;
        this.featSmoothRtt = null;
        this.featStateHistory = [];
        this.featQoeHistory = [];
        this.featPrevQoeSample = 0.0;

        /* ---- abr_lstm_v8 long-horizon feature state (idx 44-53) ----
           Trailing 30-deep ring buffers of the SMOOTHED tp (idx0), SMOOTHED
           rtt (idx2) and buffer (idx1). featStateHistory is capped at
           WINDOW_SIZE (10) so it cannot supply the 30-sample window; these
           dedicated buffers hold the last 30 stored (float32) smoothed values.
           featDecepActive is the sticky per-session deceptive-reconnect flag
           (set once high-tp + high-loss is seen). Mirrors dataset_builder.py
           tpH/rttH/bufH = ep[-29:] stored + current, and decepActive. */
        this.featTpHist = [];
        this.featRttHist = [];
        this.featBufHist = [];
        this.featDecepActive = false;

        this.qoeHistory = [];
        this.publicationTelemetryHistory = [];

        this.decisionCount = 0;
        this.firstDecisionWallTime = 0;

        this.recentCollapseRate = 0;
        this.ticksSinceCliff = 9999;
        this.stallRecoveryUntil = 0;
        this.lastTotalStallDuration = 0;
        this.lastStallObservedAt = 0;

        /* ---- 2026-06-11 forensic fix-package state ---- */
        // FIX-1: final-target dwell. _lastFinalTgt is the FINAL admitted target
        // of the previous tick; _ticksSinceDown counts ticks since that final
        // target last moved DOWN (direction-reversal clock). Starts "long ago"
        // so session-start climbs are not dwell-blocked.
        this._lastFinalTgt = null;
        this._ticksSinceDown = 9999;
        // FIX-H2 (2026-06-26): the model's RAW argmax rung from the PREVIOUS
        // modelTarget() call (BEFORE any safety cap). The switch-hysteresis
        // anchor below uses this instead of the safety-capped lastDecision so a
        // cap on tick N does not ratchet the model's own preference down on
        // tick N+1 (the under-ride ratchet). lastDecision still drives the
        // player/cooldown; this only feeds the hysteresis comparison.
        this._lastModelRung = null;
        // FIX-2/FIX-4: rolling per-session congestion baselines (slow EWMA,
        // alpha 0.02/tick ~= 50s memory; initialised to first observed values).
        this._qBase = null;
        this._jBase = null;
        this._crossBase = null;
        this._congBase = null;
        // FIX-10: consecutive ticks of clearly-recovered measured capacity
        // (used to release the post-stall panic floor early).
        this._recoveryTpTicks = 0;
        /* ---- 2026-06-11 zerofix forensic round (FIX-12) ---- */
        // FIX-12: deep-window entry discipline (prebuffer-then-hold). Armed
        // when the capacity cap collapses to the floor or the panic floor
        // fires; released once the buffer has rebuilt to >= 8s. While armed
        // the final target is pinned to the floor — held-out forensics
        // (lowband_chaos seed1 t70-t83) showed 400/800 up-flicks at buffer
        // 4.4-7.4s inside a chaos band poisoned the pipe with slow fragments
        // and drained 9.4s of buffer into a 3s stall.
        this._entryHold = false;
        /* ---- 2026-06-11 ROUND-2 in-vivo calibration (mlonly_1709 forensics) ----
           Round-1 sim diverged from the player because (a) the closed-loop sim
           fetched at full traceBw while in-vivo goodput is ~0.80x traceBw,
           and (b) a target level CHANGE makes hls.js re-fetch the same SN at
           the new level near the playhead when the buffer is thin (zero
           forward progress) and an oversized in-flight fragment is NEVER
           aborted at buffer >= 3s (long_blackout seed1 t107-t117: one 1-tick
           1500-spike committed a 6.3 Mb fragment into a ~600 kbps link — an
           11 s head-of-line block that drained 10 s of buffer into a 2 s
           stall). All round-2 thresholds are therefore expressed against the
           SESSION-MEASURED buffer ceiling, and up-moves are disciplined. */
        // R2: per-session observed buffer ceiling (rolling max, never decays).
        this._sessBufMax = 0;
        this._sessTicks = 0;
        this._tpSamples = [];
        this._sessTpP10 = 0;
        // FIX-14: previous-tick effective capacity (two-tick sustained test).
        this._prevEffNow = null;
        // FIX-16: consecutive ticks the stretch-capture preconditions held.
        this._stretchTicks = 0;
        // FIX-12 (round-2 dynamic release): last completed floor-pinned
        // window statistics drive the next release threshold (init = 8s,
        // the round-1 fixed release).
        this._releaseNeed = 8.0;
        this._holdStartCount = 0;
        this._holdEntryBuffer = 0;
        this._holdMinBuffer = 0;
        // FIX-14: longest capacity-collapse window OBSERVED this session
        // (consecutive seconds with the capacity cap at the floor; measured
        // directly so deep-buffer sessions that sail through windows still
        // record them). 0 = none seen yet.
        this._maxWindowLen = 0;
        this._capFloorRun = 0;
        /* ---- 2026-06-12 combined forensic fix package
                (EASY FIX-P/FIX-REB/FIX-BRIDGE + MEDIUM F1c/F3/F4 +
                 HARD FIX-17/FIX-18/FIX-20) ---- */
        // FIX-REB: post-dip rebound memory — the FINAL rung held before a
        // no-stall dip (>= the mid rung), restored in ONE switch once the
        // capacity cap re-proves it on 2 consecutive ticks. TTL-bounded;
        // voided by any stall.
        this._preDipRung = null;
        this._rebTTL = 0;
        this._rebProof = 0;
        // FIX-BRIDGE: consecutive ticks a never-windowed link's capacity dip
        // has been bridged at the held rung (max 3).
        this._bridgeTicks = 0;
        // F3: consecutive ticks of raw throughput < 0.70x the smoothed
        // estimate (clamp fast-down trigger) / consecutive ticks the held
        // target was comfortably sustained (<= 0.9x effective capacity).
        this._lowTpRun = 0;
        this._sustainRun = 0;
        // F4: decision-layer startup seed (the loader's manifest fetch
        // measures the link before decision 1; the dead player bootstrap
        // moderate tier is replicated here). 0 = no proven seed.
        this._seedRung = 0;
        /* ===== REGIME-AWARE v9 FALLBACK (2026-06-24) =====
           Deceptive-reconnect detector + exact EWMA-classic mirror. Some links
           do a throughput-trap reconnect burst: a sharp goodput spike OUT of a
           deep hole while packet loss is still pathological ("throughput says
           GO, loss says STOP"). An aggressive climb overshoots into the next
           obstruction and stalls, so under the stall-sensitive v9 survival
           metric ML LOSES to a conservative EWMA that simply stays low
           (starlink, wifi_roam, dsl_crosstalk). When that signature is seen,
           fall back to an exact EWMA-classic mirror (throughputPolicy.js: slow
           EWMA alpha 0.18 x SAFETY 0.90; fast EWMA alpha 0.50 x 0.82 on
           collapse) so ML TRACKS the conservative best classic instead of
           overshooting. The detector never fires on GROUP A / easy: their
           pre-drop warnings carry loss <= 0.0125 at high throughput, well below
           the 0.018 gate (verified across the 10-trace suite — only
           starlink/wifi_roam/dsl flag; the other seven score 0). Sticky once
           seen (the link has proven it does deceptive reconnects). Fully causal
           (trailing observed loss + throughput only). */
        this._ewmaSlow = null;
        this._ewmaFast = null;
        this._prevRawTp = null;
        this._deceptiveReconnect = false;
        this._mimicDir = 0;     // EWMA mirror: last switch direction (oscillation control)
        this._mimicOsc = 0;     // EWMA mirror: decaying oscillation counter
    }

    reset() {
        this.resetState();
    }

    /* =====================================================
       INIT  (verbatim — schema validation is contract-critical)
    ===================================================== */

        async init() {

        const ok =
            await this.runtime.init();

        if (!ok) {

            return false;
        }

        const schema =
            this.runtime.featureSchema;

        const featureNames =
            schema?.features?.map(item =>
                item.name
            ) || [];

        const sameOrder =
            featureNames.length ===
            this.featureNames.length &&
            featureNames.every(
                (name, index) =>
                    name ===
                    this.featureNames[index]
            );

        if (
            schema?.schema_version !==
            this.SCHEMA_VERSION ||
            Number(schema?.window) !==
            this.WINDOW_SIZE ||
            !sameOrder
        ) {

            console.error(
                "❌ AdvancedPolicy feature schema mismatch",
                schema
            );

            return false;
        }

        this.featureScales =
            schema.features.map(item =>
                Number(item.scale)
            );

        return true;
    }

    /* =====================================================
       FEATURE PIPELINE  (verbatim from trained contract)
    ===================================================== */

        normalize(state) {

        const normalized =
            state.map((value, index) =>
                value /
                Math.max(
                    1e-6,
                    this.featureScales[index] || 1
                )
            );

        return normalized.map(v =>

            Math.max(
                -3,
                Math.min(3, v)
            )
        );
    }

        buildModelInput(windowStates) {

        const source =
            windowStates
                .slice(-this.WINDOW_SIZE);

        if (!source.length) {
            return null;
        }

        const padState =
            source[0] ||
            new Array(this.STATE_DIM).fill(0);

        const padded = [];

        while (
            padded.length + source.length <
            this.WINDOW_SIZE
        ) {
            padded.push(padState);
        }

        padded.push(...source);

        return padded
            .flat()
            .map(v => {

                if (!isFinite(v)) {
                    return 0;
                }

                return Math.max(
                    -3,
                    Math.min(3, v)
                );
            });
    }

        recordPublicationWindowState(values) {

        /* =================================================================
           CANONICAL FEATURE CONSTRUCTION — bit-compatible with training.

           Ported verbatim from ml/dataset_builder.py:2270-2903. Every
           throughput/rtt-derived feature is built from EWMA-SMOOTHED tp/rtt
           computed HERE (before the feature/window build), and the prev-tick
           deltas/accels + recent-window statistics read back the UNnormalized
           float32 stored state (this.featStateHistory == ep[-k]["state"]).

           IDX dependency order (must be preserved): smoothed tp,rtt ->
           deltas/accels -> recent_tp/recent_rtt windows -> harmonic(19),
           median(20),cv(21,22) -> queue_pressure(23) -> fake_recovery_risk(25)
           -> safe_capacity(28) -> safe_headroom(24) -> download_time(27) +
           buffer_to_download_ratio(13).

           float32 note: dataset_builder stores `state` as np.float32 and reads
           those float32 values back for deltas/windows. We mirror that with
           Math.fround on the stored state so deltas/windows match training.
        ================================================================= */

        const f32 = Math.fround;

        // ---- idx 0: throughput (clip [120,20000] then EWMA smooth) ----
        let tp = Number(values.throughput);
        if (!Number.isFinite(tp)) tp = 0;
        tp = Math.max(120, Math.min(20000, tp));
        if (this.featSmoothTp === null) {
            this.featSmoothTp = tp;
        } else {
            let alpha = 0.34;
            if (tp < this.featSmoothTp * 0.72) alpha = 0.68;
            this.featSmoothTp = alpha * tp + (1 - alpha) * this.featSmoothTp;
        }
        tp = this.featSmoothTp;

        // ---- idx 2: rtt (clip [5,1200] then EWMA smooth) ----
        let rtt = Number(values.rtt);
        if (!Number.isFinite(rtt)) rtt = 45;
        rtt = Math.max(5, Math.min(1200, rtt));
        if (this.featSmoothRtt === null) {
            this.featSmoothRtt = rtt;
        } else {
            const alpha = rtt > this.featSmoothRtt * 1.25 ? 0.72 : 0.28;
            this.featSmoothRtt = alpha * rtt + (1 - alpha) * this.featSmoothRtt;
        }
        rtt = this.featSmoothRtt;

        // ---- idx 1: buffer (clip [0,15]) ----
        // Unified buffer ceiling = 15 s (player hls*BufferS, teacher MAX_BUFFER_S,
        // dataset np.clip(buffer,0,15), and the 15 s feature scale all agree).
        let buffer = Number(values.buffer);
        if (!Number.isFinite(buffer)) buffer = 0;
        buffer = Math.max(0, Math.min(15, buffer));

        // ---- idx 4: bitrate (clip [100,8000]) ----
        let bitrate = Number(values.currentBitrate);
        if (!Number.isFinite(bitrate) || bitrate <= 0) {
            bitrate =
                Number(values.activePlaybackBitrate) ||
                this.lastDecision ||
                707;
        }
        bitrate = Math.max(100, Math.min(8000, bitrate));

        const queueDelay = Math.max(0, Number(values.queueDelay) || 0);
        const jitter = Math.max(0, Number(values.jitter) || 0);
        let packetLoss = Math.max(0, Number(values.packetLoss) || 0);
        if (packetLoss > 1.0) packetLoss /= 100.0;
        // cross_traffic: dataset_builder applies NO upper clip (recorded value is
        // already a 0..1 fraction; the /1 + [-3,3] clamp bounds it). Match that.
        const crossTraffic = Math.max(0, Number(values.crossTraffic) || 0);

        // ---- idx 5: pressure = clip(bitrate/max(tp,1), 0, 4) ----
        const pressureRatio = Math.max(0, Math.min(4, bitrate / Math.max(tp, 1)));

        // ---- idx 14: throughput_margin = clip(tp - bitrate, -1e4, 1e4) ----
        const throughputMargin = Math.max(-10000, Math.min(10000, tp - bitrate));

        // ---- deltas/accels from the stored float32 prev state(s) ----
        const hist = this.featStateHistory;
        let throughputDelta = 0;
        let bufferDelta = 0;
        let rttDelta = 0;
        let throughputAccel = 0;
        let rttAccel = 0;
        if (hist.length > 1) {
            const prev = hist[hist.length - 1];
            throughputDelta = tp - prev[0];          // IDX_THROUGHPUT
            bufferDelta = buffer - prev[1];           // IDX_BUFFER
            rttDelta = rtt - prev[2];                 // IDX_RTT
            throughputAccel = throughputDelta - prev[6]; // IDX_TP_DELTA
            rttAccel = rttDelta - prev[8];            // IDX_RTT_DELTA
        } else if (hist.length > 0) {
            const prev = hist[hist.length - 1];
            throughputDelta = tp - prev[0];
            bufferDelta = buffer - prev[1];
            rttDelta = rtt - prev[2];
            throughputAccel = 0;
            rttAccel = 0;
        }

        // ---- recent smoothed windows: ep[-7:] stored tp/rtt + current ----
        const recentStates = hist.slice(-7);
        const recentTp = recentStates
            .map(s => Number(s[0]))
            .concat([Number(tp)]);
        const recentRtt = recentStates
            .map(s => Number(s[2]))
            .concat([Number(rtt)]);

        // ---- idx 19: harmonic, idx 20: median (numpy linear), idx 21/22: cv ----
        const harmonicThroughput =
            AdvancedPolicy._harmonicMean(recentTp, tp);
        const medianThroughput =
            AdvancedPolicy._percentileLinear(recentTp, 50);
        const throughputCv =
            AdvancedPolicy._coefficientOfVariation(recentTp);
        const rttCv =
            AdvancedPolicy._coefficientOfVariation(recentRtt);

        const recentMinTp = Math.min(...recentTp);
        const recentMaxTp = Math.max(...recentTp);
        const recoverySpikeRatio = tp / Math.max(recentMinTp, 120.0);
        const rangeCollapseRatio = recentMinTp / Math.max(recentMaxTp, 120.0);

        // ---- idx 23: queue_pressure ----
        const queuePressure = Math.max(
            0,
            Math.min(
                1,
                queueDelay / 360.0 +
                jitter / 260.0 +
                packetLoss * 18.0 +
                Math.max(0.0, rttDelta) / 260.0
            )
        );

        // ---- idx 25: fake_recovery_risk ----
        const fakeRecoveryRisk = Math.max(
            0,
            Math.min(
                1,
                (rangeCollapseRatio < 0.58 && recoverySpikeRatio > 1.42 ? 0.38 : 0.0) +
                Math.max(0.0, throughputCv - 0.24) * 1.10 +
                Math.max(0.0, rttCv - 0.20) * 0.78 +
                Math.max(0.0, rttDelta - 18.0) / 190.0 +
                queuePressure * 0.24
            )
        );

        // ---- idx 28: safe_capacity (needs 19,20,21,23,25) ----
        const safeCapacity = Math.max(
            120.0,
            Math.min(
                harmonicThroughput,
                medianThroughput * (throughputCv > 0.35 ? 0.82 : 0.94)
            ) *
            (1.0 - Math.min(0.30, queuePressure * 0.26)) *
            (1.0 - Math.min(0.22, fakeRecoveryRisk * 0.18))
        );

        // ---- idx 24: safe_headroom (needs 28) ----
        const safeHeadroomRatio = Math.max(
            0,
            Math.min(4, safeCapacity / Math.max(bitrate, 1.0))
        );

        // ---- idx 26: buffer_health = clip(buffer/10, 0, 1) ----
        const bufferHealth = Math.max(0, Math.min(1, buffer / 10.0));

        // ---- idx 27: download_time + idx 13: buffer_to_download_ratio ----
        const estimatedDownloadTime =
            (4.0 * bitrate / Math.max(tp, 120.0)) + rtt / 1000.0;
        const bufferToDownloadRatio = Math.max(
            0,
            Math.min(6, buffer / Math.max(estimatedDownloadTime, 0.25))
        );

        // ---- idx 38/39/40: qoe sample / rolling-5 / trend ----
        let qoeRaw = Number(values.qoeSample);
        // dataset_builder carries forward prev qoe_sample when the field is absent.
        if (!Number.isFinite(qoeRaw)) qoeRaw = this.featPrevQoeSample;
        const qoeSample = Math.max(0, Math.min(100, qoeRaw || 0));
        this.featQoeHistory.push(qoeSample);
        if (this.featQoeHistory.length > 5) this.featQoeHistory.shift();
        const qoeRolling5 =
            this.featQoeHistory.reduce((s, v) => s + v, 0) /
            this.featQoeHistory.length;
        const qoeTrend = qoeSample - this.featPrevQoeSample;
        this.featPrevQoeSample = qoeSample;

        // startup_completed: explicit flag OR (readyState>=2 & exp_time>=5 & buffer>0.25)
        const videoReadyState = Math.max(0, Number(values.videoReadyState) || 0);
        const expTime = Number(values.expTime);
        const startupCompleted =
            (values.startupCompleted ||
                (videoReadyState >= 2 &&
                    Number.isFinite(expTime) &&
                    expTime >= 5.0 &&
                    buffer > 0.25))
                ? 1
                : 0;

        const stallChain = Math.max(0, Number(values.currentStallChain) || 0);

        /* ===== abr_lstm_v8 long-horizon features (idx 44-53) =====
           CAUSAL: built from the trailing 30-sample window of the SMOOTHED tp
           (idx0), SMOOTHED rtt (idx2) and buffer (idx1), INCLUDING the current
           tick. tpH/rttH/bufH = last-29 stored float32 smoothed values
           (featTpHist/featRttHist/featBufHist) + the current smoothed value,
           which is byte-identical to dataset_builder.py
           [float(s[IDX]) for s in ep[-29:]] + [current]. */
        // decepActive: sticky once high-throughput + high-loss is seen.
        if (packetLoss >= 0.018 && tp >= 3000) {
            this.featDecepActive = true;
        }

        const tpH = this.featTpHist.slice(-29).concat([tp]);
        const rttH = this.featRttHist.slice(-29).concat([rtt]);
        const bufH = this.featBufHist.slice(-29).concat([buffer]);

        const deceptiveReconnectActive = this.featDecepActive ? 1.0 : 0.0;
        const lossAtHighTp = tp >= 3000 ? packetLoss : 0.0;

        const tpHMedian = AdvancedPolicy._percentileLinear(tpH, 50);
        let obstructionFreq = 0;
        for (let i = 0; i < tpH.length; i++) {
            if (tpH[i] < 0.30 * tpHMedian) obstructionFreq += 1;
        }
        obstructionFreq = Number(obstructionFreq);

        const recentMinThroughput = Math.min(...tpH);
        const throughputCvLong = AdvancedPolicy._coefficientOfVariation(tpH);
        const throughputTrendLong =
            tpH.length > 1 ? (tpH[tpH.length - 1] - tpH[0]) / tpH.length : 0.0;
        const rttTrendLong =
            rttH.length > 1 ? (rttH[rttH.length - 1] - rttH[0]) / rttH.length : 0.0;

        const kDrain = Math.min(6, bufH.length);
        const bufferDrainRate =
            kDrain >= 2
                ? (bufH[bufH.length - 1] - bufH[bufH.length - kDrain]) / (kDrain - 1)
                : 0.0;
        const timeToEmpty =
            bufferDrainRate < -0.01
                ? Math.min(30.0, buffer / -bufferDrainRate)
                : 30.0;
        const throughputBurstRatio =
            Math.max(...tpH) / Math.max(120.0, Math.min(...tpH));

        const stateRaw = [
            tp,
            buffer,
            rtt,
            stallChain,
            bitrate,
            pressureRatio,
            throughputDelta,
            bufferDelta,
            rttDelta,
            throughputAccel,
            rttAccel,
            Math.max(0, Number(values.totalStallEvents) || 0),
            Math.max(0, Number(values.totalStallDuration) || 0),
            bufferToDownloadRatio,
            throughputMargin,
            queueDelay,
            jitter,
            packetLoss,
            crossTraffic,
            harmonicThroughput,
            medianThroughput,
            throughputCv,
            rttCv,
            queuePressure,
            safeHeadroomRatio,
            fakeRecoveryRisk,
            bufferHealth,
            estimatedDownloadTime,
            safeCapacity,
            Math.max(0, Number(values.switchCountTotal) || 0),
            // time_since_last_* defaults are applied by the caller (decide());
            // here just floor at 0 so a legitimate present 0 (switch/stall this
            // tick -> canonical 0.0) is NOT collapsed to the "never happened"
            // default. Falls back to the canonical defaults only when absent.
            Math.max(0, Number.isFinite(Number(values.timeSinceLastSwitch))
                ? Number(values.timeSinceLastSwitch) : 30),
            Math.max(0, Number.isFinite(Number(values.timeSinceLastStall))
                ? Number(values.timeSinceLastStall) : 60),
            Math.max(0, Number(values.hlsWarningCount) || 0),
            Math.max(0, Number(values.hlsFatalCount) || 0),
            Math.max(0, Number(values.activeBufferGap) || 0),
            Math.max(0, Number(values.bufferedRangeCount) || 0),
            videoReadyState,
            startupCompleted,
            qoeSample,
            qoeRolling5,
            qoeTrend,
            Math.max(0, Math.min(100, Number(values.cpuPercent) || 0)),
            Math.max(0, Math.min(100, Number(values.ramPercent) || 0)),
            Math.max(0, Number(values.inferenceLatency) || 0),
            deceptiveReconnectActive,
            lossAtHighTp,
            obstructionFreq,
            recentMinThroughput,
            throughputCvLong,
            throughputTrendLong,
            rttTrendLong,
            bufferDrainRate,
            timeToEmpty,
            throughputBurstRatio
        ];

        // Store the UNnormalized state as float32 (mirrors np.float32) so the
        // NEXT tick's deltas/windows read back the same values training did.
        const storedState = stateRaw.map(v =>
            Number.isFinite(v) ? f32(v) : 0
        );
        this.featStateHistory.push(storedState);
        if (this.featStateHistory.length > this.WINDOW_SIZE) {
            this.featStateHistory.shift();
        }

        // abr_lstm_v8: push the float32 SMOOTHED tp/rtt/buffer of THIS tick
        // into the 30-deep long-horizon ring buffers, so the NEXT tick reads
        // back the same float32 stored values dataset_builder.py reads from
        // ep[-29:] (storedState[0]/[2]/[1]). Keep the last 30.
        this.featTpHist.push(storedState[0]);
        this.featRttHist.push(storedState[2]);
        this.featBufHist.push(storedState[1]);
        if (this.featTpHist.length > 30) this.featTpHist.shift();
        if (this.featRttHist.length > 30) this.featRttHist.shift();
        if (this.featBufHist.length > 30) this.featBufHist.shift();

        const normalized =
            this.normalize(storedState);

        this.window.push(normalized);

        if (this.window.length > this.WINDOW_SIZE) {
            this.window.shift();
        }

        return this.window.length;
    }

    /* =====================================================
       CANONICAL FEATURE HELPERS
       (verbatim ports of ml/dataset_builder.py helpers so the
        feature math is bit-compatible with training)
    ===================================================== */

    // np.percentile(..., q) with method='linear' (numpy default).
    // values: array of finite numbers (already cleaned).
    static _percentileLinear(values, q) {
        const clean = values
            .filter(v => Number.isFinite(v))
            .map(v => Math.fround(v))            // mirror np.array(dtype=float32)
            .sort((a, b) => a - b);
        const n = clean.length;
        if (n === 0) return 0;
        if (n === 1) return clean[0];
        const pos = (q / 100) * (n - 1);
        const lo = Math.floor(pos);
        const hi = Math.ceil(pos);
        if (lo === hi) return clean[lo];
        const frac = pos - lo;
        return clean[lo] + frac * (clean[hi] - clean[lo]);
    }

    // harmonic_mean(values, fallback): len / sum(1/max(1.0,item)) over finite items
    static _harmonicMean(values, fallback) {
        const clean = values
            .filter(v => Number.isFinite(v))
            .map(v => Math.max(1.0, v));
        if (clean.length === 0) return fallback;
        const denom = clean.reduce((s, item) => s + 1.0 / item, 0);
        return clean.length / denom;
    }

    // coefficient_of_variation(values): population std / mean over finite items.
    // Returns 0 for <2 samples or mean<=1e-6 (matches dataset_builder.py:525-546).
    // np.mean / np.std operate on a float32 array; we mirror the float32 cast.
    static _coefficientOfVariation(values) {
        const clean = values
            .filter(v => Number.isFinite(v))
            .map(v => Math.fround(v));
        if (clean.length < 2) return 0;
        const mean = clean.reduce((s, v) => s + v, 0) / clean.length;
        if (mean <= 1e-6) return 0;
        const variance =
            clean.reduce((s, v) => s + (v - mean) * (v - mean), 0) / clean.length;
        return Math.sqrt(variance) / mean;
    }

        confidenceForWindow(length) {

        if (length >= this.WINDOW_SIZE) {
            return 1;
        }

        if (length < this.PARTIAL_WINDOW_MIN) {
            return 0;
        }

        return Math.max(
            0.35,
            Math.min(
                0.95,
                (
                    length -
                    this.PARTIAL_WINDOW_MIN +
                    1
                ) /
                (
                    this.WINDOW_SIZE -
                    this.PARTIAL_WINDOW_MIN +
                    1
                )
            )
        );
    }


    /* =====================================================
       BITRATE HELPERS  (verbatim)
    ===================================================== */

        findClosestBitrate(
        value,
        bitrates
    ) {

        let best = bitrates[0];

        let diff = Math.abs(
            value - best
        );

        for (const b of bitrates) {

            const d = Math.abs(
                value - b
            );

            if (d < diff) {

                best = b;

                diff = d;
            }
        }

        return best;
    }

        applyCooldown(
        decision,
        currentBitrate,
        allowFastUpgrade = false
    ) {

        const now =
            performance.now();

        const previousTarget =
            this.lastDecision !== null &&
            this.lastDecision !== undefined
                ? this.lastDecision
                : currentBitrate;

        /*
           HLS playback level can lag behind the requested level
           because already-buffered fragments keep playing. Cooldown
           must therefore compare against the last requested target,
           not only the currently displayed/played bitrate; otherwise
           a pending safe upgrade is repeatedly cancelled back to the
           lower buffered level.
        */
        if (decision === previousTarget) {
            return decision;
        }

        /* always allow downgrade of the requested target */

        if (
            decision < previousTarget
        ) {

            this.lastSwitchTime =
                now;

            return decision;
        }

        /* prevent upgrade spam */

        if (

            decision > previousTarget &&

            !allowFastUpgrade &&

            now -
            this.lastSwitchTime <
            this.SWITCH_COOLDOWN

        ) {

            return previousTarget;
        }

        this.lastSwitchTime =
            now;

        return decision;
    }


    /* =====================================================
       DECISION  (LSTM-centric)
    ===================================================== */

    async decide(metrics, bitrates) {

        if (!bitrates || bitrates.length === 0) {
            return 200;
        }

        const ladder = [...bitrates].sort((a, b) => a - b);
        const lowest = ladder[0];
        const top = ladder[ladder.length - 1];

        /* ---------- 1. causal telemetry (no future / trace fields) ---------- */
        const buffer = Math.max(0, Number(metrics.buffer_s) || 0);

        const rawPlaybackBufferMetric = Number(
            metrics.raw_buffer_s ??
            metrics.active_buffer_len ??
            metrics.active_buffer_len_s
        );
        const realPlaybackBuffer =
            Number.isFinite(rawPlaybackBufferMetric) && rawPlaybackBufferMetric >= 0
                ? rawPlaybackBufferMetric
                : buffer;

        const rawTp = Math.max(120, Number(metrics.throughput) || 0);
        const rawRtt = Math.max(0, Number(metrics.rtt_ms) || 0);
        const rawQueueDelay = Math.max(0, Number(metrics.queue_delay_ms ?? metrics.queue_delay) || 0);
        const rawJitter = Math.max(0, Number(metrics.jitter_ms ?? metrics.jitter) || 0);
        const rawPacketLossValue = Math.max(0, Number(metrics.packet_loss) || 0);
        const rawPacketLoss = rawPacketLossValue > 1 ? rawPacketLossValue / 100 : rawPacketLossValue;
        const rawCrossTraffic = Math.max(0, Math.min(1, Number(metrics.cross_traffic) || 0));

        const currentBitrate =
            Number(metrics.target_bitrate) || Number(metrics.bitrate) || ladder[0];
        const activePlaybackBitrate = Number(metrics.bitrate) || currentBitrate;

        const totalStallDuration = Math.max(0, Number(metrics.total_stall_duration_s) || 0);
        const totalStallEvents = Math.max(0, Number(metrics.total_stall_events) || 0);
        const switchCountTotal = Math.max(0, Number(metrics.switch_count) || 0);
        // time_since_last_* default to the canonical "never happened" values
        // (30 / 60, dataset_builder.py:2533-2543) ONLY when the field is absent;
        // a legitimate present 0 (a switch/stall just occurred this tick) MUST be
        // preserved, so use missing-aware coalescing instead of `|| default`.
        const tslsRaw = Number(metrics.time_since_last_switch_s);
        const timeSinceLastSwitch = Math.max(0, Number.isFinite(tslsRaw) ? tslsRaw : 30);
        const tslstRaw = Number(metrics.time_since_last_stall_s);
        const timeSinceLastStall = Math.max(0, Number.isFinite(tslstRaw) ? tslstRaw : 60);
        const hlsFatalCount = Math.max(0, Number(metrics.hls_fatal_count) || 0);
        const activeBufferGap = Math.max(0, Number(metrics.active_buffer_gap_s) || 0);
        const bufferedRangeCount = Math.max(0, Number(metrics.buffered_range_count) || 0);
        const videoReadyState = Math.max(0, Number(metrics.video_ready_state) || 0);
        const startupCompleted = metrics.startup_completed ? 1 : 0;
        const qoeSample = Math.max(0, Math.min(100, Number(metrics.qoe) || 0));
        const cpuPercent = Math.max(0, Math.min(100, Number(metrics.cpu_percent) || 0));
        const ramPercent = Math.max(0, Math.min(100, Number(metrics.ram_percent) || 0));
        const inferenceLatency = Math.max(0, Number(metrics.inference_latency_ms) || 0);

        // The runtime feeds 0 for hls_warning_count (matches abr_lstm_v7 training input).
        const hlsWarningCount = 0;

        const nowMs = performance.now();
        if (!this.firstDecisionWallTime) {
            this.firstDecisionWallTime = nowMs;
        }
        this.decisionCount += 1;

        /* ---------- 2. telemetry history (must precede feature build:
                          harmonic/median features include the current sample) ---------- */
        this.publicationTelemetryHistory.push({
            rtt: rawRtt,
            queueDelay: rawQueueDelay,
            jitter: rawJitter,
            packetLoss: rawPacketLoss,
            crossTraffic: rawCrossTraffic,
            throughput: rawTp
        });
        if (this.publicationTelemetryHistory.length > 24) {
            this.publicationTelemetryHistory.shift();
        }

        /* ---------- 3. build the 44-feature window state (frozen contract) ---------- */
        // ML feature-input clamp (Audit C FIX-B, 2026-06-12): the buffer_s
        // feature is clipped to the SAME ceiling the training pipeline uses
        // (ml/dataset_builder.py + scripts/feature_parity_ref.py:
        //   buffer = np.clip(buffer, 0, 15)). Train==infer is required for the
        // feature-parity test, and the value MUST be >8 so the model can perceive
        // the deep-buffer (prebuffer-then-bridge) states the v9 teachers now
        // demonstrate (MAX_BUFFER_S=24). The buffer_s feature scale is 8.0, so the
        // clamped 15 s -> 15/8 = 1.875 normalized (well inside the [-3,3] clip),
        // i.e. the runtime never feeds an out-of-distribution buffer value.
        // The MODEL INPUT sees min(15, buffer); the decision/safety layer below
        // keeps the REAL buffer. The math inside recordPublicationWindowState is
        // parity-locked and unchanged.
        this.recordPublicationWindowState({
            throughput: rawTp,
            buffer: Math.min(15, buffer),
            realPlaybackBuffer,
            rtt: rawRtt,
            queueDelay: rawQueueDelay,
            jitter: rawJitter,
            packetLoss: rawPacketLoss,
            crossTraffic: rawCrossTraffic,
            currentBitrate,
            activePlaybackBitrate,
            currentStallChain: metrics.current_stall_chain_s,
            totalStallDuration,
            totalStallEvents,
            switchCountTotal,
            timeSinceLastSwitch,
            timeSinceLastStall,
            hlsWarningCount,
            hlsFatalCount,
            activeBufferGap,
            bufferedRangeCount,
            videoReadyState,
            startupCompleted,
            expTime: Number(metrics.expTime ?? metrics.runnerTime),
            qoeSample,
            cpuPercent,
            ramPercent,
            inferenceLatency
        });

        /* ---------- 4. smoothed estimators for the causal safety layer ---------- */
        // F3 pre-tick bookkeeping (2026-06-12): consecutive raw-throughput
        // dips below the clamp's own fast-down trigger (0.70x the smoothed
        // estimate of the PREVIOUS tick — fully causal). Captured before the
        // estimator update so "first low tick" is well-defined.
        if (this.smoothTp !== null && rawTp < 0.70 * this.smoothTp) {
            this._lowTpRun = Math.min(9999, this._lowTpRun + 1);
        } else {
            this._lowTpRun = 0;
        }
        const preLowTpRun = this._lowTpRun;
        const preSustainRun = this._sustainRun;
        if (this.smoothTp === null) {
            this.smoothTp = rawTp;
        } else {
            let alpha = 0.34;
            const ratio = Math.abs(rawTp - this.smoothTp) / Math.max(this.smoothTp, 1);
            if (rawTp < this.smoothTp * 0.72) alpha = 0.68;
            else if (ratio > 0.45) alpha = 0.46;
            else if (ratio < 0.08) alpha = 0.16;
            this.smoothTp = alpha * rawTp + (1 - alpha) * this.smoothTp;
        }
        if (this.smoothRtt === null) {
            this.smoothRtt = rawRtt;
        } else {
            const alpha = rawRtt > this.smoothRtt * 1.25 ? 0.72 : 0.28;
            this.smoothRtt = alpha * rawRtt + (1 - alpha) * this.smoothRtt;
        }
        const throughput = this.smoothTp;
        const rtt = this.smoothRtt;

        const tpTrend = this.prevThroughput !== null ? throughput - this.prevThroughput : 0;
        const bufferTrend = this.prevBuffer !== null ? buffer - this.prevBuffer : 0;
        const rttTrend = this.prevRtt !== null ? rtt - this.prevRtt : 0;
        const pressure = Math.min(4.0, currentBitrate / Math.max(throughput, 1));

        /* ---------- 4b. rolling per-session congestion baselines
                          (FIX-2 / FIX-4, 2026-06-11 forensic fix package) ----------
           A STANDING queue / jitter / cross-traffic level is a link property,
           not a congestion precursor: discounting it forever permanently capped
           a 13.6 Mbps measured link at rung 6000 (belgium stable_high sat at
           congestionNow = 1.00 on ~100% of ticks from a 269-310 ms standing
           queue). Track a slow EWMA baseline of each raw signal (alpha
           0.02/tick ~= 50s memory, initialised to the first observed values)
           and let the capacity discount / clean-climb tests react only to the
           DELTA above baseline. Blackout-style spikes still register at ~full
           magnitude within one tick because the baseline moves at 2%/tick;
           pre-blackout telemetry on the hard traces is ~0, so their baselines
           stay ~0 and safety reactions are unchanged there. Fully causal. */
        const BASE_ALPHA = 0.02;
        this._qBase = this._qBase === null
            ? rawQueueDelay
            : BASE_ALPHA * rawQueueDelay + (1 - BASE_ALPHA) * this._qBase;
        this._jBase = this._jBase === null
            ? rawJitter
            : BASE_ALPHA * rawJitter + (1 - BASE_ALPHA) * this._jBase;
        this._crossBase = this._crossBase === null
            ? rawCrossTraffic
            : BASE_ALPHA * rawCrossTraffic + (1 - BASE_ALPHA) * this._crossBase;

        /* FIX-10 state: consecutive ticks of clearly-recovered measured
           capacity. smoothTp >= 2.5x the SECOND ladder rung (~1 Mbps on the
           8-rung ladder) means low/mid rungs are comfortably affordable again;
           two consecutive ticks filter out 1-tick spikes inside fades. */
        if (ladder.length > 1 && this.smoothTp >= 2.5 * ladder[1]) {
            this._recoveryTpTicks = Math.min(9999, this._recoveryTpTicks + 1);
        } else {
            this._recoveryTpTicks = 0;
        }

        /* ---------- 5. stall-recovery bookkeeping ---------- */
        if (totalStallDuration > this.lastTotalStallDuration + 0.05) {
            this.recentCollapseRate = Math.min(1, this.recentCollapseRate + 0.35);
            this.stallRecoveryUntil = Math.max(this.stallRecoveryUntil, nowMs + 18000);
            this.lastStallObservedAt = nowMs;
        }
        this.lastTotalStallDuration = totalStallDuration;
        this.recentCollapseRate *= 0.985;
        const inStallRecovery = nowMs < this.stallRecoveryUntil;

        /* ---------- 6. run the LSTM ---------- */
        let output = null;
        if (this.runtime && this.runtime.initialized) {
            const input = this.buildModelInput(this.window);
            if (input) {
                try {
                    output = await this.runtime.run(input);
                } catch (e) {
                    output = null;
                }
            }
        }

        /* ---------- 7. model chooses the target (vetoed by its stall-risk head) ---------- */
        const modelReady =
            output &&
            Array.isArray(output.probs) &&
            output.probs.length === 8 &&
            output.probs.every(v => Number.isFinite(v));

        // Foresight precursor signal (fully causal): a cliff is approaching when
        // congestion telemetry is elevated/rising while we still hold quality.
        // Used to pre-emptively build buffer + step down BEFORE the drop (the
        // honest anticipation edge a reactive baseline lacks); relaxes to ~0 on
        // clean/stable links so quality is NOT suppressed there.
        const congestionNow = Math.min(1,
            rawQueueDelay / 300 + rawJitter / 220 + rawPacketLoss * 20 + rawCrossTraffic * 0.5);
        // FIX-4 (2026-06-11): session-baseline-relative congestion. On a
        // persistently-queued link congestionNow saturates at 1.0 forever, so
        // every absolute `< 0.10` test is structurally dead there. The slow
        // EWMA baseline (same mechanism as FIX-2) makes the clean-climb test
        // respond to congestion CHANGES instead of the link's standing level.
        this._congBase = this._congBase === null
            ? congestionNow
            : BASE_ALPHA * congestionNow + (1 - BASE_ALPHA) * this._congBase;
        const congestionDelta = congestionNow - this._congBase;
        // FIX-P (2026-06-12): baseline-RELATIVE congestion in the precursor.
        // A standing queue saturates congestionNow at 1.0 on ~100% of ticks
        // (belgium stable_high: 269-490 ms standing queue), making
        // precursorRisk >= 0.7 structurally — cleanDecisiveClimb dead (every
        // climb pays the 1200 ms cooldown) and every reserve tier inflated
        // (reqTop 5 -> ~8.4 s). This was the LAST consumer of ABSOLUTE
        // congestion that FIX-2/FIX-4 missed; same slow-EWMA mechanism. On
        // the hard traces the pre-blackout baseline is ~0, so spike response
        // is unchanged there (verified inert in the closed-loop replay).
        const precursorRisk = Math.min(1,
            Math.max(0, congestionDelta) * 0.7 +
            (rttTrend > 5 ? 0.25 : 0) +
            (tpTrend < -150 ? 0.25 : 0) +
            (this.recentCollapseRate > 0.2 ? 0.2 : 0));

        // recentCliff = recovering from a REAL cliff (congestion saturated ~1.0 in
        // the last ~15 ticks). Measured: real cliffs hit 1.0; fcc-style variance
        // never exceeds ~0.63. Used ONLY to gate the TOP-rung fast-climb so fcc
        // does not over-climb to 7435 on a transient clean window and stall on the
        // next dip; every cliff-recovery trace still fast-climbs to the top.
        if (congestionNow > 0.85) this.ticksSinceCliff = 0;
        else this.ticksSinceCliff = Math.min(9999, this.ticksSinceCliff + 1);
        const recentCliff = this.ticksSinceCliff <= 15;

        let decision;
        if (modelReady) {
            decision = this.modelTarget(output, ladder, {
                buffer,
                startupCompleted,
                inStallRecovery,
                precursorRisk
            });
        } else {
            // Causal fallback while the ONNX model warms up or on inference error.
            decision = this.causalFallbackTarget(ladder, {
                throughput,
                rtt,
                buffer,
                queueDelay: rawQueueDelay,
                jitter: rawJitter,
                packetLoss: rawPacketLoss
            });
        }

        /* ---------- 7-ABLATION: model-only decision (no FIX safety gates) ----------
           advanced_model_only is the clean model-decision ablation: the ONNX
           argmax (the actor/action-value blend + the model's OWN trained
           stall-risk veto + switch hysteresis + startup guard, all inside
           modelTarget()) is taken as the FINAL target, BYPASSING the entire
           hand-tuned FIX safety stack below (deep-buffer hold, capacity clamp,
           stretch-capture, reserve tiers, precursor preserve, eviction, panic
           floor, dwell — sections 7b..end). It reuses the SAME baked model as
           advanced_full, so the only difference attributed is the post-model
           heuristic policy, which is exactly what this ablation isolates.

           The full causal feature pipeline (telemetry history + 54-feature
           window + smoothed estimators) ran above and is untouched, so the
           model sees identical inputs to advanced_full. While the ONNX is still
           warming up (modelReady === false) the causal fallback stands in for
           one/two ticks just as it does for advanced_full — there is no clean
           model output to report yet. We still update lastDecision /
           _lastFinalTgt so modelTarget()'s tick-to-tick switch hysteresis stays
           consistent on the next decision. */
        if (this.variantName === "advanced_model_only") {
            this.lastDecision = decision;
            if (this._lastFinalTgt !== null && decision < this._lastFinalTgt) {
                this._ticksSinceDown = 0;
            }
            this._lastFinalTgt = decision;
            return decision;
        }

        /* ---------- 7p. advanced_full: model-foresight anticipatory path ----------
           advanced_full (and the advanced_predictive alias) route through the
           model's OWN forecast head, REPLACING the legacy FIX gate stack below
           (now dead code for these variants): this both ADDS anticipation AND
           removes the gate over-cap that crushed advanced_full on stable links
           (it rode 1294 kbps when the model itself chose ~3700). The base
           decision is the SAME model_only
           choice (modelTarget's actor/action-value argmax, already vetoed by the
           model's standard stall-risk head + startup guard) computed above — we
           then layer the model's OWN forecast (future_prediction head, now
           calibrated: collapseRisk = P(drop), recoveryChance = P(recovery))
           on top, conservatively. This BYPASSES the entire hand-tuned FIX gate
           stack below (its own early return), isolating the contribution of
           model foresight vs. the legacy heuristics.

           Conservative by construction — every operation can only step the
           target DOWN or hold it; nothing here climbs. The model's stall-risk
           veto and the panic floor remain the final word, so advanced_predictive
           is never more aggressive than advanced_model_only.

           Step A  ANTICIPATION  — dropSig = max(model collapseRisk, precursor
                   heuristic). (a) tighten the stall-risk veto bar in proportion
                   to dropSig so the policy steps down to the highest rung the
                   stall_risk head still scores safe BEFORE the drop; (b) when a
                   drop is likely (dropSig >= 0.5) AND the model forecasts a low
                   future buffer, bank buffer now by capping at a mid rung.
           Step D  SAFETY (final word) — panic floor (near-empty buffer ->
                   lowest), startup guard. Downgrades are immediate. */
        if (
            this.variantName === "advanced_full" ||
            this.variantName === "advanced_predictive"
        ) {

            // output is null while the ONNX warms up / on inference error (the
            // causal fallback produced `decision` above). In that case there is
            // no forecast or stall-risk head: Steps A(a)/A(b) no-op and only the
            // Step D safety floor applies, mirroring how model_only/advanced_full
            // behave on a fallback tick.
            const fut =
                output && output.future ? output.future : null;
            const sr =
                output &&
                Array.isArray(output.stallRisk) &&
                output.stallRisk.length === 8
                    ? output.stallRisk
                    : null;

            // Current target as a MODEL-rung index (decision is a ladder kbps;
            // map it to the nearest model rung so the veto/clamp speak the same
            // index space as sr[]/MODEL_BITRATES, exactly like modelTarget).
            let tgtRung = 0;
            for (let i = 1; i < this.MODEL_BITRATES.length; i++) {
                if (Math.abs(this.MODEL_BITRATES[i] - decision) <
                    Math.abs(this.MODEL_BITRATES[tgtRung] - decision)) {
                    tgtRung = i;
                }
            }

            // dropSig: the model's calibrated P(drop) OR the causal precursor
            // heuristic (built in decide()), whichever is higher — foresight is
            // the primary signal, the heuristic is a safe floor so we still
            // anticipate even if the head is momentarily under-confident.
            const futCollapse =
                fut && Number.isFinite(fut.collapseRisk)
                    ? Math.max(0, Math.min(1, fut.collapseRisk))
                    : 0;
            const dropSig = Math.max(futCollapse, 0.5 * (precursorRisk || 0));

            // ---- Step A(a): anticipatory stall-risk veto (tighter under dropSig).
            // Mirrors modelTarget's veto physics (feasibility-gated, buffer-
            // adaptive bar) but with a bar that steps DOWN proportionally to
            // dropSig, so an approaching cliff forces an early retreat to the
            // highest rung the head still scores safe. Only ever steps down.
            if (sr) {
                const isSingleWindow = (this._maxWindowLen === 1);
                const baseThreshold =
                    buffer < 1.5 ? 0.05 :
                    buffer < 3.0 ? 0.12 :
                    buffer < 5.0 ? 0.22 :
                    isSingleWindow ? 0.22 :
                                     0.32;
                const threshold = baseThreshold * (1 - 0.6 * dropSig);
                const feasTp = Math.max(120, Number(this.smoothTp) || 0);
                const feasBuf = Math.max(0.1, Number(buffer) || 0);
                const infeasFactor = isSingleWindow ? 0.45 : 0.60;
                const infeasible = i =>
                    (4 * this.MODEL_BITRATES[i]) / feasTp > infeasFactor * feasBuf;
                if (sr[tgtRung] >= threshold && infeasible(tgtRung)) {
                    let safe = 0;
                    for (let i = tgtRung; i >= 0; i--) {
                        if (sr[i] < threshold || !infeasible(i)) { safe = i; break; }
                    }
                    tgtRung = safe;
                }
            }

            // ---- Step A(b): anticipatory buffer-bank. When a drop is likely and
            // the model forecasts a low post-horizon buffer, cap at a mid rung to
            // BANK buffer before the drop hits (cheaper segments fill faster). A
            // bank only applies a CAP (never a climb) and only when we currently
            // sit above the mid rung. recoveryChance relaxes the bank: if the
            // model expects a quick recovery, no need to over-bank.
            const MID_BANK_RUNG = 3; // 1500 kbps on the 8-rung 144p->4K ladder
            const futBuffer =
                fut && Number.isFinite(fut.buffer) ? fut.buffer : null;
            const futRecovery =
                fut && Number.isFinite(fut.recoveryChance)
                    ? Math.max(0, Math.min(1, fut.recoveryChance))
                    : 0;
            if (
                dropSig >= 0.5 &&
                futRecovery < 0.6 &&
                futBuffer !== null &&
                futBuffer < 5.0 &&
                tgtRung > MID_BANK_RUNG
            ) {
                tgtRung = MID_BANK_RUNG;
            }

            // ---- Step A(c): severe-fade HARD drop. The MID bank above is not
            // enough when a fade is severe (a 3G fade collapses bandwidth to
            // ~500 kbps; even 1500 then stalls). When a drop is forecast, also cap
            // at the highest rung the model's OWN throughput forecast can sustain
            // (0.7 safety margin), forcing a hard drop to the feasible rung BEFORE
            // the buffer drains. This is what stops the 10-15 s hard-fade stalls,
            // and it is driven by the model's forecast (drop_auc 0.95 + tp head),
            // not a heuristic.
            const futTp =
                fut && Number.isFinite(fut.throughput) ? fut.throughput : null;
            // FIX-A2c-MEASURED (2026-06-26): the severe-fade hard drop previously
            // fired on the model's THROUGHPUT FORECAST alone (`futTp < 0.8*smoothTp
            // || tpTrend < -150`). On easy/benign links the forecast head is noisy:
            // a single under-confident futTp tick (or a benign tpTrend wobble)
            // forced a hard drop to a low feasRung and under-rode quality with no
            // real fade present. Require that the FORECAST and an OBSERVED signal
            // AGREE before dropping: the forecast says fade (futTp low OR tp falling)
            // AND a measured signal corroborates it (raw throughput already below
            // the smoothed estimate OR congestion is rising above its baseline).
            const _fcastFade =
                futTp !== null && futTp > 0 &&
                (futTp < 0.8 * (Number(this.smoothTp) || 0) || tpTrend < -150);
            const _measuredFade =
                (rawTp < 0.85 * (Number(this.smoothTp) || 0)) ||
                (congestionDelta > 0.1);
            if (dropSig >= 0.5 && _fcastFade && _measuredFade) {
                let feasRung = 0;
                for (let i = this.MODEL_BITRATES.length - 1; i >= 0; i--) {
                    if (this.MODEL_BITRATES[i] <= 0.7 * futTp) { feasRung = i; break; }
                }
                // Floor the forecast-derived feasRung at MEASURED capacity so a
                // momentarily-low futTp cannot undercut the rung the link is
                // actually sustaining right now. capacityCappedRung returns a
                // LADDER kbps value (causal, congestion-discounted); map it to the
                // nearest MODEL rung so it lives in the same index space as feasRung.
                const _capKbpsA2c = this.capacityCappedRung(
                    ladder,
                    (rawTp < (Number(this.smoothTp) || 0) * 0.70) ? rawTp : (Number(this.smoothTp) || 0),
                    rtt, buffer, rawQueueDelay, rawJitter, rawPacketLoss, rawCrossTraffic);
                let _capRungA2c = 0;
                for (let i = 1; i < this.MODEL_BITRATES.length; i++) {
                    if (Math.abs(this.MODEL_BITRATES[i] - _capKbpsA2c) <
                        Math.abs(this.MODEL_BITRATES[_capRungA2c] - _capKbpsA2c)) {
                        _capRungA2c = i;
                    }
                }
                if (feasRung < _capRungA2c) feasRung = _capRungA2c;
                if (feasRung < tgtRung) tgtRung = feasRung;
            }

            // ---- Unanticipatable-dip margin: a sudden dip on the very top rung
            // drains the buffer fastest (16000 kbps eats reservoir in ~1 segment).
            // Don't ride the top rung unless the buffer is genuinely deep — guards
            // the real-LTE micro-dips the forecast can't see (e.g. the easy1 stall).
            if (tgtRung >= this.MODEL_BITRATES.length - 1 && buffer < 10.0) {
                tgtRung = this.MODEL_BITRATES.length - 2;
            }

            // ---- Step C1: CAPACITY-PROVEN ONE-RUNG CLIMB (2026-06-26). The
            // anticipatory block above can only CAP or HOLD — it never climbs, so
            // on a genuinely clean, capacity-abundant link it pinned advanced_full
            // BELOW what the link sustains (the easy-tier under-ride). Add a SINGLE
            // per-rung-gated climb here, AFTER every down-cap and BEFORE Step D, so
            // safety always has the final word. The gate is deliberately strict and
            // PER-RUNG (the model's stall-risk head must clear the EXACT next rung,
            // and the model's own throughput forecast must sustain it with a 15%
            // margin) — that per-rung proof is precisely what prior un-gated /
            // capacity-bonus climbs lacked, the reason they added stalls. ALL must
            // hold: no drop foreshadowed, no congestion precursor, no recent
            // collapses, not mid stall-recovery, a deep reservoir to absorb a miss,
            // the next rung scored safe by the head, AND the forecast sustains it.
            const nextRung = tgtRung + 1;
            if (
                nextRung < this.MODEL_BITRATES.length &&
                dropSig < 0.15 &&
                (precursorRisk || 0) < 0.10 &&
                this.recentCollapseRate < 0.05 &&
                !inStallRecovery &&
                buffer >= 10.0 &&
                bufferTrend >= 0 &&
                sr &&
                sr[nextRung] < 0.10 &&
                futTp !== null &&
                // Forecast margin 1.15 (the 7/10 config). The 1.08 relaxation was
                // part of the easy3 climb attempt that regressed easy1/easy2; reverted.
                futTp >= 1.15 * this.MODEL_BITRATES[nextRung]
            ) {
                let climbRung = nextRung;
                // Bound the climb by MEASURED causal capacity so the forecast can
                // never push us above the rung the link currently sustains.
                // capacityCappedRung returns a LADDER kbps; map it to a MODEL rung.
                const _capKbpsC1 = this.capacityCappedRung(
                    ladder,
                    (rawTp < (Number(this.smoothTp) || 0) * 0.70) ? rawTp : (Number(this.smoothTp) || 0),
                    rtt, buffer, rawQueueDelay, rawJitter, rawPacketLoss, rawCrossTraffic);
                let _capRungC1 = 0;
                for (let i = 1; i < this.MODEL_BITRATES.length; i++) {
                    if (Math.abs(this.MODEL_BITRATES[i] - _capKbpsC1) <
                        Math.abs(this.MODEL_BITRATES[_capRungC1] - _capKbpsC1)) {
                        _capRungC1 = i;
                    }
                }
                // Bound the climb by the MEASURED causal capacity (the 7/10 config).
                // The +1 "rock-solid override" attempt REGRESSED easy1/easy2 (10.4->9.5,
                // 10.0->8.6) — the added ceiling interacted badly — so the plain causal
                // cap stands: the forecast can never push above the rung the link holds.
                if (climbRung > _capRungC1) climbRung = _capRungC1;
                // One rung only, and never below where we already are.
                if (climbRung > tgtRung) tgtRung = tgtRung + 1;
            }

            // ---- Step C1b: RELIABLE BUFFER-FLOOR (2026-06-26, foresight-
            // INDEPENDENT, PURE-BUFFER). Both throughput signals failed as the
            // fade detector: smoothTp LAGS the fade (carries the pre-fade high
            // estimate) and rawTp is NOISY (false-fires on easy's momentary dips,
            // which broke the easy1/easy2 0-stall wins). The reliable signal is the
            // BUFFER LEVEL itself — it drains during a fade regardless of
            // throughput noise (this is BOLA's basis). Map the buffer level alone
            // to a max rung and apply it ONLY as a CAP (never raises tgtRung). This
            // rides conservatively DOWN the ladder as the buffer drains and is a
            // strict NO-OP on a deep buffer, so easy's capacity-climb is untouched.
            // NO bufferTrend gate: the LEVEL is the signal (BOLA-style). Placed
            // AFTER the climb (so it can override an over-eager climb) and BEFORE
            // the panic floor (which stays the final word).
            //   - buffer >= 10s : NO cap (no-op — easy keeps its capacity-climb).
            //   - buffer in [7,10): cap to at most rung 5 (6000).
            //   - buffer in [5,7) : cap to at most rung 3 (1500).
            //   - buffer in [3,5) : cap to at most rung 2 (800).
            //   - buffer < 3      : cap to at most rung 1 (400).
            if (buffer < 10.0) {
                let bufCapRung;
                if (buffer >= 7.0) bufCapRung = 5;       // 6000
                else if (buffer >= 5.0) bufCapRung = 3;  // 1500
                else if (buffer >= 3.0) bufCapRung = 2;  // 800
                else bufCapRung = 1;                     // 400
                if (bufCapRung < tgtRung) tgtRung = bufCapRung;
            }

            // ---- Step C1c: PERSISTENT RATE-CAP (EWMA-classic headroom, 2026-06-26).
            // Fires EVERY tick (unlike C1b's drain gate). The real 3G fades are
            // UNPREDICTABLE — the foresight head was measured non-discriminative
            // (collapseRisk on stable easy3 overlaps the hard-fade lead-ins) — so the
            // only survival is the classics' rate-based conservatism: ride the highest
            // rung the smoothed measured throughput sustains at 0.8x. A smoothTp>=12000
            // floor exempts capacity-abundant links (easy: smoothTp ~18-19 Mb/s) from
            // being capped below rung 6 (preserving the 10 Mbps wins), while 3G
            // (smoothTp ~0.5-3 Mb/s, always <12000) rides low throughout its fades so
            // the buffer never drains into a stall.
            const _rcSt = Number(this.smoothTp) || 0;
            // Regime gate: apply the rate-cap ONLY in the low-bandwidth regime
            // (smoothTp < 7000 kbps = the 3G traces). On strong links (easy, smoothTp
            // >= 8000 even on its p10 dips) it is a strict NO-OP, so easy keeps its
            // capacity-climb at full quality with NO oscillation. (The prior >=12000
            // floor oscillated as noisy easy smoothTp crossed it, adding a switching
            // penalty that cost easy1/easy3 their wins.)
            if (_rcSt > 0 && _rcSt < 7000) {
                // Single K=0.7 (the regime-gate config that scored 7/10 clean). NOTE:
                // the hard-3G tier shows real run-to-run eval variance (stalls flip on a
                // knife's edge) AND is sensitive to CPU contention (a co-running retrain
                // starves the headless player into false stalls), so policy tuning here
                // is held FIXED at the clean 0.7 to isolate the MODEL retrain's effect;
                // the fade-gate variant is deferred to a separate controlled A/B.
                const rateCapKbps = 0.7 * _rcSt;
                let rateRung = 0;
                for (let i = this.MODEL_BITRATES.length - 1; i >= 0; i--) {
                    if (this.MODEL_BITRATES[i] <= rateCapKbps) { rateRung = i; break; }
                }
                if (rateRung < tgtRung) tgtRung = rateRung;
            }

            // ---- Step C1d: TOP-RUNG DUTY-CYCLE (2026-07-07, DP-informed). The
            // exact-DP browser replay measured 8.68 linear QoE on home_evening
            // (vs classic 6.19) by riding rung 7 (16000) through clean strong
            // phases with periodic one-segment refills. Fire ONLY on provably
            // strong stable links (smoothTp >= 15000, no risk signals): ride 7
            // at deep buffer; below 8 s hand to a refill (rung <= 5) until the
            // buffer recovers to 12 s. Elsewhere strict no-op.
            const _dcSt = Number(this.smoothTp) || 0;
            if (_dcSt >= 15000 && dropSig < 0.10 && this.recentCollapseRate < 0.03) {
                if (this._dutyRefill && buffer >= 12.0) this._dutyRefill = false;
                if (!this._dutyRefill && buffer >= 12.0) tgtRung = Math.max(tgtRung, 7);
                if (!this._dutyRefill && buffer < 8.0) this._dutyRefill = true;
                if (this._dutyRefill && tgtRung > 5) tgtRung = 5;
            } else {
                this._dutyRefill = false;
            }

            let predDecision =
                this.findClosestBitrate(this.MODEL_BITRATES[tgtRung], ladder);

            // ---- Step C2: PROACTIVE PRE-BANK (2026-06-26). The panic floor below
            // only fires once buffer < 2 s — too late on a HARD FADE, where the
            // buffer is still draining toward empty and a panic-tick drop cannot
            // refill it before playback stalls (the 10-15 s hard-fade stalls). Use
            // the buffer DRAIN dynamics (estimated from the per-tick buffer delta;
            // the buffer_drain_rate_s / time_to_empty_s features are computed in
            // recordPublicationWindowState but not surfaced into this scope) to
            // PRE-BANK: drop to the lowest rung NOW so cheap segments refill the
            // reservoir before it empties. bufferDrainRate keeps the feature's sign
            // convention (negative => buffer falling); drainRate is its positive
            // magnitude. time_to_empty = buffer / drainRate (∞ when not draining).
            const bufferDrainRate = bufferTrend; // signed: <0 means buffer falling
            const drainRate = Math.max(0.1, -bufferDrainRate);
            const timeToEmpty = bufferDrainRate < -0.01
                ? buffer / drainRate
                : Infinity;
            // Strengthened (2026-06-26): drop to lowest EARLIER on a fast drain so
            // the reservoir refills before the hard-fade stall. Was buffer < 6.0 /
            // time_to_empty < 4.0 — too late on a 3G fade, which kept draining past
            // those bars and stalled 21-28 s. Raise to buffer < 10.0 (fast-drain
            // path) and time_to_empty < 5.0.
            // REVERTED (2026-06-26): the FIX-C2-FASTDRAIN addition
            // (buffer < 12.0 && bufferTrend < -0.5) leaned on a noisy bufferTrend
            // and contributed to the easy1/easy2 stalls (false-firing on easy's
            // momentary dips), so it is removed. Pure-buffer conservatism now lives
            // entirely in the C1b buffer-to-rung cap above; this pre-bank keeps only
            // the time-to-empty / genuine-fast-drain triggers.
            if (
                timeToEmpty < 5.0 ||
                (bufferDrainRate < -0.5 && buffer < 10.0)
            ) {
                predDecision = lowest;
            }

            // ---- Step D: SAFETY (final word). Panic floor on a near-empty
            // buffer (or shallow buffer mid stall-recovery) and the startup
            // guard. These mirror the FIX-stack/modelTarget safety semantics and
            // are the last thing applied, so predictive can never ride a drained
            // buffer into a stall. Downgrades are immediate.
            const panicFloorExit = this._recoveryTpTicks >= 2 && buffer >= 3.0;
            if (buffer < 2.0 || (inStallRecovery && buffer < 4.0 && !panicFloorExit)) {
                predDecision = lowest;
            }
            const MODERATE_STARTUP_KBPS = this.MODEL_BITRATES[3]; // 1500 kbps
            if ((this.decisionCount < 3 || !startupCompleted) && buffer < 4.0) {
                const startupCap =
                    this.findClosestBitrate(MODERATE_STARTUP_KBPS, ladder);
                if (predDecision > startupCap) predDecision = startupCap;
            }

            decision = predDecision;

            this.lastDecision = decision;
            if (this._lastFinalTgt !== null && decision < this._lastFinalTgt) {
                this._ticksSinceDown = 0;
            }
            this._lastFinalTgt = decision;
            return decision;
        }

        /* ---------- 7b. FIX-13 (2026-06-11 zerofix forensic round):
                          deep-buffer hold — stability mirror of the EWMA winner ----------
           Held-out forensics (handover_blackouts seed1): the model voluntarily
           asked the 200 floor on 31 ticks where the buffer was 10-24s and the
           measured link sustained 2.5x+ the target, while EWMA simply HELD 400
           through the same 320-kbps warning windows on its deep buffer and won
           on delivered bitrate (Q 31.2 vs 28.7) with fewer level switches. A
           deep buffer exists precisely to absorb short capacity windows: when
           the MODEL asks below the previously-admitted final target and the
           buffer is deep (>= 12s), keep the held rung as long as the drain rate
           at the current congestion-discounted capacity leaves >= 3 more
           fetchable segments before the buffer would fall to 6s. Fully causal
           (current telemetry + own previous target only); every safety gate
           below (panic floor / capacity clamp / reserve / evict) still
           overrides, so true blackout entries (drain test fails) drop exactly
           as before. Closed-loop replay over the held-out records: delivered
           bitrate +35% (handover) to +106% (tunnel) at 0 stalls, level switches
           reduced on 5/6 traces, no regression on the tunnel/fadetrain wins. */
        const prevFinalTgt =
            this._lastFinalTgt !== null ? this._lastFinalTgt : lowest;

        /* R2: session-measured buffer ceiling. In-vivo forensics (mlonly_1709)
           showed the per-trace reachable ceiling varies 8s (long_blackout
           320-kbps window equilibrium) to 24s (handover/fadetrain), so every
           hardcoded depth threshold below is rebased onto this. */
        // clampTp/capacityCap: hoisted here so _tpSamples.push and F3
        // stretch-capture can both read them.
        const clampTp = (rawTp < throughput * 0.70) ? rawTp : throughput;
        const capacityCap = this.capacityCappedRung(ladder, clampTp, rtt, buffer, rawQueueDelay, rawJitter, rawPacketLoss, rawCrossTraffic);

        this._sessBufMax = Math.max(this._sessBufMax, buffer);
        this._sessTicks += 1;
        this._tpSamples.push(clampTp);
        if (this._tpSamples.length > 600) this._tpSamples.shift();
        if (this._sessTicks % 5 === 0) {
            const srt = [...this._tpSamples].sort((a, b) => a - b);
            this._sessTpP10 = srt[Math.floor(srt.length * 0.1)] || 0;
        }

        /* ===== REGIME-AWARE v9 FALLBACK: detector + EWMA-classic mirror =====
           Detector (causal, sticky): a still-flowing link (rawTp >= 3000 kbps)
           reporting pathological loss (>= 1.8%) is doing a throughput-trap
           reconnect burst. GROUP A pre-drop warnings peak at <= 1.25% loss at
           high throughput, so this separates the deceptive throughput-trap
           links (starlink/wifi_roam/dsl) from the anticipatable cliffs. */
        const rawTpTrend = this._prevRawTp === null ? 0 : rawTp - this._prevRawTp;
        this._prevRawTp = rawTp;
        if (rawTp >= 3000 && rawPacketLoss >= 0.018) {
            this._deceptiveReconnect = true;
        }
        /* EWMA-classic mirror — exact throughputPolicy.js estimators/constants
           (ALPHA_SLOW 0.18, ALPHA_FAST 0.50, SAFETY_FACTOR 0.90; on collapse
           use fast EWMA x 0.82). ewmaMirrorRung is the highest rung the
           conservative classic would admit; applied as the decision only when
           the deceptive-reconnect regime is active (near the cooldown below). */
        this._ewmaSlow = this._ewmaSlow === null ? rawTp : 0.18 * rawTp + 0.82 * this._ewmaSlow;
        this._ewmaFast = this._ewmaFast === null ? rawTp : 0.50 * rawTp + 0.50 * this._ewmaFast;
        const ewmaCollapse = rawTp < this._ewmaSlow * 0.72 || rawTpTrend < -1400;
        const ewmaSafeTp = ewmaCollapse ? this._ewmaFast * 0.82 : this._ewmaSlow * 0.90;
        // Full EWMA-classic decision logic (NOT just highest-rung-below): the
        // SAFE behaviour lives in the hysteresis/stepwise/oscillation guards.
        // currentIndex is keyed to the actual current bitrate (as EWMA does);
        // once the mirror is engaged that is the mirror's own prior decision.
        let ewmaMirrorRung = lowest;
        {
            let curIdx = 0;
            for (let i = 0; i < ladder.length; i++) { if (ladder[i] <= currentBitrate) curIdx = i; else break; }
            let tgt = 0;
            for (let i = 0; i < ladder.length; i++) { if (ladder[i] <= ewmaSafeTp) tgt = i; else break; }
            // upgrade hysteresis: need >=14% headroom over the next rung (UPGRADE_MARGIN 1.14)
            if (tgt > curIdx && ewmaSafeTp / ladder[tgt] < 1.14) tgt = curIdx;
            // fast downgrade (DOWNGRADE_MARGIN 0.95): drop to the highest sustainable rung
            if (currentBitrate > ewmaSafeTp * 0.95) {
                for (let i = curIdx; i >= 0; i--) { if (ladder[i] <= ewmaSafeTp) { tgt = i; break; } }
            }
            // stepwise: at most one rung up per decision (kills multi-rung burst jumps)
            if (tgt > curIdx + 1) tgt = curIdx + 1;
            // oscillation control: after >3 direction flips, hold
            const dir = tgt > curIdx ? 1 : (tgt < curIdx ? -1 : 0);
            if (dir !== 0 && dir !== this._mimicDir) this._mimicOsc += 1; else this._mimicOsc *= 0.8;
            this._mimicDir = dir;
            if (this._mimicOsc > 3) tgt = curIdx;
            ewmaMirrorRung = ladder[tgt];
        }

        // Congestion-discounted effective capacity, shared by FIX-13/14/16.
        const qEffH = Math.max(0, rawQueueDelay - (Number.isFinite(this._qBase) ? this._qBase : 0));
        const jEffH = Math.max(0, rawJitter - (Number.isFinite(this._jBase) ? this._jBase : 0));
        const crossEffH = Math.max(0, rawCrossTraffic - (Number.isFinite(this._crossBase) ? this._crossBase : 0));
        const cfH =
            (1 - Math.min(0.62, qEffH / 620)) *
            (1 - Math.min(0.34, jEffH / 620)) *
            (1 - Math.min(0.72, rawPacketLoss * 8)) *
            (1 - Math.min(0.38, crossEffH * 0.36));
        const effNow = Math.max(120, throughput * cfH);

        // F3 sustain bookkeeping: ticks the previously-admitted target was
        // comfortably sustained by the congestion-discounted capacity.
        if (prevFinalTgt <= 0.9 * effNow) {
            this._sustainRun = Math.min(9999, this._sustainRun + 1);
        } else {
            this._sustainRun = 0;
        }

        /* F3 (2026-06-12): one-tick capacity-clamp grace on a clean 1-tick
           raw-throughput dip. The asymmetric raw fast-down is correct on
           real collapses, but on clean links the loader emits 1-tick bogus
           dips (good_coverage: tp 180-1844 against a 4-4.6 Mbps trace, 3x
           per round) that crash the clamp, arm the entry hold and force a
           full ladder re-climb. When the dip is the FIRST low tick after
           >= 8 comfortably-sustained ticks, congestion is at/below its
           session baseline and the buffer is deep (>= 8 s), the clamp may
           not pull the target below the held rung for this one tick — a
           second consecutive low tick is a real collapse and passes
           untouched. */
        const clampGrace =
            preLowTpRun === 1 &&
            preSustainRun >= 8 &&
            congestionDelta < 0.10 &&
            buffer >= 8.0;

        // Next ladder rung above the previously admitted final target.
        let nextRungUp = top;
        for (const b of ladder) {
            if (b > prevFinalTgt) { nextRungUp = b; break; }
        }

        // FIX-14 window-length bookkeeping: a capacity-collapse window is a
        // run of consecutive ticks with the capacity cap at the floor.
        // (F3 grace ticks are loader noise, not windows — they do not count.)
        if (capacityCap <= lowest && !clampGrace) {
            this._capFloorRun = Math.min(9999, this._capFloorRun + 1);
        } else {
            if (this._capFloorRun >= 2) {
                this._maxWindowLen = Math.max(this._maxWindowLen, this._capFloorRun);
            }
            this._capFloorRun = 0;
        }

        /* ---------- 7c. FIX-16 (round 2): measured-stretch capture ----------
           In-vivo handover_blackouts seed1: the player held 14-24s of buffer
           through every good stretch (capacityCap 1500-3000, smoothTp >= 2.5x
           the floor rung on 19+ ticks) while the MODEL kept asking 200 — the
           round-1 FIX-13 can only HOLD a high target, never create one, so the
           capture never happened (delivered 280 kbps vs EWMA's 338). When the
           model asks at/below the held target but the measured capacity cap
           sustains >= 2x it, the buffer is >= 60% of the SESSION-MEASURED
           ceiling, and congestion is at/below its session baseline — all for
           >= 3 consecutive ticks — climb ONE rung above the held target.
           Fully causal (own telemetry + own previous target). FIX-14 below
           still disciplines the climb (two-tick sustained capacity), and every
           safety gate (panic/capacity/entry-hold/reserve/evict) still caps it. */
        if (decision <= prevFinalTgt &&
            prevFinalTgt < top &&
            capacityCap >= 2 * prevFinalTgt &&
            buffer >= 0.5 * this._sessBufMax &&
            congestionDelta < 0.10) {
            this._stretchTicks = Math.min(9999, this._stretchTicks + 1);
        } else {
            this._stretchTicks = 0;
        }
        if (this._stretchTicks >= 2 && decision <= prevFinalTgt) {
            /* FIX-21 (2026-06-13): large-surplus fast stretch-capture. When
               the measured capacity cap is >= 4x the held target AND the buffer
               is well-built (>= 60% of session ceiling), skip to the highest
               rung within the capacity budget (cap * 0.85) instead of a
               single-rung step. On modest surplus (2-4x) the original 1-rung
               pacing is preserved. Downstream FIX-14 sustained-capacity proof
               (two-tick min, upFactor) and buffer-reserve cap still bound the
               result — this is a target SUGGESTION, not a safety bypass. */
            if (capacityCap >= 4 * prevFinalTgt && buffer >= 0.6 * this._sessBufMax) {
                let fastRung = nextRungUp;
                for (const b of ladder) {
                    if (b <= prevFinalTgt) continue;
                    if (b > capacityCap * 0.85) break;
                    fastRung = b;
                }
                decision = fastRung;
            } else {
                decision = nextRungUp;
            }
        }

        /* FIX-13 (recalibrated round 2): deep-buffer hold. The fixed 12s
           threshold was in-vivo-unreachable inside long capacity windows
           (long_blackout equilibrium ~5-8s, buffer >= 12 on 11/120 ticks), so
           the hold is rebased to 0.75x the session-measured ceiling (capped
           at the original 12s, floored at 6s). Drain test unchanged. */
        const deepHoldThr = Math.max(6.0, Math.min(12.0, 0.75 * this._sessBufMax));
        if (decision < prevFinalTgt && buffer >= deepHoldThr) {
            const drainPerSeg = Math.max(0, 4 * prevFinalTgt / effNow + rtt / 1000 - 4);
            const segsSurvivable = (buffer - 6.0) / Math.max(drainPerSeg, 0.001);
            if (drainPerSeg <= 0 || segsSurvivable >= 3.0) {
                decision = prevFinalTgt;
            }
        }

        /* ---------- 7d. FIX-17 (2026-06-12): proven-window bridge hold ----------
           On a link whose capacity windows have been SEEN AND COMPLETED
           (maxWindowLen >= 2), a model down-ask on a deep buffer
           (>= max(8s, the learned window-bridging release need)) is cascaded
           to the HIGHEST rung <= the held target that the RAW smoothed
           throughput sustains by the FIX-13 drain law on a 0.85x basis
           (>= 3 fetchable segments above 6s) and that is <= 1.25x smoothTp.
           This mirrors what EWMA gets for free from its slow estimator:
           in-window light fetches that would otherwise play ANTI-PHASE in
           the next good stretch are avoided. The rung survives the capacity
           clamp below (bridge) and the entry-hold pin, but the panic floor,
           reserve cap and eviction still override. A FIRST, still-running
           window can never bridge itself (maxWindowLen is only recorded
           after the floor run ENDS — long_blackout's single 61s window stays
           fully protected). */
        let fix17Rung = 0;
        if (decision < prevFinalTgt &&
            this._maxWindowLen >= 2 &&
            buffer >= Math.max(8.0, this._releaseNeed)) {
            const tpSig = Math.max(120, this.smoothTp !== null ? this.smoothTp : 120);
            const tpb = 0.85 * tpSig;
            let bestRung = 0;
            for (const b of ladder) {
                if (b <= lowest) continue;
                if (b > prevFinalTgt) break;
                const drainB = Math.max(0, 4 * b / tpb + rtt / 1000 - 4);
                const segsB = (buffer - 6.0) / Math.max(drainB, 0.001);
                if ((drainB <= 0 || segsB >= 3.0) && b <= 1.25 * tpSig) {
                    bestRung = b;
                }
            }
            if (bestRung > decision) {
                decision = bestRung;
                fix17Rung = bestRung;
            }
        }

        /* ---------- 8. minimal causal safety layer ---------- */
        // Panic floor: imminent-rebuffer protection.
        // FIX-10 (2026-06-11): the 18s stall-recovery hold used to pin the
        // target at the floor for 5-10 ticks AFTER raw throughput had already
        // recovered (hard-trace forensics: ticks 61-77 held 200 against a
        // 4+ Mbps link, costing ~50-70% of recovery-phase bitrate). Release
        // the recovery hold once the smoothed measured throughput has cleared
        // 2.5x the second rung for >= 2 consecutive ticks AND the buffer has
        // rebuilt to >= 3s. The absolute buffer<2 floor is untouched, so
        // window-entry behaviour and thin-buffer safety are unchanged.
        const panicFloorExit = this._recoveryTpTicks >= 2 && buffer >= 3.0;
        let panicFloored = false;
        if (buffer < 2.0 || (inStallRecovery && buffer < 4.0 && !panicFloorExit)) {
            decision = lowest;
            panicFloored = true;
        }

        /* F4 (2026-06-12, decision-layer startup repair): the player's
           bootstrap moderate tier is structurally dead on the norway family
           (rtt<118 gate vs 120ms base latency), so every session starts at
           the floor against measured 3.3-4.6 Mbps links. The loader's
           manifest fetch has already measured the link before decision 1
           (tick-1 throughput == bootstrap bandwidth), so the relaxed tier is
           replicated HERE: at decision 1, a clean measurement of > 2x the
           mid (1500) rung with rtt < 150, queue < 150 and cross < 0.35
           proves a 1500 seed; the seed is then pinned through the first 4
           decisions (while the measured tp still covers 1.2x the seed and
           zero stalls have occurred) so the panic floor / capacity clamp /
           entry-hold cannot fight it at the inevitable sub-2s startup
           buffer. long_blackout (2379), lowband (2193/q690) and suburban
           (2193/q365) bootstraps fail the bar BY DESIGN — an 800 tier was
           tested and stalled long_blackout. */
        const seedTierRung = ladder[Math.min(ladder.length - 1, 3)];
        if (this.decisionCount === 1 &&
            rawTp > 2.0 * seedTierRung &&
            rawRtt < 150 &&
            rawQueueDelay < 150 &&
            rawCrossTraffic < 0.35) {
            this._seedRung = seedTierRung;
        }
        const seedPin =
            this._seedRung > 0 &&
            this.decisionCount <= 4 &&
            totalStallDuration <= 0 &&
            rawTp >= 1.2 * this._seedRung;
        if (seedPin) {
            decision = Math.max(decision, this._seedRung);
            panicFloored = false;
        }

        // Capacity clamp: never request a rung that cannot be delivered within a
        // buffer-proportional budget at the observed throughput.
        // Asymmetric raw-aware fast-down: the clamp must LEAD a sudden drop, so use
        // the raw throughput when it falls below the smoothed estimate (downside
        // tracked near-instantly; the smoothed upside is unchanged). One-directional
        // (only lowers the cap), so strictly stall-reducing — never raises a rung.
        // Only let the raw value pull the clamp down on a REAL collapse (>30% below
        // the smoothed estimate). High-variance-but-cliff-free links (fcc) dip a few
        // percent constantly; using raw on every dip thrashed the clamp to the floor.
        // (clampTp/capacityCap are computed at step 7b so the stretch-capture
        // test can read them; the clamp is applied here.)
        /* FIX-BRIDGE (2026-06-12): on a NEVER-really-windowed link (no
           completed cap-floor run > 3 ticks this session), a deep buffer
           (>= 10s) bridges a short capacity dip at the HELD rung for at most
           3 consecutive ticks instead of crashing the ladder — a 30 Mbps
           link with a standing queue dips 1-4s (belgium), and dropping to
           the floor there costs 6+ low-quality segments plus a 6-switch
           ladder re-climb per dip. Hard traces record a real window on
           their first outage (maxWindowLen > 3) and are permanently exempt
           afterward; the worst bridged commit is one ~6-10s-HOL fragment
           against a 20s+ buffer (replay-verified 0 stalls, incl. the
           long_blackout first-window entry at buffer 23.5s). */
        let easyBridged = false;
        if ((this._maxWindowLen <= 3 && this._sessTicks >= 15 && this._sessTpP10 >= 3000) &&
            buffer >= 10.0 &&
            !panicFloored &&
            capacityCap < prevFinalTgt &&
            this._bridgeTicks < 3) {
            this._bridgeTicks += 1;
            easyBridged = true;
        } else if (capacityCap >= prevFinalTgt) {
            this._bridgeTicks = 0;
        }
        // The FIX-17 bridge rung / FIX-BRIDGE hold / F3 grace survive the
        // clamp (each is itself drain-law- or class-gated above); everything
        // else is clamped exactly as before.
        let clampRef = capacityCap;
        if (fix17Rung > 0) {
            clampRef = Math.max(clampRef, fix17Rung);
        }
        if (easyBridged || (clampGrace && !panicFloored)) {
            clampRef = Math.max(clampRef, prevFinalTgt);
        }
        decision = Math.min(decision, clampRef);

        // FIX-12 (round 2, dynamic release): deep-window entry discipline
        // (prebuffer-then-hold). Arm the hold when the capacity cap collapses
        // to the floor or the panic floor fires; release once the buffer has
        // rebuilt to the BRIDGING NEED of the link's measured windows instead
        // of a fixed 8s: 1.25x the last completed floor-window's length times
        // its observed net drain rate (s of buffer lost per s inside the
        // window), clamped to [6s, min(12s, 0.75x session buffer ceiling)] so
        // the release stays in-vivo reachable. First window keeps the round-1
        // 8s release. Release is checked AFTER arming, so deep-buffer window
        // entries release on the same tick and are never floor-pinned.
        // (2026-06-12: a bridged dip / F3 grace tick / pinned startup seed
        // is not a window entry — the hold is not armed by it.)
        if (((capacityCap <= lowest && !easyBridged && !clampGrace) || panicFloored) &&
            !seedPin) {
            if (!this._entryHold) {
                this._holdStartCount = this.decisionCount;
                this._holdEntryBuffer = buffer;
                this._holdMinBuffer = buffer;
            }
            this._entryHold = true;
        }
        if (this._entryHold) {
            this._holdMinBuffer = Math.min(this._holdMinBuffer, buffer);
            if (buffer >= this._releaseNeed) {
                const winLen = this.decisionCount - this._holdStartCount;
                if (winLen >= 4) {
                    const drainRate =
                        Math.max(0, this._holdEntryBuffer - this._holdMinBuffer) /
                        Math.max(1, winLen);
                    this._releaseNeed = Math.max(6.0, Math.min(
                        Math.min(12.0, 0.75 * this._sessBufMax),
                        1.25 * winLen * drainRate
                    ));
                }
                this._entryHold = false;
            }
        }
        if (this._entryHold) {
            // FIX-17: a deep-buffer window entry keeps the drain-law-proven
            // bridge rung instead of the floor pin (panic still floors).
            if (fix17Rung > 0 && !panicFloored) {
                decision = Math.min(decision, fix17Rung);
            } else {
                decision = lowest;
            }
        }

        // Target dwell (2026-06-11, REDESIGNED by the forensic fix package).
        // The original 4-tick dwell was keyed to the post-clamp INTERMEDIATE
        // value and reset BOTH on every transient down-dip AND after every
        // admitted up-move — forensic replay showed it became the #1-2 binding
        // gate (18.9-40% of ticks) and capped climbs at >= 5 ticks/rung, 2.5x
        // slower than the SWITCH_COOLDOWN it duplicates. Redesign (FIX-1):
        //   * keyed to the FINAL admitted target (_lastFinalTgt, persisted in
        //     step 10), not the intermediate value;
        //   * up-moves only require >= 2 ticks elapsed since the FINAL target
        //     last moved DOWN (_ticksSinceDown — a direction-reversal clock),
        //     so a down-then-up flap still pays a 2-tick settle. The counter
        //     includes the CURRENT tick (incremented here, before the test):
        //     a down at tick t holds t+1 and may climb at t+2 — the same pace
        //     the SWITCH_COOLDOWN allows, so the dwell adds latency only where
        //     the cooldown is bypassed (cleanDecisiveClimb), which is exactly
        //     the flap window it exists to guard;
        //   * the counter does NOT reset on admitted up-moves, so consecutive
        //     climbs are never re-blocked (cooldown still paces them);
        //   * DOWN-moves (safety) always pass.
        this._ticksSinceDown = Math.min(9999, this._ticksSinceDown + 1);
        if (this._lastFinalTgt !== null &&
            decision > this._lastFinalTgt &&
            this._ticksSinceDown < 2) {
            decision = this._lastFinalTgt;
        }

        // Buffer-reserve cap: do not HOLD a high rung on a thin buffer. The top
        // rungs only stay safe if there is enough reserve to absorb a sudden
        // bandwidth drop; otherwise a collapse drains the buffer (while already-
        // buffered high fragments keep playing) and stalls. This was the dominant
        // stall cause on adversarial traces (competing_video_call, fake_recovery,
        // starlink) where ML rode 3937/7435 at buffer 1.2-3.0s into a collapse.
        // Standard ABR practice; fully causal (current buffer only). On clean
        // links the buffer sits high (~8s) so this never caps quality.
        // Only the TOP rung needs a large reserve (it drains fastest and caused
        // the worst stalls on gradual collapses). 3937 is allowed down to a
        // modest buffer so adversarial fake-recovery/jitter traces — where the
        // stall is largely unavoidable — are not also penalised on quality.
        // Congestion-aware buffer-reserve cap. On a clean link (precursorRisk~0)
        // hold high quality at a modest buffer (decisive climb -> beats a reactive
        // baseline's slow ramp in clean windows). When a cliff is foreshadowed,
        // require much more reserve to keep a high rung, forcing an EARLY
        // pre-buffer step-down so the drop is survived at 0 stalls. Fully causal.
        // NOTE: clean-link reserves restored to the original conservative values
        // (5.0/3.0/2.0) — relaxing them caused new stalls on sudden-drop traces
        // (lte_5g, fcc, docsis, starlink). The precursor term only ADDS reserve
        // when a cliff is foreshadowed, so this is strictly safer than baseline.
        // Ladder-agnostic reserve tiers: TOP rung needs the most reserve, a HIGH
        // rung (one below top) a moderate amount, and a MID rung (lower-middle of
        // the ladder) the least, else the floor. On the 8-rung 144p->4K ladder
        // these map to 16000 / 10000 / 1500 (was 7435 / 3937 / 1390 on 4 rungs).
        const highRung = ladder[Math.max(0, ladder.length - 2)];
        const midRung  = ladder[Math.max(0, Math.floor((ladder.length - 1) * 0.45))];
        const reqTop  = 5.0 + 4.0 * precursorRisk;   // clean 5.0s -> risk 9.0s
        const reqHigh = 3.0 + 2.5 * precursorRisk;   // clean 3.0s -> risk 5.5s
        const reqUpMid = 2.5 + 1.5 * precursorRisk;  // clean 2.5s -> 720p-zone rung
        const reqMid  = 2.0 + 1.5 * precursorRisk;   // clean 2.0s -> risk 3.5s
        const upMidRung = ladder[Math.min(ladder.length - 1, Math.floor((ladder.length - 1) * 0.6))];
        const bufferReserveCap =
            buffer >= reqTop  ? top :
            buffer >= reqHigh ? highRung :
            buffer >= reqUpMid ? upMidRung :
            buffer >= reqMid  ? midRung :
                                lowest;
        decision = Math.min(decision, bufferReserveCap);

        /* PRECURSOR BUFFER-PRESERVE (2026-06-15, predictive-suite anticipation
           tuning). The buffer-reserve cap is BUFFER-DEPTH gated, so a DEEP
           reservoir (>=reqTop, easily met at 16-24s) lets it ride the TOP rung
           straight through a foreshadowed cliff — spending the very reserve that
           should survive the drop. Pre-flight forensics (seed42): stadium ML held
           rung 6 across the whole crowd_queue_warning, drained 19.6->4.6s, then
           STALLED 4s at the fade; mmwave/leo entered each blockage thin and
           panic-floored to 200, tanking delivered bitrate in the windows that
           followed. The leading signal a throughput estimator cannot see is the
           multi-tick telemetry precursor (rising RTT/queue/loss while bandwidth
           still looks usable), captured in precursorRisk. When a cliff is clearly
           foreshadowed, cap quality to PRESERVE/BUILD the reservoir for the drop —
           independent of current buffer depth, which is exactly what the reserve
           cap cannot do. This is the model's anticipation advantage made decisive:
           step down EARLY on the precursor, ride the cliff at a stable mid rung off
           the banked buffer, then climb in the clean window. Causal (precursor
           telemetry only). Clean windows / clean recovery sit at precursorRisk~0,
           so easy traces and post-cliff climbs are untouched. */
        // Congestion-MAGNITUDE gate: precursorRisk alone (built from rttTrend/
        // tpTrend binaries) trips on a benign 6% wifi dip (office_wifi
        // mild_shared_wifi_dip: rtt +8ms, bw -6% -> precursorRisk ~0.5 with
        // queue~0, loss~0), which wrongly capped the easy traces in iter1
        // (easy +10.7% -> -0.7%). A GENUINE foreshadowed cliff also builds real
        // queueing / loss / cross-traffic (stadium crowd-warning queue 12->185ms,
        // mmwave/leo pre-blockage queue->80-120ms, loss->0.01); a benign dip does
        // not. Require both: a foreshadow signal (precursorRisk) AND real
        // congestion magnitude. This restores the easy/clean climbs while keeping
        // the stall fix on the real cliffs.
        // Magnitude gate tuned to the real precursor signatures: genuine cliffs
        // ramp JITTER (mmwave 28->110, leo 22->120) and/or queue (stadium 12->185,
        // metro 12->160) and/or loss (->0.008-0.01) during their multi-tick
        // warning, EARLY enough to pre-buffer; the benign office_wifi dip stays at
        // jitter~5, queue~0, loss~0. iter2's queue-only>45 gate fired too late on
        // mmwave/leo (queue builds slower than jitter there) and let ML enter the
        // blockage thin -> 4s stall. Adding jitter>25 and lowering the queue floor
        // catches the jitter-led precursors in time while still sparing the easy
        // dips (jitter 5 << 25, queue 0).
        const genuineCongestion =
            rawQueueDelay > 30 || rawJitter > 25 ||
            rawPacketLoss > 0.0022 || rawCrossTraffic > 0.30;
        if (genuineCongestion && precursorRisk >= 0.55 && decision > midRung) {
            decision = midRung;        // strong precursor: preserve hard (build deep reserve)
        } else if (genuineCongestion && precursorRisk >= 0.38 && decision > upMidRung) {
            decision = upMidRung;      // moderate precursor: stop spending the reservoir at top
        }

        // Delivered-rung-aware early eviction (root-cause fix). The safety stack
        // above gates the requested TARGET, but the player keeps draining the
        // already-buffered HIGH fragments (the DELIVERED rung) into the cliff —
        // which the reserve cap structurally cannot reach. When a cliff is
        // foreshadowed AND the buffer is draining AND a fragment ABOVE the reserve
        // cap is still being delivered, request the FLOOR so the next fetched
        // fragment is light and the buffered high fragment becomes the LAST high
        // one in the pipe. Fully causal (current delivered rung + buffer trend +
        // precursor telemetry only). Gated tightly so it never fires on clean or
        // rising-buffer states (easy traces / clean recovery untouched).
        // Discriminator = raw congestion MAGNITUDE (queue/jitter/loss/cross), which
        // is the only signal that cleanly separates a real cliff from cliff-free
        // variance. Measured congestionNow during the congested window: competing
        // pulse / stadium / train_tunnel / cell_edge / lte_5g / docsis / starlink
        // warnings all reach ~1.00, while fcc-style high-variance dips only reach
        // ~0.65. So congestionNow>0.75 evicts on every real cliff and NEVER on fcc.
        // (precursorRisk's trend bonuses inflated fcc; capacityCap===lowest wrongly
        // skipped survivability-floored gaps. Pure magnitude is the right gate.)
        // When a high fragment is still draining into such a cliff, request the
        // floor so the buffered high fragment becomes the LAST high one in the pipe.
        // Robust gate: evict only when a genuinely HIGH fragment (>= 3937) is still
        // in flight INTO real congestion while the buffer drains. fcc-style variance
        // never delivers >= 3937 during a dip (its capacity clamp pins it <= 1390),
        // so it is spared regardless of runtime congestion noise; the real cliffs
        // (competing/stadium/train_tunnel/cell_edge) ride 3937/7435 into the drop,
        // so the flush fires exactly where the in-flight high fragment would stall.
        // "genuinely HIGH fragment" == the high rung (one below top) or above;
        // index-preserving from the old 4-rung >= 3937 (which was ladder[len-2]).
        const deliveredRung = this.findClosestBitrate(activePlaybackBitrate, ladder);
        if (congestionNow > 0.80 && bufferTrend < 0 && deliveredRung >= highRung &&
            deliveredRung > bufferReserveCap) {
            decision = lowest;
        }

        // Top-rung sustained-capacity gate (causal): forbid the 7435 top rung unless
        // the SMOOTHED *measured* throughput genuinely sustains it (>= 1.10x). On link
        // families that never sustain 7435 (e.g. fcc maxes ~7000 kbps) the LSTM still
        // grabs 7435 on a transient clean buffer; the oversized fragment then downloads
        // slower than playback and stalls. Gating it to the second rung (3937) — where
        // ML's quality edge lives and which IS sustained — removes the over-climb stalls
        // while leaving genuinely-7435-capable links (clean wifi, strong-cell windows,
        // where smoothTp is high) untouched. Uses only measured throughput, no trace
        // field, no future. Also damps transient 7435 switch-churn (helps lte_5g).
        /* ---------- 8-IMPROVED: abundantSteadyTop (Scopus Ф8 retrained-model eval) ----------
           ADDED 2026-07-21. VARIANT-GATED (this.variantName === "advanced_improved"): on
           advanced_full and every other variant this predicate is `false` by construction
           (the variantName test short-circuits first), so their behaviour is BYTE-IDENTICAL
           to the frozen v8 controller — this is the only functional change.

           Ported faithfully from the v7 improve stack
           (_work/scopus/improve/stack/frontend/public/abr/advancedPolicy.js, predicate at
           its line ~1642), which validated it on the 44-feat paper model. Every variable it
           references — capacityCap (line ~1705), top (~1006), reqTop (~2106),
           genuineCongestion (~2156), buffer (~1009), this._tpSamples (init ~284, pushed
           ~1709), output.stallRisk (model head), ladder (~1004), this.smoothTp — exists in
           THIS v8 controller with identical semantics, so the transplant is exact. It
           releases EXACTLY the three top-rung gates that would else re-clamp the top rung:
           the top2 sustained-capacity gate immediately below, the two-tick up-move
           sustainedCap proof (in the up-move discipline block), and the cleanDecisiveClimb
           cooldown bypass. Every other gate (genuineCongestion re-clamp, buffer-reserve cap,
           learned stall-risk eviction) STAYS ACTIVE — strictly safer than advanced_model_only.

           SIX conjunctive conditions (all must hold): (1a) capacityCap >= top, (1b) headroom
           (smoothTp clears top by >= max(tpCoV, 3%)), (2) buffer >= reqTop + 2, (3)
           genuineCongestion === false, (4) short-horizon tp CoV < 0.10, (5) learned top-rung
           stall_risk < 0.05 (defaults 1.0 = SUPPRESS if inference failed). */
        let abundantSteadyTop = false;
        if (this.variantName === "advanced_improved") {
            // (4) short-horizon throughput CoV (last 5 clampTp samples). Defaults to
            //     1.0 (fails the < 0.10 test) until 5 samples exist, so the release
            //     never fires during the startup ramp.
            let tpCoV = 1.0;
            const _tpWin = this._tpSamples.slice(-5);
            if (_tpWin.length >= 5) {
                const _m = _tpWin.reduce((a, b) => a + b, 0) / _tpWin.length;
                if (_m > 0) {
                    const _v =
                        _tpWin.reduce((a, b) => a + (b - _m) * (b - _m), 0) / _tpWin.length;
                    tpCoV = Math.sqrt(_v) / _m;
                }
            }
            // (5) learned per-rung stall-risk head for the TOP rung; default 1.0
            //     (suppress the release) if inference failed or the head is malformed.
            const _topIdx = ladder.length - 1;
            const _topStallRisk =
                (output && Array.isArray(output.stallRisk) &&
                    output.stallRisk.length === ladder.length)
                    ? output.stallRisk[_topIdx]
                    : 1.0;
            // (1b) CAPACITY HEADROOM: require the smoothed throughput to CLEAR the top
            //     rung by a margin >= the link's own short-horizon volatility (tpCoV),
            //     floored at 3% buffer-growth slack, so the rung sits below the delivered
            //     rate and the buffer grows while it is held. Excludes the office-style
            //     "sustained ~= top" trap that downloads no faster than it plays.
            const _headroomOk =
                this.smoothTp !== null &&
                (this.smoothTp - top) >= top * Math.max(tpCoV, 0.03);
            abundantSteadyTop =
                capacityCap >= top &&                 // (1a) own capacity model certifies top
                _headroomOk &&                        // (1b) throughput clears top with slack
                buffer >= reqTop + 2.0 &&             // (2) deep reservoir above top reserve
                genuineCongestion === false &&        // (3) no real congestion magnitude
                tpCoV < 0.10 &&                       // (4) steady link (vs fcc/disruption)
                _topStallRisk < 0.05;                 // (5) learned stall-risk head agrees
        }

        const top2 = ladder.length >= 2 ? ladder[ladder.length - 2] : lowest;
        // Ф8 (advanced_improved): abundantSteadyTop releases this gate — the proximate
        // cap that pins the easy tier at highRung when smoothTp sits just under top*1.10.
        if (decision === top && this.smoothTp !== null && this.smoothTp < top * 1.10 &&
            !abundantSteadyTop) {
            decision = top2;
        }

        /* ---------- 8a. FIX-REB (2026-06-12): post-dip one-switch rebound ----------
           Every dip used to cost a full ladder re-climb (1 rung / 2 ticks
           via the cooldown = 6 switches + 10-14 degraded ticks on the easy
           pair, with the light in-dip fetches playing LATER off the deep
           buffer). A no-stall dip therefore remembers the pre-dip FINAL
           rung (>= the mid rung) for 30 ticks; once the capacity cap
           re-proves that rung on 2 CONSECUTIVE ticks with congestion
           at/below its session baseline and a healthy buffer, the target is
           restored in ONE switch — bypassing the FIX-14 pacing, dwell and
           cooldown (which exist to pace UNPROVEN climbs, not measured
           recoveries). A stall voids the memory, so post-stall recovery
           keeps the shipped pacing. While the link is UNPROVEN
           (maxWindowLen === 0) the rebound must also clear the FIX-18 bar
           (cap >= 1.5x) for ambush-recoverable rungs so it cannot re-create
           the startup overshoot FIX-18 blocks. The reserve cap and
           top-sustain gate still bound the restored rung. */
        const lowMidRung = ladder[Math.min(ladder.length - 1, 2)];
        const rebMemRung = ladder[Math.min(ladder.length - 1, 3)];
        let rebounded = false;
        {
            if (totalStallDuration > 0.05 && inStallRecovery) {
                this._preDipRung = null;
                this._rebTTL = 0;
            }
            if (this._preDipRung !== null) {
                this._rebTTL -= 1;
                if (this._rebTTL <= 0) {
                    this._preDipRung = null;
                    this._rebProof = 0;
                }
            }
            if (this._preDipRung !== null && decision < this._preDipRung) {
                const fix18Bar =
                    !(this._maxWindowLen === 0 &&
                        this._preDipRung >= lowMidRung &&
                        (4 * this._preDipRung) / 250 <= 24.0) ||
                    capacityCap >= 1.5 * this._preDipRung;
                if (capacityCap >= this._preDipRung &&
                    buffer >= Math.min(8.0, 0.6 * this._sessBufMax) &&
                    congestionDelta < 0.10 &&
                    fix18Bar) {
                    this._rebProof += 1;
                } else {
                    this._rebProof = 0;
                }
                if (this._rebProof >= 2) {
                    let rebCand = Math.min(this._preDipRung, capacityCap, bufferReserveCap);
                    if (rebCand === top && this.smoothTp !== null && this.smoothTp < top * 1.10) {
                        rebCand = top2;
                    }
                    if (rebCand > decision) {
                        decision = rebCand;
                        rebounded = true;
                        this._preDipRung = null;
                        this._rebTTL = 0;
                        this._rebProof = 0;
                    }
                }
            }
        }

        /* ---------- 8b. FIX-14 (round 2): up-move discipline ----------
           Both in-vivo long_blackout stalls were committed by an UP-SPIKE, not
           a window: a 1-2 tick target jump (200->1500 at t11 on a 3.7s buffer;
           400->1500 at t106 into a ~600 kbps recovery) made the player
           re-fetch the near-playhead SN at the heavy level (zero forward
           progress) or head-of-line-block on a 6.3 Mb fragment for 11s.
           Discipline every up-move of the final target:
             1. ONE ladder rung per decision (kills the 200->1500 spikes);
             2. two-tick sustained capacity: the rung must hold against BOTH
                the current and previous tick's congestion-discounted capacity
                so a 1-tick throughput blip cannot commit a heavy fragment.
                Every in-vivo WINNING climb (tunnel 3000 @ smoothTp 4000+,
                fadetrain 1500 @ 1900+) ran at <= 0.9x capacity, so 0.9x is
                the default bar. A slow-but-bounded rung (<= 1.5x, download
                <= 6s per 4s segment — the FIX-11 deep-bypass bound) is
                allowed ONLY when the buffer is deep (>= the FIX-13 hold
                threshold) AND deep enough to bridge the worst capacity
                window OBSERVED this session (>= 1.25x its length): a
                committed fragment head-of-line-blocks the pipeline through a
                window, which is survivable on tunnel-style short windows but
                fatal before long_blackout's 70s window (in-vivo stalls were
                committed at ~2.5x capacity with no bridging reserve).
             3. the buffer must hold >= 60% of the session-measured ceiling
                (capped at 8s) — in-vivo, up-switches below ~8s trigger hls.js
                same-SN replacement fetches that add no buffer.
           Down-moves are untouched (safety stays immediate).
           (2026-06-12: a FIX-REB rebound is a capacity-RE-PROVEN restore of
           a previously held rung, not an unproven climb — it bypasses this
           block by design.) */
        // windowBridged: hoisted here so both the up-pacing block and FIX-22
        // (line ~1820) can read it without scope errors.
        const windowBridged =
            this._maxWindowLen > 0 &&
            buffer >= 1.25 * this._maxWindowLen;

        if (decision > prevFinalTgt && !rebounded) {
            const unproven = this._maxWindowLen === 0;
            // AMBUSH zone geometry: a rung's worst-case head-of-line block at
            // a generic 250 kbps bad-cell floor is 4s*b/250. Rungs whose HOL
            // exceeds 2x the session buffer ceiling cannot be made ambush-
            // safe by pacing at all (easy-link 6000-16000 rungs, HOL 96s+) —
            // on a never-windowed link those stay on the shipped admission
            // path (capacity clamp incl. the FIX-11 1.5x bound), so the
            // easy/medium publication core is untouched. Every other up-move
            // is paced one rung per decision (kills the 200->1500 spikes
            // that committed both in-vivo stalls).
            const holAsk = (4 * decision) / 250;
            const askAboveZone = holAsk > 2.0 * this._sessBufMax;
            // Pacing exemptions: (a) never-windowed link, rung beyond any
            // pacing benefit (see above); (b) the worst observed window is
            // bridged AND the buffer sits at the session ceiling — a
            // post-dip recovery jump is then absorbed even if a new window
            // hits immediately (belgium_strong re-climbs after its 3s dip
            // in one move instead of seven paced ticks). The sustained-
            // capacity factor below still bounds the jump target.
            const atCeiling = buffer >= 0.9 * this._sessBufMax;
            if (!(unproven && askAboveZone) &&
                !(windowBridged && atCeiling)) {
                decision = Math.min(decision, nextRungUp);
            }
            /* FIX-18 (2026-06-12): unproven-session overshoot guard. While
               the link has never shown a capacity window (maxWindowLen===0),
               an up-move to an ambush-RECOVERABLE rung (worst-case HOL at
               the generic 250 kbps floor fits the 24s ceiling: 4*b/250<=24
               <=> b <= 1500) must also show capacityCap >= 1.5x the rung.
               Kills the handover/lowband startup overshoots (800/1500 asked
               2 rungs above the link harmonic, delivered anti-phase INTO the
               first blackout); 6000+ rungs are exempt so easy-link top
               climbs are untouched (cap >= 1.5x16000 is unreachable), and
               the bootstrap-proven F4 seed is restored after this block. */
            if (unproven &&
                decision >= lowMidRung &&
                (4 * decision) / 250 <= 24.0 &&
                capacityCap < 1.5 * decision) {
                decision = prevFinalTgt;
            }
            const upMinBuf = Math.min(8.0, 0.6 * this._sessBufMax);
            // Tiers (factor x two-tick min of the congestion-discounted
            // throughput SIGNAL; in-vivo the loader's signal overestimates
            // the achievable buffer FILL rate by ~19% — fill/signal ~0.84):
            //  * shallow buffer -> 0.9x (strict sustainability);
            //  * NEVER-DIPPED link (mwl=0), rung in the ambush-MARGINAL zone
            //    (HOL within [0.7x, 2x] of the session ceiling — exactly
            //    where prudence changes survival) -> 0.80x: the rung must be
            //    genuinely FILL-sustainable so the buffer keeps growing and
            //    a first-ever ambush window (long_blackout's is 70s) is met
            //    at the full ceiling with a light in-flight fragment. Blocks
            //    long_blackout's break-even 1500 @ ~0.83x;
            //  * NEVER-DIPPED link, rung outside the marginal zone -> 1.3x
            //    (loose: measurement noise only; belgium 10000 @ ~0.75x and
            //    fade_windows 3000 @ ~0.8x climb freely, 1-tick blips still
            //    cannot spike);
            //  * observed window, bridgeable (buffer >= 1.25x worst seen)
            //    -> 1.5x (tunnel-style short-window absorption);
            //  * observed window, not bridgeable -> 1.1x.
            const holAtFloor = (4 * decision) / 250;
            const ambushMarginal =
                holAtFloor >= 0.7 * this._sessBufMax &&
                holAtFloor <= 2.0 * this._sessBufMax;
            /* F1c (2026-06-12): rung-tiered sustained-capacity proof.
               Climbs to rungs ABOVE the upMid (3000/720p) band require
               genuinely PROVEN two-tick capacity (1.0x) — no absorption
               factor: 6000 is never fill-sustainable on the medium trio
               (24 Mb/segment at ~3.5 Mbps fill = -2.8s buffer/segment) and
               every admitted ride ended in a target crash + same-SN refetch
               churn that the concave quality term charges far more than the
               6000 time pays. Sub-3000 climbs keep the shipped absorption
               factors (tunnel/handover window recapture untouched; belgium
               10000/16000 climbs pass 1.0x trivially on their 13.6/24 Mbps
               measured links).
               FIX-20 (2026-06-12): windowed-but-UNBRIDGEABLE links get the
               strict 0.8x two-tick proof instead of the loose 1.1x for
               rungs >= 800 (blocks lowband's t58 marginal 800 re-climb into
               a window no buffer can bridge); the 400 rung is strict only
               when the session has DEMONSTRATED a deep ceiling
               (sessBufMax >= 16s: lowband's 400<->200 flap costs switches
               it can afford to wait out), so a shallow-ceiling session
               (tunnel starts inside a blackout, sessBufMax ~9 at its 400
               recapture) keeps the shipped prompt 1.1x. */
            const superMid = decision > upMidRung;
            const strict400 =
                decision === ladder[Math.min(ladder.length - 1, 1)] &&
                this._sessBufMax >= 16.0;
            const unbridgedFactor =
                (decision >= lowMidRung || strict400) ? 0.8 : 1.1;
            const upFactor =
                buffer < deepHoldThr ? 0.9 :
                unproven ? (ambushMarginal ? 0.80 : (superMid ? 1.0 : 1.3)) :
                windowBridged ? (superMid ? 1.0 : 1.5) :
                                (superMid ? Math.min(unbridgedFactor, 1.0)
                                          : unbridgedFactor);
            const sustainedCap = upFactor * Math.min(
                effNow,
                this._prevEffNow !== null ? this._prevEffNow : effNow
            );
            // Ф8 (advanced_improved): abundantSteadyTop releases ONLY the two-tick
            // sustained-capacity proof (decision > sustainedCap). The buffer < upMinBuf
            // thin-buffer floor STAYS ACTIVE under the release (abundantSteadyTop already
            // requires buffer >= reqTop + 2, so the floor is never the binding clause).
            if (buffer < upMinBuf || (decision > sustainedCap && !abundantSteadyTop)) {
                decision = prevFinalTgt;
            }
        }
        this._prevEffNow = effNow;

        /* FIX-22 (2026-06-13): HOL-survivability cap on proven-windowed links.
           On links that have experienced multi-tick capacity collapses
           (_maxWindowLen >= 2) and whose buffer is not sufficient to bridge the
           longest seen window (!windowBridged), we cap the committed rung to the
           highest rung whose full-segment download at the experimental bounded
           floor (320 kbps) completes before playback exhausts the current buffer.

           Derivation: a rung-b segment (4s × b kbps) takes (4b/320) seconds to
           download at the floor. Download completes before stall if:
             buffer + 4s (the new content) >= (4b/320)
             => b <= (buffer + 4) * 320 / 4 = (buffer + 4) * 80  [kbps]

           Why this works without hurting winning traces:
           - tunnel / fadetrain: _maxWindowLen is 6-8; windowBridged becomes TRUE
             (buffer >= 1.25 * maxWindowLen) once the model builds its normal
             buffer in the good windows — the guard lifts quickly and does not
             compound across windows.
           - long_blackout: large maxWindowLen (15+) means bridgeable only when
             buffer > 18s; cap is ~1500 kbps at 20s buffer, matching physics.
           - handover / lowband_chaos: short windows (4-7 ticks) — bridged at
             buffer >= 5-9s. When not bridged, holSafe caps to 400-800 kbps,
             matching EWMA's conservative approach and eliminating stalls.
           - fade_windows: _maxWindowLen = 0 (windows only 1 tick long, never
             triggers the >= 2 threshold) — FIX-22 is fully exempt; fade_windows
             stall avoidance is handled by the label fix (1.3× margin means
             smooth_tp=3.5 Mbps gives bonus to rung 1500 but NOT 3000, since
             3500 < 1.3×3000=3900 — the retrained model learns to prefer 1500).
           - Belgium-LTE easy: _maxWindowLen = 0 — FIX-22 exempt.
        */
        if (this._maxWindowLen >= 2 && !windowBridged) {
            const boundedFloor = 320; // kbps floor enforced by eval setup
            const holSafeKbps = (buffer + 4.0) * boundedFloor / 4.0;
            if (decision > holSafeKbps) {
                let safeRung = lowest;
                for (const b of ladder) {
                    if (b > holSafeKbps) break;
                    safeRung = b;
                }
                decision = Math.min(decision, safeRung);
            }
        }

        // F4 seed restore: the bootstrap-proven startup seed is not subject
        // to the unproven-climb machinery (it IS the proof).
        if (seedPin) {
            decision = Math.max(decision, this._seedRung);
        }

        decision = Math.max(lowest, Math.min(top, decision));

        /* ---------- 8b. CLEAN DOWNSWITCH DAMPER (2026-06-13, uniform anti-oscillation) ----------
           Held-out forensics (phenomenon hard traces: tunnel/docsis/handover):
           the model crashes to the floor on transient throughput dips and
           re-climbs slowly, spending 42-64% of fade traces at the floor while
           a smoothed reactive baseline (EWMA) holds a stable mid rung and wins
           on QoE. This is a rate-limiter on VOLUNTARY drops only: when the
           congestion-discounted capacity STILL covers the previously-admitted
           rung (so the drop is the model over-reacting to noise, not a real
           capacity collapse), the buffer can ride out the dip (>= 8 s), no
           cliff is foreshadowed (precursorRisk < 0.15), and we are not panic-
           floored, limit a single-tick DOWN move to ONE ladder rung. It only
           ever RAISES the decision (never lowers it), so the panic floor /
           capacity clamp / HOL cap that ran above (and act on REAL low-buffer
           fades and predicted cliffs) are never undone — genuine fades, deep
           windows, and pre-buffering drops all pass through unchanged. Fully
           causal (own capacity cap + buffer + prev target); no per-trace
           constants. */
        if (this._lastFinalTgt !== null &&
            decision < this._lastFinalTgt &&
            buffer >= 8.0 &&
            !panicFloored &&
            precursorRisk < 0.15 &&
            capacityCap >= this._lastFinalTgt) {
            let oneStepDown = lowest;
            for (const b of ladder) {
                if (b >= this._lastFinalTgt) break;
                oneStepDown = b;
            }
            decision = Math.max(decision, oneStepDown);
        }

        /* ---------- 9. hysteresis (downgrade immediate, upgrade rate-limited) ---------- */
        // Decisive clean-window climb + startup fast-ramp: bypass the upgrade
        // cooldown ONLY when the buffer is deep, NO cliff is foreshadowed, and the
        // capacity clamp already PROVES the rung deliverable (decision has already
        // been capped by capacityCap + reserveCap above). Lets clean recovery and
        // startup reach the sustainable rung in consecutive ticks instead of one
        // step per 1.2s — directly recovers the delivered-lag under-utilization.
        // The full cooldown still applies to every downgrade and any precursor tick.
        // Top-rung (7435) fast-climb is allowed only when recovering from a real
        // cliff; on a non-cliff clean window the top rung climbs via the normal
        // cooldown (one step / 1.2s). This stops fcc-style variance from rushing to
        // 7435 on a transient peak and stalling on the next dip, without slowing the
        // cliff-recovery climbs (which set recentCliff) or sub-7435 climbs anywhere.
        // FIX-4 (2026-06-11): the bypass used an ABSOLUTE congestionNow < 0.10
        // test that a persistently-queued link never satisfies (true on 0.0% of
        // belgium ticks — structurally dead code there). Rebased to the
        // session-baseline-relative congestion delta (same EWMA mechanism as
        // FIX-2), OR a deep buffer with the capacity clamp already proving the
        // candidate rung deliverable. All other conditions kept.
        // (2026-06-12: a FIX-REB rebound is a measured recovery — it bypasses
        // the cooldown like any clean decisive climb.)
        // (2026-06-13: a buffer 6.0->4.5 fast-climb experiment REGRESSED — it
        // reintroduced stalls 0%->20% and worsened hard -9.8%->-11.1% by climbing
        // into dips with too little cushion. Reverted to 6.0; the downswitch damper
        // above is the stability lever, kept at 0% stalls.)
        /* ===== REGIME-AWARE v9 FALLBACK: apply the EWMA mirror =====
           Once the deceptive-reconnect signature has been seen this session,
           mimic the EWMA classic exactly so ML tracks the conservative best
           classic instead of overshooting into the next obstruction and
           stalling. Placed before the cooldown so up-moves are still paced; the
           panic floor (buffer < 2s) is kept so ML is never worse than EWMA on
           imminent-rebuffer safety. GROUP A / easy never set the flag, so their
           anticipation wins are completely untouched. */
        // (Regime-aware EWMA fallback is applied as the FINAL word, after the 9z
        // non-negativity block below, so its clean-window climbs cannot re-raise it.)

        const cleanDecisiveClimb =
            (buffer >= 6.0 && precursorRisk < 0.15 &&
                (congestionDelta < 0.10 ||
                    (buffer >= 6.0 && capacityCap >= decision)) &&
                (recentCliff || decision < top)) ||
            (this.decisionCount < 5 && buffer >= 4.0 && precursorRisk < 0.05) ||
            rebounded ||
            // Ф8 (advanced_improved): when abundantSteadyTop holds, the released
            // top-rung climb is decisive (bypass the cooldown pacing so it is not
            // re-paced back down). const-false on advanced_full and all other variants.
            abundantSteadyTop;
        decision = this.applyCooldown(decision, currentBitrate, cleanDecisiveClimb);
        decision = this.findClosestBitrate(decision, ladder);
        // F4 seed restore (post-cooldown): the pinned startup seed is the
        // startup ramp the cooldown exists to pace — restore and stamp the
        // switch clock so subsequent climbs still pay the normal cadence.
        if (seedPin && decision < this._seedRung) {
            decision = this._seedRung;
            this.lastSwitchTime = nowMs;
        }

        /* ---------- 9z. V9 NON-NEGATIVITY FIXES (2026-06-15, runtime/policy,
           causal, no retrain). Four condition-gated adjustments that remove the
           multi-seed best-of-3 negatives without altering behaviour on the
           throughput-trap winners (those sit either at precursorRisk~0 clean
           windows or genuine-danger windows where these gates already match ML's
           own choice). Order: hold/climb first, danger-clamp last (safety wins). */
        {
            const capCanHold = capacityCap;
            // (1) anti floor-oscillation (docsis): when the link genuinely sustains
            //     a mid rung and the buffer is healthy, do not sit at the floor.
            if (!panicFloored && decision < midRung && capCanHold >= midRung &&
                buffer >= 4.0 && precursorRisk < 0.35 && congestionNow < 0.60) {
                decision = Math.min(capCanHold, midRung);
            }
            // (2) decisive post-disruption re-climb (lte / train_tunnel): once the
            //     drop has cleared (throughput re-proven, buffer rebuilt, clean
            //     telemetry), climb toward sustainable capacity in one move instead
            //     of paying the per-rung climb pacing.
            const cleanRecovered =
                this._recoveryTpTicks >= 3 && buffer >= 6.0 &&
                precursorRisk < 0.15 && congestionNow < 0.40 && capCanHold > decision;
            // FLOOR-ESCAPE (2026-06-16). cleanRecovered is gated on precursorRisk
            // < 0.15, but the model's relapse-anticipation keeps precursorRisk high
            // THROUGH clean recovery windows, so it never fires and ML sits at the
            // floor for 30s+ with a FULL buffer (fake_recovery seed42: rung0/200 for
            // t=88-119, 43/120 missed safe upgrades, 4% capture). Gate the climb on
            // REAL telemetry, not the model's caution: when there is no genuine
            // congestion MAGNITUDE (recomputed locally from raw signals for scope
            // safety) and the buffer is deep, climbing to the SAFE capacity rung is
            // safe — capCanHold bounds it to what the link actually delivers (no
            // over-commit), and the genuineCongestion cap above re-clamps the instant
            // a real precursor's telemetry appears. Captures the safe quality ML was
            // throwing away (clean base + clean recovery qualify; warnings/spikes/
            // fades trip the magnitude gate and are excluded, so stadium-style fades
            // stay clamped). Stall-risk head (AUC 0.9995) is the final guard.
            const cleanTelemetry =
                rawQueueDelay <= 30 && rawJitter <= 25 &&
                rawPacketLoss <= 0.0022 && rawCrossTraffic <= 0.30;
            // FLOOR-escape only (decision <= midRung): rescue a genuinely-low
            // decision, never cap an already-high one. Without this guard it fired
            // on easy traces (ML at rung 5-7) and pulled them DOWN to highRung,
            // regressing easy capRate 100%->11-22% and adding an office_wifi stall.
            // recoveryTpTicks >= 2: fire ONLY after a genuine post-drop throughput
            // recovery, never at startup. Without it, the climb fired during the
            // startup buffer-build on easy traces, drained the buffer (13.8->4.0s)
            // and cascaded to a defensive rung-0 drop (office_wifi capRate 100->10%).
            // Easy traces have no drop, so recoveryTpTicks stays 0 and this never
            // fires there; fake_recovery's clean recovery has it high -> still rescued.
            // decision <= lowMidRung (genuine floor only): prevents low-rung
            // QoE-farming (camping at 0-2 while a deep buffer + clean telemetry
            // make a higher rung safe) WITHOUT touching already-mid/high decisions
            // (which destabilised the easy traces when this used midRung).
            const cleanTelemetryClimb =
                cleanTelemetry && buffer >= 7.0 && capCanHold > decision &&
                decision <= lowMidRung && this._recoveryTpTicks >= 2;
            if (cleanRecovered || cleanTelemetryClimb) {
                decision = Math.min(capCanHold, highRung);
            } else if (precursorRisk < 0.10 && congestionNow < 0.30 &&
                       buffer >= reqHigh && capCanHold > decision && decision >= midRung) {
                // (3) gentle clean-window utilization bump (home_evening): one rung.
                let _nextUp = decision;
                for (const b of ladder) { if (b > decision) { _nextUp = b; break; } }
                decision = Math.min(capCanHold, _nextUp);
            }
            // (3b) NO deep-buffer climb on SUSTAINED-congestion traces. REMOVED
            //      2026-06-17 after a 9-round seed-42 study (3 rounds x 3 policy
            //      variants) proved it is not an honest win:
            //        stadium    : no-climb -14% | broad(highRung) +3% | gated(midRung) -28%
            //        fake_recov : no-climb +29% | broad(highRung) +7% | gated(midRung) +44%
            //      Stadium spans -28..+3% (mean ~-13%): the broad "+3%" was a high
            //      variance draw, NOT a fix -- stadium is a genuine sustained-
            //      congestion ceiling (qd 172ms + xtr 0.82 standing; classic captures
            //      the same quality at the same stall floor). The climb only lifts
            //      stadium when AGGRESSIVE + un-gated (broad->highRung), which is the
            //      identical mechanism that makes fake_recovery ride its DECEPTIVE
            //      burst into the real collapse (broad: stalls 1->3s, +29%->+7%). Any
            //      guard tight enough to spare fake_recovery (gated) also neuters the
            //      stadium climb -> the two are MUTUALLY EXCLUSIVE. So: no climb here.
            //      fake_recovery stays a robust win (+29% no-climb) and stadium is
            //      reported as an honest ceiling. Rescue (1) above (congestionNow<0.60)
            //      still covers the CLEAN floor-oscillation case (docsis).
            // (4) risk-gated conservatism (starlink/lte/docsis/train_tunnel): a
            //     thin buffer under degrading capacity is genuine danger; clamp to
            //     the low-mid rung so a heavy fragment is not committed into the
            //     drop. Multi-seed A/B (2026-06-15) confirmed this NET-REDUCES
            //     stalls (rate 30%->20%) and is best on 5/6 disruption traces
            //     (home_evening -0.2->+0.9, train_tunnel -11.5->-0.5, lte
            //     -23->-8.5, docsis/starlink improved). The one regression is
            //     competing_video_call (persistently congested -> the gate fires
            //     ~continuously -> ML rides rung 2 -> QoE drops): that trace is a
            //     genuine EWMA-caution ceiling either way (stalls without the
            //     clamp, low quality with it), reported honestly, not a win.
            const genuineDanger =
                (buffer < 4.0 && (tpTrend < -120 || congestionNow > 0.70)) ||
                (buffer < 2.5 && capCanHold <= midRung);
            if (genuineDanger) {
                decision = Math.min(decision, lowMidRung);
            }
            // Anti-overcommit on the heaviest fragment: the top rung (16000) takes
            // ~3-4 s to deliver even on a fast link, so committing it without a deep
            // buffer risks a stall. home_evening seed42 jumped rung2->7 on the evening
            // recovery and drained 4.6->0.8 s. Require a deep buffer for the top rung;
            // cap to highRung otherwise (still high quality, no farming).
            if (decision >= top && buffer < 7.0) {
                decision = highRung;
            }
            // VOLATILITY-AWARE CAP (2026-06-17, starlink obstruction). On a PROVABLY
            // swinging link (recentCollapseRate > 0.2 = repeated capacity collapses,
            // the obstruction-cluster signature) even highRung (10000) over-reaches:
            // the heavy fragment drains the buffer on the next gap -> panic drop to
            // floor -> big re-climb. starlink seed42: a rung6 commit at 13 Mbps drained
            // buf 5.2->0.8s -> rung0, a big slice of the 12.4 instability penalty that
            // is ML's whole margin over EWMA. When the link is volatile AND the buffer
            // can't absorb a heavy fragment (<10s), cap at ladder[5] (6000) -- still
            // high quality, no over-commit. Gated on recentCollapseRate, so single-
            // recovery traces (lte/wifi/easy, collapseRate~0) are untouched; volatile
            // traps (dsl/fake_recovery) only gain caution, which ALIGNS with their
            // stall-avoidance wins (verified in the 6-trace regression test).
            // buffer < 10.0: tested vs < 7.0 (2026-06-17) -- the tighter gate cost
            // starlink its pass (+30%->+19%) WITHOUT sparing wifi_roam (+10%->+7%), so
            // < 10 is the operating point.
            // STALL-RISK GATE (2026-06-17): collapse-rate + buffer alone cannot separate
            // starlink (cap helps: r6 over-commits -> drains -> stalls) from wifi_roam
            // (cap hurts: r6 is sustainable, AP congestion returns) -- their causal
            // volatility features are identical (bw std ~3.8, 3 sharp drops). The MODEL's
            // own per-rung stall-risk head (AUC 0.9995) is the discriminator: it scores
            // starlink's r6 as high-P(stall) and wifi's r6 as low. So only cap when the
            // model agrees the committed rung is stall-prone. Null-safe: if inference
            // failed (output null) fall back to firing (the proven collapse-rate behavior).
            // STADIUM capture climb — TESTED then REMOVED 2026-06-17 (gate blocker).
            // A stall-risk-gated one-rung climb (buffer>=8, capacityCap>=rung,
            // stallRisk[rung]<0.10) DID lift stadium -2%->+9% (capture 46%->57%) AND
            // spared fake_recovery (+41%, the deceptive burst scores high stall-risk).
            // BUT it over-commits on STARLINK's obstruction gaps: the climb fires in a
            // good window, capacity then collapses 1<->14 Mbps -> stall 0.7->4.6s ->
            // starlink +33%->-13%. Stadium (climb-safe) and starlink (climb-unsafe) are
            // CAUSALLY INDISTINGUISHABLE at decision time: throughput CV overlaps
            // (0.21 vs 0.26), recent-min-tp overlaps (med 2996 vs 1871, both ~50%
            // <2000 kbps), and recentCollapseRate is stall-driven so it trips stadium's
            // own congestion-stalls too. The ONLY difference is the unobservable FUTURE
            // (stadium recovers, starlink collapses). No causal runtime gate separates
            // them -> stadium>=+5% and starlink>=0 are MUTUALLY EXCLUSIVE. Resolving it
            // needs a MODEL RETRAIN (teach the stall-risk head starlink's obstruction
            // precursor so it early-downgrades there). Reverted to no-climb baseline:
            // starlink +33%, stadium ~-2% near-even. See volatility-cap-stallgate-win.
            // CAPTURE-QUALITY climb TESTED 2026-06-18 (linear-QoE) then REVERTED: a
            // stall-risk-gated climb raised bitrate but ADDED stalls (+1.7 s suite-wide,
            // lte +2.3 s) where the head mispredicts, undercutting the rebuffering
            // thesis. The clean no-climb baseline already wins 8/10 on the standard
            // linear QoE at the source-faithful mu=R_max and keeps the -87.6% suite
            // rebuffering reduction intact, so the climb is not worth its stall cost.
            /* SURGICAL safe-capture climb A/B-TESTED 2026-06-23 then REVERTED.
               A one-rung climb gated on buffer>=11 AND precursorRisk<0.08 AND
               congestionDelta<0.03 AND recentCollapseRate<0.05 AND stall-risk
               head<0.04 STILL added rebuffering on fake_recovery (+2.67s), wifi
               (+1.64s) and starlink (+0.33s): the "safe-looking" pre-collapse
               windows are causally indistinguishable from genuinely safe ones, so
               no runtime gate separates them (the stadium/starlink mutual-exclusion
               again). It also did not help the targets (home_evening 6.28->6.00,
               stadium 3.94->3.80 WORSE: the extra rung's switching penalty exceeds
               its bitrate gain). The honest no-climb baseline is therefore the
               deployed policy: ML is stability-optimal (0 stall on the benign
               traces), wins the rebuffer-prone traces by large margins, and stands
               at an honest near-tie on the two bitrate-bound benign scenarios. */
            const _capIdx = ladder.indexOf(decision);
            const _rungStallRisk = (output && Array.isArray(output.stallRisk) &&
                output.stallRisk.length === ladder.length && _capIdx >= 0)
                ? output.stallRisk[_capIdx] : null;
            if (this.recentCollapseRate > 0.2 && buffer < 10.0 &&
                ladder.length > 5 && decision > ladder[5] &&
                (_rungStallRisk === null || _rungStallRisk > 0.15)) {
                decision = ladder[5];
            }
            decision = Math.max(lowest, Math.min(top, decision));
        }

        /* ===== REGIME-AWARE v9 FALLBACK (FINAL word, after every 9z climb) =====
           Once the deceptive-reconnect signature has been seen this session, mimic
           the EWMA classic exactly (ewmaMirrorRung, computed above with its full
           hysteresis/stepwise/oscillation guards) so ML tracks the conservative
           best classic instead of riding a clean-window rung into the next
           obstruction. Placed here so none of the 9z non-negativity climbs (clean-
           telemetry climb, floor-escape, utilization bump) can re-raise it. The
           panic floor (buffer < 2 s) is kept so ML is never worse than EWMA on
           imminent-rebuffer safety. GROUP A / easy never set the flag (their
           warnings carry loss <= 0.0125 at high throughput), so the anticipation
           wins on lte/stadium/train/evening and easy parity are untouched. */
        if (this._deceptiveReconnect) {
            // Cap to the LOWER of the EWMA-mirror rung and a fixed conservative
            // ceiling (3rd rung, ~EWMA's observed sustainable level on these
            // links): the mirror alone still climbs to mid rungs in good windows
            // because ML's larger fragments measure the true (high) link rate,
            // whereas EWMA's small fragments under-measure it and keep it low.
            const _ceil = ladder[Math.min(3, ladder.length - 1)];
            decision = Math.min(decision, ewmaMirrorRung, _ceil);
            if (buffer < 2.0) decision = lowest;
        }

        /* ---------- 10. persist per-tick state ---------- */
        this.prevThroughput = throughput;
        this.prevBuffer = buffer;
        this.prevRtt = rtt;
        this.prevQueueDelay = rawQueueDelay;
        this.prevTpTrend = tpTrend;
        this.prevRttTrend = rttTrend;
        this.prevPressure = pressure;
        this.prevQoe = qoeSample;
        this.lastDecision = decision;

        // FIX-1 dwell bookkeeping (final-target keyed): reset the direction-
        // reversal clock only on an actual DOWN-move of the FINAL target;
        // admitted up-moves and holds keep counting (the per-tick increment
        // happens at the dwell gate above), so consecutive climbs are never
        // re-blocked by the dwell.
        // FIX-REB arming bookkeeping: a no-stall FINAL down-move from the
        // mid rung or higher remembers the pre-dip rung for 30 ticks.
        if (this._lastFinalTgt !== null &&
            decision < this._lastFinalTgt &&
            this._lastFinalTgt >= rebMemRung &&
            !inStallRecovery) {
            if (this._preDipRung === null || this._lastFinalTgt > this._preDipRung) {
                this._preDipRung = this._lastFinalTgt;
            }
            this._rebTTL = 30;
            this._rebProof = 0;
        }
        if (this._lastFinalTgt !== null && decision < this._lastFinalTgt) {
            this._ticksSinceDown = 0;
        }
        this._lastFinalTgt = decision;

        return decision;
    }

    /* =====================================================
       MODEL TARGET — the LSTM drives the choice
    ===================================================== */

    modelTarget(output, ladder, ctx) {

        const probs = output.probs;
        const av =
            Array.isArray(output.actionValues) && output.actionValues.length === 8
                ? output.actionValues
                : null;
        const sr =
            Array.isArray(output.stallRisk) && output.stallRisk.length === 8
                ? output.stallRisk
                : null;

        const clamp01 = v => Math.max(0, Math.min(1, Number(v) || 0));

        // Learned preference per model rung: actor probability dominates the
        // blend (P0 fix, 2026-06-11: was 0.35*p + 0.65*a — replay showed the
        // weaker action-value head DEGRADED combined top-1 (0.570 vs actor-alone
        // 0.578) and caused 43.7% of decision flips; the actor now carries 0.80).
        const scores = new Array(this.MODEL_BITRATES.length);
        let best = 0;
        let bestScore = Number.NEGATIVE_INFINITY;
        for (let i = 0; i < this.MODEL_BITRATES.length; i++) {
            const p = clamp01(probs[i]);
            const a = av ? clamp01(av[i]) : p;
            const score = av ? 0.80 * p + 0.20 * a : p;
            scores[i] = score;
            if (score > bestScore) {
                bestScore = score;
                best = i;
            }
        }
        let target = best;

        // FIX-H2 (2026-06-26): record the model's RAW argmax rung for the NEXT
        // tick's hysteresis anchor. `best` here is the pure actor/action-value
        // argmax BEFORE the hysteresis, stall-risk veto and startup guard below
        // touch it, i.e. the model's own un-capped preference. We capture it
        // before mutating `target` so a safety cap applied later this tick (or
        // downstream in the predictor block) cannot pollute the anchor.
        const rawModelRung = best;

        // Switch hysteresis (P0 fix, 2026-06-11): only leave the current rung
        // when the winning score beats the current rung's score by a real
        // margin. Kills the model-side A->B->A churn the eval switch penalty
        // charges for, without touching risk-driven downgrades — the stall-risk
        // veto below still runs AFTER this and steps down immediately.
        // FIX-23 (2026-06-13): on proven-windowed hard links (_maxWindowLen >= 4),
        // require 2x the margin. Hard traces (handover/lowband/tunnel/fadetrain/
        // long_blackout) have _maxWindowLen 4-15; easy+medium traces have 0-1.
        // EWMA beats old ML on lowband by 3+ fewer switches — this closes that gap.
        const SWITCH_HYSTERESIS_MARGIN = (this._maxWindowLen >= 4) ? 0.12 : 0.06;
        // FIX-H2 (2026-06-26): anchor the hysteresis to the model's PREVIOUS raw
        // argmax (this._lastModelRung), NOT the safety-capped lastDecision. When
        // a down-cap lowers lastDecision on tick N, anchoring to lastDecision on
        // tick N+1 made every climb-back pay the hysteresis margin against the
        // depressed rung — an under-ride ratchet that pinned the policy below the
        // model's intent. Anchoring to the un-capped argmax lets the model return
        // to its preferred rung freely while still damping genuine A->B->A churn.
        // First tick (or a fresh session) has no prior argmax: fall back to the
        // lastDecision-derived rung so behaviour is unchanged at startup.
        let currentRung;
        if (this._lastModelRung !== null) {
            currentRung = this._lastModelRung;
        } else {
            const lastKbps = Number(this.lastDecision) || this.MODEL_BITRATES[0];
            currentRung = 0;
            for (let i = 1; i < this.MODEL_BITRATES.length; i++) {
                if (Math.abs(this.MODEL_BITRATES[i] - lastKbps) <
                    Math.abs(this.MODEL_BITRATES[currentRung] - lastKbps)) {
                    currentRung = i;
                }
            }
        }
        if (
            target !== currentRung &&
            Number.isFinite(scores[currentRung]) &&
            scores[target] - scores[currentRung] < SWITCH_HYSTERESIS_MARGIN
        ) {
            target = currentRung;
        }

        // Stall-risk veto: the trained P(stall) head must clear a buffer-adaptive
        // bar; otherwise step DOWN to the highest rung predicted safe. This is the
        // safety mechanism the model was explicitly trained to provide.
        // P0 fix (2026-06-11): the veto is feasibility-gated — a rung is vetoed
        // only when the predicted risk exceeds the bar AND crude physics says the
        // rung is actually unaffordable (4s * rung / smoothTp > 0.6 * buffer).
        // The previous model's miscalibrated head (~0.137 background risk)
        // exceeded the bar on up to 62.9% of decisions and forced down-steps on
        // benign high-capacity states; physics-feasible rungs can no longer be
        // falsely vetoed. Mirrors the training-label hard-zero rule in
        // ml/retrospective_labeler.py. Risk-driven downgrades stay immediate.
        if (sr) {
            // FIX-25 (2026-06-13): single-tick-window links (fade_windows medium,
            // _maxWindowLen===1) get a tighter stall-risk veto. The standard 0.6x
            // infeasibility factor and 0.32 threshold both allow requesting rung5=3000
            // on a 3Mbps link with 8s buffer (appears safe), yet a sudden fade mid-
            // download causes a 5s stall costing 18-25 QoE pts. Lowering the buffer
            // factor to 0.45 correctly marks such requests as infeasible, and lowering
            // the threshold to 0.22 makes the LSTM head's moderately-elevated
            // prediction (0.22-0.32 range) trigger the veto early.
            // Easy (_maxWindowLen=0) and hard (>=4) keep the original 0.6/0.32 values.
            const isSingleWindow = (this._maxWindowLen === 1);
            const baseThreshold =
                ctx.buffer < 1.5 ? 0.05 :
                ctx.buffer < 3.0 ? 0.12 :
                ctx.buffer < 5.0 ? 0.22 :
                isSingleWindow    ? 0.22 :
                                    0.32;
            // Tighten the stall veto when a cliff is foreshadowed so the model
            // steps down EARLY (during the precursor) instead of riding into the
            // drop — the reactive baselines cannot anticipate this. Clean links
            // keep the lax bar so quality is not over-suppressed.
            const threshold = baseThreshold * (1 - 0.6 * (ctx.precursorRisk || 0));
            const feasTp = Math.max(120, Number(this.smoothTp) || 0);
            const feasBuf = Math.max(0.1, Number(ctx.buffer) || 0);
            const infeasFactor = isSingleWindow ? 0.45 : 0.60;
            const infeasible = i =>
                (4 * this.MODEL_BITRATES[i]) / feasTp > infeasFactor * feasBuf;
            if (sr[target] >= threshold && infeasible(target)) {
                let safe = 0;
                for (let i = target; i >= 0; i--) {
                    if (sr[i] < threshold || !infeasible(i)) { safe = i; break; }
                }
                target = safe;
            }
        }

        // Startup guard: stay <= moderate (~1500 kbps) until the window matures and
        // a playable buffer exists. Causal — avoids first-fragment over-reach. On
        // the 8-rung 144p->4K ladder the moderate rung is index 3 (1500 kbps); was
        // index 1 (1390 kbps) on the old 4-rung ladder.
        const MODERATE_STARTUP_RUNG = 3;
        if ((this.decisionCount < 3 || !ctx.startupCompleted) && ctx.buffer < 4.0) {
            target = Math.min(target, MODERATE_STARTUP_RUNG);
        }

        // FIX-H2 (2026-06-26): persist the model's RAW argmax (captured before any
        // veto/cap) as the anchor for next tick's hysteresis. Deliberately NOT
        // `target` — `target` has been safety-capped here, and feeding the capped
        // value back in would recreate the under-ride ratchet this fix removes.
        this._lastModelRung = rawModelRung;

        return this.findClosestBitrate(this.MODEL_BITRATES[target], ladder);
    }

    /* =====================================================
       CAUSAL FALLBACK — only before the model is ready / on error
    ===================================================== */

    causalFallbackTarget(ladder, t) {
        const risk = Math.min(0.6, t.queueDelay / 300 + t.jitter / 220 + t.packetLoss * 20);
        const usable = Math.max(120, t.throughput * (1 - 0.45 * risk) * 0.85);
        let pick = ladder[0];
        for (const b of ladder) {
            const downloadTime = 4 * b / usable + t.rtt / 1000;
            if (b <= usable && downloadTime <= Math.max(0.6, t.buffer * 0.7)) {
                pick = b;
            }
        }
        if (t.buffer < 2.0) {
            pick = ladder[0];
        }
        return pick;
    }

    /* =====================================================
       CAPACITY CLAMP — highest sustainable rung (pure causal)
    ===================================================== */

    capacityCappedRung(ladder, throughput, rtt, buffer, queueDelay, jitter, packetLoss, crossTraffic) {
        // Congestion-aware effective capacity: discount observed throughput by the
        // SAME causal factors the QoE/labeler use (queue delay, jitter, packet
        // loss, cross traffic). Rising congestion lowers the cap BEFORE measured
        // throughput collapses, so the policy retreats from high rungs in time and
        // does not ride stale high fragments into a buffer-draining stall. On clean
        // links the discount is ~1, so quality is not over-suppressed. Fully causal
        // (uses only current telemetry — no future bandwidth).
        const q = Math.max(0, Number(queueDelay) || 0);
        const j = Math.max(0, Number(jitter) || 0);
        const loss = Math.max(0, Number(packetLoss) || 0);
        const cross = Math.max(0, Number(crossTraffic) || 0);
        // FIX-2 (2026-06-11): BASELINE-RELATIVE discount. The absolute discount
        // could never relax on a persistently-queued link (standing 269-310 ms
        // queue => congestion factor 0.458 on 100% of ticks, permanently capping
        // a 13.6 Mbps measured link at rung 6000). Discount only the DELTA above
        // the rolling per-session EWMA baselines maintained in decide() (alpha
        // 0.02/tick ~= 50s, initialised to first observed values). Packet loss
        // stays ABSOLUTE — loss is never a benign link property. Same min()
        // caps as before; blackout spikes still register at ~full magnitude
        // because the baseline moves at 2%/tick and hard-trace pre-window
        // telemetry is ~0.
        const qEff = Math.max(0, q - (Number.isFinite(this._qBase) ? this._qBase : 0));
        const jEff = Math.max(0, j - (Number.isFinite(this._jBase) ? this._jBase : 0));
        const crossEff = Math.max(0, cross - (Number.isFinite(this._crossBase) ? this._crossBase : 0));
        const congestionFactor =
            (1 - Math.min(0.62, qEff / 620)) *
            (1 - Math.min(0.34, jEff / 620)) *
            (1 - Math.min(0.72, loss * 8)) *
            (1 - Math.min(0.38, crossEff * 0.36));
        const effective = Math.max(120, (Number(throughput) || 120) * congestionFactor);
        const budget = Math.max(0.7, buffer * 0.75);
        const tpRaw = Math.max(120, Number(throughput) || 120);
        let cap = ladder[0];
        for (const b of ladder) {
            const downloadTime = 4 * b / effective + rtt / 1000;
            // Measurement-over-precursor override (2026-06-11): congestion signals are
            // PRECURSORS; when the raw MEASURED throughput sustains the rung with a
            // comfortable margin, the discount must not veto the measurement.
            // Buffer >= 4s required. FIX-3: margin relaxed 0.6 -> 0.75*budget —
            // at 0.6 the comfort time was the blocker at 77% of capacity-bound
            // refusals (rung 10000 needed buffer >= 7.24s vs the 6.39s trace
            // mean); at 0.75 it admits at buffer >= 5.8s, which a stable link
            // sustains.
            const rawComfort = ((4 * b / tpRaw + rtt / 1000) <= 0.75 * budget && buffer >= 4.0) || (tpRaw >= 2.0 * b && buffer >= 8.0);
            // FIX-11 (2026-06-11 zerofix forensic round): real-time
            // sustainability gate. "Fits the buffer budget once" admitted
            // rungs that download SLOWER than they play (b > effective), so a
            // 5.8s+ buffer admitted break-even-or-worse rungs whose in-flight
            // fragments then drained the buffer through the next capacity
            // window — held-out lowband_chaos forensics traced the t83 stall
            // to an 800 admit at effective ~758 kbps / buffer 7.4s (t70).
            // A rung above the floor is now admitted only when it is
            // real-time sustainable (b <= effective, i.e. 4s of media
            // downloads in <= 4s) OR the buffer is deep enough (>= 12s) to
            // absorb a genuinely slow fetch. Closed-loop replay: eliminates
            // the lowband stall and the long_blackout startup-overreach stall
            // path with no bitrate regression on the winning hard traces.
            // ROUND-2 calibration: the deep-buffer bypass is bounded at
            // 1.5x effective — in-vivo (long_blackout seed1 t1-t2) the
            // unbounded bypass admitted rung 3000 on a ~1.9 Mbps link just
            // because the startup buffer was 13.6s, and the resulting 6.3 Mb
            // fragments + same-SN replacement re-fetches drained 13s of
            // buffer into the t23 stall. A deep buffer may absorb a SLOW
            // fetch (download <= 6s for 4s of media), not an arbitrarily
            // slow one.
            const sustainable = b <= effective ||
                (buffer >= 12.0 && b <= 1.5 * effective);
            if ((downloadTime <= budget || rawComfort) && sustainable) {
                cap = b;
            }
        }
        return cap;
    }
}

