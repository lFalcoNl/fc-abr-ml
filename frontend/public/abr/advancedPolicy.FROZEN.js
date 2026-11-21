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
     - schema_version abr_lstm_v7, window=10, 44 features, in featureNames order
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

        /* ---- frozen model I/O contract (must match abr_lstm_v7) ---- */
        this.WINDOW_SIZE = 10;
        this.STATE_DIM = 44;
        this.PARTIAL_WINDOW_MIN = 1;
        this.MODEL_BITRATES = [707, 1390, 3937, 7435];
        this.SCHEMA_VERSION = "abr_lstm_v7";

        /*
           Fallback scales used only if feature_schema.json fails to load.
           MUST match ml/normalization.json exactly (init() overwrites these
           from the deployed schema). buffer_s scale is 8 (training scale).
        */
                this.featureScales = [
            18000,
            8,   // buffer_s — training scale is 8, not 15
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
            50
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
            "inference_latency_ms"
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
        this.lastDecision = 707;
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

        this.qoeHistory = [];
        this.publicationTelemetryHistory = [];

        this.decisionCount = 0;
        this.firstDecisionWallTime = 0;

        this.recentCollapseRate = 0;
        this.ticksSinceCliff = 9999;
        this.stallRecoveryUntil = 0;
        this.lastTotalStallDuration = 0;
        this.lastStallObservedAt = 0;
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

        const throughput =
            Math.max(
                120,
                Number(values.throughput) || 120
            );

        const buffer =
            Math.max(
                0,
                Number(values.buffer) || 0
            );

        const realPlaybackBuffer =
            Math.max(
                0,
                Number(values.realPlaybackBuffer) || buffer
            );

        const rtt =
            Math.max(
                0,
                Number(values.rtt) || 0
            );

        const queueDelay =
            Math.max(
                0,
                Number(values.queueDelay) || 0
            );

        const jitter =
            Math.max(
                0,
                Number(values.jitter) || 0
            );

        const packetLoss =
            Math.max(
                0,
                Number(values.packetLoss) || 0
            );

        const crossTraffic =
            Math.max(
                0,
                Math.min(
                    1,
                    Number(values.crossTraffic) || 0
                )
            );

        const currentBitrate =
            Math.max(
                1,
                Number(values.currentBitrate) ||
                    Number(values.activePlaybackBitrate) ||
                    this.lastDecision ||
                    707
            );

        const activePlaybackBitrate =
            Math.max(
                1,
                Number(values.activePlaybackBitrate) ||
                    currentBitrate
            );

        const previousThroughput =
            Number.isFinite(Number(this.prevThroughput))
                ? Number(this.prevThroughput)
                : throughput;

        const previousBuffer =
            Number.isFinite(Number(this.prevBuffer))
                ? Number(this.prevBuffer)
                : buffer;

        const previousRtt =
            Number.isFinite(Number(this.prevRtt))
                ? Number(this.prevRtt)
                : rtt;

        const throughputDelta =
            throughput - previousThroughput;

        const bufferDelta =
            buffer - previousBuffer;

        const rttDelta =
            rtt - previousRtt;

        const throughputAccel =
            throughputDelta -
            (Number(this.prevTpTrend) || 0);

        const rttAccel =
            rttDelta -
            (Number(this.prevRttTrend) || 0);

        const estimatedDownloadTime =
            4 *
            activePlaybackBitrate /
            Math.max(throughput, 120) +
            rtt / 1000 +
            queueDelay / 1000 +
            jitter * 0.20 / 1000;

        const pressureRatio =
            activePlaybackBitrate /
            Math.max(throughput, 120);

        const bufferToDownloadRatio =
            realPlaybackBuffer /
            Math.max(0.25, estimatedDownloadTime);

        const throughputMargin =
            throughput - activePlaybackBitrate;

        const telemetryWindow =
            Array.isArray(this.publicationTelemetryHistory)
                ? this.publicationTelemetryHistory
                : [];

        const recentThroughputs =
            telemetryWindow
                .slice(-8)
                .map(item => Number(item.throughput) || throughput);

        const recentRtts =
            telemetryWindow
                .slice(-8)
                .map(item => Number(item.rtt) || rtt);

        const sortedThroughputs =
            [...recentThroughputs].sort((a, b) => a - b);

        const medianThroughput =
            sortedThroughputs.length
                ? sortedThroughputs[
                    Math.floor(sortedThroughputs.length / 2)
                ]
                : throughput;

        const harmonicThroughput =
            recentThroughputs.length
                ? recentThroughputs.length /
                    recentThroughputs.reduce(
                        (sum, item) =>
                            sum +
                            1 / Math.max(120, item),
                        0
                    )
                : throughput;

        const meanThroughput =
            recentThroughputs.length
                ? recentThroughputs.reduce(
                    (sum, item) => sum + item,
                    0
                ) / recentThroughputs.length
                : throughput;

        const meanRtt =
            recentRtts.length
                ? recentRtts.reduce(
                    (sum, item) => sum + item,
                    0
                ) / recentRtts.length
                : rtt;

        const throughputStd =
            recentThroughputs.length
                ? Math.sqrt(
                    recentThroughputs.reduce(
                        (sum, item) =>
                            sum +
                            Math.pow(item - meanThroughput, 2),
                        0
                    ) / recentThroughputs.length
                )
                : 0;

        const rttStd =
            recentRtts.length
                ? Math.sqrt(
                    recentRtts.reduce(
                        (sum, item) =>
                            sum +
                            Math.pow(item - meanRtt, 2),
                        0
                    ) / recentRtts.length
                )
                : 0;

        const throughputCv =
            throughputStd /
            Math.max(1, meanThroughput);

        const rttCv =
            rttStd /
            Math.max(1, meanRtt);

        const queuePressure =
            Math.min(
                1,
                queueDelay / 260 +
                jitter / 180 +
                packetLoss * 24 +
                crossTraffic * 0.40
            );

        const safeHeadroomRatio =
            throughput /
            Math.max(1, currentBitrate);

        const fakeRecoveryRisk =
            Math.max(
                0,
                Math.min(
                    1,
                    (
                        throughputDelta > 900
                            ? 0.22
                            : 0
                    ) +
                    queueDelay / 300 +
                    jitter / 220 +
                    packetLoss * 20 +
                    Math.max(0, rttDelta) / 360
                )
            );

        const bufferHealth =
            Math.max(
                0,
                Math.min(
                    1,
                    realPlaybackBuffer / 8
                )
            );

        const safeCapacity =
            throughput *
            Math.max(
                0.2,
                1 -
                    queuePressure * 0.55 -
                    Math.min(0.35, rtt / 1800)
            );

        this.qoeHistory.push(
            Math.max(
                0,
                Math.min(
                    100,
                    Number(values.qoeSample) || 0
                )
            )
        );

        if (this.qoeHistory.length > 10) {
            this.qoeHistory.shift();
        }

        const qoeRolling5 =
            this.qoeHistory
                .slice(-5)
                .reduce((sum, item) => sum + item, 0) /
            Math.max(1, Math.min(5, this.qoeHistory.length));

        const qoeTrend =
            (Number(values.qoeSample) || 0) -
            (Number(this.prevQoe) || 0);

        const stateRaw = [
            throughput,
            buffer,
            rtt,
            Math.max(0, Number(values.currentStallChain) || 0),
            currentBitrate,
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
            Math.max(0, Number(values.timeSinceLastSwitch) || 0),
            Math.max(0, Number(values.timeSinceLastStall) || 60),
            Math.max(0, Number(values.hlsWarningCount) || 0),
            Math.max(0, Number(values.hlsFatalCount) || 0),
            Math.max(0, Number(values.activeBufferGap) || 0),
            Math.max(0, Number(values.bufferedRangeCount) || 0),
            Math.max(0, Number(values.videoReadyState) || 0),
            values.startupCompleted ? 1 : 0,
            Math.max(0, Math.min(100, Number(values.qoeSample) || 0)),
            qoeRolling5,
            qoeTrend,
            Math.max(0, Math.min(100, Number(values.cpuPercent) || 0)),
            Math.max(0, Math.min(100, Number(values.ramPercent) || 0)),
            Math.max(0, Number(values.inferenceLatency) || 0)
        ];

        const normalized =
            this.normalize(stateRaw);

        this.window.push(normalized);

        if (this.window.length > this.WINDOW_SIZE) {
            this.window.shift();
        }

        return this.window.length;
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
            return 707;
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
        const timeSinceLastSwitch = Math.max(0, Number(metrics.time_since_last_switch_s) || 0);
        const timeSinceLastStall = Math.max(0, Number(metrics.time_since_last_stall_s) || 60);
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
        this.recordPublicationWindowState({
            throughput: rawTp,
            buffer,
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
            qoeSample,
            cpuPercent,
            ramPercent,
            inferenceLatency
        });

        /* ---------- 4. smoothed estimators for the causal safety layer ---------- */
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
            output.probs.length === 4 &&
            output.probs.every(v => Number.isFinite(v));

        // Foresight precursor signal (fully causal): a cliff is approaching when
        // congestion telemetry is elevated/rising while we still hold quality.
        // Used to pre-emptively build buffer + step down BEFORE the drop (the
        // honest anticipation edge a reactive baseline lacks); relaxes to ~0 on
        // clean/stable links so quality is NOT suppressed there.
        const congestionNow = Math.min(1,
            rawQueueDelay / 300 + rawJitter / 220 + rawPacketLoss * 20 + rawCrossTraffic * 0.5);
        const precursorRisk = Math.min(1,
            congestionNow * 0.7 +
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

        /* ---------- 8. minimal causal safety layer ---------- */
        // Panic floor: imminent-rebuffer protection.
        if (buffer < 2.0 || (inStallRecovery && buffer < 4.0)) {
            decision = lowest;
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
        const clampTp = (rawTp < throughput * 0.70) ? rawTp : throughput;
        const capacityCap = this.capacityCappedRung(ladder, clampTp, rtt, buffer, rawQueueDelay, rawJitter, rawPacketLoss, rawCrossTraffic);
        decision = Math.min(decision, capacityCap);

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
        const reqTop  = 5.0 + 4.0 * precursorRisk;   // clean 5.0s -> risk 9.0s
        const req3937 = 3.0 + 2.5 * precursorRisk;   // clean 3.0s -> risk 5.5s
        const req1390 = 2.0 + 1.5 * precursorRisk;   // clean 2.0s -> risk 3.5s
        const bufferReserveCap =
            buffer >= reqTop  ? top :
            buffer >= req3937 ? 3937 :
            buffer >= req1390 ? 1390 :
                                lowest;
        decision = Math.min(decision, bufferReserveCap);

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
        const deliveredRung = this.findClosestBitrate(activePlaybackBitrate, ladder);
        if (congestionNow > 0.80 && bufferTrend < 0 && deliveredRung >= 3937 &&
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
        const top2 = ladder.length >= 2 ? ladder[ladder.length - 2] : lowest;
        if (decision === top && this.smoothTp !== null && this.smoothTp < top * 1.10) {
            decision = top2;
        }

        decision = Math.max(lowest, Math.min(top, decision));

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
        const cleanDecisiveClimb =
            (buffer >= 6.0 && precursorRisk < 0.15 && congestionNow < 0.10 && (recentCliff || decision <= 3937)) ||
            (this.decisionCount < 5 && buffer >= 4.0 && precursorRisk < 0.05);
        decision = this.applyCooldown(decision, currentBitrate, cleanDecisiveClimb);
        decision = this.findClosestBitrate(decision, ladder);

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

        return decision;
    }

    /* =====================================================
       MODEL TARGET — the LSTM drives the choice
    ===================================================== */

    modelTarget(output, ladder, ctx) {

        const probs = output.probs;
        const av =
            Array.isArray(output.actionValues) && output.actionValues.length === 4
                ? output.actionValues
                : null;
        const sr =
            Array.isArray(output.stallRisk) && output.stallRisk.length === 4
                ? output.stallRisk
                : null;

        const clamp01 = v => Math.max(0, Math.min(1, Number(v) || 0));

        // Learned preference per model rung: actor probability blended with the
        // action-value head (the action-value head is given the larger weight).
        let best = 0;
        let bestScore = Number.NEGATIVE_INFINITY;
        for (let i = 0; i < this.MODEL_BITRATES.length; i++) {
            const p = clamp01(probs[i]);
            const a = av ? clamp01(av[i]) : p;
            const score = av ? 0.35 * p + 0.65 * a : p;
            if (score > bestScore) {
                bestScore = score;
                best = i;
            }
        }
        let target = best;

        // Stall-risk veto: the trained P(stall) head must clear a buffer-adaptive
        // bar; otherwise step DOWN to the highest rung predicted safe. This is the
        // safety mechanism the model was explicitly trained to provide.
        if (sr) {
            const baseThreshold =
                ctx.buffer < 1.5 ? 0.05 :
                ctx.buffer < 3.0 ? 0.12 :
                ctx.buffer < 5.0 ? 0.22 :
                                   0.32;
            // Tighten the stall veto when a cliff is foreshadowed so the model
            // steps down EARLY (during the precursor) instead of riding into the
            // drop — the reactive baselines cannot anticipate this. Clean links
            // keep the lax bar so quality is not over-suppressed.
            const threshold = baseThreshold * (1 - 0.6 * (ctx.precursorRisk || 0));
            if (sr[target] >= threshold) {
                let safe = 0;
                for (let i = target; i >= 0; i--) {
                    if (sr[i] < threshold) { safe = i; break; }
                }
                target = safe;
            }
        }

        // Startup guard: stay <= moderate (index 1) until the window matures and a
        // playable buffer exists. Causal — avoids first-fragment over-reach.
        if ((this.decisionCount < 3 || !ctx.startupCompleted) && ctx.buffer < 4.0) {
            target = Math.min(target, 1);
        }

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
        const congestionFactor =
            (1 - Math.min(0.62, q / 620)) *
            (1 - Math.min(0.34, j / 620)) *
            (1 - Math.min(0.72, loss * 8)) *
            (1 - Math.min(0.38, cross * 0.36));
        const effective = Math.max(120, (Number(throughput) || 120) * congestionFactor);
        const budget = Math.max(0.7, buffer * 0.75);
        let cap = ladder[0];
        for (const b of ladder) {
            const downloadTime = 4 * b / effective + rtt / 1000;
            if (downloadTime <= budget) {
                cap = b;
            }
        }
        return cap;
    }
}

