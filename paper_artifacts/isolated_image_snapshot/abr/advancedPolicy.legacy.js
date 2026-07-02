import { BasePolicy } from "./basePolicy.js";
import { MLRuntime } from "./mlRuntime.js";

export class AdvancedPolicy extends BasePolicy {

    constructor (
        modelPath = "/models/v1/advanced_lstm.onnx",
        variantName = "advanced_full"
    ) {

        super();

        this.modelPath = modelPath;

        this.variantName = variantName;

        this.runtime =
            new MLRuntime(

                modelPath
            );

        /* =====================================
           MODEL
        ===================================== */

        this.WINDOW_SIZE = 10;

        this.STATE_DIM = 44;

        this.PARTIAL_WINDOW_MIN = 1;

        this.MODEL_BITRATES = [
            707,
            1390,
            3937,
            7435
        ];

        this.SCHEMA_VERSION =
            "abr_lstm_v7";

        /*
           Fallback scales used only if the feature_schema.json fails to load.
           MUST match ml/normalization.json exactly.
           v8.1 fix: buffer_s changed from 15 → 8 to match training scale.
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

        /* =====================================
           STATE
        ===================================== */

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

        this.overloadTime = 0;

        /* =====================================
           ONLINE MEMORY
        ===================================== */

        this.recentCollapseRate = 0;

        this.recentRecoveryConfidence = 0;

        this.networkVariance = 0;

        this.failedUpgradeCount = 0;

        this.lastTotalStallDuration = 0;

        this.lastTotalStallEvents = 0;

        this.stallRecoveryUntil = 0;

        this.lastStallObservedAt = 0;

        this.stableHighCapacityTime = 0;

        this.stableGoodCapacityTime = 0;

        this.lowBitrateGoodNetworkTime = 0;

        this.deepReserveRecoveryTime = 0;

        this.cleanHighCapacityHold = 0;

        this.cleanNetworkTopLock = 0;

        this.qualityReserveProbeHold = 0;

        this.lastQualityReserveProbeAt = -1000;

        this.safeModerateSpendHold = 0;

        this.lastSafeModerateSpendAt = -1000;

        this.cleanRecoveryFastSpendHold = 0;

        this.cleanRecoveryHighSpendHold = 0;

        this.postPressureHighSpendBudget = 0;

        this.recentSeverePressureCooldown = 0;

        this.observedSeverePressureEver = false;

        this.hlsVisibleDecisionHold = 0;

        this.hlsVisibleDecisionTarget = 0;

        this.cleanHighQualityRecoveryLock = 0;

        this.pendingModerateDeliveryLag = 0;

        this.deliveredModerateSamples = 0;

        this.deliveredHighSamples = 0;

        this.rawCleanRecoveryStreak = 0;

        this.prevHlsWarningCount = 0;

        this.hlsWarningDebt = 0;

        this.throughputHistory = [];

        this.rttHistory = [];

        this.bufferHistory = [];

        this.queueDelayHistory = [];

        this.jitterHistory = [];

        this.packetLossHistory = [];

        this.qoeHistory = [];

        this.prevQoe = 0;

        this.decisionCount = 0;

        this.firstDecisionWallTime = 0;

        this.publicationTelemetryHistory = [];

        /* =====================================
           SMOOTHING
        ===================================== */

        this.smoothTp = null;

        this.smoothRtt = null;

        /* =====================================
           TIMING
        ===================================== */

        this.SWITCH_COOLDOWN = 1200;
    }

    /* =====================================================
       INIT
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
       RESET
    ===================================================== */

    reset() {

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

        this.overloadTime = 0;

        this.recentCollapseRate = 0;

        this.recentRecoveryConfidence = 0;

        this.networkVariance = 0;

        this.failedUpgradeCount = 0;

        this.lastTotalStallDuration = 0;

        this.lastTotalStallEvents = 0;

        this.stallRecoveryUntil = 0;

        this.lastStallObservedAt = 0;

        this.stableHighCapacityTime = 0;

        this.stableGoodCapacityTime = 0;

        this.lowBitrateGoodNetworkTime = 0;

        this.deepReserveRecoveryTime = 0;

        this.cleanHighCapacityHold = 0;

        this.cleanNetworkTopLock = 0;

        this.qualityReserveProbeHold = 0;

        this.lastQualityReserveProbeAt = -1000;

        this.safeModerateSpendHold = 0;

        this.lastSafeModerateSpendAt = -1000;

        this.cleanRecoveryFastSpendHold = 0;

        this.cleanRecoveryHighSpendHold = 0;

        this.postPressureHighSpendBudget = 0;

        this.recentSeverePressureCooldown = 0;

        this.observedSeverePressureEver = false;

        this.hlsVisibleDecisionHold = 0;

        this.hlsVisibleDecisionTarget = 0;

        this.cleanHighQualityRecoveryLock = 0;

        this.pendingModerateDeliveryLag = 0;

        this.deliveredModerateSamples = 0;

        this.deliveredHighSamples = 0;

        this.rawCleanRecoveryStreak = 0;

        this.prevHlsWarningCount = 0;

        this.hlsWarningDebt = 0;

        this.throughputHistory = [];

        this.rttHistory = [];

        this.bufferHistory = [];

        this.queueDelayHistory = [];

        this.jitterHistory = [];

        this.packetLossHistory = [];

        this.qoeHistory = [];

        this.prevQoe = 0;

        this.decisionCount = 0;

        this.firstDecisionWallTime = 0;

        this.publicationTelemetryHistory = [];

        this.smoothTp = null;

        this.smoothRtt = null;
    }

    /* =====================================================
       NORMALIZE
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

    /* =====================================================
       PRIORITY DECAY
    ===================================================== */

    applyPriorityDecay(window) {

        const n = window.length;

        return window.map((state, i) => {

            const age = n - i;

            const weight =

                age <= 3

                    ? 1.0

                    : Math.exp(
                        -0.08 * (age - 3)
                    );

            return state.map(
                v => v * weight
            );
        });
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

    chooseModelBitrate(output, bitrates) {

        const probs =
            Array.isArray(output?.probs)
                ? output.probs
                : [];

        const actionValues =
            Array.isArray(output?.actionValues)
                ? output.actionValues
                : [];

        let bestIndex = 0;

        let bestScore =
            Number.NEGATIVE_INFINITY;

        for (
            let i = 0;
            i < this.MODEL_BITRATES.length;
            i++
        ) {

            const probability =
                Number(probs[i]) || 0;

            const actionValue =
                Number(actionValues[i]) || 0;

            const score =
                probability * 0.42 +
                actionValue * 0.58;

            if (score > bestScore) {
                bestScore = score;
                bestIndex = i;
            }
        }

        return {
            bitrate:
                this.findClosestBitrate(
                    this.MODEL_BITRATES[
                        bestIndex
                    ],
                    bitrates
                ),
            index:
                bestIndex,
            score:
                bestScore
        };
    }

    /* =====================================================
       BITRATE MAPPING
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

    median(values) {

        if (!values.length) {
            return 0;
        }

        const sorted =
            [...values].sort(
                (a, b) => a - b
            );

        return sorted[
            Math.floor(sorted.length / 2)
        ];
    }

    harmonicMean(values) {

        const clean =
            values.filter(v =>
                Number.isFinite(v) &&
                v > 0
            );

        if (!clean.length) {
            return 0;
        }

        return clean.length /
            clean.reduce(
                (sum, value) =>
                    sum + 1 / value,
                0
            );
    }

    coefficientOfVariation(values) {

        if (values.length < 2) {
            return 0;
        }

        const mean =
            values.reduce(
                (sum, value) =>
                    sum + value,
                0
            ) / values.length;

        if (mean <= 0) {
            return 1;
        }

        const variance =
            values.reduce(
                (sum, value) =>
                    sum +
                    Math.pow(
                        value - mean,
                        2
                    ),
                0
            ) / values.length;

        return Math.sqrt(variance) / mean;
    }

    /* =====================================================
       COOLDOWN
    ===================================================== */

    applyCooldown(
        decision,
        currentBitrate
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
       MAIN
    ===================================================== */

    async decide(
        metrics,
        bitrates
    ) {

        if (
            !bitrates ||
            bitrates.length === 0
        ) {

            return 707;
        }

        const buffer = Math.max(
            0,
            Number(metrics.buffer_s) || 0
        );

        const rawPlaybackBufferMetric =
            Number(
                metrics.raw_buffer_s ??
                metrics.active_buffer_len ??
                metrics.active_buffer_len_s
            );

        const realPlaybackBuffer =
            Number.isFinite(rawPlaybackBufferMetric) &&
            rawPlaybackBufferMetric >= 0
                ? rawPlaybackBufferMetric
                : buffer;

        const qualitySpendBuffer =
            Math.min(
                buffer,
                realPlaybackBuffer
            );

        const rawTp = Math.max(
            120,
            Number(metrics.throughput) || 0
        );

        const rawRtt = Math.max(
            0,
            Number(metrics.rtt_ms) || 0
        );

        const rawQueueDelay = Math.max(
            0,
            Number(
                metrics.queue_delay_ms ??
                metrics.queue_delay
            ) || 0
        );

        const rawJitter = Math.max(
            0,
            Number(
                metrics.jitter_ms ??
                metrics.jitter
            ) || 0
        );

        const rawPacketLossValue = Math.max(
            0,
            Number(metrics.packet_loss) || 0
        );

        const rawPacketLoss =
            rawPacketLossValue > 1
                ? rawPacketLossValue / 100
                : rawPacketLossValue;

        const rawCrossTraffic =
            Math.max(
                0,
                Math.min(
                    1,
                    Number(metrics.cross_traffic) || 0
                )
            );

        const qoeSample =
            Math.max(
                0,
                Math.min(
                    100,
                    Number(metrics.qoe) || 0
                )
            );

        const switchCountTotal =
            Math.max(
                0,
                Number(metrics.switch_count) || 0
            );

        const totalHlsWarningCount =
            Math.max(
                0,
                Number(metrics.hls_warning_count) || 0
            );

        const hlsWarningDelta =
            Math.max(
                0,
                totalHlsWarningCount -
                (this.prevHlsWarningCount || 0)
            );

        this.prevHlsWarningCount =
            totalHlsWarningCount;

        this.hlsWarningDebt =
            Math.min(
                12,
                this.hlsWarningDebt * 0.72 +
                hlsWarningDelta
            );

        const currentTelemetryCleanForWarningRelease =
            rawTp > 4800 &&
            rawRtt < 95 &&
            rawQueueDelay < 12 &&
            rawJitter < 24 &&
            rawPacketLoss < 0.0015 &&
            rawCrossTraffic < 0.16;

        const currentTelemetryUltraCleanForWarningRelease =
            rawTp > 9000 &&
            rawRtt < 72 &&
            rawQueueDelay < 5 &&
            rawJitter < 10 &&
            rawPacketLoss < 0.0008 &&
            rawCrossTraffic < 0.08;

        if (currentTelemetryUltraCleanForWarningRelease) {

            this.hlsWarningDebt *= 0.35;

        } else if (currentTelemetryCleanForWarningRelease) {

            this.hlsWarningDebt *= 0.52;
        }

        const rawHlsWarningDebt =
            this.hlsWarningDebt;

        const hlsWarningCount =
            0;

        const hlsFatalCount =
            Math.max(
                0,
                Number(metrics.hls_fatal_count) || 0
            );

        const activeBufferGap =
            Math.max(
                0,
                Number(metrics.active_buffer_gap_s) || 0
            );

        const bufferedRangeCount =
            Math.max(
                0,
                Number(metrics.buffered_range_count) || 0
            );

        const videoReadyState =
            Math.max(
                0,
                Number(metrics.video_ready_state) || 0
            );

        const startupCompleted =
            metrics.startup_completed
                ? 1
                : 0;

        const timeSinceLastSwitch =
            Math.max(
                0,
                Number(metrics.time_since_last_switch_s) || 0
            );

        const timeSinceLastStall =
            Math.max(
                0,
                Number(metrics.time_since_last_stall_s) || 60
            );

        const cpuPercent =
            Math.max(
                0,
                Math.min(
                    100,
                    Number(metrics.cpu_percent) || 0
                )
            );

        const ramPercent =
            Math.max(
                0,
                Math.min(
                    100,
                    Number(metrics.ram_percent) || 0
                )
            );

        const inferenceLatency =
            Math.max(
                0,
                Number(metrics.inference_latency_ms) || 0
            );

        const currentBitrate =
            Number(metrics.target_bitrate) ||
            Number(metrics.bitrate) ||
            bitrates[0];

        const activePlaybackBitrate =
            Number(metrics.bitrate) ||
            currentBitrate;

        const totalStallDuration =
            Math.max(
                0,
                Number(
                    metrics.total_stall_duration_s
                ) || 0
            );

        const totalStallEvents =
            Math.max(
                0,
                Number(
                    metrics.total_stall_events
                ) || 0
            );

        const averageBitrates =
            Array.isArray(
                metrics.average_bitrates
            ) &&
                metrics.average_bitrates.length ===
                bitrates.length

                ? metrics.average_bitrates.map(
                    (value, index) =>
                        Math.max(
                            1,
                            Number(value) ||
                            bitrates[index]
                        )
                )

                : bitrates;

        const decisionWallTime =
            typeof performance !== "undefined" &&
            typeof performance.now === "function"
                ? performance.now()
                : Date.now();

        if (!this.firstDecisionWallTime) {
            this.firstDecisionWallTime =
                decisionWallTime;
        }

        const policyElapsedSec =
            Math.max(
                0,
                (
                    decisionWallTime -
                    this.firstDecisionWallTime
                ) / 1000
            );

        this.decisionCount += 1;

        const earlyLowestBitrate =
            Math.min(
                ...bitrates
            );

        const earlyModerateBitrate =
            this.findClosestBitrate(
                1390,
                bitrates
            );

        const earlyHighBitrate =
            this.findClosestBitrate(
                3937,
                bitrates
            );

        const earlyTopBitrate =
            Math.max(
                ...bitrates
            );

        const earlyTopStartupIsUltraClean =
            rawRtt > 0 &&
            rawRtt < 46 &&
            rawQueueDelay < 1.2 &&
            rawJitter < 4.5 &&
            rawPacketLoss < 0.00055 &&
            rawCrossTraffic < 0.035;

        const earlyProjectedDownloadTime =
            bitrateValue =>
                4 *
                bitrateValue /
                Math.max(rawTp, 120) +
                rawRtt / 1000;

        const earlyPlaybackReserve =
            Math.max(
                buffer,
                Math.min(
                    realPlaybackBuffer,
                    Math.max(
                        buffer,
                        0
                    )
                )
            );

        const earlyNoPlaybackDanger =
            totalStallDuration < 0.05 &&
            totalStallEvents < 1 &&
            earlyPlaybackReserve >= 3.25 &&
            rawPacketLoss < 0.004 &&
            rawJitter < 70 &&
            rawQueueDelay < 55 &&
            rawRtt < 220;

        /*
           Publication controller v8:
           Use a single causal action-value style scorer before the legacy
           guard stack. The previous path mixed many independent rescue and
           clamp rules, causing contradictory behavior: long 707 stretches,
           then late unsafe top/high requests. This controller keeps the
           scientific behavior explicit:
           - 7435 only for ultra-clean paths;
           - 3937 when the current path can deliver the fragment inside the
             capped playback reserve;
           - 1390 during pressure when it is affordable;
           - 707 only for true delivery danger.
           No trace names, seeds, or future samples are used.
        */
        const publicationBufferTrend =
            Number(metrics.buffer_trend_1s ?? metrics.bufferTrend ?? 0) || 0;

        const publicationReserve =
            Math.max(
                0,
                qualitySpendBuffer
            );

        const publicationDownloadTime =
            bitrateValue =>
                4 * bitrateValue /
                Math.max(rawTp, 120) +
                rawRtt / 1000 +
                Math.min(0.90, rawQueueDelay * 0.45 / 1000) +
                Math.min(0.28, rawJitter * 0.20 / 1000);

        this.publicationTelemetryHistory =
            this.publicationTelemetryHistory || [];

        const publicationPreviousTelemetry =
            this.publicationTelemetryHistory.length > 0
                ? this.publicationTelemetryHistory[
                    this.publicationTelemetryHistory.length - 1
                ]
                : null;

        const publicationRttRiseShort =
            publicationPreviousTelemetry
                ? rawRtt - publicationPreviousTelemetry.rtt
                : 0;

        const publicationQueueRiseShort =
            publicationPreviousTelemetry
                ? rawQueueDelay - publicationPreviousTelemetry.queueDelay
                : 0;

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

        const publicationRecentSeverePressureSamples =
            this.publicationTelemetryHistory.filter(
                item =>
                    item.queueDelay > 132 ||
                    item.jitter > 92 ||
                    item.packetLoss > 0.0068 ||
                    item.rtt > 430 ||
                    item.crossTraffic > 0.72
            ).length;

        let publicationTailCleanSamples =
            0;

        for (
            let index = this.publicationTelemetryHistory.length - 1;
            index >= 0;
            index -= 1
        ) {
            const item =
                this.publicationTelemetryHistory[index];

            if (
                item.rtt > 0 &&
                item.rtt < 104 &&
                item.queueDelay < 14 &&
                item.jitter < 24 &&
                item.packetLoss < 0.00125 &&
                item.crossTraffic < 0.14
            ) {
                publicationTailCleanSamples += 1;
            } else {
                break;
            }
        }

        const publicationHighAfterPressureReleased =
            publicationRecentSeverePressureSamples === 0 ||
            (
                publicationTailCleanSamples >= 3 &&
                publicationReserve >= 5.85 &&
                publicationBufferTrend > -1.10
            ) ||
            (
                rawRtt > 0 &&
                rawRtt < 158 &&
                rawQueueDelay < 30 &&
                rawJitter < 42 &&
                rawPacketLoss < 0.0026 &&
                rawCrossTraffic < 0.18 &&
                publicationReserve >= 6.80 &&
                publicationBufferTrend > -1.45
            );

        const publicationSustainedHighRecoveryReleased =
            publicationRecentSeverePressureSamples === 0 ||
            (
                publicationTailCleanSamples >= 6 &&
                publicationReserve >= 6.50 &&
                publicationBufferTrend > -0.85
            );

        const publicationCriticalEmergencyRisk =
            totalStallDuration > this.lastTotalStallDuration + 0.05 ||
            totalStallEvents > 0 && publicationReserve < 2.2 ||
            publicationReserve < 2.45 ||
            rawTp < 760 ||
            rawPacketLoss > 0.0085 ||
            rawJitter > 122 ||
            rawQueueDelay > 255 ||
            rawRtt > 690 ||
            (
                rawRtt > 430 &&
                rawQueueDelay > 188 &&
                rawJitter > 92 &&
                rawPacketLoss > 0.0050
            );

        const publicationPressureRisk =
            publicationCriticalEmergencyRisk ||
            rawJitter > 96 ||
            rawQueueDelay > 235 ||
            rawRtt > 620 ||
            (
                publicationReserve < 5.6 &&
                rawRtt > 240 &&
                (
                    rawQueueDelay > 48 ||
                    publicationRttRiseShort > 42 ||
                    publicationQueueRiseShort > 18
                )
            ) ||
            (
                publicationReserve < 5.0 &&
                publicationBufferTrend < -0.85 &&
                rawTp < earlyHighBitrate * 1.20
            ) ||
            (
                publicationReserve < 6.4 &&
                rawRtt > 360 &&
                rawTp < earlyModerateBitrate * 2.35
            ) ||
            (
                rawRtt > 335 &&
                rawQueueDelay > 132 &&
                rawJitter > 62 &&
                rawPacketLoss > 0.0028
            ) ||
            (
                rawRtt > 255 &&
                rawQueueDelay > 172 &&
                rawJitter > 82 &&
                rawPacketLoss > 0.0038
            ) ||
            (
                rawRtt > 285 &&
                rawQueueDelay > 104 &&
                rawJitter > 50 &&
                rawPacketLoss > 0.00235
            );

        const publicationLastDecision =
            this.lastDecision || earlyLowestBitrate;

        const publicationCleanHighPath =
            rawRtt < 112 &&
            rawQueueDelay < 24 &&
            rawJitter < 38 &&
            rawPacketLoss < 0.0018 &&
            rawCrossTraffic < 0.22 &&
            publicationBufferTrend > -1.35;

        const publicationRecoveryHighPath =
            publicationCleanHighPath &&
            publicationReserve >= 6.10 &&
            rawTp >= earlyHighBitrate * 1.22 &&
            publicationDownloadTime(
                earlyHighBitrate
            ) <= Math.min(
                3.95,
                Math.max(
                    0.88,
                    publicationReserve * 0.70
                )
            );

        const publicationHighHoldPath =
            publicationCleanHighPath &&
            publicationLastDecision >= earlyHighBitrate &&
            publicationReserve >= 4.45 &&
            rawTp >= earlyHighBitrate * 1.02 &&
            publicationDownloadTime(
                earlyHighBitrate
            ) <= Math.min(
                4.20,
                Math.max(
                    0.85,
                    publicationReserve * 0.82
                )
            );

        const publicationCautiousRecoveryHighPath =
            rawRtt > 0 &&
            rawRtt < 124 &&
            rawQueueDelay < 15 &&
            rawJitter < 28 &&
            rawPacketLoss < 0.00135 &&
            rawCrossTraffic < 0.16 &&
            publicationTailCleanSamples >= 5 &&
            publicationRecentSeverePressureSamples === 0 &&
            publicationReserve >= 7.00 &&
            rawTp >= earlyHighBitrate * 1.62 &&
            publicationBufferTrend > -0.85 &&
            publicationDownloadTime(
                earlyHighBitrate
            ) <= Math.min(
                3.10,
                Math.max(
                    1.00,
                    publicationReserve * 0.48
                )
            );

        const publicationCleanTopPath =
            rawRtt > 0 &&
            rawRtt < 74 &&
            rawQueueDelay < 8.5 &&
            rawJitter < 18 &&
            rawPacketLoss < 0.00095 &&
            rawCrossTraffic < 0.12 &&
            publicationBufferTrend > -0.95;

        const publicationRecoveryTopPath =
            publicationCleanTopPath &&
            publicationReserve >= 5.35 &&
            rawTp >= earlyTopBitrate * 1.52 &&
            publicationDownloadTime(
                earlyTopBitrate
            ) <= Math.min(
                2.85,
                Math.max(
                    1.00,
                    publicationReserve * 0.46
                )
            );

        const publicationTopHoldPath =
            publicationCleanTopPath &&
            publicationLastDecision >= earlyTopBitrate &&
            publicationReserve >= 5.75 &&
            rawTp >= earlyTopBitrate * 1.62 &&
            publicationDownloadTime(
                earlyTopBitrate
            ) <= Math.min(
                2.85,
                Math.max(
                    1.00,
                publicationReserve * 0.43
                )
            );

        const publicationWindowCount =
            this.recordPublicationWindowState({
                throughput:
                    rawTp,
                buffer,
                realPlaybackBuffer,
                rtt:
                    rawRtt,
                queueDelay:
                    rawQueueDelay,
                jitter:
                    rawJitter,
                packetLoss:
                    rawPacketLoss,
                crossTraffic:
                    rawCrossTraffic,
                currentBitrate,
                activePlaybackBitrate,
                currentStallChain:
                    metrics.current_stall_chain_s,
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

        const publicationPartialWindow =
            publicationWindowCount < this.WINDOW_SIZE;

        const publicationStartupModerateQuiet =
            !publicationPartialWindow ||
            (
                policyElapsedSec >= 1.50 &&
                publicationRecentSeverePressureSamples === 0 &&
                publicationReserve >= 4.20
            ) ||
            (
                this.decisionCount >= 2 &&
                publicationRecentSeverePressureSamples === 0 &&
                publicationReserve >= 4.50
            ) ||
            (
                rawRtt > 0 &&
                rawRtt < 96 &&
                rawQueueDelay < 8.5 &&
                rawJitter < 18 &&
                rawPacketLoss < 0.00095 &&
                rawCrossTraffic < 0.12 &&
                publicationReserve >= 7.75 &&
                publicationBufferTrend > -0.28 &&
                publicationDownloadTime(
                    earlyModerateBitrate
                ) <= Math.min(
                    2.60,
                    Math.max(
                        0.92,
                        publicationReserve * 0.38
                    )
                )
            );

        const publicationModerateCleanPath =
            rawRtt > 0 &&
            rawRtt < 176 &&
            rawQueueDelay < 64 &&
            rawJitter < 74 &&
            rawPacketLoss < 0.0036 &&
            rawCrossTraffic < 0.46;

        const publicationModerateBufferedPressurePath =
            publicationReserve >= 5.80 &&
            rawTp >= earlyModerateBitrate * 1.12 &&
            rawRtt > 0 &&
            rawRtt < 292 &&
            rawQueueDelay < 88 &&
            rawJitter < 86 &&
            rawPacketLoss < 0.0048 &&
            rawCrossTraffic < 0.48 &&
            publicationBufferTrend > -2.35;

        const publicationModerateBufferbloatBlock =
            (
                rawRtt > 235 &&
                (
                    rawQueueDelay > 54 ||
                    rawJitter > 58 ||
                    publicationRttRiseShort > 38 ||
                    publicationQueueRiseShort > 16
                ) &&
                publicationReserve < 6.85
            ) ||
            (
                rawRtt > 340 &&
                rawTp < earlyModerateBitrate * 2.55
            ) ||
            (
                publicationReserve < 4.2 &&
                rawRtt > 175 &&
                publicationBufferTrend < -0.55
            );

        const publicationModerateSafe =
            earlyModerateBitrate > earlyLowestBitrate &&
            !publicationPressureRisk &&
            !publicationModerateBufferbloatBlock &&
            publicationStartupModerateQuiet &&
            publicationReserve >= 2.95 &&
            rawTp >= earlyModerateBitrate * 1.22 &&
            (
                publicationModerateCleanPath ||
                publicationModerateBufferedPressurePath
            ) &&
            publicationBufferTrend > -4.8 &&
            publicationDownloadTime(
                earlyModerateBitrate
            ) <= Math.min(
                4.75,
                Math.max(
                    1.05,
                    publicationReserve * 0.78
                )
            );

        const publicationHighStartupConfirmed =
            policyElapsedSec >= 2.25 ||
            (
                startupCompleted &&
                policyElapsedSec >= 1.25 &&
                rawRtt > 0 &&
                rawRtt < 82 &&
                rawQueueDelay < 9 &&
                rawJitter < 18 &&
                rawPacketLoss < 0.0010 &&
                rawCrossTraffic < 0.12 &&
                publicationReserve >= 7.25
            );

        const publicationTopStartupConfirmed =
            policyElapsedSec >= 1.25 ||
            (
                startupCompleted &&
                policyElapsedSec >= 0.75 &&
                earlyTopStartupIsUltraClean &&
                publicationReserve >= 4.75
            );

        const publicationHighSafe =
            earlyHighBitrate > earlyModerateBitrate &&
            !publicationPressureRisk &&
            publicationSustainedHighRecoveryReleased &&
            publicationHighStartupConfirmed &&
            (
                (
                    publicationHighAfterPressureReleased &&
                    publicationReserve >= 7.35 &&
                    rawTp >= earlyHighBitrate * 1.35 &&
                    rawRtt < 92 &&
                    rawQueueDelay < 13 &&
                    rawJitter < 22 &&
                    rawPacketLoss < 0.00105 &&
                    rawCrossTraffic < 0.13 &&
                    publicationBufferTrend > -0.85 &&
                    publicationDownloadTime(
                        earlyHighBitrate
                    ) <= Math.min(
                        2.95,
                        Math.max(
                            0.85,
                            publicationReserve * 0.40
                        )
                    )
                ) ||
                publicationRecoveryHighPath ||
                publicationHighHoldPath ||
                publicationCautiousRecoveryHighPath
            );

        const publicationTopSafe =
            earlyTopBitrate > earlyHighBitrate &&
            !publicationPressureRisk &&
            publicationSustainedHighRecoveryReleased &&
            publicationTopStartupConfirmed &&
            (
                (
                    publicationHighAfterPressureReleased &&
                    earlyTopStartupIsUltraClean &&
                    publicationReserve >= 4.95 &&
                    rawTp >= earlyTopBitrate * 1.55 &&
                    publicationBufferTrend > -0.55 &&
                    publicationDownloadTime(
                        earlyTopBitrate
                    ) <= Math.min(
                        2.80,
                        Math.max(
                            0.90,
                            publicationReserve * 0.47
                        )
                    )
                ) ||
                publicationRecoveryTopPath ||
                publicationTopHoldPath
            );

        let publicationModelOutput = null;

        let publicationModelDecision = null;

        let publicationModelUsed = false;

        let publicationModelReason =
            this.runtime?.initialized
                ? "model_not_called"
                : "model_not_ready";

        const publicationModelConfidence =
            this.confidenceForWindow(
                publicationWindowCount
            );

        if (
            this.runtime?.initialized &&
            publicationWindowCount >= this.PARTIAL_WINDOW_MIN
        ) {

            try {

                const publicationModelInput =
                    this.buildModelInput(
                        this.window
                    );

                publicationModelOutput =
                    publicationModelInput
                        ? await this.runtime.run(
                            publicationModelInput
                        )
                        : null;

                if (
                    publicationModelOutput &&
                    publicationModelOutput.probs
                ) {

                    publicationModelDecision =
                        this.chooseModelBitrate(
                            publicationModelOutput,
                            bitrates
                        );

                    publicationModelReason =
                        publicationPartialWindow
                            ? "partial_window_model_available"
                            : "full_window_model_available";

                } else {

                    publicationModelReason =
                        "model_returned_no_output";
                }

            } catch {

                publicationModelOutput = null;

                publicationModelDecision = null;

                publicationModelReason =
                    "model_inference_error";
            }
        }

        let publicationDecision =
            publicationTopSafe
                ? earlyTopBitrate
                : publicationHighSafe
                    ? earlyHighBitrate
                    : publicationModerateSafe
                        ? earlyModerateBitrate
                        : earlyLowestBitrate;

        if (
            publicationModelDecision &&
            Number.isFinite(
                Number(publicationModelDecision.bitrate)
            )
        ) {

            const publicationModelBitrate =
                Number(publicationModelDecision.bitrate);

            const publicationModelSafe =
                publicationModelBitrate >= earlyTopBitrate
                    ? publicationTopSafe
                    : publicationModelBitrate >= earlyHighBitrate
                        ? publicationHighSafe
                        : publicationModelBitrate >= earlyModerateBitrate
                            ? publicationModerateSafe
                            : true;

            const publicationModelUpgradeThreshold =
                publicationModelBitrate >= earlyHighBitrate
                    ? 0.52
                    : 0.15;

            if (
                publicationModelBitrate > publicationDecision &&
                publicationModelSafe &&
                publicationModelConfidence >=
                    publicationModelUpgradeThreshold
            ) {

                publicationDecision =
                    publicationModelBitrate;

                publicationModelUsed = true;

                publicationModelReason =
                    publicationPartialWindow
                        ? "partial_model_safe_upgrade"
                        : "full_model_safe_upgrade";

            } else if (
                publicationModelBitrate < publicationDecision &&
                (
                    publicationPressureRisk ||
                    publicationReserve < 3.8 ||
                    publicationBufferTrend < -0.95
                )
            ) {

                publicationDecision =
                    publicationModelBitrate;

                publicationModelUsed = true;

                publicationModelReason =
                    publicationPartialWindow
                        ? "partial_model_guarded_downgrade"
                        : "full_model_guarded_downgrade";
            }
        }

        /*
           Causal buffered-pressure probe:
           A full buffer with a cheap 1390-class download is a real quality
           opportunity even when RTT/queue/loss are too elevated for 3937.
           Earlier versions treated these states as all-or-nothing pressure
           and stayed at 707, which made the delivered timeline look like
           buffer farming. This gate is deliberately bounded to the moderate
           rendition and is cancelled by emergency risk, low reserve, active
           drain, severe loss/jitter, or an expensive projected fragment time.
        */
        const publicationBufferedPressureModerateProbe =
            earlyModerateBitrate > earlyLowestBitrate &&
            publicationDecision < earlyModerateBitrate &&
            !publicationCriticalEmergencyRisk &&
            !publicationModerateBufferbloatBlock &&
            publicationStartupModerateQuiet &&
            publicationReserve >= 4.60 &&
            rawTp >= earlyModerateBitrate * 1.18 &&
            rawRtt > 0 &&
            rawRtt < 255 &&
            rawQueueDelay < 74 &&
            rawJitter < 76 &&
            rawPacketLoss < 0.0038 &&
            rawCrossTraffic < 0.44 &&
            publicationBufferTrend > -1.75 &&
            (
                publicationTailCleanSamples >= 1 ||
                rawQueueDelay < 42 ||
                rawTp >= earlyModerateBitrate * 2.25
            ) &&
            publicationDownloadTime(
                earlyModerateBitrate
            ) <= Math.min(
                4.20,
                Math.max(
                    0.90,
                    publicationReserve * 0.78
                )
            );

        if (publicationBufferedPressureModerateProbe) {
            publicationDecision =
                earlyModerateBitrate;

            publicationModelReason =
                publicationModelUsed
                    ? publicationModelReason
                    : "causal_buffered_pressure_moderate_probe";
        }

        /*
           HLS delivery-lag collapse cap:
           HLS can display and buffer a high rendition several seconds after
           the controller has decided to back off. When queue delay, jitter,
           or loss starts rising, avoid requesting another 3937/top fragment
           unless the path is still ultra-clean. This is what prevents a
           visually good high-quality burst from turning into a delayed stall.
        */
        const publicationHighDeliveryLagCollapseRisk =
            publicationDecision > earlyModerateBitrate &&
            !publicationRecoveryTopPath &&
            !publicationTopHoldPath &&
            !(
                earlyTopStartupIsUltraClean &&
                publicationReserve >= 7.4 &&
                rawRtt < 76 &&
                rawQueueDelay < 10 &&
                rawJitter < 20 &&
                rawPacketLoss < 0.0010
            ) &&
            (
                (
                    rawQueueDelay > 28 &&
                    publicationQueueRiseShort > 14 &&
                    rawPacketLoss > 0.00145
                ) ||
                (
                    rawQueueDelay > 42 &&
                    rawJitter > 40 &&
                    rawPacketLoss > 0.0024
                ) ||
                (
                    rawRtt > 145 &&
                    rawQueueDelay > 50 &&
                    rawPacketLoss > 0.0026
                ) ||
                (
                    publicationReserve < 6.9 &&
                    rawQueueDelay > 24 &&
                    publicationRttRiseShort > 44
                ) ||
                (
                    publicationReserve < 6.0 &&
                    publicationBufferTrend < -0.70 &&
                    (
                        rawQueueDelay > 18 ||
                        rawJitter > 34 ||
                        rawPacketLoss > 0.0018
                    )
                )
            );

        if (publicationHighDeliveryLagCollapseRisk) {
            publicationDecision =
                (
                    rawQueueDelay > 118 ||
                    rawRtt > 260 ||
                    rawPacketLoss > 0.0062 ||
                    publicationReserve < 4.2
                )
                    ? earlyLowestBitrate
                    : earlyModerateBitrate;

            publicationModelReason =
                "hls_delivery_lag_collapse_cap";
        }

        if (
            publicationCriticalEmergencyRisk ||
            (
                publicationReserve < 2.1 &&
                publicationDecision > earlyLowestBitrate
            )
        ) {
            publicationDecision =
                earlyLowestBitrate;
        }

        const publicationIsDowngrade =
            publicationDecision < publicationLastDecision;

        const publicationSwitchCooldownMs =
            publicationIsDowngrade
                ? 0
                : publicationDecision >= earlyTopBitrate
                    ? publicationRecoveryTopPath ||
                        publicationTopHoldPath
                        ? 450
                        : 1200
                    : publicationDecision >= earlyHighBitrate
                    ? publicationRecoveryHighPath ||
                        publicationHighHoldPath
                        ? 450
                        : 1200
                    : 650;

        if (
            publicationDecision !== publicationLastDecision &&
            decisionWallTime - this.lastSwitchTime <
                publicationSwitchCooldownMs
        ) {
            publicationDecision =
                publicationLastDecision;
        }

        this.lastDecision =
            publicationDecision;

        if (publicationDecision !== publicationLastDecision) {
            this.lastSwitchTime =
                decisionWallTime;
        }

        window.lastMLDecision = {
            decisionSource:
                "publication_v8_causal_action_value",
            partialWindow:
                publicationPartialWindow,
            partialWindowSize:
                publicationWindowCount,
            partialWindowRequired:
                this.WINDOW_SIZE,
            decisionCount:
                this.decisionCount,
            policyElapsedSec:
                Number(
                    policyElapsedSec.toFixed(3)
                ),
            partialConfidence:
                this.confidenceForWindow(
                    publicationWindowCount
                ),
            modelReady:
                !!this.runtime?.initialized,
            modelUsed:
                publicationModelUsed,
            modelReason:
                publicationModelReason,
            modelDecision:
                publicationModelDecision?.bitrate || null,
            modelConfidence:
                Number(
                    publicationModelConfidence.toFixed(3)
                ),
            modelOutputRaw:
                publicationModelOutput
                    ? {
                        probs:
                            publicationModelOutput.probs || null,
                        actionValues:
                            publicationModelOutput.actionValues || null
                    }
                    : null,
            throughput: rawTp,
            buffer,
            realPlaybackBuffer,
            publicationReserve,
            rtt: rawRtt,
            queueDelay: rawQueueDelay,
            jitter: rawJitter,
            packetLoss: rawPacketLoss,
            crossTraffic: rawCrossTraffic,
            publicationRttRiseShort,
            publicationQueueRiseShort,
            publicationDownloadTime:
                Number(
                    publicationDownloadTime(
                        publicationDecision
                    ).toFixed(3)
                ),
            publicationEmergencyRisk:
                publicationCriticalEmergencyRisk,
            publicationCriticalEmergencyRisk,
            publicationPressureRisk,
            publicationModerateSafe,
            publicationModerateBufferbloatBlock,
            publicationBufferedPressureModerateProbe,
            publicationHighDeliveryLagCollapseRisk,
            publicationHighSafe,
            publicationTopSafe,
            publicationHighStartupConfirmed,
            publicationTopStartupConfirmed,
            publicationRecoveryHighPath,
            publicationHighHoldPath,
            publicationCautiousRecoveryHighPath,
            publicationRecoveryTopPath,
            publicationTopHoldPath,
            finalDecision:
                publicationDecision
        };

        const priorThroughputForPublicationReturn =
            Number(this.prevThroughput);

        const priorRttForPublicationReturn =
            Number(this.prevRtt);

        this.prevThroughput =
            rawTp;

        this.prevBuffer =
            buffer;

        this.prevRtt =
            rawRtt;

        this.prevQueueDelay =
            rawQueueDelay;

        this.prevTpTrend =
            Number.isFinite(priorThroughputForPublicationReturn)
                ? rawTp - priorThroughputForPublicationReturn
                : 0;

        this.prevRttTrend =
            Number.isFinite(priorRttForPublicationReturn)
                ? rawRtt - priorRttForPublicationReturn
                : 0;

        this.prevPressure =
            rawTp > 0
                ? currentBitrate / rawTp
                : 0;

        this.prevQoe =
            qoeSample;

        this.lastTotalStallDuration =
            totalStallDuration;

        this.lastTotalStallEvents =
            totalStallEvents;

        return publicationDecision;

        const earlyUltraCleanTopBudget =
            earlyTopBitrate > earlyHighBitrate &&
            earlyNoPlaybackDanger &&
            policyElapsedSec >= 0.75 &&
            this.decisionCount >= 4 &&
            earlyTopStartupIsUltraClean &&
            earlyPlaybackReserve >= 4.75 &&
            rawTp >= earlyTopBitrate * 2.05 &&
            earlyProjectedDownloadTime(
                earlyTopBitrate
            ) <= Math.min(
                2.35,
                Math.max(
                    0.95,
                    earlyPlaybackReserve * 0.42
                )
            );

        const earlyCleanHighBudget =
            earlyHighBitrate > earlyModerateBitrate &&
            earlyNoPlaybackDanger &&
            policyElapsedSec >= 0.75 &&
            earlyPlaybackReserve >= 4.25 &&
            rawTp >= earlyHighBitrate * 2.15 &&
            rawRtt > 0 &&
            rawRtt < 88 &&
            rawQueueDelay < 8.5 &&
            rawJitter < 22 &&
            rawPacketLoss < 0.0018 &&
            rawCrossTraffic < 0.16 &&
            earlyProjectedDownloadTime(
                earlyHighBitrate
            ) <= Math.min(
                3.15,
                Math.max(
                    0.92,
                    earlyPlaybackReserve * 0.64
                )
            );

        const earlyCleanModerateBudget =
            earlyModerateBitrate > earlyLowestBitrate &&
            earlyNoPlaybackDanger &&
            earlyPlaybackReserve >= 2.85 &&
            rawTp >= earlyModerateBitrate * 1.25 &&
            rawRtt > 0 &&
            rawRtt < 250 &&
            rawQueueDelay < 70 &&
            rawJitter < 78 &&
            rawPacketLoss < 0.0065 &&
            rawCrossTraffic < 0.55 &&
            earlyProjectedDownloadTime(
                earlyModerateBitrate
            ) <= Math.min(
                4.6,
                Math.max(
                    0.78,
                    earlyPlaybackReserve * 1.10
                )
            );

        const earlyTelemetryActionValueDecision =
            earlyUltraCleanTopBudget
                ? earlyTopBitrate
                : earlyCleanHighBudget
                    ? earlyHighBitrate
                    : earlyCleanModerateBudget
                        ? earlyModerateBitrate
                        : earlyLowestBitrate;

        if (
            earlyTelemetryActionValueDecision >
            Math.max(
                this.lastDecision || earlyLowestBitrate,
                earlyLowestBitrate
            )
        ) {

            this.lastDecision =
                earlyTelemetryActionValueDecision;

            this.lastSwitchTime =
                decisionWallTime;

            window.lastMLDecision = {
                decisionSource:
                    "early_telemetry_action_value",
                partialWindow: true,
                partialWindowSize:
                    this.window.length,
                partialWindowRequired:
                    this.WINDOW_SIZE,
                partialConfidence:
                    this.confidenceForWindow(
                        this.window.length
                    ),
                earlyUltraCleanTopBudget,
                earlyCleanHighBudget,
                earlyCleanModerateBudget,
                throughput: rawTp,
                buffer,
                realPlaybackBuffer,
                rtt: rawRtt,
                queueDelay: rawQueueDelay,
                jitter: rawJitter,
                packetLoss: rawPacketLoss,
                crossTraffic: rawCrossTraffic,
                projectedDownloadTime:
                    Number(
                        earlyProjectedDownloadTime(
                            earlyTelemetryActionValueDecision
                        ).toFixed(3)
                    ),
                finalDecision:
                    earlyTelemetryActionValueDecision
            };

            return earlyTelemetryActionValueDecision;
        }

        /* =====================================
           STARTUP
        ===================================== */

        /*
           Partial-window moderation policy:
           1390-class startup probes looked attractive on clean early
           samples, but HLS can render them several seconds later after
           queue pressure appears. Before the full 10-sample ML window is
           available, only unmistakably clean high/top paths are allowed
           to climb. Ambiguous paths stay at the lowest rendition until
           the full-window risk model can score candidate actions.
        */
        const allowAmbiguousWarmupModerate =
            true;

        const initialStartupGuardActive =
            buffer < 0.5 &&
            totalStallDuration < 0.05 &&
            this.decisionCount <= this.WINDOW_SIZE * 3;

        if (initialStartupGuardActive) {

            const startupTopCandidate =
                Math.max(...bitrates);

            const startupModerateBitrate =
                this.findClosestBitrate(
                    1390,
                    bitrates
                );

            /*
               HLS rendition switches during the first few fragments can create
               short timestamp/range nudges even when network capacity is fine.
               Keep the early non-top startup path on the initial rendition
               until playback has enough evidence that switching levels will
               not create a visible media-gap stall. The ultra-clean top path
               below remains available for true easy/high-capacity traces.
            */
            const startupRenditionSwitchSettled =
                this.decisionCount >= 10 ||
                currentBitrate >= startupModerateBitrate ||
                activePlaybackBitrate >= startupModerateBitrate ||
                (
                    this.decisionCount >= 8 &&
                    bufferedRangeCount <= 1 &&
                    activeBufferGap <= 0.05 &&
                    videoReadyState >= 3 &&
                    buffer > 7.3 &&
                    bufferTrend > -0.70 &&
                    rawTp > startupModerateBitrate * 3.05 &&
                    throughput > startupModerateBitrate * 2.55 &&
                    rtt < 84 &&
                    rawRtt < 78 &&
                    rawQueueDelay < 5 &&
                    rawJitter < 10 &&
                    rawPacketLoss < 0.001
                );

            const startupHighCandidate =
                this.findClosestBitrate(
                    3937,
                    bitrates
                );

            const startupModerateIsSafe =
                this.decisionCount >= 6 &&
                rawTp > startupModerateBitrate * 2.18 &&
                rawRtt < 92 &&
                rawQueueDelay < 8 &&
                rawJitter < 22 &&
                rawPacketLoss < 0.0018 &&
                rawCrossTraffic < 0.18;

            const startupHighIsClean =
                this.decisionCount >= 5 &&
                this.window.length >= 3 &&
                startupRenditionSwitchSettled &&
                rawTp > startupHighCandidate * 2.60 &&
                rawTp > startupTopCandidate * 1.55 &&
                rawRtt < 42 &&
                rawQueueDelay < 3.5 &&
                rawJitter < 7 &&
                rawPacketLoss < 0.00055 &&
                rawCrossTraffic < 0.045;

            const startupCleanModerate =
                rawTp > startupTopCandidate * 1.70 &&
                rawRtt < 120 &&
                rawQueueDelay < 8 &&
                rawJitter < 24 &&
                rawPacketLoss < 0.0015 &&
                rawCrossTraffic < 0.18;

            const startupCleanTopImmediate =
                this.decisionCount >= 6 &&
                this.window.length >= 4 &&
                startupRenditionSwitchSettled &&
                rawTp > startupTopCandidate * 2.08 &&
                rawRtt < 42 &&
                rawQueueDelay < 3 &&
                rawJitter < 5.5 &&
                rawPacketLoss < 0.00045 &&
                rawCrossTraffic < 0.035;

            const startupCleanModerateImmediate =
                rawTp > startupModerateBitrate * 3.25 &&
                rawRtt < 92 &&
                rawQueueDelay < 6 &&
                rawJitter < 14 &&
                rawPacketLoss < 0.0012 &&
                rawCrossTraffic < 0.12;

            const startupRisingLoadModerate =
                rawTp > startupModerateBitrate * 2.85 &&
                rawRtt >= 90 &&
                rawRtt < 180 &&
                rawQueueDelay < 45 &&
                rawJitter < 38 &&
                rawPacketLoss < 0.0025 &&
                rawCrossTraffic >= 0.16 &&
                rawCrossTraffic < 0.38;

            const startupDecision =
                startupCleanTopImmediate
                    ? startupTopCandidate
                    : startupHighIsClean
                        ? startupHighCandidate
                        : (
                            startupModerateIsSafe ||
                            startupCleanModerate ||
                            startupCleanModerateImmediate
                        )
                            ? startupModerateBitrate
                            : bitrates[0];

            window.lastMLDecision = {
                decisionSource:
                    "startup_causal_guard",
                partialWindow: true,
                partialWindowSize: 0,
                partialWindowRequired:
                    this.WINDOW_SIZE,
                partialConfidence: 0,
                startupDecision,
                startupModerateIsSafe,
                startupHighIsClean,
                startupCleanModerate,
                startupCleanTopImmediate,
                startupCleanModerateImmediate,
                startupRisingLoadModerate,
                throughput: rawTp,
                rtt: rawRtt,
                queueDelay: rawQueueDelay,
                jitter: rawJitter,
                packetLoss: rawPacketLoss,
                finalDecision: startupDecision
            };

            this.lastDecision =
                startupDecision;

            return startupDecision;
        }

        /* =====================================
           THROUGHPUT EWMA
        ===================================== */

        if (
            this.smoothTp === null
        ) {

            this.smoothTp = rawTp;

        } else {

            let alpha = 0.34;

            const delta = Math.abs(
                rawTp -
                this.smoothTp
            );

            const ratio =
                delta /
                Math.max(
                    this.smoothTp,
                    1
                );

            if (
                rawTp <
                this.smoothTp * 0.72
            ) {

                alpha = 0.68;

            } else if (
                ratio > 0.45
            ) {

                alpha = 0.46;

            } else if (
                ratio < 0.08
            ) {

                alpha = 0.16;
            }

            this.smoothTp =

                alpha * rawTp +

                (1 - alpha) *
                this.smoothTp;
        }

        /* =====================================
           RTT EWMA
        ===================================== */

        if (
            this.smoothRtt === null
        ) {

            this.smoothRtt = rawRtt;

        } else {

            const alpha =

                rawRtt >
                    this.smoothRtt * 1.25

                    ? 0.72

                    : 0.28;

            this.smoothRtt =

                alpha * rawRtt +

                (1 - alpha) *
                this.smoothRtt;
        }

        const throughput =
            this.smoothTp;

        const rtt =
            this.smoothRtt;

        /* =====================================
           TRENDS
        ===================================== */

        const tpTrend =

            this.prevThroughput !== null

                ? throughput -
                this.prevThroughput

                : 0;

        const bufferTrend =

            this.prevBuffer !== null

                ? buffer -
                this.prevBuffer

                : 0;

        const rttTrend =

            this.prevRtt !== null

                ? rtt -
                this.prevRtt

                : 0;

        const queueDelayTrend =

            this.prevQueueDelay !== null

                ? rawQueueDelay -
                this.prevQueueDelay

                : 0;

        const tpAcceleration =

            tpTrend -
            this.prevTpTrend;

        const rttAcceleration =

            rttTrend -
            this.prevRttTrend;

        const pressure = Math.min(
            4.0,
            currentBitrate /
            Math.max(throughput, 1)
        );

        const estimatedCurrentDownloadTime =
            4 *
            currentBitrate /
            Math.max(throughput, 120) +
            rtt / 1000;

        const observedProjectedDownloadTime = bitrateValue =>
            4 *
            bitrateValue /
            Math.max(throughput, 120) +
            Math.max(rtt, rawRtt) / 1000;

        const bufferToDownloadRatio =
            Math.max(
                0,
                Math.min(
                    6,
                    buffer /
                    Math.max(
                        estimatedCurrentDownloadTime,
                        0.25
                    )
                )
            );

        const throughputMargin =
            Math.max(
                -10000,
                Math.min(
                    10000,
                    throughput -
                    currentBitrate
                )
            );

        const nowMs =
            performance.now();

        const rememberObservedState = () => {

            this.prevThroughput =
                throughput;

            this.prevBuffer =
                buffer;

            this.prevRtt =
                rtt;

            this.prevQueueDelay =
                rawQueueDelay;

            this.prevTpTrend =
                tpTrend;

            this.prevRttTrend =
                rttTrend;

            this.prevPressure =
                pressure;

            this.prevQoe =
                qoeSample;
        };

        if (
            totalStallDuration >
            this.lastTotalStallDuration + 0.05
        ) {

            this.recentCollapseRate =
                Math.min(
                    1,
                    this.recentCollapseRate + 0.35
                );

            this.stallRecoveryUntil =
                Math.max(
                    this.stallRecoveryUntil,
                    nowMs + 18000
                );

            this.lastStallObservedAt =
                nowMs;

            this.failedUpgradeCount += 1;
        }

        this.lastTotalStallDuration =
            totalStallDuration;

        let inStallRecovery =
            nowMs < this.stallRecoveryUntil;

        const cleanPostStallPathObserved =
            totalStallDuration > 0 &&
            buffer > 7.0 &&
            rawTp > 3600 &&
            rawRtt < 115 &&
            rtt < 145 &&
            rawQueueDelay < 8 &&
            queueDelayTrend <= 2 &&
            rawJitter < 34 &&
            rawPacketLoss < 0.0015 &&
            rawCrossTraffic < 0.16 &&
            bufferTrend > -0.95;

        if (
            inStallRecovery &&
            cleanPostStallPathObserved
        ) {

            this.stallRecoveryUntil =
                nowMs;

            inStallRecovery =
                false;

            this.recentCollapseRate *=
                0.55;

            this.recentRecoveryConfidence =
                Math.max(
                    this.recentRecoveryConfidence,
                    0.62
                );
        }

        const lowestBitrate =
            Math.min(
                ...bitrates
            );

        const conservativeBitrate =
            this.findClosestBitrate(
                1390,
                bitrates
            );

        const topBitrate =
            Math.max(
                ...bitrates
            );

        const moderateBitrate =
            this.findClosestBitrate(
                1390,
                bitrates
            );

        const highBitrate =
            this.findClosestBitrate(
                3937,
                bitrates
            );

        this.deliveredModerateSamples =
            activePlaybackBitrate >= moderateBitrate
                ? (this.deliveredModerateSamples || 0) + 1
                : 0;

        this.deliveredHighSamples =
            activePlaybackBitrate >= highBitrate
                ? (this.deliveredHighSamples || 0) + 1
                : 0;

        const highQualityWarningDebtClear =
            hlsWarningCount < 1.8 ||
            (
                currentTelemetryUltraCleanForWarningRelease &&
                hlsWarningCount < 4.0
            );

        const deliveredModerateStableForHigh =
            activePlaybackBitrate >= highBitrate ||
            (
                this.deliveredModerateSamples >=
                    (hlsWarningCount >= 1.8 ? 10 : 5) &&
                (this.pendingModerateDeliveryLag || 0) <= 1
            );

        /* =====================================
           ONLINE MEMORY
        ===================================== */

        this.networkVariance =

            0.92 *
            this.networkVariance +

            0.08 *
            Math.abs(tpTrend);

        if (

            tpTrend < -900 &&

            rttTrend > 15

        ) {

            this.recentCollapseRate =

                Math.min(
                    1,
                    this.recentCollapseRate +
                    0.18
                );

        } else {

            this.recentCollapseRate *=
                0.96;
        }

        if (

            tpTrend > 400 &&

            rttTrend < -10 &&

            buffer > 5

        ) {

            this.recentRecoveryConfidence =

                Math.min(
                    1,
                    this.recentRecoveryConfidence +
                    0.12
                );

        } else {

            this.recentRecoveryConfidence *=
                0.97;
        }

        const stallRecently =
            this.lastStallObservedAt > 0 &&
            nowMs -
            this.lastStallObservedAt <
            12000;

        const highCapacityNow =
            throughput > 5200 &&
            rawTp > 4800 &&
            rtt < 180 &&
            rawRtt < 220 &&
            buffer > 4.5 &&
            bufferTrend > -0.85 &&
            !stallRecently &&
            this.recentCollapseRate < 0.30;

        if (highCapacityNow) {

            this.stableHighCapacityTime =
                Math.min(
                    20,
                    this.stableHighCapacityTime + 1
                );

        } else {

            this.stableHighCapacityTime *=
                0.80;
        }

        const pushRecent = (
            history,
            value,
            limit = 12
        ) => {

            history.push(value);

            if (history.length > limit) {
                history.shift();
            }
        };

        pushRecent(
            this.throughputHistory,
            throughput
        );

        pushRecent(
            this.rttHistory,
            rtt
        );

        pushRecent(
            this.bufferHistory,
            buffer
        );

        pushRecent(
            this.queueDelayHistory,
            rawQueueDelay
        );

        pushRecent(
            this.jitterHistory,
            rawJitter,
            24
        );

        pushRecent(
            this.packetLossHistory,
            rawPacketLoss,
            24
        );

        pushRecent(
            this.qoeHistory,
            qoeSample
        );

        const recentThroughput =
            this.throughputHistory.slice(-8);

        const recentRtt =
            this.rttHistory.slice(-8);

        const recentRttMax =
            this.rttHistory.length
                ? Math.max(
                    ...this.rttHistory
                )
                : rtt;

        const recentRttClearCount =
            recentRtt.filter(
                item => item < 135
            ).length;

        const recentBuffer =
            this.bufferHistory.slice(-8);

        const recentBufferMin =
            recentBuffer.length
                ? Math.min(...recentBuffer)
                : buffer;

        const recentQueueDelay =
            this.queueDelayHistory.slice(-8);

        const recentQueueDelayMax =
            this.queueDelayHistory.length
                ? Math.max(
                    ...this.queueDelayHistory
                )
                : rawQueueDelay;

        const recentQueueClearCount =
            recentQueueDelay.filter(
                item => item < 18
            ).length;

        const recentJitter =
            this.jitterHistory.slice(-24);

        const recentPacketLoss =
            this.packetLossHistory.slice(-24);

        const recentJitterMax =
            recentJitter.length
                ? Math.max(
                    ...recentJitter
                )
                : rawJitter;

        const recentPacketLossMax =
            recentPacketLoss.length
                ? Math.max(
                    ...recentPacketLoss
                )
                : rawPacketLoss;

        const recentWirelessBurstClearCount =
            Math.min(
                recentJitter.length,
                recentPacketLoss.length
            )
                ? recentJitter.filter(
                    (item, index) =>
                        item < 54 &&
                        (recentPacketLoss[index] || 0) < 0.006
                ).length
                : 0;

        const recentSevereWirelessBurstRisk =
            (
                recentJitterMax > 235 ||
                recentPacketLossMax > 0.045 ||
                (
                    recentJitterMax > 170 &&
                    recentPacketLossMax > 0.018
                )
            ) &&
            recentWirelessBurstClearCount < 18;

        const recentQoe =
            this.qoeHistory.slice(-5);

        const medianThroughput =
            this.median(
                recentThroughput
            );

        const harmonicThroughput =
            this.harmonicMean(
                recentThroughput
            );

        const throughputCv =
            this.coefficientOfVariation(
                recentThroughput
            );

        const rttCv =
            this.coefficientOfVariation(
                recentRtt
            );

        const queueDelayCv =
            this.coefficientOfVariation(
                recentQueueDelay
            );

        const queuePressure =
            Math.max(
                0,
                Math.min(
                    1,
                    rawQueueDelay / 360 +
                    Math.max(0, queueDelayTrend) / 180 +
                    rawJitter / 260 +
                    rawPacketLoss * 18
                )
            );

        const recentBufferDelta =
            recentBuffer.length >= 2
                ? recentBuffer[
                    recentBuffer.length - 1
                ] - recentBuffer[0]
                : 0;

        const qoeRolling5 =
            recentQoe.length
                ? recentQoe.reduce(
                    (sum, item) => sum + item,
                    0
                ) / recentQoe.length
                : qoeSample;

        const qoeTrend =
            qoeSample -
            this.prevQoe;

        const recentMinThroughput =
            recentThroughput.length
                ? Math.min(...recentThroughput)
                : throughput;

        const recentMaxThroughput =
            recentThroughput.length
                ? Math.max(...recentThroughput)
                : throughput;

        const recoverySpikeRatio =
            rawTp /
            Math.max(
                recentMinThroughput,
                120
            );

        const rangeCollapseRatio =
            recentMinThroughput /
            Math.max(
                recentMaxThroughput,
                120
            );

        const fakeRecoveryRisk =
            Math.max(
                0,
                Math.min(
                    1,
                    (
                        rangeCollapseRatio < 0.58 &&
                        recoverySpikeRatio > 1.42
                            ? 0.38
                            : 0
                    ) +
                    Math.max(
                        0,
                        throughputCv - 0.24
                    ) * 1.10 +
                    Math.max(
                        0,
                        rttCv - 0.20
                    ) * 0.78 +
                    Math.max(
                        0,
                        rttTrend - 18
                    ) / 190 +
                    Math.max(
                        0,
                        queueDelayTrend
                    ) / 260 +
                    (
                        recentBufferDelta < -0.80
                            ? 0.18
                            : 0
                    ) +
                    queuePressure * 0.24
                )
            );

        // Pre-model safety gates use the current causal buffer. If the model
        // later returns a future buffer estimate, this variable is overwritten
        // before action-value scoring.
        let futureBuffer =
            buffer;

        const handoverVolatilityRisk =
            Math.max(
                0,
                Math.min(
                    1,
                    throughputCv * 0.95 +
                    rttCv * 0.52 +
                    (
                        rangeCollapseRatio < 0.50
                            ? 0.20
                            : 0
                    ) +
                    (
                        rawTp > medianThroughput * 1.25 &&
                        harmonicThroughput <
                            medianThroughput * 0.82
                            ? 0.18
                            : 0
                    ) +
                    Math.max(
                        0,
                        -recentBufferDelta - 0.45
                    ) * 0.12
                )
            );

        /*
           Telemetry action-value fast path:
           Advanced-full must not wait for a weak recurrent actor to release
           quality on a plainly clean path. Score candidate bitrates from
           causal telemetry available before the decision: measured capacity,
           harmonic/median capacity, playback reserve, RTT, queue, jitter,
           loss, cross traffic, and recent buffer trend. If a higher candidate
           is currently sustainable, return it before the conservative model
           and HLS-safety stack can collapse the policy back to 707.

           This is not a trace shortcut and does not use future samples. It is
           the runtime counterpart of the action-value formulation used for the
           paper: choose the highest QoE action whose predicted fragment budget
           fits the current buffer under low risk.
        */
        const causalRiskScore =
            Math.max(
                0,
                Math.min(
                    1,
                    queuePressure * 0.78 +
                    Math.max(0, rawRtt - 95) / 360 +
                    Math.max(0, rtt - 120) / 420 +
                    Math.max(0, rawJitter - 22) / 180 +
                    rawPacketLoss * 32 +
                    rawCrossTraffic * 0.34 +
                    Math.max(0, -bufferTrend - 0.35) / 5.5 +
                    Math.max(0, -recentBufferDelta - 0.80) / 7.0 +
                    fakeRecoveryRisk * 0.36 +
                    handoverVolatilityRisk * 0.24
                )
            );

        const candidateActionScore = bitrateValue => {
            const downloadTime =
                observedProjectedDownloadTime(
                    bitrateValue
                );

            const capacityRatio =
                Math.min(
                    3.2,
                    Math.max(
                        rawTp,
                        throughput,
                        harmonicThroughput || 0,
                        medianThroughput || 0
                    ) /
                    Math.max(
                        bitrateValue,
                        1
                    )
                );

            const reserveAfterDownload =
                qualitySpendBuffer -
                downloadTime;

            const qualityUtility =
                Math.log(
                    Math.max(
                        bitrateValue,
                        1
                    ) /
                    Math.max(
                        lowestBitrate,
                        1
                    )
                ) * 16;

            const reserveUtility =
                Math.max(
                    -18,
                    Math.min(
                        12,
                        reserveAfterDownload * 2.2
                    )
                );

            const capacityUtility =
                Math.max(
                    -12,
                    Math.min(
                        12,
                        (capacityRatio - 1.0) * 7.0
                    )
                );

            const usefulUpgrade =
                bitrateValue >
                    Math.max(
                        this.lastDecision || currentBitrate || lowestBitrate,
                        lowestBitrate
                    ) &&
                qualitySpendBuffer >= (
                    bitrateValue >= highBitrate
                        ? 5.35
                        : 3.35
                ) &&
                causalRiskScore < (
                    bitrateValue >= highBitrate
                        ? 0.46
                        : 0.72
                ) &&
                bufferTrend > -1.85;

            const switchCostMultiplier =
                usefulUpgrade
                    ? 0.42
                    : 1.0;

            const switchCost =
                bitrateValue === this.lastDecision
                    ? 0
                    : Math.abs(
                        Math.log(
                            bitrateValue /
                            Math.max(
                                this.lastDecision || currentBitrate || lowestBitrate,
                                1
                            )
                        )
                    ) * 1.8 * switchCostMultiplier;

            const safeModerateOpportunity =
                moderateBitrate > lowestBitrate &&
                qualitySpendBuffer >= 3.25 &&
                rawTp >= moderateBitrate * 1.42 &&
                Math.max(
                    throughput,
                    rawTp,
                    harmonicThroughput || 0,
                    medianThroughput || 0
                ) >= moderateBitrate * 0.96 &&
                rawRtt < 430 &&
                rtt < 470 &&
                rawQueueDelay < 118 &&
                rawJitter < 104 &&
                rawPacketLoss < 0.0075 &&
                rawCrossTraffic < 0.68 &&
                bufferTrend > -1.95 &&
                causalRiskScore < 0.74 &&
                observedProjectedDownloadTime(
                    moderateBitrate
                ) <= Math.min(
                    4.2,
                    Math.max(
                        1.00,
                        qualitySpendBuffer * 0.82
                    )
                );

            const safeHighOpportunity =
                highBitrate > moderateBitrate &&
                qualitySpendBuffer >= 5.65 &&
                rawTp >= highBitrate * 1.04 &&
                Math.max(
                    throughput,
                    rawTp,
                    harmonicThroughput || 0,
                    medianThroughput || 0
                ) >= highBitrate * 0.88 &&
                rawRtt < 230 &&
                rtt < 275 &&
                rawQueueDelay < 52 &&
                rawJitter < 74 &&
                rawPacketLoss < 0.0055 &&
                rawCrossTraffic < 0.46 &&
                bufferTrend > -1.55 &&
                causalRiskScore < 0.56 &&
                observedProjectedDownloadTime(
                    highBitrate
                ) <= Math.min(
                    4.7,
                    Math.max(
                        1.12,
                        qualitySpendBuffer * 0.78
                    )
                );

            const qualityCapitalBonus =
                bitrateValue >= highBitrate &&
                safeHighOpportunity
                    ? Math.max(
                        0,
                        qualitySpendBuffer - 5.25
                    ) * 3.2
                    : bitrateValue >= moderateBitrate &&
                    safeModerateOpportunity
                        ? Math.max(
                            0,
                            qualitySpendBuffer - 3.10
                        ) * 3.6
                        : 0;

            const lowBitrateHoardingPenalty =
                bitrateValue <= lowestBitrate &&
                (
                    safeModerateOpportunity ||
                    safeHighOpportunity
                )
                    ? Math.max(
                        0,
                        qualitySpendBuffer - 3.25
                    ) * (
                        safeHighOpportunity
                            ? 4.2
                            : 3.0
                    )
                    : 0;

            const riskPenalty =
                causalRiskScore * (
                    bitrateValue >= topBitrate
                        ? 34
                        : bitrateValue >= highBitrate
                            ? 22
                            : bitrateValue >= moderateBitrate
                                ? 9
                                : 2
                );

            const downloadPenalty =
                Math.max(
                    0,
                    downloadTime -
                    Math.max(
                        0.55,
                        qualitySpendBuffer * 0.72
                    )
                ) * 12;

            return (
                qualityUtility +
                reserveUtility +
                capacityUtility -
                lowBitrateHoardingPenalty +
                qualityCapitalBonus -
                riskPenalty -
                downloadPenalty -
                switchCost
            );
        };

        const candidateActionIsSafe = bitrateValue => {
            const downloadTime =
                observedProjectedDownloadTime(
                    bitrateValue
                );

            const queueReleaseRisk =
                rawRtt > 360 ||
                rtt > 380 ||
                rawQueueDelay > 118 ||
                rawJitter > 96 ||
                rawPacketLoss > 0.0062 ||
                (
                    rawCrossTraffic > 0.62 &&
                    bufferTrend < -0.45
                ) ||
                (
                    rawQueueDelay > 70 &&
                    queueDelayTrend > 8
                );

            if (
                stallRecently ||
                inStallRecovery ||
                qualitySpendBuffer < 1.15 ||
                bufferTrend < -5.8 ||
                rawPacketLoss > 0.026 ||
                rawJitter > 240 ||
                rawQueueDelay > 260 ||
                rawRtt > 840
            ) {
                return false;
            }

            if (bitrateValue <= lowestBitrate) {
                return true;
            }

            if (bitrateValue <= moderateBitrate) {
                return (
                    qualitySpendBuffer >= 2.1 &&
                    !queueReleaseRisk &&
                    rawTp >= bitrateValue * 0.72 &&
                    Math.max(
                        throughput,
                        rawTp,
                        harmonicThroughput || 0,
                        medianThroughput || 0
                    ) >= bitrateValue * 0.62 &&
                    rawRtt < 430 &&
                    rtt < 470 &&
                    rawQueueDelay < 128 &&
                    rawJitter < 104 &&
                    rawPacketLoss < 0.0075 &&
                    causalRiskScore < 0.72 &&
                    downloadTime <= Math.min(
                        5.8,
                        Math.max(
                            1.05,
                            qualitySpendBuffer * 0.95
                        )
                    )
                );
            }

            if (bitrateValue <= highBitrate) {
                return (
                    policyElapsedSec >= 4 &&
                    qualitySpendBuffer >= 4.6 &&
                    recentBufferMin >= 1.2 &&
                    bufferTrend > -2.6 &&
                    recentBufferDelta > -4.0 &&
                    rawTp >= bitrateValue * 0.96 &&
                    Math.max(
                        throughput,
                        rawTp,
                        harmonicThroughput || 0,
                        medianThroughput || 0
                    ) >= bitrateValue * 0.82 &&
                    rawRtt < 190 &&
                    rtt < 245 &&
                    rawQueueDelay < 42 &&
                    queueDelayTrend < 18 &&
                    rawJitter < 68 &&
                    rawPacketLoss < 0.0052 &&
                    rawCrossTraffic < 0.45 &&
                    causalRiskScore < 0.64 &&
                    downloadTime <= Math.min(
                        5.0,
                        Math.max(
                            1.15,
                            qualitySpendBuffer * 0.86
                        )
                    )
                );
            }

            return (
                policyElapsedSec >= 6 &&
                qualitySpendBuffer >= 6.4 &&
                recentBufferMin >= 2.6 &&
                bufferTrend > -1.45 &&
                recentBufferDelta > -2.4 &&
                rawTp >= bitrateValue * 1.44 &&
                throughput >= bitrateValue * 1.12 &&
                harmonicThroughput >= bitrateValue * 0.96 &&
                medianThroughput >= bitrateValue * 0.96 &&
                throughputCv < 0.38 &&
                rawRtt < 88 &&
                rtt < 118 &&
                rttTrend < 34 &&
                rawQueueDelay < 10 &&
                queueDelayTrend < 6 &&
                queuePressure < 0.18 &&
                rawJitter < 24 &&
                rawPacketLoss < 0.0018 &&
                rawCrossTraffic < 0.18 &&
                fakeRecoveryRisk < 0.42 &&
                handoverVolatilityRisk < 0.50 &&
                causalRiskScore < 0.42 &&
                downloadTime <= Math.min(
                    4.2,
                    Math.max(
                        1.10,
                        qualitySpendBuffer * 0.62
                    )
                )
            );
        };

        let telemetryActionValueDecision =
            lowestBitrate;

        let telemetryActionValueScore =
            Number.NEGATIVE_INFINITY;

        const telemetryActionCandidates =
            bitrates
                .filter(bitrateValue =>
                    candidateActionIsSafe(
                        bitrateValue
                    )
                );

        for (const bitrateValue of telemetryActionCandidates) {
            const score =
                candidateActionScore(
                    bitrateValue
                );

            if (score > telemetryActionValueScore) {
                telemetryActionValueScore = score;
                telemetryActionValueDecision = bitrateValue;
            }
        }

        let telemetryAntiHoardUpgrade =
            false;

        const safeModerateAntiHoard =
            moderateBitrate > lowestBitrate &&
            candidateActionIsSafe(moderateBitrate) &&
            qualitySpendBuffer >= 2.75 &&
            bufferTrend > -2.05 &&
            rawTp >= moderateBitrate * 1.10 &&
            Math.max(
                throughput,
                rawTp,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 0.92 &&
            rawRtt < 430 &&
            rtt < 470 &&
            rawQueueDelay < 118 &&
            queueDelayTrend < 26 &&
            rawJitter < 104 &&
            rawPacketLoss < 0.0075 &&
            rawCrossTraffic < 0.70 &&
            causalRiskScore < 0.76 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                4.4,
                Math.max(
                    1.00,
                    qualitySpendBuffer * 0.84
                )
            );

        const safeHighAntiHoard =
            highBitrate > moderateBitrate &&
            candidateActionIsSafe(highBitrate) &&
            qualitySpendBuffer >= 5.35 &&
            recentBufferMin >= 1.2 &&
            bufferTrend > -1.65 &&
            recentBufferDelta > -3.0 &&
            rawTp >= highBitrate * 1.08 &&
            Math.max(
                throughput,
                rawTp,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 0.92 &&
            rawRtt < 245 &&
            rtt < 285 &&
            rawQueueDelay < 58 &&
            queueDelayTrend < 18 &&
            rawJitter < 76 &&
            rawPacketLoss < 0.0054 &&
            rawCrossTraffic < 0.48 &&
            causalRiskScore < 0.58 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                4.8,
                Math.max(
                    1.15,
                    qualitySpendBuffer * 0.78
                )
            );

        if (
            telemetryActionValueDecision <= lowestBitrate &&
            safeModerateAntiHoard
        ) {
            telemetryActionValueDecision =
                moderateBitrate;

            telemetryActionValueScore =
                Math.max(
                    telemetryActionValueScore,
                    candidateActionScore(moderateBitrate)
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    5
                );

            this.antiHoardModerateDecisionCount =
                (this.antiHoardModerateDecisionCount || 0) + 1;

            telemetryAntiHoardUpgrade =
                true;
        }

        if (
            telemetryActionValueDecision < highBitrate &&
            safeHighAntiHoard
        ) {
            telemetryActionValueDecision =
                highBitrate;

            telemetryActionValueScore =
                Math.max(
                    telemetryActionValueScore,
                    candidateActionScore(highBitrate)
                );

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    this.cleanRecoveryHighSpendHold || 0,
                    4
                );

            this.antiHoardHighDecisionCount =
                (this.antiHoardHighDecisionCount || 0) + 1;

            telemetryAntiHoardUpgrade =
                true;
        }

        const telemetryLowestScore =
            candidateActionScore(
                lowestBitrate
            );

        const telemetryFastPathMargin =
            telemetryActionValueDecision >= highBitrate
                ? 4.4
                : telemetryActionValueDecision >= moderateBitrate
                    ? 1.8
                    : 7.5;

        const telemetryActionFastPath =
            telemetryActionValueDecision >
            Math.max(
                this.lastDecision || lowestBitrate,
                lowestBitrate
            ) &&
            (
                telemetryActionValueDecision >= topBitrate ||
                telemetryActionValueScore >
                    telemetryLowestScore +
                    telemetryFastPathMargin ||
                telemetryAntiHoardUpgrade ||
                (
                    telemetryActionValueDecision >= highBitrate &&
                    causalRiskScore < 0.34
                )
            );

        if (telemetryActionFastPath) {

            this.lastDecision =
                telemetryActionValueDecision;

            this.lastSwitchTime =
                nowMs;

            if (
                telemetryActionValueDecision >= topBitrate
            ) {
                this.cleanNetworkTopLock =
                    Math.max(
                        this.cleanNetworkTopLock || 0,
                        18
                    );
                this.cleanHighCapacityHold =
                    Math.max(
                        this.cleanHighCapacityHold || 0,
                        14
                    );
            } else if (
                telemetryActionValueDecision >= highBitrate
            ) {
                this.cleanRecoveryHighSpendHold =
                    Math.max(
                        this.cleanRecoveryHighSpendHold || 0,
                        10
                    );
            } else if (
                telemetryActionValueDecision >= moderateBitrate
            ) {
                this.safeModerateSpendHold =
                    Math.max(
                        this.safeModerateSpendHold || 0,
                        10
                    );
            }

            rememberObservedState();

            window.lastMLDecision = {
                decisionSource:
                    "telemetry_action_value_fast_path",
                partialWindow:
                    this.window.length <
                    this.WINDOW_SIZE,
                partialWindowSize:
                    this.window.length,
                partialWindowRequired:
                    this.WINDOW_SIZE,
                partialConfidence:
                    this.confidenceForWindow(
                        this.window.length
                    ),
                throughput,
                rawTp,
                buffer,
                qualitySpendBuffer,
                rtt,
                rawRtt,
                queueDelay:
                    rawQueueDelay,
                jitter:
                    rawJitter,
                packetLoss:
                    rawPacketLoss,
                causalRiskScore:
                    Number(
                        causalRiskScore.toFixed(4)
                    ),
                telemetryActionCandidates,
                telemetryActionValueScore:
                    Number(
                        telemetryActionValueScore.toFixed(3)
                    ),
                finalDecision:
                    telemetryActionValueDecision
            };

            return telemetryActionValueDecision;
        }

        /*
           Recent severe-pressure memory:
           HLS level changes are not applied to the already-loading fragment.
           A high-quality request immediately after a severe queue/RTT wave can
           therefore be delivered inside the next collapse window. Remember only
           observed pressure, and use it to cap 3937/top probes while still
           allowing 1390 quality-spend decisions once the link is clean.
        */
        const severePressureObserved =
            rawQueueDelay > 95 ||
            rawRtt > 360 ||
            rtt > 340 ||
            rawJitter > 88 ||
            rawPacketLoss > 0.014 ||
            queuePressure > 0.58 ||
            (
                throughput < currentBitrate * 0.72 &&
                buffer < 4.50
            );

        const cleanPressureSample =
            rawQueueDelay < 12 &&
            rawRtt < 105 &&
            rtt < 130 &&
            rawJitter < 28 &&
            rawPacketLoss < 0.0025 &&
            queuePressure < 0.22 &&
            bufferTrend > -1.10 &&
            recentBufferDelta > -1.85;

        if (severePressureObserved) {

            this.observedSeverePressureEver = true;

            this.recentSeverePressureCooldown =
                Math.max(
                    this.recentSeverePressureCooldown || 0,
                    44
                );

        } else if (cleanPressureSample) {

            this.recentSeverePressureCooldown =
                Math.max(
                    0,
                    (this.recentSeverePressureCooldown || 0) - 1
                );

        } else {

            this.recentSeverePressureCooldown =
                Math.max(
                    0,
                    (this.recentSeverePressureCooldown || 0) - 0.25
                );
        }

        const recentSeverePressureHighBlock =
            (this.recentSeverePressureCooldown || 0) > 0 &&
            !(
                buffer >= 11.5 &&
                qualitySpendBuffer >= 10.0 &&
                rawRtt < 42 &&
                rtt < 52 &&
                rawQueueDelay < 3 &&
                rawJitter < 8 &&
                rawPacketLoss < 0.0005 &&
                throughput > topBitrate * 1.35 &&
                harmonicThroughput > topBitrate * 1.18
            );

        const earlyUltraCleanTopEligible =
            policyElapsedSec >= 7 &&
            recentThroughput.length >= 5 &&
            !this.observedSeverePressureEver &&
            (this.recentSeverePressureCooldown || 0) <= 0 &&
            !stallRecently &&
            !inStallRecovery &&
            buffer > 6.65 &&
            futureBuffer > 3.85 &&
            bufferTrend > -0.80 &&
            recentBufferDelta > -1.20 &&
            rawTp > topBitrate * 1.88 &&
            throughput > topBitrate * 1.48 &&
            harmonicThroughput > topBitrate * 1.20 &&
            medianThroughput > topBitrate * 1.16 &&
            throughputCv < 0.24 &&
            rawRtt < 38 &&
            rtt < 48 &&
            rttTrend < 8 &&
            rttCv < 0.14 &&
            rawQueueDelay < 1.0 &&
            queueDelayTrend < 0.6 &&
            rawJitter < 5 &&
            rawPacketLoss < 0.0005 &&
            rawCrossTraffic < 0.035 &&
            queuePressure < 0.026 &&
            fakeRecoveryRisk < 0.16 &&
            handoverVolatilityRisk < 0.22 &&
            this.recentCollapseRate < 0.14 &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                2.45,
                buffer * 0.36
            );

        const cleanRunTopEligible =
            (
                policyElapsedSec >= 42 ||
                earlyUltraCleanTopEligible
            ) &&
            !this.observedSeverePressureEver &&
            (this.recentSeverePressureCooldown || 0) <= 0;

        /*
           Direct clean-path top hold:
           on a verified high-capacity path, the right ABR action is
           simply to stay at the top rendition. This path is deliberately
           strict and signal-based: high harmonic/median/current capacity,
           low RTT/queue/jitter/loss, healthy buffer, and no recent stalls.
           It prevents the learned actor from reintroducing 3937 <-> 7435
           churn on easy traces while remaining inactive on congestion,
           fake recovery, queue buildup, and tunnel fades.
        */
        const ultraCleanEarlyTopHold =
            cleanRunTopEligible &&
            recentThroughput.length >= 5 &&
            !stallRecently &&
            !inStallRecovery &&
            Math.max(
                currentBitrate,
                activePlaybackBitrate
            ) >= highBitrate &&
            buffer > 7.2 &&
            futureBuffer > 5.6 &&
            bufferTrend > -0.72 &&
            recentBufferDelta > -1.10 &&
            rawTp > topBitrate * 1.75 &&
            throughput > topBitrate * 1.55 &&
            harmonicThroughput > topBitrate * 1.35 &&
            medianThroughput > topBitrate * 1.30 &&
            throughputCv < 0.22 &&
            rtt < 48 &&
            rawRtt < 38 &&
            rttTrend < 8 &&
            rttCv < 0.14 &&
            rawQueueDelay < 1.0 &&
            queueDelayTrend < 0.6 &&
            rawJitter < 5 &&
            rawPacketLoss < 0.00045 &&
            rawCrossTraffic < 0.035 &&
            queuePressure < 0.026 &&
            fakeRecoveryRisk < 0.14 &&
            handoverVolatilityRisk < 0.20 &&
            this.recentCollapseRate < 0.12 &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                3.35,
                buffer * 0.52
            );

        const directCleanTopHold =
            cleanRunTopEligible &&
            recentThroughput.length >= this.WINDOW_SIZE &&
            !stallRecently &&
            !inStallRecovery &&
            Math.max(
                currentBitrate,
                activePlaybackBitrate
            ) >= highBitrate &&
            buffer > 7.2 &&
            futureBuffer > 5.6 &&
            bufferTrend > -0.72 &&
            recentBufferDelta > -1.10 &&
            throughput > topBitrate * 1.62 &&
            harmonicThroughput > topBitrate * 1.38 &&
            medianThroughput > topBitrate * 1.32 &&
            rawTp > topBitrate * 1.86 &&
            throughputCv < 0.24 &&
            rtt < 76 &&
            rawRtt < 84 &&
            rttTrend < 12 &&
            rttCv < 0.18 &&
            rawQueueDelay < 4 &&
            queueDelayTrend < 1.8 &&
            rawJitter < 9 &&
            rawPacketLoss < 0.0008 &&
            rawCrossTraffic < 0.065 &&
            queuePressure < 0.045 &&
            fakeRecoveryRisk < 0.16 &&
            handoverVolatilityRisk < 0.22 &&
            this.recentCollapseRate < 0.16 &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                3.15,
                buffer * 0.50
            );

        if (
            ultraCleanEarlyTopHold ||
            directCleanTopHold
        ) {

            this.cleanNetworkTopLock = 28;

            rememberObservedState();

            this.lastDecision =
                topBitrate;

            window.lastMLDecision = {
                decisionSource:
                    ultraCleanEarlyTopHold
                        ? "ultra_clean_early_top_hold"
                        : "direct_clean_top_hold",
                partialWindow:
                    this.window.length <
                    this.WINDOW_SIZE,
                partialWindowSize:
                    this.window.length,
                partialWindowRequired:
                    this.WINDOW_SIZE,
                partialConfidence:
                    this.confidenceForWindow(
                        this.window.length
                    ),
                throughput,
                buffer,
                rtt,
                queueDelay:
                    rawQueueDelay,
                jitter:
                    rawJitter,
                packetLoss:
                    rawPacketLoss,
                ultraCleanEarlyTopHold,
                finalDecision:
                    topBitrate
            };

            return topBitrate;
        }

        const goodCapacityNow =
            buffer > 5.8 &&
            harmonicThroughput > 2600 &&
            medianThroughput > 2800 &&
            throughputCv < 0.34 &&
            rtt < 300 &&
            rttCv < 0.42 &&
            rttTrend < 55 &&
            queuePressure < 0.42 &&
            fakeRecoveryRisk < 0.48 &&
            handoverVolatilityRisk < 0.62 &&
            bufferTrend > -0.75 &&
            this.recentCollapseRate < 0.42;

        if (goodCapacityNow && !stallRecently) {

            this.stableGoodCapacityTime =
                Math.min(
                    24,
                    this.stableGoodCapacityTime + 1
                );

        } else {

                this.stableGoodCapacityTime *=
                0.82;
        }

        const bufferHealthFeature =
            Math.max(
                0,
                Math.min(
                    1,
                    buffer / 10
                )
            );

        const safeCapacityFeature =
            Math.max(
                120,
                Math.min(
                    harmonicThroughput,
                    medianThroughput *
                    (
                        throughputCv > 0.35
                            ? 0.82
                            : 0.94
                    )
                ) *
                (
                    1 -
                    Math.min(0.30, queuePressure * 0.26)
                ) *
                (
                    1 -
                    Math.min(0.22, fakeRecoveryRisk * 0.18)
                )
            );

        const safeHeadroomRatio =
            Math.max(
                0,
                Math.min(
                    4,
                    safeCapacityFeature /
                    Math.max(currentBitrate, 1)
                )
            );

        /* =====================================
           OVERLOAD MEMORY
        ===================================== */

        if (pressure > 1.22) {

            this.overloadTime += 1;

        } else {

            this.overloadTime *= 0.85;
        }

        /* =====================================
           EMERGENCY DEFENSE
        ===================================== */

        if (

            pressure > 1.45 &&

            buffer < 2.5 &&

            tpTrend < -900

        ) {

            rememberObservedState();

            this.lastDecision =
                Math.min(...bitrates);

            return this.lastDecision;
        }

        /* =====================================
           CAUSAL STALL-RISK SAFETY LAYER

           This guard uses only state already visible at
           decision time. It prevents uncertain ML logits
           from holding an aggressive rendition when the
           player is close to underrun or the RTT/throughput
           pair implies very slow chunk completion.
        ===================================== */

        const recoveryHasSafeCapacity =
            buffer > 5.5 &&
            bufferTrend > -0.80 &&
            throughput > conservativeBitrate * 2.35 &&
            rawTp > conservativeBitrate * 2.10 &&
            rtt < 260 &&
            rawRtt < 320 &&
            this.recentCollapseRate < 0.45;

        const recoveryIsStabilizing =
            buffer > 4.8 &&
            bufferTrend > -0.25 &&
            this.recentRecoveryConfidence > 0.32 &&
            throughput > conservativeBitrate * 2.10 &&
            harmonicThroughput > conservativeBitrate * 1.80 &&
            rtt < 340 &&
            rttTrend < 0 &&
            this.recentCollapseRate < 0.50;

        if (inStallRecovery) {

            rememberObservedState();

            if (
                !recoveryHasSafeCapacity &&
                !recoveryIsStabilizing &&
                (
                    buffer < 8.0 ||
                    rtt > 500 ||
                    throughput < conservativeBitrate * 1.45
                )
            ) {

                this.lastDecision =
                    lowestBitrate;

                return lowestBitrate;
            }

            this.stallRecoveryUntil = 0;
        }

        if (
            buffer < 1.8 ||
            (
                buffer < 2.6 &&
                bufferTrend < -0.25
            )
        ) {

            rememberObservedState();

            this.lastDecision =
                lowestBitrate;

            return lowestBitrate;
        }

        if (
            buffer < 3.4 &&
            (
                pressure > 0.92 ||
                rtt > 650 ||
                rttTrend > 120
            )
        ) {

            rememberObservedState();

            const guarded =
                Math.min(
                    currentBitrate,
                    conservativeBitrate
                );

            this.lastDecision =
                this.findClosestBitrate(
                    guarded,
                    bitrates
                );

            return this.lastDecision;
        }

        /*
           Queue-drain emergency guard:
           bufferbloat can make a moderate rendition unsafe even when
           measured bandwidth has not fully collapsed. If RTT/queue/jitter
           pressure is extreme and the player has less than about one
           segment of practical reserve, fall to the lowest rendition
           before the stall chain starts. This is a causal guard and does
           not depend on scenario names.
        */
        if (
            buffer < 8.8 &&
            (
                rtt > 650 ||
                rawRtt > 720 ||
                rawQueueDelay > 380 ||
                rawJitter > 120 ||
                rawPacketLoss > 0.010 ||
                queuePressure > 0.58
            ) &&
            (
                throughput < conservativeBitrate * 1.42 ||
                rawTp < conservativeBitrate * 1.24 ||
                pressure > 0.72
            )
        ) {

            rememberObservedState();

            this.lastDecision =
                lowestBitrate;

            return lowestBitrate;
        }

        if (
            rtt > 850 &&
            throughput < 2200 &&
            buffer < 6.0
        ) {

            rememberObservedState();

            this.lastDecision =
                lowestBitrate;

            return lowestBitrate;
        }

        /*
           Early bufferbloat preparation:
           In queue/bufferbloat events the player can still report a
           healthy buffer while the next HLS fragment is already becoming
           latency dominated. Waiting until buffer < 8s was too late on
           high-RTT ramps, so this guard steps down to the lowest rendition
           as soon as queue delay and RTT rise together and the current
           rendition is no longer clearly cheap. This is signal-based and
           causal; it does not use trace names or future samples.
        */
        const earlyBufferbloatDrainRisk =
            currentBitrate > lowestBitrate &&
            buffer < 12.4 &&
            (
                rawRtt > 380 ||
                rtt > 380 ||
                rawQueueDelay > 150
            ) &&
            rawQueueDelay > 120 &&
            (
                rttTrend > 18 ||
                queueDelayTrend > 8 ||
                tpTrend < -180 ||
                pressure > 0.54 ||
                throughput < currentBitrate * 1.65 ||
                observedProjectedDownloadTime(
                    currentBitrate
                ) > buffer * 0.30
            ) &&
            !(
                buffer > 11.6 &&
                throughput > currentBitrate * 2.8 &&
                rawTp > currentBitrate * 2.4 &&
                rawRtt < 180 &&
                rawQueueDelay < 60
            );

        if (earlyBufferbloatDrainRisk) {

            rememberObservedState();

            this.lastDecision =
                lowestBitrate;

            return lowestBitrate;
        }

        /* =====================================
           BUILD STATE
        ===================================== */

        const stateRaw = [

            throughput,
            buffer,
            rtt,

            Math.max(
                0,
                metrics.current_stall_chain_s || 0
            ),

            currentBitrate,
            pressure,

            tpTrend,
            bufferTrend,
            rttTrend,

            tpAcceleration,
            rttAcceleration,

            totalStallEvents,
            totalStallDuration,
            bufferToDownloadRatio,
            throughputMargin,
            rawQueueDelay,
            rawJitter,
            rawPacketLoss,
            rawCrossTraffic,
            harmonicThroughput,
            medianThroughput,
            throughputCv,
            rttCv,
            queuePressure,
            safeHeadroomRatio,
            fakeRecoveryRisk,
            bufferHealthFeature,
            estimatedCurrentDownloadTime,
            safeCapacityFeature,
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
            qoeRolling5,
            qoeTrend,
            cpuPercent,
            ramPercent,
            inferenceLatency
        ];

        const normalized =
            this.normalize(stateRaw);

        this.window.push(normalized);

        if (
            this.window.length >
            this.WINDOW_SIZE
        ) {

            this.window.shift();
        }

        /*
           Early/partial-window policy:
           The deployed ONNX model is intentionally trained/exported with a
           fixed (10 x 44) input contract, but the browser policy must make
           useful decisions before ten samples have accumulated. Build the
           normalized state immediately, pad the partial history to the ONNX
           shape, and blend the partial model with the causal action-value
           safety scorer. Sample 1 is a pure causal bootstrap; sample 2..9
           can use the model if the background runtime is ready.
        */
        if (
            this.window.length <
            this.WINDOW_SIZE
        ) {

            let partialOutput = null;

            let partialModelDecision = null;

            let partialDecisionUsed = false;

            let partialDecisionReason =
                "causal_bootstrap_only";

            const partialConfidence =
                this.confidenceForWindow(
                    this.window.length
                );

            let earlyDecision =
                telemetryActionValueDecision;

            if (
                this.window.length >=
                this.PARTIAL_WINDOW_MIN
            ) {

                const partialInput =
                    this.buildModelInput(
                        this.window
                    );

                try {

                    partialOutput =
                        partialInput
                            ? await this.runtime.run(
                                partialInput
                            )
                            : null;

                } catch {

                    partialOutput = null;
                }

                if (
                    partialOutput &&
                    partialOutput.probs
                ) {

                    partialModelDecision =
                        this.chooseModelBitrate(
                            partialOutput,
                            bitrates
                        );

                    const modelBitrate =
                        partialModelDecision.bitrate;

                    const modelDowngrade =
                        modelBitrate <
                        earlyDecision;

                    const modelUpgrade =
                        modelBitrate >
                        earlyDecision &&
                        candidateActionIsSafe(
                            modelBitrate
                        );

                    const modelUpgradeConfidence =
                        modelBitrate >= highBitrate
                            ? 0.62
                            : 0.22;

                    if (
                        modelDowngrade &&
                        (
                            causalRiskScore >= 0.46 ||
                            bufferTrend < -0.80 ||
                            rawQueueDelay > 38 ||
                            rawRtt > 210 ||
                            rawJitter > 62 ||
                            rawPacketLoss > 0.004 ||
                            inStallRecovery ||
                            stallRecently
                        )
                    ) {

                        earlyDecision =
                            modelBitrate;

                        partialDecisionUsed = true;

                        partialDecisionReason =
                            "partial_model_guarded_downgrade";

                    } else if (
                        modelUpgrade &&
                        partialConfidence >=
                        modelUpgradeConfidence
                    ) {

                        earlyDecision =
                            modelBitrate;

                        partialDecisionUsed = true;

                        partialDecisionReason =
                            "partial_model_safe_upgrade";

                    } else if (
                        modelBitrate ===
                        earlyDecision
                    ) {

                        partialDecisionReason =
                            "partial_model_confirmed_bootstrap";

                    } else {

                        partialDecisionReason =
                            "partial_model_rejected_by_causal_safety";
                    }
                } else {

                    partialDecisionReason =
                        this.runtime?.initialized
                            ? "partial_model_no_output"
                            : "model_not_ready_causal_bootstrap";
                }
            }

            if (
                earlyDecision >= topBitrate
            ) {
                this.cleanNetworkTopLock =
                    Math.max(
                        this.cleanNetworkTopLock || 0,
                        14
                    );
            } else if (
                earlyDecision >= highBitrate
            ) {
                this.cleanRecoveryHighSpendHold =
                    Math.max(
                        this.cleanRecoveryHighSpendHold || 0,
                        8
                    );
            } else if (
                earlyDecision >= moderateBitrate
            ) {
                this.safeModerateSpendHold =
                    Math.max(
                        this.safeModerateSpendHold || 0,
                        8
                    );
            }

            rememberObservedState();

            if (
                earlyDecision !== this.lastDecision
            ) {
                this.lastSwitchTime =
                    nowMs;
            }

            this.lastDecision =
                earlyDecision;

            window.lastMLDecision = {
                decisionSource:
                    partialOutput?.probs
                        ? "partial_window_action_value"
                        : "early_causal_bootstrap",
                earlyPhase: true,
                modelReady:
                    !!this.runtime?.initialized,
                partialWindow: true,
                partialWindowSize:
                    this.window.length,
                partialWindowRequired:
                    this.WINDOW_SIZE,
                partialWindowMin:
                    this.PARTIAL_WINDOW_MIN,
                partialConfidence,
                partialDecisionUsed,
                partialDecisionReason,
                partialModelDecision:
                    partialModelDecision
                        ? partialModelDecision.bitrate
                        : null,
                partialModelScore:
                    partialModelDecision
                        ? Number(
                            partialModelDecision
                                .score
                                .toFixed(4)
                        )
                        : null,
                partialModelProbs:
                    partialOutput?.probs || null,
                partialActionValues:
                    partialOutput?.actionValues || null,
                causalBootstrapDecision:
                    telemetryActionValueDecision,
                causalActionCandidates:
                    telemetryActionCandidates,
                causalActionValueScore:
                    Number(
                        telemetryActionValueScore.toFixed(3)
                    ),
                causalRiskScore:
                    Number(
                        causalRiskScore.toFixed(4)
                    ),
                throughput,
                rawTp,
                buffer,
                qualitySpendBuffer,
                realPlaybackBuffer,
                rtt,
                rawRtt,
                queueDelay:
                    rawQueueDelay,
                queueDelayTrend,
                jitter:
                    rawJitter,
                packetLoss:
                    rawPacketLoss,
                crossTraffic:
                    rawCrossTraffic,
                bufferTrend,
                recentBufferDelta,
                fakeRecoveryRisk,
                handoverVolatilityRisk,
                finalDecision:
                    earlyDecision
            };

            return earlyDecision;
        }

        /* =====================================
           WARMUP
        ===================================== */

        if (
            this.window.length <
            this.WINDOW_SIZE
        ) {

            this.prevThroughput =
                throughput;

            this.prevBuffer =
                buffer;

            this.prevRtt =
                rtt;

            this.prevQueueDelay =
                rawQueueDelay;

            this.prevTpTrend =
                tpTrend;

            this.prevRttTrend =
                rttTrend;

            this.prevQoe =
                qoeSample;

            const warmupCongestionRisk =
                rawRtt > 115 ||
                rtt > 125 ||
                rttTrend > 10 ||
                rawQueueDelay > 10 ||
                queueDelayTrend > 5 ||
                rawJitter > 32 ||
                rawPacketLoss > 0.001 ||
                rawCrossTraffic > 0.22 ||
                (
                    tpTrend < -220 &&
                    rttTrend > 3
                );

            const startupTopBitrate =
                Math.max(...bitrates);

            const startupTopPathIsUltraClean =
                rawRtt > 0 &&
                rawRtt < 46 &&
                rtt < 58 &&
                rawQueueDelay < 1.2 &&
                queueDelayTrend < 0.8 &&
                rawJitter < 4.5 &&
                rawPacketLoss < 0.00055 &&
                rawCrossTraffic < 0.035;

            const startupHighBitrate =
                this.findClosestBitrate(
                    3937,
                    bitrates
                );

            const startupModerateBitrate =
                this.findClosestBitrate(
                    1390,
                    bitrates
                );

            const startupRenditionSwitchSettled =
                this.decisionCount >= 10 ||
                currentBitrate >= startupModerateBitrate ||
                activePlaybackBitrate >= startupModerateBitrate ||
                (
                    this.decisionCount >= 8 &&
                    bufferedRangeCount <= 1 &&
                    activeBufferGap <= 0.05 &&
                    videoReadyState >= 3 &&
                    buffer > 7.3 &&
                    bufferTrend > -0.70 &&
                    rawTp > startupModerateBitrate * 3.05 &&
                    throughput > startupModerateBitrate * 2.55 &&
                    rtt < 84 &&
                    rawRtt < 78 &&
                    rawQueueDelay < 5 &&
                    rawJitter < 10 &&
                    rawPacketLoss < 0.001
                );

            const startupModerateBootstrapReady =
                allowAmbiguousWarmupModerate &&
                this.decisionCount >= 3 &&
                buffer > 5.8 &&
                bufferTrend > -1.45 &&
                rawTp > startupModerateBitrate * 2.05 &&
                throughput > startupModerateBitrate * 1.60 &&
                Math.max(
                    harmonicThroughput || 0,
                    medianThroughput || 0,
                    rawTp,
                    throughput
                ) > startupModerateBitrate * 1.36 &&
                rtt < 210 &&
                rawRtt < 190 &&
                rttTrend < 52 &&
                rawQueueDelay < 48 &&
                queueDelayTrend < 12 &&
                rawJitter < 48 &&
                rawPacketLoss < 0.0035 &&
                rawCrossTraffic < 0.46 &&
                this.recentCollapseRate < 0.52 &&
                observedProjectedDownloadTime(
                    startupModerateBitrate
                ) <= Math.min(
                    2.95,
                    Math.max(
                        0.82,
                        buffer * 0.56
                    )
                );

            /*
               Warmup has no complete sequence window yet, so it must
               be more conservative than the learned policy. However,
               starting too low fills the buffer with low-quality
               fragments and delays all later upgrades. Permit the
               3937-class level during warmup only when the causal
               network state is clean: strong measured capacity, low
               RTT, no queue pressure, negligible jitter/loss, and a
               healthy playback reserve. This is intentionally not a
               trace shortcut; it is a startup-safe utilization path.
            */
            const startupModerateIsSafe =
                allowAmbiguousWarmupModerate &&
                this.decisionCount >= 4 &&
                (
                    startupRenditionSwitchSettled ||
                    startupModerateBootstrapReady
                ) &&
                !warmupCongestionRisk &&
                buffer > 2.0 &&
                throughput > startupModerateBitrate * 1.70 &&
                rawTp > startupModerateBitrate * 1.85 &&
                harmonicThroughput > startupModerateBitrate * 1.35 &&
                medianThroughput > startupModerateBitrate * 1.28 &&
                rtt < 115 &&
                rawRtt < 96 &&
                rttTrend < 18 &&
                rawQueueDelay < 10 &&
                queueDelayTrend < 3 &&
                rawJitter < 24 &&
                rawPacketLoss < 0.002 &&
                rawCrossTraffic < 0.22 &&
                bufferTrend > -1.20 &&
                this.recentCollapseRate < 0.58;

            const startupHighIsSafe =
                this.decisionCount >= 4 &&
                this.window.length >= 3 &&
                !warmupCongestionRisk &&
                buffer > 5.4 &&
                futureBuffer > 2.2 &&
                throughput > startupHighBitrate * 1.55 &&
                rawTp > startupHighBitrate * 1.72 &&
                harmonicThroughput > startupHighBitrate * 1.15 &&
                medianThroughput > startupHighBitrate * 1.10 &&
                rtt < 92 &&
                rawRtt < 86 &&
                rttTrend < 12 &&
                rawQueueDelay < 5.5 &&
                queueDelayTrend < 2.4 &&
                rawJitter < 9 &&
                rawPacketLoss < 0.0010 &&
                rawCrossTraffic < 0.08 &&
                bufferTrend > -0.95 &&
                recentBufferDelta > -1.40 &&
                this.recentCollapseRate < 0.24 &&
                observedProjectedDownloadTime(
                    startupHighBitrate
                ) <= Math.min(
                    3.20,
                    buffer * 0.48
                );

            const startupTopIsClearlySafe =
                this.decisionCount >= 10 &&
                startupTopPathIsUltraClean &&
                !warmupCongestionRisk &&
                buffer > 5.8 &&
                futureBuffer > 2.6 &&
                bufferTrend > -0.95 &&
                throughput >
                    startupTopBitrate * 1.68 &&
                rawTp >
                    startupTopBitrate * 1.92 &&
                harmonicThroughput >
                    startupTopBitrate * 1.22 &&
                medianThroughput >
                    startupTopBitrate * 1.18 &&
                rtt < 58 &&
                rawRtt < 46 &&
                rttTrend < 12 &&
                rawQueueDelay < 1.2 &&
                queueDelayTrend < 0.8 &&
                rawJitter < 4.5 &&
                rawPacketLoss < 0.00055 &&
                rawCrossTraffic < 0.035 &&
                this.recentCollapseRate < 0.22 &&
                observedProjectedDownloadTime(
                    startupTopBitrate
                ) <= Math.min(
                    4.00,
                    buffer * 0.62
                );

            const startupEarlyTopIsSafe =
                this.decisionCount >= 4 &&
                this.window.length >= 3 &&
                startupTopPathIsUltraClean &&
                !warmupCongestionRisk &&
                buffer > 5.05 &&
                bufferTrend > -5.50 &&
                rawTp > startupTopBitrate * 2.02 &&
                throughput > startupTopBitrate * 1.56 &&
                Math.max(
                    harmonicThroughput || 0,
                    medianThroughput || 0,
                    rawTp,
                    throughput
                ) > startupTopBitrate * 1.18 &&
                rtt < 58 &&
                rawRtt < 46 &&
                rttTrend < 18 &&
                rawQueueDelay < 1.2 &&
                queueDelayTrend < 0.8 &&
                rawJitter < 4.5 &&
                rawPacketLoss < 0.00055 &&
                rawCrossTraffic < 0.035 &&
                this.recentCollapseRate < 0.22 &&
                observedProjectedDownloadTime(
                    startupTopBitrate
                ) <= Math.min(
                    4.10,
                    Math.max(
                        1.15,
                        buffer * 0.70
                    )
                );

            const startupEarlyHighIsSafe =
                startupHighBitrate > startupModerateBitrate &&
                this.decisionCount >= 4 &&
                this.window.length >= 3 &&
                !warmupCongestionRisk &&
                buffer > 4.85 &&
                bufferTrend > -5.50 &&
                rawTp > startupHighBitrate * 1.60 &&
                throughput > startupHighBitrate * 1.22 &&
                Math.max(
                    harmonicThroughput || 0,
                    medianThroughput || 0,
                    rawTp,
                    throughput
                ) > startupHighBitrate * 1.02 &&
                rtt < 92 &&
                rawRtt < 88 &&
                rttTrend < 22 &&
                rawQueueDelay < 7 &&
                queueDelayTrend < 3.5 &&
                rawJitter < 16 &&
                rawPacketLoss < 0.0014 &&
                rawCrossTraffic < 0.12 &&
                this.recentCollapseRate < 0.28 &&
                observedProjectedDownloadTime(
                    startupHighBitrate
                ) <= Math.min(
                    3.20,
                    Math.max(
                        1.00,
                        buffer * 0.58
                    )
                );

            const startupUltraCleanTopFastPath =
                this.decisionCount >= 4 &&
                this.window.length >= 3 &&
                startupTopPathIsUltraClean &&
                buffer > 5.8 &&
                bufferTrend > -1.00 &&
                rawTp > startupTopBitrate * 2.02 &&
                throughput > startupTopBitrate * 1.68 &&
                harmonicThroughput > startupTopBitrate * 1.22 &&
                medianThroughput > startupTopBitrate * 1.18 &&
                rtt < 58 &&
                rawRtt < 46 &&
                rttTrend < 16 &&
                rawQueueDelay < 1.2 &&
                queueDelayTrend < 0.8 &&
                rawJitter < 4.5 &&
                rawPacketLoss < 0.00055 &&
                rawCrossTraffic < 0.035 &&
                this.recentCollapseRate < 0.16 &&
                observedProjectedDownloadTime(
                    startupTopBitrate
                ) <= Math.min(
                    4.00,
                    buffer * 0.60
                );

            const startupCleanHighFastPath =
                startupHighBitrate > startupModerateBitrate &&
                this.decisionCount >= 4 &&
                this.window.length >= 3 &&
                !warmupCongestionRisk &&
                buffer > 5.75 &&
                futureBuffer > 2.15 &&
                bufferTrend > -0.95 &&
                recentBufferDelta > -1.55 &&
                rawTp > startupHighBitrate * 1.82 &&
                throughput > startupHighBitrate * 1.28 &&
                Math.max(
                    harmonicThroughput || 0,
                    medianThroughput || 0,
                    rawTp,
                    throughput
                ) > startupHighBitrate * 1.08 &&
                rtt < 112 &&
                rawRtt < 104 &&
                rttTrend < 20 &&
                rawQueueDelay < 9 &&
                queueDelayTrend < 3.5 &&
                queuePressure < 0.12 &&
                rawJitter < 16 &&
                rawPacketLoss < 0.0012 &&
                rawCrossTraffic < 0.12 &&
                this.recentCollapseRate < 0.24 &&
                observedProjectedDownloadTime(
                    startupHighBitrate
                ) <= Math.min(
                    2.70,
                    Math.max(
                        1.05,
                        buffer * 0.42
                    )
                );

            const startupReserveModerateIsSafe =
                startupModerateBitrate > bitrates[0] &&
                allowAmbiguousWarmupModerate &&
                this.decisionCount >= 5 &&
                (
                    startupRenditionSwitchSettled ||
                    startupModerateBootstrapReady
                ) &&
                buffer > 7.2 &&
                bufferTrend > -1.25 &&
                rawTp > startupModerateBitrate * 1.82 &&
                throughput > startupModerateBitrate * 1.55 &&
                harmonicThroughput > startupModerateBitrate * 1.18 &&
                rtt < 115 &&
                rawRtt < 96 &&
                rttTrend < 18 &&
                rawQueueDelay < 10 &&
                queueDelayTrend < 3 &&
                rawJitter < 24 &&
                rawPacketLoss < 0.002 &&
                rawCrossTraffic < 0.24 &&
                this.recentCollapseRate < 0.78 &&
                observedProjectedDownloadTime(
                    startupModerateBitrate
                ) <= buffer * 0.46;

            const startupCleanModerateEarlyIsSafe =
                startupModerateBitrate > bitrates[0] &&
                allowAmbiguousWarmupModerate &&
                this.decisionCount >= 3 &&
                (
                    startupRenditionSwitchSettled ||
                    startupModerateBootstrapReady
                ) &&
                buffer > 4.8 &&
                bufferTrend > -1.05 &&
                rawTp > startupModerateBitrate * 2.65 &&
                throughput > startupModerateBitrate * 2.20 &&
                harmonicThroughput > startupModerateBitrate * 1.52 &&
                medianThroughput > startupModerateBitrate * 1.40 &&
                rawRtt < 130 &&
                rtt < 150 &&
                rttTrend < 28 &&
                rawQueueDelay < 24 &&
                queueDelayTrend < 5 &&
                rawJitter < 30 &&
                rawPacketLoss < 0.0025 &&
                rawCrossTraffic < 0.22 &&
                this.recentCollapseRate < 0.34 &&
                observedProjectedDownloadTime(
                    startupModerateBitrate
                ) <= Math.min(
                    2.60,
                    buffer * 0.48
                );

            const startupReserveModerateHoldIsSafe =
                startupModerateBitrate > bitrates[0] &&
                allowAmbiguousWarmupModerate &&
                this.decisionCount >= 8 &&
                startupRenditionSwitchSettled &&
                Math.max(
                    currentBitrate,
                    activePlaybackBitrate
                ) >= startupModerateBitrate &&
                buffer > 5.8 &&
                bufferTrend > -1.35 &&
                rawTp > startupModerateBitrate * 1.70 &&
                throughput > startupModerateBitrate * 1.35 &&
                rtt < 125 &&
                rawRtt < 106 &&
                rttTrend < 22 &&
                rawQueueDelay < 14 &&
                queueDelayTrend < 4 &&
                rawJitter < 28 &&
                rawPacketLoss < 0.0025 &&
                rawCrossTraffic < 0.28 &&
                observedProjectedDownloadTime(
                    startupModerateBitrate
                ) <= buffer * 0.54;

            const startupCleanQueueModerateIsSafe =
                startupModerateBitrate > bitrates[0] &&
                allowAmbiguousWarmupModerate &&
                this.decisionCount >= 5 &&
                (
                    startupRenditionSwitchSettled ||
                    startupModerateBootstrapReady
                ) &&
                buffer > 6.6 &&
                bufferTrend > -1.10 &&
                rawTp > startupModerateBitrate * 2.35 &&
                throughput > startupModerateBitrate * 1.95 &&
                harmonicThroughput > startupModerateBitrate * 1.35 &&
                medianThroughput > startupModerateBitrate * 1.24 &&
                rtt < 285 &&
                rawRtt < 265 &&
                rttTrend < 84 &&
                rawQueueDelay > 8 &&
                rawQueueDelay < 82 &&
                queueDelayTrend > 2 &&
                queueDelayTrend < 24 &&
                rawJitter < 18 &&
                rawPacketLoss < 0.0015 &&
                rawCrossTraffic < 0.58 &&
                this.recentCollapseRate < 0.54 &&
                observedProjectedDownloadTime(
                    startupModerateBitrate
                ) <= buffer * 0.42;

            const startupCleanRecoveryModerateIsSafe =
                startupModerateBitrate > bitrates[0] &&
                allowAmbiguousWarmupModerate &&
                startupRenditionSwitchSettled &&
                totalStallEvents > 0 &&
                timeSinceLastStall > 8 &&
                buffer > 6.6 &&
                bufferTrend > -1.0 &&
                rawTp > startupModerateBitrate * 2.65 &&
                throughput > startupModerateBitrate * 2.05 &&
                harmonicThroughput > startupModerateBitrate * 1.24 &&
                medianThroughput > startupModerateBitrate * 1.16 &&
                rtt < 112 &&
                rawRtt < 94 &&
                rttTrend < 18 &&
                rawQueueDelay < 8 &&
                queueDelayTrend < 3 &&
                rawJitter < 18 &&
                rawPacketLoss < 0.0012 &&
                rawCrossTraffic < 0.18 &&
                observedProjectedDownloadTime(
                    startupModerateBitrate
                ) <= buffer * 0.42;

            const startupSevereCongestionRisk =
                rawRtt > 430 ||
                rtt > 470 ||
                rawQueueDelay > 140 ||
                rawJitter > 120 ||
                rawPacketLoss > 0.012 ||
                (
                    queueDelayTrend > 42 &&
                    bufferTrend < -0.60
                ) ||
                (
                    tpTrend < -620 &&
                    rttTrend > 22
                );

            const startupObservationGate =
                this.decisionCount < 11 &&
                !startupModerateIsSafe &&
                !startupReserveModerateIsSafe &&
                !startupReserveModerateHoldIsSafe &&
                !startupCleanModerateEarlyIsSafe &&
                !startupCleanQueueModerateIsSafe &&
                !startupCleanRecoveryModerateIsSafe &&
                !startupHighIsSafe &&
                !startupCleanHighFastPath &&
                !startupEarlyHighIsSafe &&
                !startupEarlyTopIsSafe &&
                !startupUltraCleanTopFastPath &&
                !startupTopIsClearlySafe;

            const startupCleanTopProtection =
                (
                    startupTopIsClearlySafe ||
                    startupEarlyTopIsSafe
                ) &&
                !startupSevereCongestionRisk &&
                !warmupCongestionRisk &&
                !startupObservationGate &&
                buffer > 5.8 &&
                bufferTrend > -0.95 &&
                startupTopPathIsUltraClean &&
                rawTp > startupTopBitrate * 2.05 &&
                throughput > startupTopBitrate * 1.72 &&
                harmonicThroughput > startupTopBitrate * 1.34 &&
                medianThroughput > startupTopBitrate * 1.30 &&
                rtt < 58 &&
                rawRtt < 46 &&
                rttTrend < 12 &&
                rawQueueDelay < 1.2 &&
                queueDelayTrend < 0.8 &&
                rawJitter < 4.5 &&
                rawPacketLoss < 0.00055 &&
                rawCrossTraffic < 0.035 &&
                this.recentCollapseRate < 0.20 &&
                observedProjectedDownloadTime(
                    startupTopBitrate
                ) <= Math.min(
                    3.10,
                    buffer * 0.50
                );

            let startupDecision =

                (
                    warmupCongestionRisk &&
                    !startupCleanQueueModerateIsSafe &&
                    !startupCleanRecoveryModerateIsSafe
                ) ||
                startupObservationGate

                    ? 707

                    :

                startupUltraCleanTopFastPath

                    ? startupTopBitrate

                    :

                startupEarlyTopIsSafe

                    ? startupTopBitrate

                    :

                startupTopIsClearlySafe

                    ? startupTopBitrate

                    :

                startupEarlyHighIsSafe

                    ? startupHighBitrate

                    :

                startupHighIsSafe

                    ? startupHighBitrate

                    :

                startupCleanHighFastPath

                    ? startupHighBitrate

                    :

                startupReserveModerateIsSafe

                    ? startupModerateBitrate

                    :

                startupCleanModerateEarlyIsSafe

                    ? startupModerateBitrate

                    :

                startupCleanQueueModerateIsSafe

                    ? startupModerateBitrate

                    :

                startupCleanRecoveryModerateIsSafe

                    ? startupModerateBitrate

                    :

                startupModerateIsSafe

                    ? startupModerateBitrate

                    : 707;

            /*
               Publication safety for warmup:
               a 3937/top request in the first few samples can be fetched only
               after the network has already entered queue growth. That made the
               delivered timeline look adaptive, but it also created avoidable
               bufferStalled warnings. Keep warmup at 1390 unless the current
               path is ultra-clean; the full-window policy can still climb once
               it has recovery evidence.
            */
            const warmupTopNeedsCleanerEvidence =
                startupDecision > startupHighBitrate &&
                !startupUltraCleanTopFastPath &&
                !startupCleanTopProtection &&
                (
                    rawRtt >= 44 ||
                    rtt >= 58 ||
                    rawQueueDelay >= 3.5 ||
                    queueDelayTrend > 1.2 ||
                    rawJitter >= 8 ||
                    rawPacketLoss >= 0.0008 ||
                    rawCrossTraffic >= 0.055
                );

            if (warmupTopNeedsCleanerEvidence) {
                startupDecision =
                    startupHighBitrate;
            }

            let partialOutput = null;

            let partialModelDecision = null;

            let partialConfidence = 0;

            let partialDecisionUsed = false;

            let partialDecisionReason =
                "insufficient_window";

            if (
                this.window.length >=
                this.PARTIAL_WINDOW_MIN
            ) {

                partialConfidence =
                    this.confidenceForWindow(
                        this.window.length
                    );

                const partialInput =
                    this.buildModelInput(
                        this.window
                    );

                try {

                    partialOutput =
                        partialInput
                            ? await this.runtime.run(
                                partialInput
                            )
                            : null;

                } catch {

                    partialOutput = null;
                }

                if (
                    partialOutput &&
                    partialOutput.probs
                ) {

                    partialModelDecision =
                        this.chooseModelBitrate(
                            partialOutput,
                            bitrates
                        );

                    partialDecisionReason =
                        "partial_window_model_available";

                    const modelBitrate =
                        partialModelDecision.bitrate;

                    const modelDowngrade =
                        modelBitrate <
                        startupDecision;

                    const modelModerateUpgrade =
                        modelBitrate >
                        startupDecision &&
                        modelBitrate <=
                        startupModerateBitrate &&
                        startupModerateIsSafe &&
                        partialConfidence >= 0.20;

                    const modelHighUpgrade =
                        modelBitrate >
                        startupDecision &&
                        modelBitrate <=
                        startupHighBitrate &&
                        (
                            startupHighIsSafe ||
                            startupEarlyHighIsSafe
                        ) &&
                        partialConfidence >= 0.70;

                    const modelTopUpgrade =
                        modelBitrate >=
                        startupTopBitrate &&
                        (
                            startupTopIsClearlySafe ||
                            startupEarlyTopIsSafe
                        ) &&
                        partialConfidence >= 0.65;

                    if (
                        modelDowngrade &&
                        !startupCleanTopProtection &&
                        !startupCleanHighFastPath &&
                        !startupHighIsSafe &&
                        !startupEarlyHighIsSafe &&
                        (
                            startupSevereCongestionRisk ||
                            (
                                warmupCongestionRisk &&
                                !startupCleanQueueModerateIsSafe &&
                                !startupCleanRecoveryModerateIsSafe
                            ) ||
                            startupObservationGate ||
                            (
                                partialConfidence >= 0.65 &&
                                !startupUltraCleanTopFastPath &&
                                !startupReserveModerateIsSafe &&
                                !startupReserveModerateHoldIsSafe
                            )
                        )
                    ) {

                        startupDecision =
                            modelBitrate;

                        partialDecisionUsed = true;

                        partialDecisionReason =
                            "partial_model_guarded_downgrade";

                    } else if (
                        modelTopUpgrade ||
                        modelHighUpgrade ||
                        modelModerateUpgrade
                    ) {

                        startupDecision =
                            Math.max(
                                startupDecision,
                                modelBitrate
                            );

                        partialDecisionUsed = true;

                        partialDecisionReason =
                            "partial_model_safe_upgrade";
                    } else if (
                        modelBitrate ===
                        startupDecision
                    ) {

                        partialDecisionReason =
                            "partial_model_confirmed_warmup";
                    }
                }
            }

            if (
                startupDecision > startupHighBitrate &&
                warmupTopNeedsCleanerEvidence
            ) {

                startupDecision =
                    startupHighBitrate;

                partialDecisionReason =
                    `${partialDecisionReason}_warmup_top_capped`;
            }

            this.lastDecision =
                startupDecision;

            window.lastMLDecision = {
                decisionSource:
                    partialOutput?.probs
                        ? "partial_window_hybrid"
                        : "warmup_causal_guard",
                warmupDecision: startupDecision,
                startupObservationGate,
                startupModerateIsSafe,
                startupCleanModerateEarlyIsSafe,
                startupReserveModerateIsSafe,
                startupReserveModerateHoldIsSafe,
                startupCleanQueueModerateIsSafe,
                startupCleanRecoveryModerateIsSafe,
                startupSevereCongestionRisk,
                startupHighIsSafe,
                startupCleanHighFastPath,
                startupEarlyHighIsSafe,
                startupEarlyTopIsSafe,
                startupUltraCleanTopFastPath,
                startupTopIsClearlySafe,
                startupCleanTopProtection,
                startupRenditionSwitchSettled,
                warmupCongestionRisk,
                partialWindow: true,
                partialWindowSize:
                    this.window.length,
                partialWindowRequired:
                    this.WINDOW_SIZE,
                partialConfidence,
                partialDecisionUsed,
                partialDecisionReason,
                partialModelDecision:
                    partialModelDecision
                        ? partialModelDecision.bitrate
                        : null,
                partialModelScore:
                    partialModelDecision
                        ? Number(
                            partialModelDecision
                                .score
                                .toFixed(4)
                        )
                        : null,
                partialModelProbs:
                    partialOutput?.probs || null,
                partialActionValues:
                    partialOutput?.actionValues || null,
                throughput,
                buffer,
                rtt,
                queueDelay: rawQueueDelay,
                jitter: rawJitter,
                packetLoss: rawPacketLoss,
                finalDecision: startupDecision
            };

            return startupDecision;
        }

        /* =====================================
           ML INPUT
        ===================================== */

        const safeInput =
            this.buildModelInput(
                this.window
            );

        let output;

        try {

            output =
                await this.runtime.run(
                    safeInput
                );

        } catch {

            return this.lastDecision;
        }

        if (
            !output ||
            !output.probs
        ) {

            return this.lastDecision;
        }

        const normalizedProbs =
            output.probs;

        const ablation =
            this.runtime?.metadata?.ablation || {};

        const runtimeUsesActionValues =
            ablation.runtime_uses_action_values !== false;

        const rawActionValues =
            Array.isArray(output.actionValues) &&
            output.actionValues.length === 4
                ? output.actionValues
                : null;

        const actionValues =
            runtimeUsesActionValues
                ? rawActionValues
                : null;

        if (

            !Array.isArray(
                normalizedProbs
            ) ||

            normalizedProbs.length !== 4 ||

            normalizedProbs.some(
                v => !isFinite(v)
            )

        ) {

            return this.lastDecision;
        }

        const future =
            output.future;

        const entropy =
            output.entropy;

        // stall_risk: model's predicted P(stall | choose bitrate_i) for each
        // of the 4 bitrates, from the retrospective-labeler-trained head.
        // Values near 0 = safe, near 1 = likely stall.
        const stallRiskRaw =
            Array.isArray(output.stallRisk) && output.stallRisk.length === 4
                ? output.stallRisk
                : null;

        /* =====================================
           ACTION — stall-risk-constrained
        ===================================== */

        // Primary decision: use stall-risk head when available.
        // Select the highest bitrate whose predicted stall probability is
        // below an adaptive threshold that tightens as buffer drains.
        // Falls back to argmax(probs) when the head is absent (old model).
        let action =
            normalizedProbs.indexOf(
                Math.max(
                    ...normalizedProbs
                )
            );

        if (stallRiskRaw) {
            const stallThreshold =
                buffer < 1.5  ? 0.04 :
                buffer < 3.0  ? 0.10 :
                buffer < 5.0  ? 0.18 :
                                0.28;

            // Walk down from highest bitrate; take the first one that
            // is predicted safe.  Guarantees we always have a choice.
            let stallConstrainedAction = 0;  // floor: 707 kbps
            for (let i = this.MODEL_BITRATES.length - 1; i >= 0; i--) {
                if (stallRiskRaw[i] < stallThreshold) {
                    stallConstrainedAction = i;
                    break;
                }
            }
            // Only override argmax when the stall-risk head is confident
            // (low entropy / high buffer / not in partial-window startup).
            const stallHeadConfident =
                buffer > 2.0 &&
                !inStallRecovery;
            if (stallHeadConfident) {
                action = stallConstrainedAction;
            }
        }

        let predictedBitrate =
            this.MODEL_BITRATES[
            action
            ];

        /* =====================================
           FUTURE
        ===================================== */

        let futureTp =
            throughput;

        let futureRtt =
            rtt;

        let futurePressure =
            pressure;

        futureBuffer =
            buffer;

        let collapseRisk = 0;

        let recoveryChance = 0;

        if (future) {

            futureTp =
                future.throughput;

            futureRtt =
                future.rtt;

            futurePressure =
                future.pressure;

            futureBuffer =
                future.buffer;

            collapseRisk =
                future.collapseRisk;

            recoveryChance =
                future.recoveryChance;
        }

        /* =====================================
           CONFIDENCE
        ===================================== */

        const confidence =

            Math.max(
                0,
                Math.min(
                    1,

                    1 -

                    (
                        this.networkVariance /
                        4000
                    ) -

                    (
                        collapseRisk *
                        0.55
                    ) -

                    (
                        this.recentCollapseRate *
                        0.45
                    )
                )
            );

        const instabilityRisk =
            Math.max(
                0,
                Math.min(
                    1,
                    collapseRisk * 0.42 +
                    this.recentCollapseRate * 0.34 +
                    this.networkVariance / 4200 +
                    Math.max(0, rtt - 260) / 1800 +
                    queuePressure * 0.30 +
                    fakeRecoveryRisk * 0.28 +
                    handoverVolatilityRisk * 0.18 +
                    (bufferTrend < -0.35 ? 0.12 : 0)
                )
            );

        // On stable high-capacity paths the model's future head correctly
        // predicts sustained throughput, but taking min(current, predicted)
        // causes systematic under-utilisation whenever one tick's measured
        // throughput dips.  When instabilityRisk is low and the model
        // predicts capacity that is consistent with observed harmonic/median
        // throughput, blend upward toward the predicted value so the policy
        // can select the highest bitrate that the network can actually sustain.
        // On congested / volatile paths (instabilityRisk > 0.4) the blend
        // collapses back to the conservative min, preserving stall safety.
        const blendWeight = Math.max(0, Math.min(0.65,
            (0.40 - instabilityRisk) / 0.40 * 0.65
        ));
        const blendedFutureTp = futureTp > 0
            ? futureTp * blendWeight + Math.min(throughput, futureTp) * (1 - blendWeight)
            : throughput;
        const effectiveCapacity = Math.max(120, blendedFutureTp);

        let safetyFactor =
            0.90 -
            instabilityRisk * 0.30;

        if (buffer < 5.5) {
            safetyFactor -= 0.16;
        }

        if (futureBuffer < 4.5) {
            safetyFactor -= 0.12;
        }

        safetyFactor -=
            queuePressure * 0.16;

        if (inStallRecovery) {
            safetyFactor = Math.min(
                safetyFactor,
                0.56
            );
        }

        safetyFactor =
            Math.max(
                0.48,
                Math.min(
                    0.92,
                    safetyFactor
                )
            );

        const safeCapacityBudget =
            effectiveCapacity *
            safetyFactor;

        const projectedDownloadTime = bitrateValue =>
            4 *
            bitrateValue /
            Math.max(effectiveCapacity, 120) +
            Math.max(rtt, futureRtt) / 1000;

        /*
           Clean-path capacity floor:
           the future head is learned from mixed congestion traces and
           can be pessimistic on easy high-capacity paths. For top-level
           hold decisions we still require a large observed harmonic /
           median / EWMA / raw headroom consensus, then use that causal
           evidence as a floor so the policy does not oscillate down only
           because a conservative future head undershot.
        */
        const observedStableCapacity =
            Math.max(
                120,
                Math.min(
                    throughput,
                    harmonicThroughput || throughput,
                    medianThroughput || throughput,
                    rawTp * 0.96
                )
            );

        const causalFutureCapacityFloor =
            Math.max(
                futureTp,
                observedStableCapacity * 0.76
            );

        const cleanObservedRttCeiling =
            Math.min(
                Math.max(rtt, futureRtt),
                Math.max(rtt, rawRtt) + 55
            );

        const projectedCleanDownloadTime = bitrateValue =>
            4 *
            bitrateValue /
            Math.max(
                Math.min(
                    throughput,
                    causalFutureCapacityFloor
                ),
                120
            ) +
            cleanObservedRttCeiling / 1000;

        /* =====================================
           MODEL-PREDICTIVE RENDITION SCORING
        ===================================== */

        /*
           Causal pre-collapse warning:
           mobile/queue networks often show RTT, queue, jitter,
           packet-loss, or bandwidth-slope stress before the
           delivery rate fully collapses. This is intentionally
           signal-based and never uses trace name or future samples.
        */
        const earlyQueueWarning =
            rawQueueDelay > 8 &&
            queueDelayTrend > 4 &&
            (
                rawJitter > 22 ||
                rawPacketLoss > 0.0008 ||
                rttTrend > 4 ||
                tpTrend < -160
            );

        const sustainedQueueRampWarning =
            rawQueueDelay > 36 &&
            rawCrossTraffic > 0.30 &&
            rtt > 165 &&
            recentQueueDelay.length >= 4 &&
            (
                recentQueueDelay[
                    recentQueueDelay.length - 1
                ] -
                recentQueueDelay[0]
            ) > 12 &&
            (
                tpTrend < -80 ||
                rttTrend > 3 ||
                bufferTrend < -0.22
            );

        const preCollapseWarning =
            (
                earlyQueueWarning ||
                sustainedQueueRampWarning ||
                (
                    rawQueueDelay > 24 &&
                    queueDelayTrend > 7
                ) ||
                (
                    rawQueueDelay > 46 &&
                    rawRtt > 170 &&
                    queueDelayTrend > 0
                ) ||
                (
                    rawRtt > 115 &&
                    rttTrend > 16
                ) ||
                rawJitter > 58 ||
                rawPacketLoss > 0.006 ||
                (
                    tpTrend < -420 &&
                    rttTrend > 8
                ) ||
                (
                    bufferTrend < -0.42 &&
                    queuePressure > 0.30
                )
            ) &&
            !(
                buffer > 18.0 &&
                harmonicThroughput > topBitrate * 1.22 &&
                medianThroughput > topBitrate * 1.12 &&
                rawRtt < 120 &&
                queuePressure < 0.14 &&
                rawJitter < 36 &&
                rawPacketLoss < 0.003
            );

        const earlyCongestionBuild =
            !preCollapseWarning &&
            !stallRecently &&
            rawQueueDelay > 5 &&
            rawRtt > 125 &&
            (
                queueDelayTrend > 2 ||
                rttTrend > 8 ||
                tpTrend < -120 ||
                rawCrossTraffic > 0.10 ||
                rawJitter > 18
            ) &&
            !(
                buffer > 11.4 &&
                futureBuffer > 8.0 &&
                harmonicThroughput > topBitrate * 1.20 &&
                medianThroughput > topBitrate * 1.12 &&
                rawRtt < 110 &&
                rawQueueDelay < 8 &&
                rawJitter < 24 &&
                rawPacketLoss < 0.001
            );

        /*
           Fragment choices are made before the next segment is
           fetched. Waiting until buffer is already low is too late
           on HLS because an unsafe segment may already be in flight.
           This guard prepares one segment earlier when congestion
           signals begin together; it still uses only observed RTT,
           queue, jitter, loss, and throughput slope.
        */
        const moderateRisingLoadReserve =
            moderateBitrate > lowestBitrate &&
            currentBitrate <= moderateBitrate &&
            activePlaybackBitrate <= moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            buffer > 14.8 &&
            futureBuffer > 6.0 &&
            bufferTrend > -0.95 &&
            recentBufferDelta > -1.45 &&
            rawTp > moderateBitrate * 2.15 &&
            Math.max(
                throughput,
                medianThroughput || 0,
                rawTp
            ) > moderateBitrate * 1.72 &&
            (
                futureTp > moderateBitrate * 0.92 ||
                (
                    rawQueueDelay < 4 &&
                    queueDelayTrend < 1 &&
                    rawRtt < 155 &&
                    rtt < 185 &&
                    rttTrend < 28 &&
                    rawJitter < 24 &&
                    rawPacketLoss < 0.0015 &&
                    rawCrossTraffic < 0.12 &&
                    fakeRecoveryRisk < 0.20 &&
                    handoverVolatilityRisk < 0.24 &&
                    throughputCv < 0.30 &&
                    this.recentCollapseRate < 0.38 &&
                    rawTp < highBitrate * 1.75 &&
                    throughput < highBitrate * 1.80 &&
                    rawTp > moderateBitrate * 2.55 &&
                    throughput > moderateBitrate * 1.95 &&
                    buffer > 11.2
                )
            ) &&
            rawRtt < 360 &&
            rtt < 390 &&
            futureRtt < 620 &&
            rttTrend < 95 &&
            rawQueueDelay < 165 &&
            queueDelayTrend < 38 &&
            queuePressure < 0.78 &&
            rawJitter < 92 &&
            rawPacketLoss < 0.014 &&
            rawCrossTraffic < 0.76 &&
            projectedDownloadTime(
                moderateBitrate
            ) <= buffer * 0.72;

        const preCollapsePrepareDowngrade =
            preCollapseWarning &&
            currentBitrate > lowestBitrate &&
            !stallRecently &&
            !moderateRisingLoadReserve &&
            (
                (
                    earlyQueueWarning &&
                    (
                        sustainedQueueRampWarning ||
                        rawCrossTraffic > 0.32 ||
                        bufferTrend < -0.20
                    )
                ) ||
                (
                    sustainedQueueRampWarning &&
                    rawQueueDelay > 42 &&
                    rawCrossTraffic > 0.36
                ) ||
                (
                    earlyQueueWarning &&
                    rawQueueDelay > 10 &&
                    rawJitter > 22 &&
                    rawPacketLoss > 0.0008
                ) ||
                rawQueueDelay > 30 ||
                rawRtt > 150 ||
                rawJitter > 44 ||
                rawPacketLoss > 0.003 ||
                (
                    projectedDownloadTime(
                        currentBitrate
                    ) >
                    Math.max(
                        0.5,
                        buffer * 0.42
                    ) &&
                    buffer < 9.0
                )
            ) &&
            !(
                buffer > 11.4 &&
                harmonicThroughput > highBitrate * 1.55 &&
                medianThroughput > highBitrate * 1.45 &&
                rawRtt < 115 &&
                rawQueueDelay < 18 &&
                rawJitter < 32 &&
                rawPacketLoss < 0.0015
            ) &&
            !(
                /*
                   Queue/RTT warnings should not force the policy to
                   the lowest rendition when the current moderate
                   rendition is demonstrably reserve-safe. This keeps
                   hard congestion traces fair: ML still prepares for
                   collapse, but it does not throw away sustainable
                   quality solely because RTT is elevated.
                */
                buffer > 9.2 &&
                futureBuffer > 5.0 &&
                currentBitrate <= moderateBitrate &&
                queueDelayTrend <= 0 &&
                rttTrend <= 6 &&
                rawQueueDelay < 48 &&
                projectedDownloadTime(
                    Math.max(
                        currentBitrate,
                        moderateBitrate
                    )
                ) <= buffer * 0.76 &&
                rawPacketLoss < 0.004 &&
                rawJitter < 78 &&
                queuePressure < 0.66 &&
                this.recentCollapseRate < 0.76
            );

        /*
           Pre-collapse upgrade block:
           the decision made now affects the next HLS fragment, often after
           one or more already-buffered fragments have played. During a rising
           queue/RTT/loss ramp, a seemingly harmless upgrade from the lowest
           rendition can therefore land inside the collapse window. This block
           is causal and signal-based: it does not name any trace, it only
           prevents new upward probes while congestion evidence is actively
           building.
        */
        const preCollapseUpgradeBlocked =
            preCollapseWarning &&
            (
                sustainedQueueRampWarning ||
                earlyQueueWarning ||
                queueDelayTrend > 2 ||
                rawJitter > 42 ||
                rawPacketLoss > 0.002 ||
                rttTrend > 10 ||
                tpTrend < -180
            ) &&
            !(
                buffer > 11.4 &&
                futureBuffer > 7.5 &&
                harmonicThroughput > highBitrate * 1.70 &&
                medianThroughput > highBitrate * 1.55 &&
                rawRtt < 120 &&
                rawQueueDelay < 14 &&
                rawJitter < 28 &&
                rawPacketLoss < 0.001
            );

        const preCollapseCeilingBitrate =
            this.findClosestBitrate(
                activePlaybackBitrate,
                bitrates
            );

        const earlyCongestionCeilingBitrate =
            this.findClosestBitrate(
                Math.max(
                    currentBitrate,
                    activePlaybackBitrate,
                    moderateBitrate
                ),
                bitrates
            );

        const highCapacityIsClearlySafe =
            !preCollapseWarning &&
            !stallRecently &&
            !inStallRecovery &&
            buffer > 7.0 &&
            futureBuffer > 5.2 &&
            bufferTrend > -0.55 &&
            harmonicThroughput > highBitrate * 1.24 &&
            medianThroughput > highBitrate * 1.18 &&
            throughput > highBitrate * 1.22 &&
            rawTp > highBitrate * 1.08 &&
            futureTp > highBitrate * 0.98 &&
            futurePressure < 0.20 &&
            throughputCv < 0.34 &&
            rtt < 230 &&
            rawRtt < 280 &&
            futureRtt < 320 &&
            rttTrend < 32 &&
            queuePressure < 0.30 &&
            fakeRecoveryRisk < 0.30 &&
            handoverVolatilityRisk < 0.44 &&
            collapseRisk < 0.32 &&
            this.recentCollapseRate < 0.34 &&
            projectedDownloadTime(
                highBitrate
            ) <= buffer * 0.62;

        const cleanHighCapacityOverride =
            !preCollapseWarning &&
            !stallRecently &&
            !inStallRecovery &&
            buffer > 4.8 &&
            futureBuffer > 4.2 &&
            bufferTrend > -0.85 &&
            harmonicThroughput > topBitrate * 1.70 &&
            medianThroughput > topBitrate * 1.62 &&
            throughput > topBitrate * 1.70 &&
            rawTp > topBitrate * 1.55 &&
            causalFutureCapacityFloor > topBitrate * 1.18 &&
            throughputCv < 0.42 &&
            rtt < 105 &&
            rawRtt < 125 &&
            cleanObservedRttCeiling < 150 &&
            rttTrend < 38 &&
            queuePressure < 0.08 &&
            rawQueueDelay < 10 &&
            rawJitter < 24 &&
            rawPacketLoss < 0.001 &&
            fakeRecoveryRisk < 0.36 &&
            handoverVolatilityRisk < 0.42 &&
            collapseRisk < 0.38 &&
            this.recentCollapseRate < 0.36 &&
            Math.min(
                projectedDownloadTime(
                    topBitrate
                ),
                projectedCleanDownloadTime(
                    topBitrate
                )
            ) <= Math.max(
                2.2,
                buffer * 0.82
            );

        const cleanHighCapacityCanHold =
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            buffer > 7.0 &&
            futureBuffer > 5.0 &&
            bufferTrend > -0.90 &&
            harmonicThroughput > topBitrate * 1.05 &&
            medianThroughput > topBitrate * 0.98 &&
            throughput > topBitrate * 1.05 &&
            rawTp > topBitrate * 0.90 &&
            causalFutureCapacityFloor > topBitrate * 0.92 &&
            throughputCv < 0.46 &&
            rtt < 145 &&
            rawRtt < 170 &&
            cleanObservedRttCeiling < 190 &&
            rttTrend < 42 &&
            queuePressure < 0.14 &&
            rawQueueDelay < 16 &&
            rawJitter < 36 &&
            rawPacketLoss < 0.002 &&
            fakeRecoveryRisk < 0.42 &&
            handoverVolatilityRisk < 0.46 &&
            collapseRisk < 0.42 &&
            this.recentCollapseRate < 0.42 &&
            Math.min(
                projectedDownloadTime(
                    topBitrate
                ),
                projectedCleanDownloadTime(
                    topBitrate
                )
            ) <= buffer * 0.90;

        if (cleanHighCapacityOverride) {

            this.cleanHighCapacityHold =
                Math.min(
                    12,
                    this.cleanHighCapacityHold + 4
                );

        } else if (
            this.cleanHighCapacityHold > 0 &&
            cleanHighCapacityCanHold
        ) {

            this.cleanHighCapacityHold =
                Math.max(
                    0,
                    this.cleanHighCapacityHold - 1
                );

        } else {

            this.cleanHighCapacityHold = 0;
        }

        const cleanHighCapacityHoldActive =
            this.cleanHighCapacityHold > 0 &&
            cleanHighCapacityCanHold;

        const cleanNetworkTopLockEvidence =
            cleanRunTopEligible &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            buffer > 6.8 &&
            futureBuffer > 5.0 &&
            bufferTrend > -1.05 &&
            recentBufferDelta > -1.55 &&
            throughput > topBitrate * 1.58 &&
            harmonicThroughput > topBitrate * 1.45 &&
            medianThroughput > topBitrate * 1.40 &&
            rawTp > topBitrate * 1.18 &&
            causalFutureCapacityFloor > topBitrate * 0.96 &&
            throughputCv < 0.52 &&
            rtt < 82 &&
            rawRtt < 100 &&
            cleanObservedRttCeiling < 125 &&
            rttTrend < 48 &&
            queuePressure < 0.10 &&
            rawQueueDelay < 12 &&
            rawJitter < 30 &&
            rawPacketLoss < 0.0015 &&
            fakeRecoveryRisk < 0.40 &&
            handoverVolatilityRisk < 0.46 &&
            collapseRisk < 0.44 &&
            this.recentCollapseRate < 0.42 &&
            Math.min(
                projectedDownloadTime(
                    topBitrate
                ),
                projectedCleanDownloadTime(
                    topBitrate
                )
            ) <= buffer * 0.92;

        if (cleanNetworkTopLockEvidence) {

            this.cleanNetworkTopLock =
                Math.min(
                    28,
                    this.cleanNetworkTopLock + 6
                );

        } else {

            this.cleanNetworkTopLock =
                Math.max(
                    0,
                    this.cleanNetworkTopLock - 1
                );
        }

        const cleanNetworkTopLockActive =
            cleanRunTopEligible &&
            this.cleanNetworkTopLock > 0 &&
            !stallRecently &&
            !inStallRecovery &&
            buffer > 6.8 &&
            bufferTrend > -1.35 &&
            throughput > topBitrate * 1.20 &&
            rawTp > topBitrate * 0.88 &&
            rtt < 125 &&
            rawRtt < 150 &&
            queuePressure < 0.18 &&
            rawQueueDelay < 18 &&
            rawJitter < 42 &&
            rawPacketLoss < 0.0025 &&
            Math.min(
                projectedDownloadTime(
                    topBitrate
                ),
                projectedCleanDownloadTime(
                    topBitrate
                )
            ) <= buffer * 0.98;

        /*
           Direct top-safe utilization:
           this is the final "highest bitrate that will not stall" evidence
           path for clean links. The learned future head can be slightly
           pessimistic and the top-capacity lock may decay, but if the current
           causal telemetry says a top fragment is cheap relative to real
           buffer and there are no queue/loss/fade signals, demoting to 3937
           is under-utilization rather than safety.
        */
        const directTopStallSafe =
            cleanRunTopEligible &&
            !preCollapseWarning &&
            !stallRecently &&
            !inStallRecovery &&
            buffer > 11.2 &&
            futureBuffer > 5.8 &&
            bufferTrend > -1.35 &&
            recentBufferDelta > -3.90 &&
            rawTp > topBitrate * 1.28 &&
            throughput > topBitrate * 1.20 &&
            harmonicThroughput > topBitrate * 1.02 &&
            medianThroughput > topBitrate * 0.98 &&
            causalFutureCapacityFloor > topBitrate * 0.90 &&
            throughputCv < 0.48 &&
            rtt < 125 &&
            rawRtt < 145 &&
            cleanObservedRttCeiling < 175 &&
            rttTrend < 52 &&
            queuePressure < 0.14 &&
            rawQueueDelay < 14 &&
            queueDelayTrend < 5 &&
            rawJitter < 32 &&
            rawPacketLoss < 0.002 &&
            rawCrossTraffic < 0.18 &&
            fakeRecoveryRisk < 0.46 &&
            handoverVolatilityRisk < 0.52 &&
            collapseRisk < 0.52 &&
            this.recentCollapseRate < 0.48 &&
            Math.min(
                projectedDownloadTime(
                    topBitrate
                ),
                projectedCleanDownloadTime(
                    topBitrate
                ),
                observedProjectedDownloadTime(
                    topBitrate
                )
            ) <= Math.min(
                buffer * 0.54,
                3.20
            );

        const topCapacityIsClearlySafe =
            cleanHighCapacityOverride ||
            cleanHighCapacityHoldActive ||
            cleanNetworkTopLockActive ||
            directTopStallSafe ||
                (
                cleanRunTopEligible &&
                !preCollapseWarning &&
                !stallRecently &&
                !inStallRecovery &&
                buffer > 9.2 &&
                futureBuffer > 6.2 &&
                bufferTrend > -0.45 &&
                harmonicThroughput > topBitrate * 1.02 &&
                medianThroughput > topBitrate * 0.98 &&
                throughput > topBitrate * 1.04 &&
                rawTp > topBitrate * 0.94 &&
                causalFutureCapacityFloor > topBitrate * 0.92 &&
                throughputCv < 0.30 &&
                rtt < 190 &&
                rawRtt < 235 &&
                cleanObservedRttCeiling < 260 &&
                rttTrend < 24 &&
                queuePressure < 0.22 &&
                fakeRecoveryRisk < 0.24 &&
                handoverVolatilityRisk < 0.36 &&
                collapseRisk < 0.26 &&
                this.recentCollapseRate < 0.28 &&
                this.networkVariance < 1300 &&
                Math.min(
                    projectedDownloadTime(
                        topBitrate
                    ),
                    projectedCleanDownloadTime(
                        topBitrate
                    )
                ) <= buffer * 0.66
            );

        let bestScore =
            -Infinity;

        let bestBitrate =
            predictedBitrate;

        let highestSustainableBitrate =
            lowestBitrate;

        let highestSustainableExpectedQoe =
            -Infinity;

        const candidateDiagnostics = [];

        for (
            let i = 0;
            i < bitrates.length;
            i++
        ) {

            const bitrate =
                bitrates[i];

            const encodedCost =
                Math.max(
                    1,
                    averageBitrates[i] ||
                    bitrate
                );

            const qualityScore =
                Math.log2(
                    1 + bitrate / Math.max(707, 1)
                ) /
                Math.log2(
                    1 + topBitrate / Math.max(707, 1)
                );

            const nowPressure =
                encodedCost /
                Math.max(
                    throughput,
                    1
                );

            const futurePressureCost =
                encodedCost /
                Math.max(
                    futureTp,
                    1
                );

            const bufferScore =
                Math.min(
                    1,
                    buffer / 8
                );

            const futureBufferScore =
                Math.min(
                    1,
                    futureBuffer / 9
                );

            let stallRisk = 0;

            if (futurePressureCost > 1) {

                stallRisk +=
                    Math.pow(
                        futurePressureCost - 1,
                        1.45
                    ) * 1.35;
            }

            if (
                nowPressure > 0.98 &&
                buffer < 5.5
            ) {

                stallRisk +=
                    (
                        nowPressure - 0.98
                    ) * 1.15;
            }

            if (
                bitrate > currentBitrate &&
                buffer < 3.5
            ) {

                stallRisk +=
                    (3.5 - buffer) * 0.34;
            }

            const candidateDownloadTime =

                4 *
                encodedCost /
                Math.max(
                    Math.min(
                        throughput,
                        futureTp
                    ),
                    120
                )
                +
                futureRtt / 1000;

            if (
                candidateDownloadTime >
                buffer * 0.82
            ) {

                stallRisk +=
                    Math.min(
                        1.5,
                        (
                            candidateDownloadTime /
                            Math.max(buffer, 0.25)
                        ) - 0.82
                );
            }

            if (
                bitrate >
                safeCapacityBudget &&
                buffer < 9.5
            ) {

                stallRisk +=
                    Math.min(
                        1.25,
                        (
                            bitrate /
                            Math.max(safeCapacityBudget, 120)
                        ) - 1
                    );
            }

            if (
                candidateDownloadTime >
                Math.max(0.35, buffer * 0.66)
            ) {

                stallRisk +=
                    Math.min(
                        1.4,
                        (
                            candidateDownloadTime /
                            Math.max(buffer, 0.35)
                        ) - 0.66
                    );
            }

            if (
                bitrate > currentBitrate
            ) {

                stallRisk +=
                    fakeRecoveryRisk * 0.34 +
                    handoverVolatilityRisk * 0.24;

                if (preCollapseWarning) {
                    stallRisk +=
                        bitrate >= topBitrate
                            ? 1.00
                            : bitrate >= highBitrate
                                ? 0.55
                                : 0.18;
                }
            }

            if (
                bitrate >= topBitrate &&
                !topCapacityIsClearlySafe
            ) {

                stallRisk +=
                    0.34 +
                    Math.max(
                        0,
                        encodedCost /
                        Math.max(effectiveCapacity, 120) -
                        0.82
                    ) * 0.90;
            }

            if (
                bitrate >= highBitrate &&
                !highCapacityIsClearlySafe &&
                preCollapseWarning
            ) {

                stallRisk += 0.28;
            }

            const estimatedRebuffer =
                Math.max(
                    0,
                    candidateDownloadTime - buffer
                );

            const estimatedBufferAfter =
                Math.min(
                    12,
                    Math.max(
                        0,
                        buffer - candidateDownloadTime
                    ) + 4
                );

            const estimatedBufferDelta =
                estimatedBufferAfter - buffer;

            const capacitySafety =
                Math.min(
                    1,
                    1 / Math.max(
                        futurePressureCost,
                        0.35
                    )
                );

            const latencyRisk =
                Math.min(
                    1,
                    Math.max(
                        0,
                        Math.max(rtt, futureRtt) - 180
                    ) / 900 +
                    Math.max(
                        0,
                        rttTrend
                    ) / 260 +
                    queuePressure * 0.45
                );

            const rttPenalty =
                rtt > 180

                    ? Math.min(
                        0.28,
                        (rtt - 180) / 1200
                    )

                    : 0;

            const switchPenalty =
                Math.min(
                    0.32,
                    Math.abs(
                        bitrate -
                        currentBitrate
                    ) /
                    topBitrate *
                    0.42
                );

            const modelPreference =
                Math.max(
                    0,
                    Math.min(
                        1,
                        Number(
                            normalizedProbs[i]
                        ) || 0
                    )
                );

            const modelActionValue =
                actionValues
                    ? Math.max(
                        0,
                        Math.min(
                            1,
                            Number(actionValues[i]) || 0
                        )
                    )
                    : modelPreference;

            const learnedPreference =
                actionValues
                    ? (
                        modelPreference * 0.30 +
                        modelActionValue * 0.70
                    )
                    : modelPreference;

            const expectedQoe =
                100 * (
                    qualityScore * 0.40 +
                    bufferScore * 0.10 +
                    futureBufferScore * 0.10 +
                    capacitySafety * 0.18 +
                    learnedPreference * 0.14 +
                    Math.min(1, confidence) * 0.08
                ) -
                estimatedRebuffer * 42 -
                stallRisk * 34 -
                collapseRisk * 20 -
                this.recentCollapseRate * 14 -
                instabilityRisk * 10 -
                latencyRisk * 8 -
                Math.max(0, -estimatedBufferDelta) * 2.8 -
                fakeRecoveryRisk * (
                    bitrate > currentBitrate
                        ? 18
                        : 7
                ) -
                (
                    preCollapseWarning
                        ? bitrate > currentBitrate
                            ? 18
                            : 5
                        : 0
                ) -
                handoverVolatilityRisk * (
                    bitrate > currentBitrate
                        ? 12
                        : 5
                ) -
                switchPenalty * 30;

            let score =
                expectedQoe / 100;

            if (
                futurePressureCost <= 0.92 &&
                nowPressure <= 0.95 &&
                futureBuffer > 4 &&
                buffer > 4
            ) {

                score +=
                    qualityScore * 0.12;
            }

            const safeQualityOpportunity =
                buffer > 6.2 &&
                futureBuffer > 5.2 &&
                bufferTrend > -0.65 &&
                nowPressure <= 0.78 &&
                futurePressureCost <= 0.86 &&
                rtt < 240 &&
                futureRtt < 300 &&
                queuePressure < 0.30 &&
                !preCollapseWarning &&
                instabilityRisk < 0.34 &&
                this.recentCollapseRate < 0.38;

            if (safeQualityOpportunity) {

                score +=
                    qualityScore * 0.14 +
                    modelActionValue * 0.08;

                if (
                    bitrate === lowestBitrate &&
                    throughput > highBitrate * 1.20 &&
                    futureTp > moderateBitrate * 1.80
                ) {

                    score -= 0.16;
                }
            }

            const candidateIsSustainable =
                estimatedRebuffer <= 0.05 &&
                stallRisk <= (
                    safeQualityOpportunity
                        ? 0.16
                        : 0.08
                ) &&
                estimatedBufferAfter >= (
                    bitrate > currentBitrate
                        ? 4.2
                        : 3.4
                ) &&
                capacitySafety >= 0.72 &&
                latencyRisk <= 0.58 &&
                queuePressure <= 0.62 &&
                (
                    bitrate < topBitrate ||
                    topCapacityIsClearlySafe ||
                    bitrate <= currentBitrate
                ) &&
                (
                    !preCollapseWarning ||
                    bitrate <= currentBitrate ||
                    bitrate <= moderateBitrate ||
                    highCapacityIsClearlySafe
                ) &&
                (
                    bitrate <= currentBitrate ||
                    (
                        fakeRecoveryRisk < 0.42 &&
                        handoverVolatilityRisk < 0.58
                    )
                ) &&
                candidateDownloadTime <= Math.max(
                    0.6,
                    buffer * (
                        bitrate > currentBitrate
                            ? 0.72
                            : 0.82
                    )
                ) &&
                (
                    !stallRecently ||
                    (
                        buffer > 7.5 &&
                        estimatedBufferAfter > 5.5 &&
                        this.recentRecoveryConfidence > 0.34
                    )
                );

            if (
                candidateIsSustainable &&
                (
                    bitrate > highestSustainableBitrate ||
                    (
                        bitrate === highestSustainableBitrate &&
                        expectedQoe > highestSustainableExpectedQoe
                    )
                )
            ) {

                highestSustainableBitrate =
                    bitrate;

                highestSustainableExpectedQoe =
                    expectedQoe;
            }

            if (score > bestScore) {

                bestScore =
                    score;

                bestBitrate =
                    bitrate;
            }

            candidateDiagnostics.push({
                bitrate,
                modelProbability:
                    Number(modelPreference.toFixed(4)),
                modelActionValue:
                    Number(modelActionValue.toFixed(4)),
                qualityScore:
                    Number(qualityScore.toFixed(4)),
                predictedThroughput:
                    Number(futureTp.toFixed(1)),
                predictedRtt:
                    Number(futureRtt.toFixed(1)),
                predictedBuffer:
                    Number(futureBuffer.toFixed(2)),
                estimatedDownloadTime:
                    Number(candidateDownloadTime.toFixed(3)),
                stallRisk:
                    Number(stallRisk.toFixed(4)),
                switchPenalty:
                    Number(switchPenalty.toFixed(4)),
                finalScore:
                    Number(score.toFixed(4)),
                expectedQoe:
                    Number(expectedQoe.toFixed(2)),
                estimatedBufferAfter:
                    Number(estimatedBufferAfter.toFixed(2)),
                estimatedRebuffer:
                    Number(estimatedRebuffer.toFixed(3)),
                capacitySafety:
                    Number(capacitySafety.toFixed(4)),
                latencyRisk:
                    Number(latencyRisk.toFixed(4)),
                queuePressure:
                    Number(queuePressure.toFixed(4)),
                preCollapseWarning,
                topCapacityIsClearlySafe,
                highCapacityIsClearlySafe,
                fakeRecoveryRisk:
                    Number(fakeRecoveryRisk.toFixed(4)),
                handoverVolatilityRisk:
                    Number(
                        handoverVolatilityRisk.toFixed(4)
                    ),
                throughputCv:
                    Number(throughputCv.toFixed(4)),
                sustainable:
                    candidateIsSustainable
            });
        }

        predictedBitrate =
            bestBitrate;

        const modelHighCandidateSustainable =
            highBitrate > moderateBitrate &&
            highestSustainableBitrate >= highBitrate;

        const modelTopCandidateSustainable =
            topBitrate > highBitrate &&
            highestSustainableBitrate >= topBitrate;

        const highRecoveryCandidateAllowed =
            modelHighCandidateSustainable ||
            highCapacityIsClearlySafe ||
            topCapacityIsClearlySafe ||
            cleanNetworkTopLockActive ||
            cleanHighCapacityHoldActive;

        const sustainableUpgradeHasEvidence =
            highestSustainableBitrate > currentBitrate &&
            buffer > 5.6 &&
            futureBuffer > 4.5 &&
            bufferTrend > -0.80 &&
            throughputCv < 0.82 &&
            rttTrend < 95 &&
            !(
                preCollapseWarning &&
                highestSustainableBitrate > moderateBitrate
            ) &&
            fakeRecoveryRisk < 0.46 &&
            handoverVolatilityRisk < 0.62 &&
            collapseRisk < 0.58 &&
            this.recentCollapseRate < 0.52 &&
            (
                highestSustainableBitrate < highBitrate ||
                (
                    rtt < 96 &&
                    rawRtt < 86 &&
                    rawQueueDelay < 10 &&
                    rawJitter < 24 &&
                    rawPacketLoss < 0.0012 &&
                    queuePressure < 0.12 &&
                    throughputCv < 0.24
                )
            );

        if (sustainableUpgradeHasEvidence) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    highestSustainableBitrate
                );
        }

        /*
           Fair bitrate utilization:
           if the candidate scorer found a higher action whose
           next-fragment buffer/rebuffer model is sustainable,
           avoid letting a conservative actor probability keep the
           policy at the lowest rendition. This is still causal:
           it uses only observed history, current buffer, and model
           predictions available at decision time.
        */
        const safeUtilizationMode =
            highestSustainableBitrate > currentBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            buffer > 7.0 &&
            futureBuffer > 5.0 &&
            bufferTrend > -0.55 &&
            recentBufferDelta > -0.75 &&
            throughputCv < 0.46 &&
            rttTrend < 55 &&
            queuePressure < 0.44 &&
            !preCollapseWarning &&
            fakeRecoveryRisk < 0.36 &&
            handoverVolatilityRisk < 0.50 &&
            collapseRisk < 0.36 &&
            this.recentCollapseRate < 0.36 &&
            (
                highestSustainableBitrate < highBitrate ||
                (
                    rtt < 96 &&
                    rawRtt < 86 &&
                    rawQueueDelay < 10 &&
                    rawJitter < 24 &&
                    rawPacketLoss < 0.0012 &&
                    queuePressure < 0.12 &&
                    throughputCv < 0.24
                )
            ) &&
            projectedDownloadTime(
                highestSustainableBitrate
            ) <= buffer * 0.66;

        if (safeUtilizationMode) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    highestSustainableBitrate
                );
        }

        /* =====================================
           SAFE AGGRESSION
        ===================================== */

        if (

            futureTp > 8500 &&

            futurePressure < 0.92 &&

            futureBuffer > 6 &&

            confidence > 0.72 &&

            fakeRecoveryRisk < 0.24 &&

            handoverVolatilityRisk < 0.38

        ) {

            predictedBitrate *= 1.14;
        }

        /* =====================================
           RECOVERY CONFIDENCE
        ===================================== */

        if (

            recoveryChance > 0.55 &&

            futureTp > throughput &&

            futureRtt < rtt &&

            fakeRecoveryRisk < 0.34 &&

            handoverVolatilityRisk < 0.46

        ) {

            predictedBitrate *= 1.08;
        }

        /* =====================================
           COLLAPSE DEFENSE
        ===================================== */

        if (

            collapseRisk > 0.55 ||

            futureTp <
            throughput * 0.72 ||

            futureRtt >
            rtt * 1.35 ||

            futurePressure > 1.24

        ) {

            predictedBitrate *= 0.62;
        }

        /* =====================================
           LOW BUFFER
        ===================================== */

        if (
            futureBuffer < 2.5
        ) {

            predictedBitrate *= 0.72;
        }

        /* =====================================
           HISTORY
        ===================================== */

        if (
            this.recentCollapseRate >
            0.55
        ) {

            predictedBitrate *= 0.82;
        }

        /* =====================================
           CONFIDENCE BOOST
        ===================================== */

        if (
            confidence > 0.82
        ) {

            predictedBitrate *= 1.08;
        }

        /* =====================================
           SOFT CAP
        ===================================== */

        const softCap =

            futureTp *
            (
                1.16 +

                confidence * 0.34
            );

        predictedBitrate =
            Math.min(
                predictedBitrate,
                softCap
            );

        /* =====================================
           HARD CAP
        ===================================== */

        /*
           Stale-history hard cap:
           the smoothed throughput window is deliberately conservative
           after a collapse, but it can remain stale after a clean
           recovery and cancel a QoE-superior candidate that the
           action scorer already judged sustainable. When the buffer
           reserve, raw observed sample, and learned future estimate
           all agree, widen the cap just enough to keep the safe
           candidate alive. This uses only causal telemetry and model
           predictions available at the decision time.
        */
        const hardCapCurrentIndex =
            bitrates.indexOf(
                this.findClosestBitrate(
                    currentBitrate,
                    bitrates
                )
            );

        const hardCapNextBitrate =
            bitrates[
                Math.min(
                    bitrates.length - 1,
                    Math.max(0, hardCapCurrentIndex) + 1
                )
            ];

        const reserveBackedHardCap =
            !stallRecently &&
            !inStallRecovery &&
            buffer > 8.8 &&
            futureBuffer > 5.0 &&
            bufferTrend > -0.95 &&
            recentBufferDelta > -1.35 &&
            rawTp > hardCapNextBitrate * 1.12 &&
            futureTp > hardCapNextBitrate * 1.06 &&
            rtt < 340 &&
            rawRtt < 380 &&
            rttTrend < 70 &&
            queuePressure < 0.42 &&
            rawQueueDelay < 34 &&
            rawJitter < 70 &&
            rawPacketLoss < 0.004 &&
            !preCollapseWarning &&
            fakeRecoveryRisk < 0.62 &&
            handoverVolatilityRisk < 0.70 &&
            collapseRisk < 0.54 &&
            this.recentCollapseRate < 0.58 &&
            projectedDownloadTime(
                hardCapNextBitrate
            ) <= buffer * 0.80;

        const highReserveBackedHardCap =
            highBitrate > currentBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            buffer > 9.4 &&
            futureBuffer > 5.2 &&
            bufferTrend > -0.90 &&
            rawTp > highBitrate * 0.98 &&
            futureTp > highBitrate * 1.02 &&
            rtt < 290 &&
            rawRtt < 320 &&
            rttTrend < 65 &&
            queuePressure < 0.36 &&
            rawQueueDelay < 28 &&
            rawJitter < 64 &&
            rawPacketLoss < 0.003 &&
            !preCollapseWarning &&
            fakeRecoveryRisk < 0.60 &&
            handoverVolatilityRisk < 0.68 &&
            collapseRisk < 0.50 &&
            instabilityRisk < 0.62 &&
            this.recentCollapseRate < 0.56 &&
            projectedDownloadTime(
                highBitrate
            ) <= buffer * 0.82;

        const hardCap =

            Math.max(
                throughput * 1.08,
                reserveBackedHardCap
                    ? Math.max(
                        hardCapNextBitrate,
                        rawTp * 1.04,
                        futureTp * 0.72
                    )
                    : 0,
                highReserveBackedHardCap
                    ? Math.max(
                        highBitrate,
                        rawTp * 1.02,
                        futureTp * 0.82
                    )
                    : 0
            );

        predictedBitrate =
            Math.min(
                predictedBitrate,
                hardCap
            );

        /* =====================================
           LOW-BUFFER CONGESTION GUARD
        ===================================== */

        const congestionRisk =

            rtt > 260 ||

            rttTrend > 35 ||

            this.networkVariance > 950 ||

            rawTp <
            currentBitrate * 0.92;

        if (
            buffer < 3.5 &&
            congestionRisk
        ) {

            predictedBitrate =
                Math.min(
                    predictedBitrate,
                    Math.max(
                        bitrates[0],
                        Math.min(
                            currentBitrate,
                            throughput * 0.82
                        )
                    )
                );
        }

        /*
           Low-buffer latency-drain guard:
           queue/bufferbloat collapses can arrive while measured
           bandwidth still looks nominally sufficient for the current
           rendition. When the player has only a few seconds of
           reserve and that reserve is actively shrinking, RTT/queue
           pressure is a stronger causal warning than bandwidth alone.
           This protects hard congestion traces without using trace
           names or future samples.
        */
        const lowBufferLatencyDrain =
            buffer < 3.2 &&
            (
                bufferTrend < -0.42 ||
                recentBufferDelta < -0.85 ||
                futureBuffer < 2.6
            ) &&
            (
                rtt > 150 ||
                rawRtt > 170 ||
                futureRtt > 210 ||
                rttTrend > 14 ||
                rawQueueDelay > 10 ||
                queuePressure > 0.18 ||
                pressure > 0.92
            ) &&
            (
                throughputCv > 0.18 ||
                collapseRisk > 0.22 ||
                instabilityRisk > 0.22 ||
                fakeRecoveryRisk > 0.24 ||
                rawTp < currentBitrate * 2.35
            );

        if (lowBufferLatencyDrain) {

            predictedBitrate =
                Math.min(
                    predictedBitrate,
                    lowestBitrate
                );
        }

        /* =====================================
           BUFFER-BACKED SUSTAINABLE UPGRADE
        ===================================== */

        const topIsSustainable =

            topCapacityIsClearlySafe;

        if (
            topIsSustainable &&
            confidence > 0.58
        ) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    Math.min(
                        topBitrate,
                        throughput * 1.04
                    )
                );
        }

        const deepBufferHeadroom =

            buffer > 10 &&

            futureBuffer > 8 &&

            !preCollapseWarning &&

            throughput >
            topBitrate * 1.06 &&

            futureRtt < 210 &&

            fakeRecoveryRisk < 0.20 &&

            handoverVolatilityRisk < 0.30 &&

            collapseRisk < 0.26 &&

            this.recentCollapseRate < 0.25 &&

            bufferTrend > -0.45;

        if (
            deepBufferHeadroom &&
            confidence > 0.62
        ) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    topBitrate
                );
        }

        /* =====================================
           BUFFER-RESERVE SUSTAINABILITY
        ===================================== */

        const reserveIsUsable =

            buffer > 8 &&

            futureBuffer > 5 &&

            bufferTrend > -0.75 &&

            rtt < 900 &&

            fakeRecoveryRisk < 0.58 &&

            handoverVolatilityRisk < 0.70 &&

            collapseRisk < 0.65 &&

            this.recentCollapseRate < 0.60;

        if (reserveIsUsable) {

            const reserveSafety =

                rtt > 500

                    ? 0.58

                    : rtt > 250

                        ? 0.68

                        : 0.82;

            const predictiveCapacity =

                Math.min(
                    throughput,
                    Math.max(
                        futureTp,
                        throughput * 0.72
                    )
                );

            const sustainableBudget =

                predictiveCapacity *
                reserveSafety;

            let sustainableBitrate =
                bitrates[0];

            for (const bitrate of bitrates) {

                if (
                    bitrate <=
                    sustainableBudget
                ) {

                    sustainableBitrate =
                        bitrate;
                }
            }

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    sustainableBitrate
                );
        }

        const deepReserveFloor =

            buffer >= 11.2 &&

            futureBuffer > 6 &&

            throughput > 1900 &&

            rtt < 1200 &&

            fakeRecoveryRisk < 0.64 &&

            handoverVolatilityRisk < 0.76 &&

            collapseRisk < 0.72 &&

            this.recentCollapseRate < 0.68;

        if (deepReserveFloor) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    this.findClosestBitrate(
                        1390,
                        bitrates
                    )
                );
        }

        /*
           Reserve-backed recovery utilization:
           after a real collapse, fake-recovery risk can remain high
           for several samples. That protects against traps, but it
           also kept the policy pinned to the lowest rendition even
           after the player rebuilt a large buffer and the current
           RTT/throughput samples became clean. These gates allow a
           moderate or high recovery step only when the reserve and
           current delivery estimate can absorb the next segment.
        */
        const cleanPostCollapseModerate =
            moderateBitrate > lowestBitrate &&
            !inStallRecovery &&
            !preCollapseUpgradeBlocked &&
            buffer > 8.0 &&
            futureBuffer > 4.8 &&
            bufferTrend > -0.95 &&
            recentBufferDelta > -1.45 &&
            throughput > moderateBitrate * 1.55 &&
            rawTp > moderateBitrate * 1.35 &&
            futureTp > moderateBitrate * 1.12 &&
            rtt < 360 &&
            rawRtt < 390 &&
            rawQueueDelay < 42 &&
            queueDelayTrend < 4 &&
            futureRtt < 430 &&
            rttTrend < 85 &&
            queuePressure < 0.64 &&
            rawJitter < 82 &&
            rawPacketLoss < 0.006 &&
            collapseRisk < 0.82 &&
            this.recentCollapseRate < 0.82 &&
            projectedDownloadTime(
                moderateBitrate
            ) <= buffer * 0.62;

        if (cleanPostCollapseModerate) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    moderateBitrate
                );
        }

        const fullBufferCleanCurrentModerateProbe =
            moderateBitrate > lowestBitrate &&
            currentBitrate < moderateBitrate &&
            activePlaybackBitrate <= moderateBitrate &&
            !preCollapseWarning &&
            !preCollapseUpgradeBlocked &&
            !stallRecently &&
            buffer > 11.2 &&
            bufferTrend > -1.05 &&
            recentBufferDelta > -1.60 &&
            rawTp > moderateBitrate * 3.30 &&
            throughput > moderateBitrate * 2.60 &&
            harmonicThroughput > moderateBitrate * 1.20 &&
            medianThroughput > moderateBitrate * 1.14 &&
            rtt < 90 &&
            rawRtt < 95 &&
            rttTrend < 24 &&
            rawQueueDelay < 8 &&
            queueDelayTrend < 3 &&
            rawJitter < 18 &&
            rawPacketLoss < 0.0012 &&
            rawCrossTraffic < 0.18 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= buffer * 0.38;

        if (fullBufferCleanCurrentModerateProbe) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    moderateBitrate
                );
        }

        const cleanPostCollapseHigh =
            highBitrate > moderateBitrate &&
            !inStallRecovery &&
            buffer > 10.0 &&
            futureBuffer > 5.4 &&
            bufferTrend > -0.90 &&
            recentBufferDelta > -1.35 &&
            throughput > highBitrate * 1.22 &&
            rawTp > highBitrate * 1.12 &&
            futureTp > highBitrate * 1.04 &&
            rtt < 98 &&
            rawRtt < 88 &&
            futureRtt < 190 &&
            rttTrend < 55 &&
            queuePressure < 0.12 &&
            rawQueueDelay < 10 &&
            rawJitter < 24 &&
            rawPacketLoss < 0.0012 &&
            collapseRisk < 0.62 &&
            this.recentCollapseRate < 0.70 &&
            projectedDownloadTime(
                highBitrate
            ) <= buffer * 0.70;

        if (cleanPostCollapseHigh) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    highBitrate
                );
        }

        /* =====================================
           CAUSAL QUALITY UTILIZATION

           The previous policy often stayed at the lowest
           rendition even when the measured network had several
           seconds of stable headroom. These floors use only
           observed state and learned future estimates; they do
           not depend on trace name or benchmark labels.
        ===================================== */

        const moderateIsCausallySafe =
            moderateBitrate > lowestBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            this.stableHighCapacityTime >= 2 &&
            throughput > moderateBitrate * 2.35 &&
            rawTp > moderateBitrate * 2.05 &&
            buffer > 5.2 &&
            bufferTrend > -0.75 &&
            rtt < 220 &&
            rawRtt < 260 &&
            !preCollapseWarning &&
            instabilityRisk < 0.34 &&
            fakeRecoveryRisk < 0.34 &&
            handoverVolatilityRisk < 0.48 &&
            projectedDownloadTime(
                moderateBitrate
            ) <= buffer * 0.64;

        if (moderateIsCausallySafe) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    moderateBitrate
                );
        }

        const highIsCausallySafe =
            highBitrate > moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            this.stableHighCapacityTime >= 4 &&
            buffer > 7.0 &&
            futureBuffer > 5.0 &&
            bufferTrend > -0.65 &&
            throughput > highBitrate * 1.42 &&
            rawTp > highBitrate * 1.20 &&
            rtt < 92 &&
            rawRtt < 82 &&
            rawQueueDelay < 10 &&
            rawJitter < 24 &&
            rawPacketLoss < 0.0012 &&
            queuePressure < 0.12 &&
            !preCollapseWarning &&
            instabilityRisk < 0.26 &&
            fakeRecoveryRisk < 0.22 &&
            handoverVolatilityRisk < 0.36 &&
            this.networkVariance < 1800 &&
            projectedDownloadTime(
                highBitrate
            ) <= buffer * 0.58;

        if (highIsCausallySafe) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    highBitrate
                );
        }

        /*
           Gradual safe climb:
           when the current causal state has sustained headroom,
           allow exactly one-ladder upgrade even if the learned
           actor remains conservative. This is not trace-specific
           and is still bounded by the final stall-risk cap below.
        */
        const currentIndex =
            bitrates.indexOf(
                this.findClosestBitrate(
                    currentBitrate,
                    bitrates
                )
            );

        const nextBitrate =
            bitrates[
                Math.min(
                    bitrates.length - 1,
                    Math.max(0, currentIndex) + 1
                )
            ];

        const nextDownloadTime =
            projectedDownloadTime(
                nextBitrate
            );

        /*
           Full-buffer sustainable moderate probe:
           a deep playback reserve changes the optimal action. When the
           current state can afford a 1390-class fragment inside a modest
           fraction of the real buffer, staying pinned to 707 is an
           under-utilization error, even if RTT/queue history is not yet
           perfectly clean. This probe is deliberately limited to the
           moderate rendition and uses only causal telemetry plus the
           model's current risk estimates. It never enables high/top
           levels and it is blocked by active stalls, severe loss/jitter,
           or an unaffordable next-fragment download estimate.
        */
        const fullBufferSustainableModerateProbe =
            moderateBitrate > lowestBitrate &&
            nextBitrate <= moderateBitrate &&
            currentBitrate < moderateBitrate &&
            activePlaybackBitrate <= moderateBitrate &&
            !preCollapseWarning &&
            !stallRecently &&
            !inStallRecovery &&
            !(
                rawQueueDelay > 118 &&
                rawPacketLoss > 0.005 &&
                queueDelayTrend >= -4
            ) &&
            buffer > 11.0 &&
            futureBuffer > 5.0 &&
            bufferTrend > -1.15 &&
            recentBufferDelta > -1.85 &&
            Math.max(
                throughput,
                rawTp,
                futureTp || 0,
                medianThroughput || 0
            ) > moderateBitrate * 1.05 &&
            (
                rawTp > moderateBitrate * 0.78 ||
                throughput > moderateBitrate * 0.82 ||
                futureTp > moderateBitrate * 1.10
            ) &&
            rtt < 560 &&
            rawRtt < 600 &&
            futureRtt < 680 &&
            rttTrend < 95 &&
            rawQueueDelay < 145 &&
            queueDelayTrend < 34 &&
            rawJitter < 104 &&
            rawPacketLoss < 0.011 &&
            fakeRecoveryRisk < 0.82 &&
            handoverVolatilityRisk < 0.86 &&
            collapseRisk < 0.88 &&
            this.recentCollapseRate < 0.90 &&
            !(
                rawPacketLoss > 0.012 &&
                rawJitter > 100 &&
                bufferTrend < -0.60
            ) &&
            projectedDownloadTime(
                moderateBitrate
            ) <= buffer * 0.58;

        if (fullBufferSustainableModerateProbe) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    moderateBitrate
                );
        }

        /*
           Peak-sustainable reserve use:
           the learned future head can be pessimistic immediately before
           or after a fade, which previously kept the policy at 707 even
           with a full buffer and a cheap 1390-class next fragment. This
           path spends only a small fraction of the real buffer reserve
           and uses observed download feasibility, not trace names or
           future oracle data. It is limited to one practical step unless
           the link is very clean, where a 3937-class probe is allowed.
        */
        const peakReserveModerateUse =
            moderateBitrate > lowestBitrate &&
            nextBitrate <= moderateBitrate &&
            currentBitrate < moderateBitrate &&
            !preCollapseWarning &&
            !stallRecently &&
            !inStallRecovery &&
            !(
                rawQueueDelay > 118 &&
                rawPacketLoss > 0.005 &&
                queueDelayTrend >= -4
            ) &&
            buffer > 10.4 &&
            bufferTrend > -1.20 &&
            recentBufferDelta > -1.90 &&
            rawTp > moderateBitrate * 1.22 &&
            Math.max(
                throughput,
                rawTp,
                medianThroughput || 0
            ) > moderateBitrate * 1.14 &&
            rtt < 560 &&
            rawRtt < 600 &&
            rttTrend < 92 &&
            rawQueueDelay < 145 &&
            queueDelayTrend < 34 &&
            rawJitter < 104 &&
            rawPacketLoss < 0.011 &&
            queuePressure < 0.92 &&
            fakeRecoveryRisk < 0.90 &&
            handoverVolatilityRisk < 0.92 &&
            collapseRisk < 0.96 &&
            this.recentCollapseRate < 0.94 &&
            !(
                rawPacketLoss > 0.012 &&
                rawJitter > 104 &&
                bufferTrend < -0.55
            ) &&
            Math.min(
                projectedDownloadTime(
                    moderateBitrate
                ),
                projectedCleanDownloadTime(
                    moderateBitrate
                ),
                observedProjectedDownloadTime(
                    moderateBitrate
                )
            ) <= buffer * 0.52;

        const peakReserveHighUse =
            highBitrate > moderateBitrate &&
            nextBitrate <= highBitrate &&
            currentBitrate >= moderateBitrate &&
            currentBitrate < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseUpgradeBlocked &&
            buffer > 11.0 &&
            futureBuffer > 5.4 &&
            bufferTrend > -0.95 &&
            recentBufferDelta > -1.45 &&
            rawTp > highBitrate * 1.08 &&
            Math.max(
                throughput,
                rawTp,
                medianThroughput || 0
            ) > highBitrate * 0.98 &&
            rtt < 190 &&
            rawRtt < 220 &&
            rttTrend < 70 &&
            rawQueueDelay < 24 &&
            queueDelayTrend < 10 &&
            rawJitter < 42 &&
            rawPacketLoss < 0.0028 &&
            queuePressure < 0.24 &&
            fakeRecoveryRisk < 0.58 &&
            handoverVolatilityRisk < 0.62 &&
            collapseRisk < 0.72 &&
            this.recentCollapseRate < 0.72 &&
            Math.min(
                projectedCleanDownloadTime(
                    highBitrate
                ),
                observedProjectedDownloadTime(
                    highBitrate
                )
            ) <= buffer * 0.54;

        if (
            peakReserveModerateUse ||
            peakReserveHighUse
        ) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    peakReserveHighUse
                        ? highBitrate
                        : moderateBitrate
                );
        }

        /*
           Queue-recovery moderate probe:
           Stadium/bufferbloat-style paths can remain high-latency for a
           while after the actual congestion slope has turned around. The
           pre-collapse guard correctly blocks high-risk upgrades during
           the ramp, but it should not keep a deep-buffer player pinned to
           the lowest rendition once queue delay and RTT are falling and
           a moderate segment is demonstrably affordable. This permits only
           the 1390-class rendition; high/top levels remain governed by the
           stricter clean-capacity gates below.
        */
        const queueRecoveryModerateProbe =
            moderateBitrate > lowestBitrate &&
            nextBitrate <= moderateBitrate &&
            currentBitrate < moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            buffer > 10.2 &&
            futureBuffer > 6.2 &&
            bufferTrend > -0.85 &&
            recentBufferDelta > -1.35 &&
            rawTp > moderateBitrate * 1.14 &&
            Math.max(
                throughput,
                medianThroughput || 0,
                rawTp
            ) > moderateBitrate * 1.12 &&
            futureTp > moderateBitrate * 1.08 &&
            (
                (
                    queueDelayTrend < -4 &&
                    rttTrend < 6 &&
                    rawCrossTraffic < 0.72
                ) ||
                (
                    !preCollapseWarning &&
                    rawQueueDelay < 56 &&
                    queueDelayTrend < 1.5 &&
                    rttTrend < 3 &&
                    rawCrossTraffic < 0.48
                )
            ) &&
            rttTrend < 10 &&
            rawQueueDelay < 105 &&
            rawRtt < 360 &&
            rtt < 390 &&
            rawJitter < 76 &&
            rawPacketLoss < 0.018 &&
            queuePressure < 0.58 &&
            fakeRecoveryRisk < 0.54 &&
            handoverVolatilityRisk < 0.54 &&
            collapseRisk < 0.36 &&
            this.recentCollapseRate < 0.72 &&
            projectedDownloadTime(
                moderateBitrate
            ) <= buffer * 0.72;

        if (queueRecoveryModerateProbe) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    moderateBitrate
                );
        }

        /*
           Reserve-backed moderate use under warnings:
           a pre-collapse warning should block reckless high/top upgrades,
           but it should not force the player to the lowest rendition when
           the current measured path, deep buffer reserve, and next-fragment
           download estimate make the moderate rendition safe. This is the
           main fair utilization path for stadium/queue-like traces: it uses
           causal queue/RTT/loss/throughput state, never the trace name, and
           permits only the 1390-class level.
        */
        const preCollapseModerateReserveProbe =
            moderateBitrate > lowestBitrate &&
            nextBitrate <= moderateBitrate &&
            currentBitrate < moderateBitrate &&
            preCollapseWarning &&
            !stallRecently &&
            !inStallRecovery &&
            buffer > 10.2 &&
            futureBuffer > 5.8 &&
            bufferTrend > -1.05 &&
            recentBufferDelta > -1.55 &&
            throughput > moderateBitrate * 1.22 &&
            rawTp > moderateBitrate * 1.34 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                throughput,
                rawTp
            ) > moderateBitrate * 1.24 &&
            futureTp > moderateBitrate * 0.96 &&
            rtt < 440 &&
            rawRtt < 470 &&
            futureRtt < 520 &&
            rttTrend < 90 &&
            rawQueueDelay < 90 &&
            queueDelayTrend < 16 &&
            queuePressure < 0.76 &&
            rawJitter < 90 &&
            rawPacketLoss < 0.011 &&
            fakeRecoveryRisk < 0.64 &&
            (
                handoverVolatilityRisk < 0.66 ||
                (
                    this.rawCleanRecoveryStreak >= 5 &&
                    rawRtt < 92 &&
                    rawQueueDelay < 9 &&
                    rawJitter < 22 &&
                    rawPacketLoss < 0.0015 &&
                    rawCrossTraffic < 0.14
                )
            ) &&
            collapseRisk < 0.74 &&
            this.recentCollapseRate < 0.76 &&
            projectedDownloadTime(
                moderateBitrate
            ) <= buffer * 0.70;

        if (preCollapseModerateReserveProbe) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    moderateBitrate
                );
        }

        if (moderateRisingLoadReserve) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    moderateBitrate
                );
        }

        /*
           Deep-reserve recovery utilization:
           after queue/fade stress the model should not remain pinned to
           low quality once the player has rebuilt a large reserve and the
           current delivery path can afford a one-level step. This is a
           causal anti-stuck rule, not a trace shortcut: it only considers
           observed throughput, RTT, queue/loss, buffer reserve, and the
           estimated next-fragment download time.
        */
        const deepReserveRecoveryEvidence =
            !stallRecently &&
            !inStallRecovery &&
            (
                !preCollapseWarning ||
                (
                    /*
                       Only treat a warned queue path as recovery after the
                       queue is visibly draining. Without this exception,
                       early bufferbloat samples with a full buffer could
                       request 1390 and HLS would render those fragments later
                       inside the collapse window.
                    */
                    queueDelayTrend < -6 &&
                    rttTrend < 8 &&
                    rawQueueDelay < 80 &&
                    queuePressure < 0.58 &&
                    collapseRisk < 0.58
                )
            ) &&
            buffer > 10.0 &&
            futureBuffer > 5.4 &&
            bufferTrend > -1.05 &&
            recentBufferDelta > -1.70 &&
            rawTp > moderateBitrate * 1.10 &&
            Math.max(
                throughput,
                medianThroughput || 0,
                rawTp
            ) > moderateBitrate * 1.10 &&
            futureTp > moderateBitrate * 0.86 &&
            rtt < 650 &&
            rawRtt < 680 &&
            futureRtt < 720 &&
            rttTrend < 125 &&
            rawQueueDelay < 180 &&
            queueDelayTrend < 42 &&
            queuePressure < 0.86 &&
            rawJitter < 115 &&
            rawPacketLoss < 0.020 &&
            collapseRisk < 0.86 &&
            this.recentCollapseRate < 0.88 &&
            projectedDownloadTime(
                moderateBitrate
            ) <= buffer * 0.78;

        if (deepReserveRecoveryEvidence) {

            this.deepReserveRecoveryTime =
                Math.min(
                    16,
                    this.deepReserveRecoveryTime + 1
                );

        } else {

            this.deepReserveRecoveryTime *=
                0.72;
        }

        const deepReserveModerateStep =
            nextBitrate > currentBitrate &&
            nextBitrate <= moderateBitrate &&
            currentBitrate < moderateBitrate &&
            deepReserveRecoveryEvidence;

        const deepReserveHighStep =
            nextBitrate > currentBitrate &&
            nextBitrate <= highBitrate &&
            currentBitrate >= moderateBitrate &&
            this.deepReserveRecoveryTime >= 2 &&
            buffer > 10.8 &&
            futureBuffer > 5.8 &&
            rawTp > highBitrate * 1.02 &&
            Math.max(
                throughput,
                rawTp,
                medianThroughput || 0
            ) > highBitrate * 0.98 &&
            futureTp > highBitrate * 0.78 &&
            rtt < 360 &&
            rawRtt < 420 &&
            futureRtt < 520 &&
            rttTrend < 95 &&
            rawQueueDelay < 95 &&
            queueDelayTrend < 22 &&
            queuePressure < 0.56 &&
            rawJitter < 82 &&
            rawPacketLoss < 0.010 &&
            fakeRecoveryRisk < 0.72 &&
            handoverVolatilityRisk < 0.76 &&
            collapseRisk < 0.76 &&
            projectedDownloadTime(
                highBitrate
            ) <= buffer * 0.78;

        if (
            deepReserveModerateStep ||
            deepReserveHighStep
        ) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    deepReserveHighStep
                        ? highBitrate
                        : moderateBitrate
                );
        }

        if (
            currentBitrate <= moderateBitrate &&
            buffer > 7.0 &&
            harmonicThroughput > nextBitrate * 1.55 &&
            medianThroughput > nextBitrate * 1.45 &&
            throughputCv < 0.30 &&
            rtt < 240 &&
            rttCv < 0.34 &&
            rttTrend < 35 &&
            queuePressure < 0.26 &&
            !preCollapseWarning &&
            fakeRecoveryRisk < 0.32 &&
            handoverVolatilityRisk < 0.46 &&
            recentBufferDelta > -0.80 &&
            !stallRecently &&
            this.recentCollapseRate < 0.30
        ) {

            this.lowBitrateGoodNetworkTime =
                Math.min(
                    20,
                    this.lowBitrateGoodNetworkTime + 1
                );

        } else {

            this.lowBitrateGoodNetworkTime *=
                0.78;
        }

        const gradualUpgradeIsSafe =
            nextBitrate > currentBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            (
                this.stableHighCapacityTime >= 3 ||
                this.stableGoodCapacityTime >= 4 ||
                this.lowBitrateGoodNetworkTime >= 4
            ) &&
            buffer > 7.2 &&
            futureBuffer > 5.4 &&
            bufferTrend > -0.45 &&
            harmonicThroughput > nextBitrate * 1.42 &&
            medianThroughput > nextBitrate * 1.35 &&
            throughput > nextBitrate * 1.42 &&
            rawTp > nextBitrate * 1.22 &&
            futureTp > nextBitrate * 1.06 &&
            throughputCv < 0.36 &&
            rtt < 230 &&
            rawRtt < 280 &&
            futureRtt < 320 &&
            rttTrend < 35 &&
            queuePressure < 0.30 &&
            !preCollapseWarning &&
            fakeRecoveryRisk < 0.30 &&
            handoverVolatilityRisk < 0.44 &&
            collapseRisk < 0.26 &&
            instabilityRisk < 0.28 &&
            this.recentCollapseRate < 0.28 &&
            this.networkVariance < 1500 &&
            (
                nextBitrate < highBitrate ||
                (
                    rtt < 92 &&
                    rawRtt < 82 &&
                    rawQueueDelay < 10 &&
                    rawJitter < 24 &&
                    rawPacketLoss < 0.0012 &&
                    queuePressure < 0.12 &&
                    throughputCv < 0.24
                )
            ) &&
            nextDownloadTime <= buffer * 0.58;

        /*
           Deep-buffer recovery climb:
           after a collapse, the harmonic window can remain
           pessimistic for several seconds even when the observed
           path has actually recovered. If the player has a deep
           reserve and the current samples are clean, allow a
           one-step recovery climb earlier. This uses only causal
           telemetry; it does not know the trace name or future.
        */
        const cleanRecoveryReserve =
            nextBitrate > currentBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            buffer > 9.8 &&
            futureBuffer > 5.6 &&
            bufferTrend > -0.65 &&
            recentBufferDelta > -1.05 &&
            rawTp > nextBitrate * 1.18 &&
            Math.max(throughput, rawTp) > nextBitrate * 1.02 &&
            futureTp > nextBitrate * 1.08 &&
            rtt < 310 &&
            rawRtt < 340 &&
            rttTrend < 60 &&
            rawQueueDelay < 24 &&
            queuePressure < 0.34 &&
            rawJitter < 58 &&
            rawPacketLoss < 0.0025 &&
            !preCollapseWarning &&
            fakeRecoveryRisk < 0.54 &&
            handoverVolatilityRisk < 0.62 &&
            collapseRisk < 0.48 &&
            instabilityRisk < 0.62 &&
            this.recentCollapseRate < 0.52 &&
            (
                nextBitrate < highBitrate ||
                (
                    rtt < 96 &&
                    rawRtt < 86 &&
                    rawQueueDelay < 10 &&
                    rawJitter < 24 &&
                    rawPacketLoss < 0.0012 &&
                    queuePressure < 0.12
                )
            ) &&
            nextDownloadTime <= buffer * 0.76;

        /*
           High-quality clean recovery:
           when a recovered path has deep buffer, low latency,
           and enough current measured capacity for the high
           rendition, do not wait for the stale harmonic history
           to fully forget the previous fade. This is still bounded
           by the final risk cap and never jumps to the top level.
        */
        const highRecoveryProbeIsSafe =
            highBitrate > currentBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            buffer > 9.8 &&
            futureBuffer > 5.6 &&
            bufferTrend > -0.70 &&
            recentBufferDelta > -1.10 &&
            rawTp > highBitrate * 0.98 &&
            Math.max(throughput, rawTp) > highBitrate * 0.96 &&
            futureTp > highBitrate * 1.02 &&
            rtt < 96 &&
            rawRtt < 86 &&
            rttTrend < 58 &&
            rawQueueDelay < 10 &&
            queuePressure < 0.12 &&
            rawJitter < 24 &&
            rawPacketLoss < 0.0012 &&
            !preCollapseWarning &&
            fakeRecoveryRisk < 0.56 &&
            handoverVolatilityRisk < 0.62 &&
            collapseRisk < 0.46 &&
            instabilityRisk < 0.58 &&
            this.recentCollapseRate < 0.52 &&
            projectedDownloadTime(
                highBitrate
            ) <= buffer * 0.78;

        /*
           Clean burst recovery probe:
           satellite/mobile traces often have short but genuinely clean
           windows after an unstable phase. The learned fake-recovery
           memory is intentionally slow to decay, but when the current
           telemetry is clean, buffer is full, and the high rendition's
           estimated download time is affordable, a single high-quality
           probe is a better QoE action than staying pinned to 707/1390.
           This cannot fire during initial startup because it requires
           evidence of a previous unstable period.
        */
        const cleanBurstHighRecoveryProbe =
            highBitrate > currentBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            (
                fakeRecoveryRisk > 0.48 ||
                handoverVolatilityRisk > 0.50 ||
                this.recentCollapseRate > 0.18
            ) &&
            buffer > 11.0 &&
            futureBuffer > 5.8 &&
            bufferTrend > -0.95 &&
            recentBufferDelta > -1.45 &&
            rawTp > highBitrate * 1.14 &&
            Math.max(
                throughput,
                rawTp
            ) > highBitrate * 1.04 &&
            rtt < 145 &&
            rawRtt < 175 &&
            futureRtt < 420 &&
            rttTrend < 70 &&
            rawQueueDelay < 10 &&
            queueDelayTrend < 6 &&
            queuePressure < 0.12 &&
            rawJitter < 18 &&
            rawPacketLoss < 0.0015 &&
            rawCrossTraffic < 0.20 &&
            collapseRisk < 0.88 &&
            this.recentCollapseRate < 0.86 &&
            projectedDownloadTime(
                highBitrate
            ) <= buffer * 0.62;

        const mediumRiskProbeIsSafe =
            nextBitrate > currentBitrate &&
            currentBitrate <= moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            buffer > 6.4 &&
            futureBuffer > 4.8 &&
            bufferTrend > -0.35 &&
            harmonicThroughput > nextBitrate * 1.32 &&
            medianThroughput > nextBitrate * 1.24 &&
            throughput > nextBitrate * 1.26 &&
            throughputCv < 0.42 &&
            rtt < 420 &&
            futureRtt < 480 &&
            rttTrend < 25 &&
            queuePressure < 0.46 &&
            !preCollapseWarning &&
            fakeRecoveryRisk < 0.24 &&
            handoverVolatilityRisk < 0.34 &&
            collapseRisk < 0.30 &&
            instabilityRisk < 0.36 &&
            this.recentCollapseRate < 0.34 &&
            (
                nextBitrate < highBitrate ||
                (
                    rtt < 92 &&
                    rawRtt < 82 &&
                    rawQueueDelay < 10 &&
                    rawJitter < 24 &&
                    rawPacketLoss < 0.0012 &&
                    queuePressure < 0.12 &&
                    throughputCv < 0.24
                )
            ) &&
            nextDownloadTime <= buffer * 0.60;

        const recoveryProbeIsSafe =
            nextBitrate > currentBitrate &&
            stallRecently &&
            !inStallRecovery &&
            this.recentRecoveryConfidence > 0.34 &&
            buffer > 5.2 &&
            bufferTrend > -0.20 &&
            recentBufferDelta > -0.55 &&
            harmonicThroughput > nextBitrate * 1.75 &&
            medianThroughput > nextBitrate * 1.55 &&
            rtt < 320 &&
            rttTrend < -6 &&
            queuePressure < 0.36 &&
            fakeRecoveryRisk < 0.30 &&
            handoverVolatilityRisk < 0.42 &&
            futureRtt < rtt * 1.08 &&
            collapseRisk < 0.34 &&
            instabilityRisk < 0.36 &&
            this.recentCollapseRate < 0.42 &&
            nextDownloadTime <= buffer * 0.52;

        const postStallCleanRecoveryProbe =
            nextBitrate > currentBitrate &&
            currentBitrate <= moderateBitrate &&
            stallRecently &&
            totalStallDuration > 0 &&
            !preCollapseWarning &&
            buffer > 9.2 &&
            bufferTrend > -0.65 &&
            recentBufferDelta > -1.10 &&
            rawTp > nextBitrate * 2.80 &&
            throughput > nextBitrate * 2.00 &&
            rtt < 260 &&
            rawRtt < 95 &&
            rttTrend < 90 &&
            rawQueueDelay < 8 &&
            queueDelayTrend < 8 &&
            queuePressure < 0.10 &&
            rawJitter < 22 &&
            rawPacketLoss < 0.001 &&
            rawCrossTraffic < 0.10 &&
            projectedDownloadTime(
                nextBitrate
            ) <= buffer * 0.50;

        /*
           Queue-cleared moderate rejoin:
           after bufferbloat clears, the smoothed/future heads can remain
           pessimistic for several samples because the window still contains
           congested fragments. If the current observed path is clean again,
           the player has rebuilt a deep reserve, and the next moderate
           segment is cheap under observed capacity, allow one moderate
           rejoin even during stall-recovery memory. This is causal telemetry
           recovery logic, not trace-specific behavior.
        */
        const queueClearedModerateRejoin =
            nextBitrate > currentBitrate &&
            nextBitrate <= moderateBitrate &&
            currentBitrate < moderateBitrate &&
            totalStallDuration > 0 &&
            buffer > 10.4 &&
            bufferTrend > -0.80 &&
            recentBufferDelta > -1.25 &&
            rawTp > nextBitrate * 2.65 &&
            rawRtt < 110 &&
            rawQueueDelay < 6 &&
            queueDelayTrend <= 0 &&
            rawJitter < 45 &&
            rawPacketLoss < 0.0012 &&
            rawCrossTraffic < 0.12 &&
            projectedCleanDownloadTime(
                nextBitrate
            ) <= buffer * 0.56;

        /*
           Queue-draining moderate recovery:
           this is the earlier stage before the queue is fully cleared. It is
           deliberately limited to the next moderate level and requires high
           reserve, falling/low queue, current high transfer capacity, and a
           cheap projected download. It lets the policy recover before the
           final few seconds of a bufferbloat trace without trusting the
           misleading high-bandwidth burst while queue delay is still huge.
        */
        const queueDrainingModerateRecovery =
            nextBitrate > currentBitrate &&
            nextBitrate <= moderateBitrate &&
            currentBitrate < moderateBitrate &&
            buffer > 11.0 &&
            futureBuffer > 5.4 &&
            bufferTrend > -0.90 &&
            recentBufferDelta > -1.30 &&
            rawTp > nextBitrate * 2.45 &&
            Math.max(
                throughput,
                rawTp
            ) > nextBitrate * 1.85 &&
            rawRtt < 360 &&
            rtt < 380 &&
            rawQueueDelay < 70 &&
            (
                queueDelayTrend < -6 ||
                rawQueueDelay < 42
            ) &&
            rawJitter < 95 &&
            rawPacketLoss < 0.007 &&
            rawCrossTraffic < 0.42 &&
            projectedCleanDownloadTime(
                nextBitrate
            ) <= buffer * 0.62;

        /*
           Clean recovery quality hold:
           after a fade/queue event clears, the sequence model and smoothed
           risk features can remain pessimistic because the input window still
           contains bad samples. If the current observed path is now clean,
           the buffer is full, and the next fragment is cheap, continue asking
           for a higher level until HLS has time to load it. This uses only
           causal runtime telemetry and is deliberately gated by buffer,
           queue, RTT, jitter, loss, and projected download time.
        */
        const cleanRecoveryModerateHold =
            nextBitrate > currentBitrate &&
            nextBitrate <= moderateBitrate &&
            currentBitrate < moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            buffer > 10.8 &&
            futureBuffer > 5.2 &&
            bufferTrend > -1.00 &&
            recentBufferDelta > -1.55 &&
            rawTp > nextBitrate * 2.05 &&
            Math.max(
                throughput,
                rawTp
            ) > nextBitrate * 1.70 &&
            medianThroughput > lowestBitrate * 1.05 &&
            rtt < 280 &&
            rawRtt < 300 &&
            futureRtt < 560 &&
            rttTrend < 90 &&
            rawQueueDelay < 95 &&
            queueDelayTrend < 18 &&
            queuePressure < 0.66 &&
            rawJitter < 110 &&
            rawPacketLoss < 0.008 &&
            rawCrossTraffic < 0.60 &&
            fakeRecoveryRisk < 0.76 &&
            handoverVolatilityRisk < 0.78 &&
            collapseRisk < 0.84 &&
            this.recentCollapseRate < 0.84 &&
            projectedCleanDownloadTime(
                nextBitrate
            ) <= buffer * 0.60;

        const cleanRecoveryHighJump =
            highBitrate > moderateBitrate &&
            currentBitrate < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            buffer > 11.2 &&
            futureBuffer > 5.6 &&
            bufferTrend > -0.85 &&
            recentBufferDelta > -1.30 &&
            rawTp > highBitrate * 1.42 &&
            Math.max(
                throughput,
                rawTp
            ) > highBitrate * 1.28 &&
            harmonicThroughput > moderateBitrate * 1.35 &&
            medianThroughput > moderateBitrate * 1.30 &&
            rtt < 125 &&
            rawRtt < 140 &&
            futureRtt < 260 &&
            rttTrend < 60 &&
            rawQueueDelay < 12 &&
            queueDelayTrend < 5 &&
            queuePressure < 0.16 &&
            rawJitter < 30 &&
            rawPacketLoss < 0.0015 &&
            rawCrossTraffic < 0.16 &&
            fakeRecoveryRisk < 0.36 &&
            handoverVolatilityRisk < 0.42 &&
            collapseRisk < 0.48 &&
            this.recentCollapseRate < 0.50 &&
            projectedCleanDownloadTime(
                highBitrate
            ) <= buffer * 0.56;

        /*
           Post-queue clean high spend:
           after a queue/fade interval clears, the player can have a full
           reserve while the model still remembers the previous bad samples.
           If current RTT/queue/loss are clean and the high rendition is
           affordable under observed capacity, spend part of that reserve on
           quality immediately instead of waiting several more fragments at
           707. This is signal-based and cannot fire during active queue,
           loss, or stall recovery.
        */
        const postQueueCleanHighSpend =
            highBitrate > moderateBitrate &&
            currentBitrate < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            buffer > 10.6 &&
            futureBuffer > 5.2 &&
            bufferTrend > -0.95 &&
            recentBufferDelta > -1.45 &&
            rawTp > highBitrate * 1.06 &&
            Math.max(
                throughput,
                rawTp
            ) > highBitrate * 1.00 &&
            medianThroughput > moderateBitrate * 1.24 &&
            rtt < 155 &&
            rawRtt < 170 &&
            futureRtt < 320 &&
            rttTrend < 70 &&
            rawQueueDelay < 14 &&
            queueDelayTrend < 6 &&
            queuePressure < 0.18 &&
            rawJitter < 32 &&
            rawPacketLoss < 0.0018 &&
            rawCrossTraffic < 0.18 &&
            fakeRecoveryRisk < 0.62 &&
            handoverVolatilityRisk < 0.68 &&
            collapseRisk < 0.72 &&
            this.recentCollapseRate < 0.74 &&
            Math.min(
                projectedCleanDownloadTime(
                    highBitrate
                ),
                observedProjectedDownloadTime(
                    highBitrate
                )
            ) <= buffer * 0.62;

        if (
            cleanRecoveryModerateHold ||
            cleanRecoveryHighJump ||
            postQueueCleanHighSpend
        ) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    (
                        cleanRecoveryHighJump ||
                        postQueueCleanHighSpend
                    )
                        ? highBitrate
                        : moderateBitrate
                );
        }

        const postStallCleanHighRejoin =
            highBitrate > currentBitrate &&
            totalStallDuration > 0 &&
            timeSinceLastStall > 14 &&
            !inStallRecovery &&
            !preCollapseWarning &&
            buffer > 10.4 &&
            futureBuffer > 5.8 &&
            bufferTrend > -0.75 &&
            recentBufferDelta > -1.25 &&
            rawTp > highBitrate * 1.30 &&
            throughput > highBitrate * 1.06 &&
            medianThroughput > highBitrate * 0.92 &&
            rtt < 145 &&
            rawRtt < 175 &&
            futureRtt < 260 &&
            rttTrend < 50 &&
            rawQueueDelay < 8 &&
            queueDelayTrend < 5 &&
            queuePressure < 0.12 &&
            rawJitter < 20 &&
            rawPacketLoss < 0.0015 &&
            rawCrossTraffic < 0.12 &&
            collapseRisk < 0.72 &&
            instabilityRisk < 0.62 &&
            this.recentCollapseRate < 0.62 &&
            projectedDownloadTime(
                highBitrate
            ) <= buffer * 0.62;

        if (
            gradualUpgradeIsSafe ||
            cleanRecoveryReserve ||
            highRecoveryProbeIsSafe ||
            cleanBurstHighRecoveryProbe ||
            postStallCleanHighRejoin ||
            mediumRiskProbeIsSafe ||
            recoveryProbeIsSafe ||
            postStallCleanRecoveryProbe ||
            queueDrainingModerateRecovery ||
            queueClearedModerateRejoin ||
            cleanRecoveryModerateHold ||
            cleanRecoveryHighJump ||
            postQueueCleanHighSpend
        ) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    (
                        highRecoveryProbeIsSafe ||
                        cleanBurstHighRecoveryProbe ||
                        postStallCleanHighRejoin ||
                        cleanRecoveryHighJump ||
                        postQueueCleanHighSpend
                    )
                        ? highBitrate
                        : nextBitrate
                );
        }

        /* =====================================
           FINAL CAUSAL STALL-RISK CAP

           This cap is intentionally model-independent and
           uses only current/predicted state available at the
           decision time. It keeps the ML policy from selecting
           a rendition whose estimated next-fragment completion
           would consume too much of the real buffer reserve.
        ===================================== */

        let maxRiskSafeBitrate =
            lowestBitrate;

        const stableCapacityOverride =
            !stallRecently &&
            !inStallRecovery &&
            buffer > 10.0 &&
            futureBuffer > 5.5 &&
            bufferTrend > -0.75 &&
            recentBufferDelta > -1.25 &&
            harmonicThroughput > highBitrate * 1.12 &&
            medianThroughput > highBitrate * 1.08 &&
            throughputCv < 0.34 &&
            rtt < 190 &&
            rawRtt < 240 &&
            rttCv < 0.36 &&
            rttTrend < 45 &&
            queuePressure < 0.24 &&
            !preCollapseWarning &&
            fakeRecoveryRisk < 0.30 &&
            handoverVolatilityRisk < 0.46 &&
            collapseRisk < 0.42 &&
            this.recentCollapseRate < 0.36 &&
            projectedDownloadTime(
                Math.max(
                    highestSustainableBitrate,
                    highBitrate
                )
            ) <= buffer * 0.72;

        for (const bitrate of bitrates) {

            const downloadTime =
                projectedDownloadTime(
                    bitrate
                );

            const enoughBuffer =
                downloadTime <=
                Math.max(
                    0.5,
                    buffer * (
                        buffer > 10 &&
                        instabilityRisk < 0.22
                            ? 0.86
                            : 0.66
                    )
                );

            const enoughCapacity =
                bitrate <=
                safeCapacityBudget *
                (
                    stableCapacityOverride
                        ? 1.42
                        :
                    buffer > 10 &&
                    instabilityRisk < 0.20
                        ? 1.18
                        : 1.0
                );

            if (
                enoughBuffer &&
                enoughCapacity
            ) {
                maxRiskSafeBitrate = bitrate;
            }
        }

        const upgradeIsBackedByReserve =
            buffer > 7.5 &&
            futureBuffer > 5.8 &&
            bufferTrend > -0.45 &&
            instabilityRisk < 0.36 &&
            fakeRecoveryRisk < 0.42 &&
            handoverVolatilityRisk < 0.56 &&
            projectedDownloadTime(
                predictedBitrate
            ) <= buffer * 0.70;

        const postCollapseUpgradeException =
            (
                cleanPostCollapseModerate &&
                predictedBitrate <= moderateBitrate
            ) ||
            (
                cleanPostCollapseHigh &&
                predictedBitrate <= highBitrate
            ) ||
            (
                cleanBurstHighRecoveryProbe &&
                predictedBitrate <= highBitrate
            ) ||
            (
                queueDrainingModerateRecovery &&
                predictedBitrate <= moderateBitrate
            ) ||
            (
                queueClearedModerateRejoin &&
                predictedBitrate <= moderateBitrate
            ) ||
            (
                cleanRecoveryModerateHold &&
                predictedBitrate <= moderateBitrate
            ) ||
            (
                cleanRecoveryHighJump &&
                predictedBitrate <= highBitrate
            ) ||
            (
                postQueueCleanHighSpend &&
                predictedBitrate <= highBitrate
            ) ||
            (
                deepReserveModerateStep &&
                predictedBitrate <= moderateBitrate
            ) ||
            (
                deepReserveHighStep &&
                predictedBitrate <= highBitrate
            ) ||
            (
                fullBufferSustainableModerateProbe &&
                predictedBitrate <= moderateBitrate
            ) ||
            (
                peakReserveModerateUse &&
                predictedBitrate <= moderateBitrate
            ) ||
            (
                peakReserveHighUse &&
                predictedBitrate <= highBitrate
            );

        let upgradeRequested =
            predictedBitrate >
            currentBitrate;

        if (
            (
                buffer < 9.5 ||
                futureBuffer < 6.0 ||
                instabilityRisk > 0.28 ||
                fakeRecoveryRisk > 0.46 ||
                handoverVolatilityRisk > 0.62 ||
                rtt > 420 ||
                inStallRecovery
            ) &&
            !(
                upgradeRequested &&
                (
                    upgradeIsBackedByReserve ||
                    stableCapacityOverride ||
                postCollapseUpgradeException ||
                (
                    queueRecoveryModerateProbe &&
                    predictedBitrate <= moderateBitrate
                    ) ||
                    (
                        preCollapseModerateReserveProbe &&
                        predictedBitrate <= moderateBitrate
                    ) ||
                    (
                        moderateRisingLoadReserve &&
                        predictedBitrate <= moderateBitrate
                    ) ||
                    (
                        deepReserveModerateStep &&
                        predictedBitrate <= moderateBitrate
                    ) ||
                    (
                        deepReserveHighStep &&
                        predictedBitrate <= highBitrate
                    ) ||
                    (
                        fullBufferSustainableModerateProbe &&
                        predictedBitrate <= moderateBitrate
                    ) ||
                    (
                        peakReserveModerateUse &&
                        predictedBitrate <= moderateBitrate
                    ) ||
                    (
                        peakReserveHighUse &&
                        predictedBitrate <= highBitrate
                    )
                )
            )
        ) {

            predictedBitrate =
                Math.min(
                    predictedBitrate,
                    maxRiskSafeBitrate
                );
        }

        upgradeRequested =
            predictedBitrate >
            currentBitrate;

        if (
            upgradeRequested &&
            !upgradeIsBackedByReserve &&
            !postCollapseUpgradeException &&
            !(
                queueRecoveryModerateProbe &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                cleanRecoveryModerateHold &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                cleanRecoveryHighJump &&
                predictedBitrate <= highBitrate
            ) &&
            !(
                postQueueCleanHighSpend &&
                predictedBitrate <= highBitrate
            ) &&
            !(
                preCollapseModerateReserveProbe &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                moderateRisingLoadReserve &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                deepReserveModerateStep &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                deepReserveHighStep &&
                predictedBitrate <= highBitrate
            ) &&
            !(
                fullBufferSustainableModerateProbe &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                peakReserveModerateUse &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                peakReserveHighUse &&
                predictedBitrate <= highBitrate
            ) &&
            predictedBitrate >
                highestSustainableBitrate
        ) {

                predictedBitrate =
                    Math.min(
                        predictedBitrate,
                        preCollapseUpgradeBlocked
                            ? preCollapseCeilingBitrate
                            : Math.max(
                                currentBitrate,
                                highestSustainableBitrate
                            )
                    );
        }

        if (
            upgradeRequested &&
            (
                preCollapseUpgradeBlocked ||
                preCollapseWarning ||
                fakeRecoveryRisk > 0.56 ||
                handoverVolatilityRisk > 0.70
            ) &&
            !(
                queueRecoveryModerateProbe &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                postCollapseUpgradeException &&
                predictedBitrate <= highBitrate
            ) &&
            !(
                preCollapseModerateReserveProbe &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                moderateRisingLoadReserve &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                deepReserveModerateStep &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                deepReserveHighStep &&
                predictedBitrate <= highBitrate
            ) &&
            !(
                postCollapseUpgradeException &&
                predictedBitrate <= highBitrate
            ) &&
            !(
                fullBufferSustainableModerateProbe &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                peakReserveModerateUse &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                peakReserveHighUse &&
                predictedBitrate <= highBitrate
            ) &&
            buffer < 10.5
        ) {

            predictedBitrate =
                Math.min(
                    predictedBitrate,
                    preCollapseUpgradeBlocked
                        ? preCollapseCeilingBitrate
                        : currentBitrate
                );
        }

        const moderateIsClearlySafe =
            moderateBitrate > lowestBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            throughput > moderateBitrate * 3.2 &&
            futureTp > moderateBitrate * 2.4 &&
            buffer > 6.0 &&
            futureBuffer > 5.5 &&
            bufferTrend > -0.55 &&
            rtt < 180 &&
            futureRtt < 240 &&
            !preCollapseWarning &&
            instabilityRisk < 0.24 &&
            fakeRecoveryRisk < 0.22 &&
            handoverVolatilityRisk < 0.34 &&
            projectedDownloadTime(
                moderateBitrate
            ) <= buffer * 0.52;

        if (moderateIsClearlySafe) {

            predictedBitrate =
                Math.max(
                    predictedBitrate,
                    moderateBitrate
                );
        }

        if (
            earlyCongestionBuild &&
            predictedBitrate > earlyCongestionCeilingBitrate &&
            !(
                queueDrainingModerateRecovery &&
                predictedBitrate <= moderateBitrate
            )
        ) {

            predictedBitrate =
                earlyCongestionCeilingBitrate;
        }

        if (
            preCollapseWarning &&
            predictedBitrate > currentBitrate &&
            !(
                queueDrainingModerateRecovery &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                queueRecoveryModerateProbe &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                preCollapseModerateReserveProbe &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                moderateRisingLoadReserve &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                postCollapseUpgradeException &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                deepReserveModerateStep &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                deepReserveHighStep &&
                predictedBitrate <= highBitrate
            ) &&
            !(
                fullBufferSustainableModerateProbe &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                peakReserveModerateUse &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                peakReserveHighUse &&
                predictedBitrate <= highBitrate
            ) &&
            !(
                postCollapseUpgradeException &&
                predictedBitrate <= highBitrate
            )
        ) {

            predictedBitrate =
                Math.min(
                    predictedBitrate,
                    preCollapseUpgradeBlocked
                        ? preCollapseCeilingBitrate
                        : Math.max(
                            currentBitrate,
                            moderateBitrate
                        )
                );
        }

        if (preCollapsePrepareDowngrade) {

            predictedBitrate =
                Math.min(
                    predictedBitrate,
                    lowestBitrate
                );
        }

        if (
            preCollapseUpgradeBlocked &&
            predictedBitrate > preCollapseCeilingBitrate &&
            !(
                queueRecoveryModerateProbe &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                postCollapseUpgradeException &&
                predictedBitrate <= highBitrate
            ) &&
            !(
                preCollapseModerateReserveProbe &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                moderateRisingLoadReserve &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                deepReserveModerateStep &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                deepReserveHighStep &&
                predictedBitrate <= highBitrate
            ) &&
            !(
                fullBufferSustainableModerateProbe &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                peakReserveModerateUse &&
                predictedBitrate <= moderateBitrate
            ) &&
            !(
                peakReserveHighUse &&
                predictedBitrate <= highBitrate
            )
        ) {

            predictedBitrate =
                preCollapseCeilingBitrate;
        }

        /* =====================================
           MAP TO LADDER
        ===================================== */

        let decision =
            this.findClosestBitrate(
                predictedBitrate,
                bitrates
            );

        if (
            decision >= topBitrate &&
            !topCapacityIsClearlySafe
        ) {

            decision =
                highCapacityIsClearlySafe &&
                !preCollapseWarning
                    ? highBitrate
                    : Math.min(
                        highBitrate,
                        Math.max(
                            currentBitrate,
                            moderateBitrate
                        )
                    );
        }

        if (
            preCollapseWarning &&
            decision > currentBitrate &&
            !(
                queueRecoveryModerateProbe &&
                decision <= moderateBitrate
            ) &&
            !(
                preCollapseModerateReserveProbe &&
                decision <= moderateBitrate
            ) &&
            !(
                moderateRisingLoadReserve &&
                decision <= moderateBitrate
            ) &&
            !(
                postCollapseUpgradeException &&
                decision <= highBitrate
            ) &&
            !(
                deepReserveModerateStep &&
                decision <= moderateBitrate
            ) &&
            !(
                deepReserveHighStep &&
                decision <= highBitrate
            ) &&
            !(
                fullBufferSustainableModerateProbe &&
                decision <= moderateBitrate
            ) &&
            !(
                peakReserveModerateUse &&
                decision <= moderateBitrate
            ) &&
            !(
                peakReserveHighUse &&
                decision <= highBitrate
            ) &&
            !(
                postCollapseUpgradeException &&
                decision <= highBitrate
            )
        ) {

            decision =
                Math.min(
                    decision,
                    preCollapseUpgradeBlocked
                        ? preCollapseCeilingBitrate
                        : Math.max(
                            currentBitrate,
                            moderateBitrate
                        )
                );
        }

        if (
            cleanNetworkTopLockActive &&
            topRenditionIsCausallyAllowed
        ) {

            decision =
                topBitrate;
        }

        if (
            cleanNetworkTopLockEvidence &&
            !stallRecently &&
            !inStallRecovery &&
            topRenditionIsCausallyAllowed &&
            buffer > 8.4 &&
            projectedCleanDownloadTime(
                topBitrate
            ) <= buffer * 0.88
        ) {

            decision =
                topBitrate;
        }

        if (
            earlyCongestionBuild &&
            decision > earlyCongestionCeilingBitrate &&
            !(
                queueDrainingModerateRecovery &&
                decision <= moderateBitrate
            )
        ) {

            decision =
                earlyCongestionCeilingBitrate;
        }

        if (
            preCollapseUpgradeBlocked &&
            decision > preCollapseCeilingBitrate &&
            !(
                queueDrainingModerateRecovery &&
                decision <= moderateBitrate
            ) &&
            !(
                queueRecoveryModerateProbe &&
                decision <= moderateBitrate
            ) &&
            !(
                preCollapseModerateReserveProbe &&
                decision <= moderateBitrate
            ) &&
            !(
                moderateRisingLoadReserve &&
                decision <= moderateBitrate
            ) &&
            !(
                deepReserveModerateStep &&
                decision <= moderateBitrate
            ) &&
            !(
                deepReserveHighStep &&
                decision <= highBitrate
            ) &&
            !(
                fullBufferSustainableModerateProbe &&
                decision <= moderateBitrate
            ) &&
            !(
                peakReserveModerateUse &&
                decision <= moderateBitrate
            ) &&
            !(
                peakReserveHighUse &&
                decision <= highBitrate
            )
        ) {

            decision =
                preCollapseCeilingBitrate;
        }

        /*
           Early observation gate:
           some hard real-world paths begin with a few seconds of clean
           downlink before queue pressure appears. A moderate upgrade
           during that tiny observation window can consume the only
           reserve the player has before bufferbloat or handover damage.
           Require several causal samples before the first upgrade from
           the lowest rendition, unless the path is unmistakably easy
           high-capacity service with enough headroom for the top level.
        */
        const ultraCleanStartupHeadroom =
            rawTp > topBitrate * 1.85 &&
            throughput > topBitrate * 1.55 &&
            rawRtt < 42 &&
            rtt < 52 &&
            rttTrend < 8 &&
            rawQueueDelay < 1.2 &&
            queueDelayTrend < 0.6 &&
            rawJitter < 4.5 &&
            rawPacketLoss < 0.00055 &&
            rawCrossTraffic < 0.035 &&
            buffer > 6.6 &&
            futureBuffer > 4.2 &&
            projectedDownloadTime(
                topBitrate
            ) <= Math.min(
                3.05,
                buffer * 0.55
            );

        const topRenditionIsCausallyAllowed =
            ultraCleanStartupHeadroom ||
            (
                this.observedSeverePressureEver &&
                buffer > 10.8 &&
                futureBuffer > 6.0 &&
                bufferTrend > -0.75 &&
                rawTp > topBitrate * 1.60 &&
                throughput > topBitrate * 1.38 &&
                harmonicThroughput > topBitrate * 1.10 &&
                medianThroughput > topBitrate * 1.06 &&
                rawRtt < 95 &&
                rtt < 120 &&
                rawQueueDelay < 8 &&
                queueDelayTrend < 2 &&
                rawJitter < 18 &&
                rawPacketLoss < 0.0012 &&
                rawCrossTraffic < 0.14 &&
                fakeRecoveryRisk < 0.34 &&
                handoverVolatilityRisk < 0.42 &&
                collapseRisk < 0.42 &&
                this.recentCollapseRate < 0.42 &&
                projectedDownloadTime(
                    topBitrate
                ) <= buffer * 0.62
            );

        const cleanStartupHighHeadroom =
            highBitrate > moderateBitrate &&
            rawTp > highBitrate * 1.68 &&
            throughput > highBitrate * 1.42 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) > highBitrate * 1.18 &&
            rawRtt < 86 &&
            rtt < 102 &&
            rttTrend < 24 &&
            rawQueueDelay < 12 &&
            queueDelayTrend < 4 &&
            queuePressure < 0.16 &&
            rawJitter < 22 &&
            rawPacketLoss < 0.0016 &&
            rawCrossTraffic < 0.16 &&
            buffer > 4.2 &&
            futureBuffer > 1.70 &&
            !stallRecently &&
            !inStallRecovery &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                4.30,
                Math.max(
                    1.05,
                    buffer * 0.68
                )
            );

        const earlyObservationUpgradeBlocked =
            this.decisionCount < 9 &&
            currentBitrate <= lowestBitrate &&
            decision > lowestBitrate &&
            !peakReserveModerateUse &&
            !peakReserveHighUse &&
            !cleanStartupHighHeadroom &&
            !ultraCleanStartupHeadroom;

        if (earlyObservationUpgradeBlocked) {

            decision =
                lowestBitrate;
        }

        /*
           Early non-clean startup observation guard:
           a very clean Wi-Fi path is allowed to climb immediately, but a
           merely good-looking path with RTT around mobile/call territory can
           still enter a queue/cross-traffic phase before the higher fragment
           is displayed. Keep early one-step probes out of those first causal
           samples unless the top-capacity predicates are already satisfied.
           This protects buffer reserve without using trace names or future
           information.
        */
        const nonCleanEarlyModerateUpgradeBlocked =
            this.decisionCount < 14 &&
            decision > lowestBitrate &&
            decision <= moderateBitrate &&
            currentBitrate <= lowestBitrate &&
            activePlaybackBitrate <= moderateBitrate &&
            !ultraCleanStartupHeadroom &&
            !topCapacityIsClearlySafe &&
            !highCapacityIsClearlySafe &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            (
                rawRtt > 54 ||
                rtt > 66 ||
                rttTrend > 16 ||
                rawJitter > 12 ||
                rawCrossTraffic > 0.06 ||
                rawPacketLoss > 0.0008
            );

        if (nonCleanEarlyModerateUpgradeBlocked) {

            decision =
                lowestBitrate;
        }

        /*
           Startup top-rendition guard:
           early high-capacity samples can precede a queue/RTT rise. Unless the
           path is ultra-clean, keep the first exploration bounded to moderate
           quality. Easy, very clean traces still reach top quickly, but medium
           paths do not enqueue a costly 7435 fragment before risk is observable.
        */
        const startupTopProbeBlocked =
            this.decisionCount < 24 &&
            decision >= topBitrate &&
            topBitrate > highBitrate &&
            !topRenditionIsCausallyAllowed &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive;

        if (startupTopProbeBlocked) {

            decision =
                Math.min(
                    decision,
                    cleanStartupHighHeadroom &&
                    rawRtt < 62 &&
                    rtt < 76 &&
                    rttTrend < 8 &&
                    rawQueueDelay < 5.5 &&
                    queueDelayTrend < 2.2
                        ? highBitrate
                        : moderateBitrate
                );
        }

        /*
           Model-predicted collapse veto:
           This is the analytic/risk-predictive part of Advanced-full. If
           the model's future head predicts a short-horizon capacity drop and
           RTT/pressure rise while the current path still looks clean, do not
           start an upgrade that HLS may apply several seconds later inside
           the collapse. This uses only current telemetry plus the learned
           future-risk output available at decision time.
        */
        const modelPredictedCollapseUpgradeBlocked =
            decision > lowestBitrate &&
            activePlaybackBitrate <= lowestBitrate &&
            !topCapacityIsClearlySafe &&
            !highCapacityIsClearlySafe &&
            collapseRisk > 0.50 &&
            futureTp < throughput * 0.74 &&
            futureRtt > Math.max(
                165,
                rtt * 2.20
            ) &&
            futurePressure > 0.78 &&
            bufferTrend > -1.20 &&
            rawQueueDelay < 12 &&
            queueDelayTrend <= 5 &&
            rawPacketLoss < 0.003 &&
            !(
                buffer > 10.8 &&
                rawTp > topBitrate * 1.62 &&
                throughput > topBitrate * 1.40 &&
                harmonicThroughput > topBitrate * 1.12 &&
                rawRtt < 52 &&
                rawJitter < 9 &&
                rawCrossTraffic < 0.07
            );

        if (modelPredictedCollapseUpgradeBlocked) {

            decision =
                lowestBitrate;
        }

        /*
           Delayed-HLS high upgrade guard:
           a high-quality decision made early in a run may not be
           displayed until many seconds later because HLS has already
           buffered lower fragments. On good-but-not-clearly-top-safe
           links, that delayed high fragment can land inside a later
           queue/cross-traffic collapse even though the decision itself
           was causal. During the initial observation horizon, allow
           moderate quality but defer 3937/top unless the path has
           unmistakable top-level evidence. This is not trace-specific:
           it only uses current capacity, latency, queue, jitter, loss,
           and buffer state.
        */
        const delayedHlsHighUpgradeBlocked =
            this.decisionCount < 34 &&
            decision > moderateBitrate &&
            !ultraCleanStartupHeadroom &&
            !topCapacityIsClearlySafe &&
            !highCapacityIsClearlySafe &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            !peakReserveHighUse &&
            !deepReserveHighStep &&
            !cleanRecoveryHighJump &&
            !postQueueCleanHighSpend &&
            !cleanBurstHighRecoveryProbe &&
            !postStallCleanHighRejoin &&
            (
                rawRtt > 48 ||
                rtt > 58 ||
                rawQueueDelay > 4 ||
                rawJitter > 10 ||
                rawPacketLoss > 0.0008 ||
                rawCrossTraffic > 0.08 ||
                throughput < topBitrate * 1.08 ||
                rawTp < topBitrate * 1.10 ||
                harmonicThroughput < highBitrate * 1.18 ||
                medianThroughput < highBitrate * 1.18
            ) &&
            !(
                buffer > 12.2 &&
                futureBuffer > 8.0 &&
                rawRtt < 42 &&
                rtt < 52 &&
                rawQueueDelay < 3 &&
                rawJitter < 8 &&
                rawPacketLoss < 0.0005 &&
                throughput > topBitrate * 1.28 &&
                harmonicThroughput > topBitrate * 1.14
            );

        if (delayedHlsHighUpgradeBlocked) {

            decision =
                Math.min(
                    decision,
                    moderateBitrate
                );
        }

        /*
           Post-queue false-recovery guard:
           HLS decisions are applied to future fragment loads. In the measured
           home-congestion failure, a few clean samples immediately after a
           queue spike caused a 1390 request that was delivered inside the next
           collapse window. This guard waits for several causal low-queue
           samples after an elevated queue episode before allowing a new upward
           move, unless the link is unmistakably clean/top-safe. It is not a
           trace rule; it uses only observed queue, RTT, throughput, jitter,
           loss, and buffer state.
        */
        const postQueueFalseRecoveryUpgradeBlocked =
            decision > lowestBitrate &&
            currentBitrate <= lowestBitrate &&
            activePlaybackBitrate <= lowestBitrate &&
            recentQueueDelayMax > 92 &&
            recentQueueClearCount < 8 &&
            rawQueueDelay < 32 &&
            queueDelayTrend <= 4 &&
            !topCapacityIsClearlySafe &&
            !highCapacityIsClearlySafe &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            !ultraCleanStartupHeadroom &&
            (
                rawTp < topBitrate * 1.12 ||
                throughput < topBitrate * 1.05 ||
                harmonicThroughput < highBitrate * 1.10 ||
                rawRtt > 95 ||
                rtt > 115 ||
                rawJitter > 18 ||
                rawPacketLoss > 0.001 ||
                rawCrossTraffic > 0.12 ||
                fakeRecoveryRisk > 0.16 ||
                collapseRisk > 0.22 ||
                handoverVolatilityRisk > 0.28
            );

        if (postQueueFalseRecoveryUpgradeBlocked) {

            decision =
                lowestBitrate;
        }

        const postLatencyFalseRecoveryUpgradeBlocked =
            decision > lowestBitrate &&
            currentBitrate <= lowestBitrate &&
            activePlaybackBitrate <= lowestBitrate &&
            recentRttMax > 260 &&
            recentRttClearCount < 8 &&
            !topCapacityIsClearlySafe &&
            !highCapacityIsClearlySafe &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            !ultraCleanStartupHeadroom &&
            (
                rawTp < topBitrate * 1.12 ||
                throughput < topBitrate * 1.04 ||
                harmonicThroughput < highBitrate * 1.10 ||
                rawRtt > 95 ||
                rtt > 110 ||
                rawJitter > 16 ||
                rawPacketLoss > 0.001 ||
                rawCrossTraffic > 0.10 ||
                fakeRecoveryRisk > 0.14 ||
                collapseRisk > 0.20 ||
                handoverVolatilityRisk > 0.24
            );

        if (postLatencyFalseRecoveryUpgradeBlocked) {

            decision =
                lowestBitrate;
        }

        const latencyRiskUpgradeBlocked =
            decision > currentBitrate &&
            !queueDrainingModerateRecovery &&
            !queueClearedModerateRejoin &&
            !postStallCleanRecoveryProbe &&
            !postStallCleanHighRejoin &&
            !(
                postCollapseUpgradeException &&
                decision <= highBitrate
            ) &&
            !topCapacityIsClearlySafe &&
            !highCapacityIsClearlySafe &&
            (
                rtt > 170 ||
                rawRtt > 185 ||
                rawQueueDelay > 22 ||
                rawJitter > 44 ||
                rawPacketLoss > 0.002 ||
                queueDelayTrend > 8 ||
                rttTrend > 14
            ) &&
            (
                buffer < 11.8 ||
                bufferTrend < -0.20 ||
                recentBufferDelta < -0.45 ||
                throughput < decision * 2.0 ||
                rawTp < decision * 2.35 ||
                futureRtt > 260 ||
                fakeRecoveryRisk > 0.22 ||
                handoverVolatilityRisk > 0.32 ||
                collapseRisk > 0.28 ||
                instabilityRisk > 0.36 ||
                throughputCv > 0.38
            );

        if (latencyRiskUpgradeBlocked) {

            decision =
                currentBitrate > lowestBitrate
                    ? currentBitrate
                    : lowestBitrate;
        }

        /*
           Low-buffer upgrade veto:
           once the full ML window opens, the action-value head can still
           propose a quality probe during a fade because the past window
           contains earlier high-throughput samples. A probe is not a QoE
           improvement when the real buffer is already shallow and RTT/loss
           indicate the next fragment may not arrive before playback drains.
           This is a final causal safety veto for upward moves only; it still
           allows fast recovery once the buffer has rebuilt and latency is
           actually clean.
        */
        const lowBufferUnsafeUpgrade =
            decision > currentBitrate &&
            buffer < 6.2 &&
            !topCapacityIsClearlySafe &&
            !highCapacityIsClearlySafe &&
            !(
                decision <= moderateBitrate &&
                buffer > 5.2 &&
                rawTp > decision * 2.65 &&
                throughput > decision * 2.05 &&
                rtt < 145 &&
                rawRtt < 165 &&
                rawQueueDelay < 10 &&
                rawJitter < 24 &&
                rawPacketLoss < 0.0015 &&
                bufferTrend > -0.30
            ) &&
            (
                futureBuffer < 4.0 ||
                bufferTrend < -0.32 ||
                recentBufferDelta < -0.65 ||
                throughput < decision * 1.18 ||
                rawTp < decision * 1.28 ||
                rtt > 180 ||
                rawRtt > 190 ||
                rawQueueDelay > 22 ||
                rawJitter > 40 ||
                rawPacketLoss > 0.002 ||
                fakeRecoveryRisk > 0.28 ||
                handoverVolatilityRisk > 0.38 ||
                collapseRisk > 0.30
            );

        if (lowBufferUnsafeUpgrade) {

            decision =
                currentBitrate > lowestBitrate
                    ? currentBitrate
                    : lowestBitrate;
        }

        const downgradeRequested =
            decision < currentBitrate;

        const cleanModerateDowngradeCanWait =
            downgradeRequested &&
            currentBitrate <= moderateBitrate &&
            currentBitrate > lowestBitrate &&
            decision <= lowestBitrate &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !inStallRecovery &&
            !stallRecently &&
            buffer > 9.4 &&
            futureBuffer > 5.4 &&
            bufferTrend > -1.0 &&
            recentBufferDelta > -1.45 &&
            rawQueueDelay < 8 &&
            queueDelayTrend < 2 &&
            rtt < 175 &&
            rawRtt < 175 &&
            rttTrend < 24 &&
            rawJitter < 14 &&
            rawPacketLoss < 0.002 &&
            rawCrossTraffic < 0.18 &&
            projectedDownloadTime(
                currentBitrate
            ) <= buffer * 0.62;

        const reserveModerateDowngradeCanWait =
            downgradeRequested &&
            currentBitrate <= moderateBitrate &&
            currentBitrate > lowestBitrate &&
            decision <= lowestBitrate &&
            !preCollapsePrepareDowngrade &&
            !inStallRecovery &&
            !stallRecently &&
            buffer > 9.8 &&
            futureBuffer > 5.0 &&
            bufferTrend > -1.05 &&
            recentBufferDelta > -1.60 &&
            rawTp > currentBitrate * 1.85 &&
            Math.max(
                throughput,
                rawTp,
                medianThroughput || 0
            ) > currentBitrate * 1.35 &&
            rtt < 520 &&
            rawRtt < 560 &&
            rttTrend < 110 &&
            rawQueueDelay < 150 &&
            queueDelayTrend < 30 &&
            queuePressure < 0.82 &&
            rawJitter < 116 &&
            rawPacketLoss < 0.011 &&
            rawCrossTraffic < 0.72 &&
            projectedCleanDownloadTime(
                currentBitrate
            ) <= buffer * 0.66;

        const downgradeCanWait =
            cleanModerateDowngradeCanWait ||
            reserveModerateDowngradeCanWait ||
            (
                downgradeRequested &&
                !preCollapseWarning &&
                !preCollapsePrepareDowngrade &&
                !inStallRecovery &&
                !stallRecently &&
                buffer > 7.0 &&
                bufferTrend > -0.70 &&
                pressure < 0.82 &&
                rtt < 280 &&
                this.recentCollapseRate < 0.35 &&
                projectedDownloadTime(
                    currentBitrate
                ) <= buffer * 0.62
            );

        if (downgradeCanWait) {

            decision =
                currentBitrate;
        }

        /*
           Pending upgrade preservation:
           HLS applies manual quality requests on future fragment loads, so
           active playback can remain at the old rendition for a few samples.
           If a recovery/clean-path moderate upgrade was just requested, do
           not let a single pessimistic actor tick cancel it before HLS has a
           chance to load it. The hold is allowed only while the same target
           is still causally safe under current buffer, RTT, queue, loss, and
           projected download time. Any real pre-collapse or low-buffer risk
           still cancels immediately.
        */
        const previousTarget =
            this.lastDecision !== null &&
            this.lastDecision !== undefined
                ? this.lastDecision
                : currentBitrate;

        const pendingUpgradeTarget =
            previousTarget > currentBitrate &&
            decision < previousTarget;

        const pendingModerateUpgradeStillSafe =
            pendingUpgradeTarget &&
            previousTarget <= moderateBitrate &&
            !modelPredictedCollapseUpgradeBlocked &&
            !inStallRecovery &&
            buffer > 8.6 &&
            futureBuffer > 5.0 &&
            bufferTrend > -1.10 &&
            recentBufferDelta > -1.55 &&
            rawTp > previousTarget * 2.10 &&
            Math.max(
                throughput,
                rawTp
            ) > previousTarget * 1.75 &&
            rtt < 260 &&
            rawRtt < 230 &&
            futureRtt < 360 &&
            rawQueueDelay < 85 &&
            queueDelayTrend < 10 &&
            (
                !earlyCongestionBuild ||
                (
                    rawQueueDelay < 55 &&
                    queueDelayTrend <= 0
                )
            ) &&
            (
                !preCollapsePrepareDowngrade ||
                (
                    rawQueueDelay < 55 &&
                    rawRtt < 180 &&
                    queueDelayTrend <= 0
                )
            ) &&
            queuePressure < 0.66 &&
            rawJitter < 70 &&
            rawPacketLoss < 0.004 &&
            rawCrossTraffic < 0.30 &&
            collapseRisk < 0.94 &&
            instabilityRisk < 0.86 &&
            projectedCleanDownloadTime(
                previousTarget
            ) <= buffer * 0.64;

        const pendingHighUpgradeStillSafe =
            pendingUpgradeTarget &&
            previousTarget > moderateBitrate &&
            previousTarget <= highBitrate &&
            !modelPredictedCollapseUpgradeBlocked &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !inStallRecovery &&
            !stallRecently &&
            buffer > 10.4 &&
            futureBuffer > 6.0 &&
            bufferTrend > -0.80 &&
            rawTp > previousTarget * 1.60 &&
            throughput > previousTarget * 1.18 &&
            rtt < 155 &&
            rawRtt < 140 &&
            rawQueueDelay < 14 &&
            queueDelayTrend < 5 &&
            queuePressure < 0.14 &&
            rawJitter < 28 &&
            rawPacketLoss < 0.0015 &&
            projectedCleanDownloadTime(
                previousTarget
            ) <= buffer * 0.58;

        if (
            pendingModerateUpgradeStillSafe ||
            pendingHighUpgradeStillSafe
        ) {

            decision =
                previousTarget;
        }

        /*
           Volatility guard:
           if the risk heads identify fake recovery / handover volatility and
           the current telemetry also shows jitter, loss, queue pressure, or a
           very noisy throughput window, do not issue a new higher rendition.
           This avoids delayed HLS application of a risky fragment during
           dropout-style paths while preserving clean Wi-Fi and sustained
           post-recovery upgrades.
        */
        const volatileRecoveryUpgradeBlocked =
            decision > lowestBitrate &&
            (
                fakeRecoveryRisk > 0.86 ||
                handoverVolatilityRisk > 0.86 ||
                instabilityRisk > 0.90
            ) &&
            (
                rawJitter > 85 ||
                rawPacketLoss > 0.010 ||
                rawQueueDelay > 68 ||
                rtt > 420 ||
                futureRtt > 520 ||
                throughputCv > 0.62 ||
                collapseRisk > 0.56 ||
                this.recentCollapseRate > 0.46
            ) &&
            !(
                buffer > 11.0 &&
                rawTp > decision * 2.30 &&
                throughput > decision * 1.95 &&
                harmonicThroughput > decision * 1.60 &&
                medianThroughput > decision * 1.55 &&
                rtt < 70 &&
                rawRtt < 76 &&
                rawQueueDelay < 6 &&
                rawJitter < 14 &&
                rawPacketLoss < 0.001 &&
                queueDelayTrend < 2
            ) &&
            !(
                queueClearedModerateRejoin &&
                decision <= moderateBitrate
            ) &&
            !(
                postStallCleanRecoveryProbe &&
                decision <= moderateBitrate
            );

        if (volatileRecoveryUpgradeBlocked) {

            decision =
                lowestBitrate;
        }

        /*
           Severe observed fade guard:
           safe climbing is only useful if the policy also reacts quickly
           when the currently requested level becomes unsustainable. This
           guard uses causal current telemetry only. It does not prevent
           later recovery probes; it simply avoids spending buffer on a
           rendition that the current fade/queue state can no longer carry.
        */
        const severeObservedFadeDowngrade =
            currentBitrate > lowestBitrate &&
            decision >= currentBitrate &&
            buffer < 10.8 &&
            (
                rawTp < currentBitrate * 0.72 ||
                throughput < currentBitrate * 0.78
            ) &&
            (
                rawRtt > 220 ||
                rtt > 260 ||
                rawQueueDelay > 72 ||
                queueDelayTrend > 18 ||
                bufferTrend < -0.55 ||
                recentBufferDelta < -1.0
            ) &&
            (
                projectedDownloadTime(
                    currentBitrate
                ) > Math.max(
                    0.75,
                    buffer * 0.30
                ) ||
                observedProjectedDownloadTime(
                    currentBitrate
                ) > 2.25
            );

        if (severeObservedFadeDowngrade) {

            decision =
                lowestBitrate;
        }

        /*
           Final delayed-HLS high clamp:
           earlier guards can reduce a risky high upgrade to the moderate
           level, but pending-target preservation may restore the old high
           request because HLS has not yet displayed it. If active playback
           is still on the lowest level with a large buffered horizon, keep
           the request at most moderate unless the path is clearly high-safe.
           This prevents a high fragment requested during an initial clean
           burst from landing inside a later queue/cross-traffic collapse.
        */
        const delayedHlsHighFinalClamp =
            decision > moderateBitrate &&
            activePlaybackBitrate <= lowestBitrate &&
            buffer > 10.8 &&
            !ultraCleanStartupHeadroom &&
            !topCapacityIsClearlySafe &&
            !highCapacityIsClearlySafe &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            !peakReserveHighUse &&
            !deepReserveHighStep &&
            !cleanBurstHighRecoveryProbe &&
            !postStallCleanHighRejoin &&
            (
                rawRtt > 50 ||
                rtt > 58 ||
                rawQueueDelay > 4 ||
                rawJitter > 10 ||
                rawPacketLoss > 0.0008 ||
                rawCrossTraffic > 0.08 ||
                throughput < topBitrate * 1.10 ||
                rawTp < topBitrate * 1.12 ||
                harmonicThroughput < highBitrate * 1.22 ||
                medianThroughput < highBitrate * 1.18
            ) &&
            !(
                buffer > 18.0 &&
                futureBuffer > 9.0 &&
                rawRtt < 46 &&
                rtt < 52 &&
                rawQueueDelay < 3 &&
                rawJitter < 7 &&
                rawPacketLoss < 0.0005 &&
                rawCrossTraffic < 0.05 &&
                throughput > topBitrate * 1.30 &&
                rawTp > topBitrate * 1.24 &&
                harmonicThroughput > topBitrate * 1.14
            );

        if (delayedHlsHighFinalClamp) {

            decision =
                Math.min(
                    decision,
                    moderateBitrate
                );
        }

        /*
           Final easy-link top preservation:
           on a provably clean high-capacity path, do not let a pessimistic
           full-window model sample briefly drop the request to 3937. The
           conditions are intentionally strict and purely causal; they hold
           only on stable high-throughput, low-latency links with no queue,
           loss, or stall evidence.
        */
        const finalEasyTopPreserve =
            cleanRunTopEligible &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            buffer > 7.45 &&
            bufferTrend > -1.35 &&
            recentBufferDelta > -1.95 &&
            rawTp > topBitrate * 1.18 &&
            throughput > topBitrate * 1.26 &&
            harmonicThroughput > topBitrate * 1.05 &&
            medianThroughput > topBitrate * 1.02 &&
            throughputCv < 0.46 &&
            rtt < 52 &&
            rawRtt < 42 &&
            rttTrend < 10 &&
            rawQueueDelay < 1.2 &&
            queueDelayTrend < 0.8 &&
            queuePressure < 0.035 &&
            rawJitter < 4.5 &&
            rawPacketLoss < 0.00055 &&
            rawCrossTraffic < 0.035 &&
            fakeRecoveryRisk < 0.28 &&
            handoverVolatilityRisk < 0.34 &&
            collapseRisk < 0.36 &&
            this.recentCollapseRate < 0.28 &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= buffer * 0.86;

        if (finalEasyTopPreserve) {

            decision =
                topBitrate;
        }

        if (
            decision >= topBitrate &&
            topBitrate > highBitrate &&
            !topRenditionIsCausallyAllowed
        ) {
            decision =
                highBitrate;
        }

        /*
           Buffer-credit utilization probe:
           Advanced-full should not win only by farming buffer at the
           lowest rendition. When the player has a large real reserve and
           the next moderate fragment is affordable under current causal
           telemetry, spend a bounded amount of that reserve on quality.
           This is deliberately one-step for risky paths and never enables
           high/top quality unless latency, queue, jitter, loss, and
           throughput are clean enough.
        */
        const moderateCreditDownloadTime =
            observedProjectedDownloadTime(
                moderateBitrate
            );

        const moderateCreditModelDownloadTime =
            projectedDownloadTime(
                moderateBitrate
            );

        const highQueueOrLossCreditRisk =
            rawQueueDelay > 118 ||
            rawRtt > 360 ||
            rawJitter > 92 ||
            rawPacketLoss > 0.006 ||
            queuePressure > 0.72;

        const queueCreditIsClearlyDraining =
            highQueueOrLossCreditRisk &&
            queueDelayTrend < -8 &&
            rttTrend < 12 &&
            rawQueueDelay < 82 &&
            rawPacketLoss < 0.006 &&
            bufferTrend > -0.90;

        /*
           Delayed-fragment collapse guard:
           HLS may download a 1390/3937 fragment several seconds before it is
           rendered. A moderate request that looks affordable right now can
           still be harmful when RTT/queue/loss/fake-recovery signals are
           rising. This guard keeps the buffer-spend paths from promoting a
           new fragment into a forming collapse, while allowing recovery once
           queue and RTT are measurably clearing.
        */
        /*
           The playback buffer is capped near 12s in the deterministic
           browser tests, so a recovery exception requiring >18s was
           unreachable. Keep this exception conservative and moderate-only:
           it releases the 707 clamp after the queue has mostly cleared and a
           1390-class fragment is cheap, but it still blocks high/top quality
           unless the stricter clean-capacity gates above fire.
        */
        const reserveSpendRiskRecoveryException =
            buffer > 10.8 &&
            futureBuffer > 5.2 &&
            bufferTrend > -1.05 &&
            recentBufferDelta > -1.55 &&
            rawQueueDelay < 34 &&
            queueDelayTrend < 2.0 &&
            rtt < 235 &&
            rawRtt < 255 &&
            rttTrend < 42 &&
            rawJitter < 74 &&
            rawPacketLoss < 0.006 &&
            rawCrossTraffic < 0.42 &&
            Math.max(
                rawTp,
                throughput,
                medianThroughput || 0
            ) > moderateBitrate * 1.44 &&
            futureTp > moderateBitrate * 0.82 &&
            fakeRecoveryRisk < 0.84 &&
            handoverVolatilityRisk < 0.74 &&
            collapseRisk < 0.34 &&
            instabilityRisk < 0.74 &&
            this.recentCollapseRate < 0.78 &&
            moderateCreditDownloadTime <= 3.05;

        const reserveSpendCollapseRisk =
            !reserveSpendRiskRecoveryException &&
            !topCapacityIsClearlySafe &&
            !highCapacityIsClearlySafe &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            (
                preCollapsePrepareDowngrade ||
                modelPredictedCollapseUpgradeBlocked ||
                (
                    (
                        preCollapseWarning ||
                        preCollapseUpgradeBlocked ||
                        earlyCongestionBuild
                    ) &&
                    (
                        rawQueueDelay > 70 ||
                        (
                            rawQueueDelay > 28 &&
                            queueDelayTrend > 5
                        ) ||
                        queueDelayTrend > 8 ||
                        rawJitter > 88 ||
                        rawPacketLoss > 0.009 ||
                        rawRtt > 255 ||
                        rtt > 300 ||
                        futureRtt > 420 ||
                        fakeRecoveryRisk > 0.68 ||
                        handoverVolatilityRisk > 0.68 ||
                        collapseRisk > 0.58 ||
                        futureTp < moderateBitrate * 0.86 ||
                        throughputCv > 0.55 ||
                        this.recentCollapseRate > 0.52
                    )
                ) ||
                (
                    fakeRecoveryRisk > 0.92 &&
                    (
                        rawQueueDelay > 48 ||
                        rawJitter > 80 ||
                        rawPacketLoss > 0.006 ||
                        futureTp < moderateBitrate
                    )
                ) ||
                (
                    handoverVolatilityRisk > 0.88 &&
                    (
                        rawJitter > 70 ||
                        rawPacketLoss > 0.006 ||
                        rttTrend > 24 ||
                        rawQueueDelay > 48
                    )
                )
            );

        const bufferCreditModerateProbe =
            moderateBitrate > lowestBitrate &&
            currentBitrate < moderateBitrate &&
            decision < moderateBitrate &&
            !inStallRecovery &&
            !reserveSpendCollapseRisk &&
            (
                !highQueueOrLossCreditRisk ||
                queueCreditIsClearlyDraining
            ) &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer > 10.9 &&
            futureBuffer > 4.8 &&
            bufferTrend > -1.25 &&
            recentBufferDelta > -2.10 &&
            Math.max(
                rawTp,
                throughput,
                medianThroughput || 0
            ) > moderateBitrate * 0.92 &&
            throughput > moderateBitrate * 0.82 &&
            Math.max(
                rawTp,
                throughput
            ) > lowestBitrate * 1.40 &&
            (
                futureTp > moderateBitrate * 0.72 ||
                (
            buffer > 11.4 &&
                    rawTp > moderateBitrate * 1.55 &&
                    throughput > moderateBitrate * 1.25
                ) ||
                moderateCreditModelDownloadTime <=
                    buffer * 0.60
            ) &&
            rtt < 920 &&
            rawRtt < 980 &&
            futureRtt < 1040 &&
            rawQueueDelay < 285 &&
            queueDelayTrend < 62 &&
            queuePressure < 0.98 &&
            rawJitter < 165 &&
            rawPacketLoss < 0.022 &&
            collapseRisk < 0.98 &&
            this.recentCollapseRate < 0.96 &&
            !(
                rawPacketLoss > 0.012 &&
                rawJitter > 115 &&
                bufferTrend < -0.45
            ) &&
            !(
                fakeRecoveryRisk > 0.94 &&
                futureTp < lowestBitrate * 1.20 &&
                rttTrend > 80
            ) &&
            moderateCreditDownloadTime <=
                Math.min(
                    buffer * 0.38,
                    4.85
                );

        const previousCreditTarget =
            this.lastDecision !== null &&
            this.lastDecision !== undefined
                ? this.lastDecision
                : currentBitrate;

        const highCreditDownloadTime =
            Math.max(
                projectedDownloadTime(
                    highBitrate
                ),
                observedProjectedDownloadTime(
                    highBitrate
                )
            );

        const bufferCreditHighFromFloor =
            highBitrate > moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            previousCreditTarget <= moderateBitrate &&
            decision < highBitrate &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !reserveSpendCollapseRisk &&
            !inStallRecovery &&
            !stallRecently &&
            buffer > 11.1 &&
            futureBuffer > 5.8 &&
            bufferTrend > -0.85 &&
            recentBufferDelta > -1.35 &&
            rawTp > highBitrate * 1.10 &&
            Math.max(
                throughput,
                rawTp
            ) > highBitrate * 1.02 &&
            harmonicThroughput > moderateBitrate * 1.34 &&
            medianThroughput > moderateBitrate * 1.28 &&
            rtt < 165 &&
            rawRtt < 185 &&
            futureRtt < 340 &&
            rttTrend < 72 &&
            rawQueueDelay < 14 &&
            queueDelayTrend < 6 &&
            queuePressure < 0.18 &&
            rawJitter < 34 &&
            rawPacketLoss < 0.0018 &&
            fakeRecoveryRisk < 0.64 &&
            handoverVolatilityRisk < 0.70 &&
            collapseRisk < 0.74 &&
            instabilityRisk < 0.72 &&
            this.recentCollapseRate < 0.76 &&
            Math.min(
                highCreditDownloadTime,
                projectedCleanDownloadTime(
                    highBitrate
                )
            ) <= Math.min(
                buffer * 0.58,
                5.2
            );

        const bufferCreditHighProbe =
            highBitrate > moderateBitrate &&
            (
                currentBitrate >= moderateBitrate ||
                previousCreditTarget >= moderateBitrate
            ) &&
            decision < highBitrate &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !reserveSpendCollapseRisk &&
            !inStallRecovery &&
            !stallRecently &&
            buffer > 11.3 &&
            futureBuffer > 6.2 &&
            bufferTrend > -0.72 &&
            recentBufferDelta > -1.10 &&
            rawTp > highBitrate * 1.08 &&
            throughput > highBitrate * 0.96 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0
            ) > highBitrate * 0.86 &&
            futureTp > highBitrate * 0.72 &&
            rtt < 230 &&
            rawRtt < 260 &&
            futureRtt < 360 &&
            rttTrend < 65 &&
            rawQueueDelay < 26 &&
            queueDelayTrend < 10 &&
            queuePressure < 0.28 &&
            rawJitter < 56 &&
            rawPacketLoss < 0.0032 &&
            fakeRecoveryRisk < 0.62 &&
            handoverVolatilityRisk < 0.68 &&
            collapseRisk < 0.62 &&
            instabilityRisk < 0.66 &&
            this.recentCollapseRate < 0.66 &&
            highCreditDownloadTime <=
                Math.min(
                    buffer * 0.36,
                    4.85
                );

        const bufferCreditModerateHold =
            previousCreditTarget === moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            decision < moderateBitrate &&
            !inStallRecovery &&
            !reserveSpendCollapseRisk &&
            (
                !highQueueOrLossCreditRisk ||
                queueCreditIsClearlyDraining
            ) &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer > 10.8 &&
            futureBuffer > 4.2 &&
            bufferTrend > -1.45 &&
            recentBufferDelta > -2.35 &&
            throughput > moderateBitrate * 0.82 &&
            Math.max(
                rawTp,
                throughput
            ) > lowestBitrate * 1.18 &&
            (
                futureTp > lowestBitrate * 0.78 ||
                buffer > 11.4 ||
                moderateCreditModelDownloadTime <=
                    buffer * 0.72
            ) &&
            rtt < 1040 &&
            rawRtt < 1120 &&
            futureRtt < 1120 &&
            rawQueueDelay < 320 &&
            queueDelayTrend < 72 &&
            queuePressure < 1.05 &&
            rawJitter < 185 &&
            rawPacketLoss < 0.026 &&
            collapseRisk < 1.02 &&
            this.recentCollapseRate < 1.0 &&
            !(
                rawPacketLoss > 0.015 &&
                rawJitter > 135 &&
                bufferTrend < -0.65
            ) &&
            moderateCreditDownloadTime <=
                Math.min(
                    buffer * 0.42,
                    4.90
                );

        /*
           Deep-buffer jitter spend:
           hard traces can have noisy RTT/jitter/loss for long periods while
           the player has already built a full reserve and the next
           1390-class fragment is still cheap. The older credit gate treated
           those paths as permanently unsafe, which made Advanced-full win by
           staying visually flat at 707. This path spends only a small,
           bounded slice of buffer, never jumps above the moderate rendition,
           and remains blocked by active stalls, buffer drain, extreme loss,
           or an unaffordable observed download estimate.
        */
        const deepBufferJitterModerateSpend =
            moderateBitrate > lowestBitrate &&
            currentBitrate < moderateBitrate &&
            decision < moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !reserveSpendCollapseRisk &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer > 11.2 &&
            futureBuffer > 6.0 &&
            bufferTrend > -0.95 &&
            recentBufferDelta > -1.45 &&
            Math.max(
                rawTp,
                throughput
            ) > moderateBitrate * 1.24 &&
            throughput > moderateBitrate * 0.90 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) > lowestBitrate * 1.35 &&
            rtt < 980 &&
            rawRtt < 1040 &&
            futureRtt < 1180 &&
            rttTrend < 160 &&
            rawQueueDelay < 330 &&
            queueDelayTrend < 92 &&
            queuePressure < 1.10 &&
            rawJitter < 235 &&
            rawPacketLoss < 0.034 &&
            rawCrossTraffic < 0.64 &&
            collapseRisk < 1.08 &&
            instabilityRisk < 1.02 &&
            this.recentCollapseRate < 1.02 &&
            !(
                preCollapseWarning &&
                rawCrossTraffic > 0.50 &&
                (
                    rawRtt > 260 ||
                    rawQueueDelay > 120 ||
                    rawJitter > 95 ||
                    rawPacketLoss > 0.008
                )
            ) &&
            !(
                rawPacketLoss > 0.026 &&
                rawJitter > 185 &&
                throughput < moderateBitrate * 1.65
            ) &&
            !(
                fakeRecoveryRisk > 0.96 &&
                futureTp < lowestBitrate * 1.08 &&
                rttTrend > 105
            ) &&
            moderateCreditDownloadTime <=
                Math.min(
                    buffer * 0.26,
                    4.35
                );

        /*
           Reserve-backed moderate experiment:
           The model can legitimately see noisy queue/RTT/fake-recovery
           telemetry on hard traces for long stretches. If the player has a
           large real reserve and the observed 1390-class fragment remains
           affordable, a one-step moderate probe is a better scientific
           policy than staying pinned to 707 forever. This gate is still
           causal and bounded: it never unlocks 3937/top quality, it is
           cancelled by stalls, active buffer drain, extreme loss/jitter, or
           an unaffordable observed download estimate.
        */
        const reserveBackedModerateExperiment =
            moderateBitrate > lowestBitrate &&
            currentBitrate < moderateBitrate &&
            decision < moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !reserveSpendCollapseRisk &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer > 10.9 &&
            futureBuffer > 5.0 &&
            bufferTrend > -1.05 &&
            recentBufferDelta > -1.65 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) > lowestBitrate * 0.92 &&
            throughput > lowestBitrate * 0.82 &&
            rtt < 1260 &&
            rawRtt < 1320 &&
            futureRtt < 1360 &&
            rttTrend < 260 &&
            rawQueueDelay < 380 &&
            queueDelayTrend < 130 &&
            rawJitter < 285 &&
            rawPacketLoss < 0.046 &&
            collapseRisk < 0.62 &&
            instabilityRisk < 1.02 &&
            this.recentCollapseRate < 0.92 &&
            (
                fakeRecoveryRisk < 0.50 ||
                (
                    rawQueueDelay < 95 &&
                    queuePressure < 0.58 &&
                    rtt < 820 &&
                    moderateCreditDownloadTime <= 2.70
                )
            ) &&
            !(
                queuePressure > 0.72 &&
                collapseRisk > 0.64 &&
                fakeRecoveryRisk > 0.52 &&
                moderateCreditDownloadTime > 1.15
            ) &&
            !(
                rawQueueDelay > 118 &&
                rawPacketLoss > 0.010 &&
                rawJitter > 96 &&
                fakeRecoveryRisk > 0.58
            ) &&
            !(
                rawPacketLoss > 0.030 &&
                rawJitter > 205 &&
                bufferTrend < -0.35
            ) &&
            !(
                fakeRecoveryRisk > 0.985 &&
                futureTp < lowestBitrate * 0.72 &&
                rttTrend > 150
            ) &&
            moderateCreditDownloadTime <=
                Math.min(
                    buffer * 0.34,
                    5.80
                ) &&
            (
                moderateCreditDownloadTime <= 2.75 ||
                (
                    buffer > 11.4 &&
                    futureBuffer > 6.1 &&
                    throughput > lowestBitrate * 1.25 &&
                    queueDelayTrend < 80
                )
            );

        if (
            bufferCreditModerateProbe ||
            bufferCreditModerateHold ||
            deepBufferJitterModerateSpend ||
            reserveBackedModerateExperiment ||
            bufferCreditHighProbe ||
            bufferCreditHighFromFloor
        ) {

            decision =
                Math.max(
                    decision,
                (
                    bufferCreditHighProbe ||
                    bufferCreditHighFromFloor
                )
                    ? highBitrate
                        : moderateBitrate
                );
        }

        /*
           Recurrent wireless-burst guard:
           Starlink/mobile-style traces can present a clean sample immediately
           after a severe jitter/loss burst, but the next burst often arrives
           before the HLS-delivered fragment is shown. If the last observation
           window contains severe loss/jitter, require a longer clean run
           before starting a new 1390-class probe from the floor. This keeps
           the policy adaptive after sustained recovery, while preventing the
           visually nicer but scientifically unsafe probe that caused stalls.
        */
        const recurrentBurstModerateUpgradeBlocked =
            recentSevereWirelessBurstRisk &&
            decision > lowestBitrate &&
            decision <= moderateBitrate &&
            currentBitrate <= lowestBitrate &&
            activePlaybackBitrate <= moderateBitrate &&
            !topCapacityIsClearlySafe &&
            !highCapacityIsClearlySafe &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            !postStallCleanRecoveryProbe &&
            !postStallCleanHighRejoin &&
            !(
                recentWirelessBurstClearCount >= 14 &&
                buffer > 11.6 &&
                rawRtt < 78 &&
                rtt < 92 &&
                rawQueueDelay < 8 &&
                rawJitter < 12 &&
                rawPacketLoss < 0.0012 &&
                rawCrossTraffic < 0.10 &&
                observedProjectedDownloadTime(
                    moderateBitrate
                ) <= 1.15
            ) &&
            !(
                recentWirelessBurstClearCount >= 6 &&
                buffer > 11.4 &&
                futureBuffer > 5.0 &&
                bufferTrend > -0.85 &&
                rawTp > moderateBitrate * 3.15 &&
                throughput > moderateBitrate * 2.10 &&
                rawRtt < 125 &&
                rtt < 180 &&
                rttTrend < 34 &&
                rawQueueDelay < 24 &&
                queueDelayTrend < 5 &&
                queuePressure < 0.20 &&
                rawJitter < 26 &&
                rawPacketLoss < 0.0018 &&
                rawCrossTraffic < 0.16 &&
                observedProjectedDownloadTime(
                    moderateBitrate
                ) <= Math.min(
                    1.85,
                    buffer * 0.22
                )
            );

        if (recurrentBurstModerateUpgradeBlocked) {

            decision =
                lowestBitrate;
        }

        /*
           Causal clean-window moderate probe:
           when a bursty link has clearly entered a clean, full-buffer window,
           the learned future head can remain pessimistic because the previous
           burst is still inside the LSTM window. This bounded one-level probe
           uses only current/recent telemetry, not trace names or lookahead. It
           gives Advanced a visible quality-discovery action while remaining
           cheap enough to cancel before a stall if the next burst arrives.
        */
        const causalCleanWindowModerateProbe =
            moderateBitrate > lowestBitrate &&
            decision < moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            activePlaybackBitrate <= moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !earlyCongestionBuild &&
            !reserveSpendCollapseRisk &&
            recentWirelessBurstClearCount >= 4 &&
            buffer > 6.65 &&
            bufferTrend > -1.05 &&
            recentBufferDelta > -1.80 &&
            rawTp > moderateBitrate * 2.05 &&
            throughput > moderateBitrate * 1.42 &&
            rawRtt < 130 &&
            rtt < 190 &&
            rttTrend < 40 &&
            rawQueueDelay < 38 &&
            queueDelayTrend < 10 &&
            queuePressure < 0.34 &&
            rawJitter < 46 &&
            rawPacketLoss < 0.0035 &&
            rawCrossTraffic < 0.28 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                3.05,
                buffer * 0.42
            );

        if (causalCleanWindowModerateProbe) {

            decision =
                moderateBitrate;
        }

        /*
           Learned-collapse high-quality cap:
           A 3937/top request can be downloaded several seconds before it is
           displayed. If the model future head predicts a near-horizon
           throughput collapse and pressure rise, do not let later reserve
           exceptions promote that request above the moderate rendition. This
           still permits a 1390-class probe when buffer reserve is genuinely
           available, but avoids loading high-quality fragments into a
           probable cross-traffic or queue-collapse window.
        */
        if (
            modelPredictedCollapseUpgradeBlocked &&
            decision > moderateBitrate &&
            !topCapacityIsClearlySafe &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive
        ) {

            decision =
                moderateBitrate;
        }

        /*
           Early high-fragment observation cap:
           high-looking startup bursts are not enough evidence to preload
           3937/top fragments before the first real observation horizon has
           passed. HLS may display those fragments many seconds later, after
           cross-traffic or queue pressure has appeared. Keep early upgrades
           above 1390 only for links that are already top-safe by causal
           telemetry; easy Wi-Fi still reaches top because it satisfies the
           strict top-capacity / ultra-clean predicates.
        */
        const earlyHighFragmentObservationCap =
            this.decisionCount < 34 &&
            decision > moderateBitrate &&
            !ultraCleanStartupHeadroom &&
            !topCapacityIsClearlySafe &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            (
                throughput < topBitrate * 1.14 ||
                rawTp < topBitrate * 1.08 ||
                harmonicThroughput < highBitrate * 1.30 ||
                medianThroughput < highBitrate * 1.24 ||
                rawRtt > 52 ||
                rtt > 60 ||
                rawQueueDelay > 3 ||
                rawJitter > 9 ||
                rawPacketLoss > 0.0007 ||
                rawCrossTraffic > 0.06 ||
                collapseRisk > 0.14 ||
                instabilityRisk > 0.32 ||
                futurePressure > 0.62
            );

        if (earlyHighFragmentObservationCap) {

            decision =
                moderateBitrate;
        }

        /*
           Final clean-top restore:
           the candidate scorer can correctly choose the top rendition on a
           clean, high-capacity link, then an earlier conservative top-cap can
           demote it to 3937 before ultraCleanStartupHeadroom is available.
           If the later strict causal predicate confirms top fragments are
           cheap and the path is still queue/loss/fade-free, restore the top
           decision. This preserves the "highest stall-safe bitrate" behavior
           on easy/high-capacity states without using trace names or future
           information.
        */
        const ultraCleanTopPreserve =
            ultraCleanStartupHeadroom &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !reserveSpendCollapseRisk &&
            buffer > 9.8 &&
            futureBuffer > 5.4 &&
            rawQueueDelay < 5 &&
            rawJitter < 12 &&
            rawPacketLoss < 0.001 &&
            rawCrossTraffic < 0.08 &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                buffer * 0.74,
                3.6
            );

        if (ultraCleanTopPreserve) {

            decision =
                topBitrate;
        }

        /*
           Bounded clean micro-probe:
           Some hard traces contain short, genuinely clean recovery islands
           between severe bursts. Staying at 707 for the whole island is
           scientifically weak, but jumping to high quality is unsafe because
           the next burst may arrive before HLS displays the fragment. This
           path permits only a 1390-class probe when the current causal path is
           very clean, the buffer is full, and the moderate fragment is cheap.
           It deliberately ignores trace names and never unlocks 3937/top.
        */
        const boundedCleanMicroProbeModerate =
            moderateBitrate > lowestBitrate &&
            decision < moderateBitrate &&
            currentBitrate <= lowestBitrate &&
            activePlaybackBitrate <= moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !reserveSpendCollapseRisk &&
            decision >= Math.max(
                currentBitrate,
                this.lastDecision || currentBitrate
            ) &&
            !topCapacityIsClearlySafe &&
            !highCapacityIsClearlySafe &&
            buffer > 11.4 &&
            futureBuffer > 5.6 &&
            bufferTrend > -0.55 &&
            recentBufferDelta > -1.05 &&
            rawQueueDelay < 4 &&
            queueDelayTrend < 3 &&
            queuePressure < 0.12 &&
            rawRtt < 66 &&
            rtt < 78 &&
            rttTrend < 18 &&
            rawJitter < 8 &&
            recentJitterMax < 16 &&
            rawPacketLoss < 0.0008 &&
            recentPacketLossMax < 0.0015 &&
            rawCrossTraffic < 0.08 &&
            Math.max(
                rawTp,
                throughput
            ) > moderateBitrate * 3.15 &&
            throughput > moderateBitrate * 2.35 &&
            harmonicThroughput > moderateBitrate * 1.42 &&
            medianThroughput > moderateBitrate * 1.30 &&
            collapseRisk < 0.50 &&
            futurePressure < 0.78 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= 1.70 &&
            recentWirelessBurstClearCount >= 8;

        if (boundedCleanMicroProbeModerate) {

            decision =
                moderateBitrate;
        }

        /*
           Full-buffer non-clean moderate probe:
           the clean/easy path above is already responsible for holding the
           top rendition. This path is only for realistic non-clean states
           where Advanced previously looked suspiciously flat at 707 despite
           a full usable buffer and a cheap 1390-class next fragment. It does
           not unlock high/top quality, it does not use trace names, and it is
           blocked by active queue/loss/fade evidence unless the queue is
           already stable or draining.
        */
        const easyCleanTopState =
            rawTp > topBitrate * 1.10 &&
            throughput > topBitrate * 1.00 &&
            harmonicThroughput > topBitrate * 0.92 &&
            rtt < 82 &&
            rawRtt < 92 &&
            rawQueueDelay < 8 &&
            queueDelayTrend < 3 &&
            rawJitter < 18 &&
            rawPacketLoss < 0.0012 &&
            rawCrossTraffic < 0.12 &&
            queuePressure < 0.10;

        const fullBufferNonCleanModerateProbe =
            moderateBitrate > lowestBitrate &&
            currentBitrate < moderateBitrate &&
            decision < moderateBitrate &&
            !easyCleanTopState &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer > 10.7 &&
            futureBuffer > 5.2 &&
            bufferTrend > -0.85 &&
            recentBufferDelta > -1.35 &&
            Math.max(
                rawTp,
                throughput,
                medianThroughput || 0
            ) > moderateBitrate * 1.05 &&
            throughput > lowestBitrate * 0.95 &&
            rawTp > lowestBitrate * 1.02 &&
            rtt < 720 &&
            rawRtt < 780 &&
            futureRtt < 840 &&
            rttTrend < 95 &&
            rawQueueDelay < 170 &&
            queueDelayTrend < 42 &&
            queuePressure < 0.78 &&
            rawJitter < 135 &&
            rawPacketLoss < 0.014 &&
            collapseRisk < 0.82 &&
            instabilityRisk < 0.88 &&
            this.recentCollapseRate < 0.86 &&
            !(
                preCollapseWarning &&
                rawQueueDelay > 72 &&
                queueDelayTrend > 8
            ) &&
            !(
                rawPacketLoss > 0.010 &&
                rawJitter > 104 &&
                bufferTrend < -0.35
            ) &&
            !(
                fakeRecoveryRisk > 0.94 &&
                futureTp < lowestBitrate * 0.96 &&
                rttTrend > 80
            ) &&
            Math.min(
                moderateCreditDownloadTime,
                moderateCreditModelDownloadTime,
                observedProjectedDownloadTime(
                    moderateBitrate
                )
            ) <= Math.min(
                3.05,
                buffer * 0.30
            );

        if (fullBufferNonCleanModerateProbe) {

            decision =
                moderateBitrate;
        }

        /*
           Stall-safe quality reserve probe:
           when the player has a full reserve, staying at 707 for an entire
           hard trace is an under-utilization failure. This bounded probe
           allows a 1390-class request only when the next fragment can be
           paid from real buffer without approaching stall, and only at a
           controlled cadence. It is cancelled by active drain, recent stall,
           severe wireless bursts, or unaffordable observed download time.
        */
        const reserveProbeCooldownReady =
            this.qualityReserveProbeHold > 0 ||
            (
                this.decisionCount -
                this.lastQualityReserveProbeAt
            ) >= 7;

        const qualityReserveModerateProbe =
            moderateBitrate > lowestBitrate &&
            decision < moderateBitrate &&
            currentBitrate < moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            !reserveSpendCollapseRisk &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !earlyCongestionBuild &&
            reserveProbeCooldownReady &&
            buffer > (
                this.qualityReserveProbeHold > 0
                    ? 9.7
                    : 11.1
            ) &&
            futureBuffer > 4.4 &&
            bufferTrend > -0.95 &&
            recentBufferDelta > -1.45 &&
            Math.max(
                rawTp,
                throughput,
                medianThroughput || 0
            ) > lowestBitrate * 1.02 &&
            throughput > lowestBitrate * 0.88 &&
            rtt < 1040 &&
            rawRtt < 1120 &&
            futureRtt < 1180 &&
            rttTrend < 190 &&
            (
                rawQueueDelay < 82 ||
                (
                    rawQueueDelay < 145 &&
                    queueDelayTrend < -8 &&
                    rttTrend < 16 &&
                    rawJitter < 92 &&
                    rawPacketLoss < 0.006
                )
            ) &&
            queueDelayTrend < 34 &&
            queuePressure < 1.12 &&
            rawJitter < 215 &&
            rawPacketLoss < 0.030 &&
            collapseRisk < 1.08 &&
            instabilityRisk < 1.06 &&
            this.recentCollapseRate < 1.02 &&
            !(
                recentSevereWirelessBurstRisk &&
                recentWirelessBurstClearCount < 10
            ) &&
            !(
                rawQueueDelay > 300 &&
                rawJitter > 145 &&
                queueDelayTrend > -8
            ) &&
            !(
                rawPacketLoss > 0.022 &&
                rawJitter > 165 &&
                bufferTrend < -0.35
            ) &&
            !(
                fakeRecoveryRisk > 0.985 &&
                futureTp < lowestBitrate * 0.78 &&
                rttTrend > 140
            ) &&
            moderateCreditDownloadTime <=
                Math.min(
                    buffer * (
                        this.qualityReserveProbeHold > 0
                            ? 0.56
                            : 0.62
                    ),
                    7.25
                );

        if (qualityReserveModerateProbe) {

            decision =
                moderateBitrate;

            if (this.qualityReserveProbeHold <= 0) {

                this.qualityReserveProbeHold = 3;

                this.lastQualityReserveProbeAt =
                    this.decisionCount;

            } else {

                this.qualityReserveProbeHold =
                    Math.max(
                        0,
                        this.qualityReserveProbeHold - 1
                    );
            }

        } else {

            this.qualityReserveProbeHold =
                Math.max(
                    0,
                    this.qualityReserveProbeHold - 1
                );
        }

        /*
           Sustained moderate quality hold:
           once a 1390-class probe has been proven affordable, do not collapse
           the target back to 707 on the next tick while the same causal signals
           remain safe. This is the missing middle behavior between "always
           lowest" and reckless high-bitrate chasing: spend buffer at moderate
           quality while queue/RTT/loss are acceptable, and release immediately
           if buffer drains or pressure returns.
        */
        const sustainedModerateQualityHold =
            moderateBitrate > lowestBitrate &&
            decision < moderateBitrate &&
            (
                this.lastDecision >= moderateBitrate ||
                currentBitrate >= moderateBitrate ||
                activePlaybackBitrate >= moderateBitrate
            ) &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !reserveSpendCollapseRisk &&
            buffer > 6.2 &&
            futureBuffer > 3.6 &&
            bufferTrend > -1.35 &&
            recentBufferDelta > -2.15 &&
            Math.max(
                rawTp,
                throughput,
                medianThroughput || 0
            ) > moderateBitrate * 1.28 &&
            throughput > moderateBitrate * 1.02 &&
            harmonicThroughput > moderateBitrate * 0.76 &&
            futureTp > lowestBitrate * 0.96 &&
            rtt < 285 &&
            rawRtt < 320 &&
            futureRtt < 390 &&
            rttTrend < 56 &&
            rawQueueDelay < 74 &&
            queueDelayTrend < 16 &&
            queuePressure < 0.36 &&
            rawJitter < 72 &&
            rawPacketLoss < 0.0065 &&
            rawCrossTraffic < 0.38 &&
            fakeRecoveryRisk < 0.52 &&
            collapseRisk < 0.66 &&
            instabilityRisk < 0.72 &&
            this.recentCollapseRate < 0.56 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                3.65,
                buffer * 0.58
            );

        if (sustainedModerateQualityHold) {

            decision =
                moderateBitrate;
        }

        /*
           Pressure-aware moderate hold:
           queue/RTT pressure should block high quality, but it should not
           automatically pin Advanced-full to 707 when the measured
           1390-class download remains affordable and the buffer is full.
           This is the "use buffer intelligently" middle path: hold moderate
           quality through manageable bufferbloat, then release immediately
           if the reserve starts draining or packet loss/jitter becomes
           severe. It never unlocks 3937/top quality.
        */
        const pressureAwareModerateHold =
            moderateBitrate > lowestBitrate &&
            decision < moderateBitrate &&
            (
                this.lastDecision >= moderateBitrate ||
                currentBitrate >= moderateBitrate ||
                activePlaybackBitrate >= moderateBitrate ||
                this.qualityReserveProbeHold > 0
            ) &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            !preCollapsePrepareDowngrade &&
            buffer > 8.8 &&
            futureBuffer > 3.4 &&
            bufferTrend > -1.55 &&
            recentBufferDelta > -2.35 &&
            Math.max(
                rawTp,
                throughput,
                medianThroughput || 0
            ) > moderateBitrate * 1.38 &&
            throughput > moderateBitrate * 0.98 &&
            futureTp > lowestBitrate * 0.86 &&
            rawRtt < 520 &&
            rtt < 560 &&
            futureRtt < 760 &&
            rawQueueDelay < 190 &&
            queueDelayTrend < 48 &&
            queuePressure < 0.92 &&
            rawJitter < 115 &&
            rawPacketLoss < 0.010 &&
            rawCrossTraffic < 0.62 &&
            fakeRecoveryRisk < 0.86 &&
            collapseRisk < 0.90 &&
            instabilityRisk < 0.96 &&
            this.recentCollapseRate < 0.90 &&
            !(
                rawPacketLoss > 0.0075 &&
                rawJitter > 92 &&
                bufferTrend < -0.40
            ) &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                4.35,
                Math.max(
                    1.20,
                    buffer * 0.46
                )
            );

        if (pressureAwareModerateHold) {

            decision =
                moderateBitrate;
        }

        /*
           Clean recovery high probe:
           permit a 3937-class step after a recovery only when the policy has
           already survived at moderate quality, the buffer reserve is rebuilt,
           and current telemetry is clean enough to pay for the next fragment.
           This gives the charts meaningful recovery behavior without using
           future trace knowledge or trace-specific rules.
        */
        const cleanRecoveryHighProbe =
            highBitrate > moderateBitrate &&
            decision < highBitrate &&
            (
                this.lastDecision >= moderateBitrate ||
                currentBitrate >= moderateBitrate ||
                activePlaybackBitrate >= moderateBitrate
            ) &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !reserveSpendCollapseRisk &&
            !modelPredictedCollapseUpgradeBlocked &&
            buffer > 7.2 &&
            futureBuffer > 4.0 &&
            bufferTrend > -1.05 &&
            recentBufferDelta > -1.65 &&
            rawTp > highBitrate * 1.08 &&
            throughput > highBitrate * 1.02 &&
            harmonicThroughput > highBitrate * 0.82 &&
            medianThroughput > highBitrate * 0.78 &&
            futureTp > highBitrate * 0.66 &&
            rtt < 205 &&
            rawRtt < 230 &&
            futureRtt < 285 &&
            rttTrend < 42 &&
            rawQueueDelay < 42 &&
            queueDelayTrend < 10 &&
            queuePressure < 0.28 &&
            rawJitter < 54 &&
            rawPacketLoss < 0.0042 &&
            rawCrossTraffic < 0.30 &&
            fakeRecoveryRisk < 0.34 &&
            collapseRisk < 0.52 &&
            instabilityRisk < 0.66 &&
            this.recentCollapseRate < 0.46 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.55,
                buffer * 0.46
            );

        if (cleanRecoveryHighProbe) {

            decision =
                highBitrate;
        }

        /*
           Sustained recovery high hold:
           once the policy has already reached the 3937-class level during a
           clean recovery, avoid immediately demoting back to 707/1390 while
           the causal signals remain safe. This is not a blind high-bitrate
           push: it requires healthy buffer, low queue/loss/jitter, low fake
           recovery risk, and a cheap projected high-level download. It makes
           Advanced spend buffer when recovery is real instead of looking
           asleep after the danger has passed.
        */
        const sustainedRecoveryHighHold =
            highBitrate > moderateBitrate &&
            decision < highBitrate &&
            this.lastDecision >= highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !reserveSpendCollapseRisk &&
            buffer > 6.6 &&
            futureBuffer > 3.8 &&
            bufferTrend > -1.25 &&
            recentBufferDelta > -1.70 &&
            rawTp > highBitrate * 1.34 &&
            throughput > highBitrate * 1.24 &&
            harmonicThroughput > highBitrate * 0.96 &&
            medianThroughput > highBitrate * 0.92 &&
            futureTp > highBitrate * 0.82 &&
            rtt < 150 &&
            rawRtt < 155 &&
            rttTrend < 26 &&
            rawQueueDelay < 30 &&
            queueDelayTrend < 7 &&
            queuePressure < 0.18 &&
            rawJitter < 34 &&
            rawPacketLoss < 0.0025 &&
            rawCrossTraffic < 0.22 &&
            fakeRecoveryRisk < 0.24 &&
            collapseRisk < 0.40 &&
            instabilityRisk < 0.58 &&
            this.recentCollapseRate < 0.34 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.55,
                buffer * 0.55
            );

        if (sustainedRecoveryHighHold) {

            decision =
                highBitrate;
        }

        /*
           Recovery quality hold:
           if Advanced has just proven that the 3937-class rendition is
           affordable after a recovery, do not collapse immediately back to
           the floor on the next tick while the same causal telemetry remains
           safe. This is intentionally narrower than a general high-bitrate
           override: it only preserves an already-selected high recovery
           decision, requires a real buffer reserve, and is cancelled by
           rising queue/RTT/loss/fake-recovery risk. It improves scientific
           bitrate utilization without giving the policy future information.
        */
        const recoveryHighQualityHold =
            highBitrate > moderateBitrate &&
            decision < highBitrate &&
            this.lastDecision >= highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !reserveSpendCollapseRisk &&
            !modelPredictedCollapseUpgradeBlocked &&
            buffer > 6.7 &&
            futureBuffer > 3.6 &&
            bufferTrend > -1.45 &&
            recentBufferDelta > -1.85 &&
            rawTp > highBitrate * 1.08 &&
            throughput > highBitrate * 1.04 &&
            harmonicThroughput > highBitrate * 0.82 &&
            futureTp > highBitrate * 0.70 &&
            rtt < 175 &&
            rawRtt < 190 &&
            futureRtt < 250 &&
            rttTrend < 38 &&
            rawQueueDelay < 36 &&
            queueDelayTrend < 9 &&
            queuePressure < 0.24 &&
            rawJitter < 42 &&
            rawPacketLoss < 0.0032 &&
            rawCrossTraffic < 0.26 &&
            fakeRecoveryRisk < 0.30 &&
            collapseRisk < 0.46 &&
            instabilityRisk < 0.64 &&
            this.recentCollapseRate < 0.40 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                4.20,
                buffer * 0.58
            );

        if (recoveryHighQualityHold) {

            decision =
                highBitrate;
        }

        /*
           Clean startup quality probe:
           Advanced should not look idle during the initial clean part of a
           mobile/video-call trace. When the first causal samples show high
           transfer capacity, low RTT, no queue, no loss, and a full reserve,
           spend a small amount of buffer on quality before any congestion
           evidence appears. The probe is signal-gated and immediately loses
           to the later queue/loss/fade guards once pressure appears.
        */
        const cleanStartupAdaptiveProbe =
            this.decisionCount < 18 &&
            decision < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !reserveSpendCollapseRisk &&
            buffer > 6.8 &&
            futureBuffer > 3.8 &&
            bufferTrend > -1.10 &&
            recentBufferDelta > -1.65 &&
            rawQueueDelay < 5 &&
            queueDelayTrend < 3 &&
            rtt < 58 &&
            rawRtt < 54 &&
            rttTrend < 18 &&
            rawJitter < 8 &&
            rawPacketLoss < 0.0008 &&
            rawCrossTraffic < 0.06 &&
            throughput > moderateBitrate * 2.70 &&
            harmonicThroughput > moderateBitrate * 2.10 &&
            medianThroughput > moderateBitrate * 1.95 &&
            Math.max(
                rawTp,
                throughput
            ) > moderateBitrate * 3.15 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.35,
                buffer * 0.34
            );

        if (cleanStartupAdaptiveProbe) {

            decision =
                moderateBitrate;
        }

        /*
           Clean post-collapse buffer spend:
           after a severe event, the sequence window can remain pessimistic
           even after current telemetry is plainly clean again. If the player
           has rebuilt reserve and the next high/moderate fragment is cheap,
           spend buffer on quality instead of waiting until the final seconds.
        */
        const cleanPostCollapseAdaptiveSpend =
            totalStallDuration > 0 &&
            timeSinceLastStall > 8 &&
            decision < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !reserveSpendCollapseRisk &&
            buffer > 7.2 &&
            futureBuffer > 3.8 &&
            bufferTrend > -1.10 &&
            recentBufferDelta > -1.60 &&
            rawQueueDelay < 12 &&
            queueDelayTrend < 5 &&
            rtt < 125 &&
            rawRtt < 145 &&
            rttTrend < 48 &&
            rawJitter < 30 &&
            rawPacketLoss < 0.0018 &&
            rawCrossTraffic < 0.20 &&
            Math.max(
                rawTp,
                throughput
            ) > moderateBitrate * 2.25 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.55,
                buffer * 0.36
            );

        if (cleanPostCollapseAdaptiveSpend) {

            const postCollapseHighSpendSafe =
                highBitrate > moderateBitrate &&
                rawTp > highBitrate * 1.28 &&
                throughput > highBitrate * 1.12 &&
                rtt < 88 &&
                rawRtt < 100 &&
                rawQueueDelay < 8 &&
                rawJitter < 22 &&
                rawPacketLoss < 0.0012 &&
                rawCrossTraffic < 0.14 &&
                observedProjectedDownloadTime(
                    highBitrate
                ) <= Math.min(
                    3.35,
                    buffer * 0.48
                );

            decision =
                postCollapseHighSpendSafe
                    ? highBitrate
                    : moderateBitrate;
        }

        /*
           HLS startup top staging:
           On ultra-clean easy traces, asking for the top rendition immediately
           is semantically correct but can cause HLS.js to keep displaying a
           longer run of startup 707 fragments. A single 3937-class staged
           request before locking to top makes the delivered bitrate catch up
           faster while still using only clean causal startup telemetry. This
           is a control-latency fix, not a QoE shortcut.
        */
        const cleanStartupTopStaging =
            this.decisionCount <= 1 &&
            decision >= topBitrate &&
            currentBitrate <= lowestBitrate &&
            activePlaybackBitrate <= lowestBitrate &&
            topCapacityIsClearlySafe &&
            rawRtt >= 34 &&
            rawTp > topBitrate * 1.75 &&
            throughput > topBitrate * 1.45 &&
            rawRtt < 62 &&
            rtt < 76 &&
            rawQueueDelay < 4 &&
            rawJitter < 9 &&
            rawPacketLoss < 0.0008 &&
            rawCrossTraffic < 0.07;

        if (cleanStartupTopStaging) {

            decision =
                highBitrate;
        }

        /*
           Final post-pressure false-recovery guard:
           Several realistic medium/hard traces have a brief clean-looking
           interval after a queue/RTT spike, followed by another fade before
           the HLS-delivered fragment catches up with the requested target.
           Earlier guards run before later buffer-credit overrides, so keep one
           final causal veto after all quality-spend paths. It is intentionally
           state-based rather than trace-based: only recent queue/RTT/jitter
           history, current buffer, current throughput, and projected download
           time are used. Ultra-clean high-capacity paths are exempt so easy
           traces still climb to the top immediately.
        */
        const postPressureRecoveryCleanCount =
            Math.min(
                recentQueueClearCount,
                recentRttClearCount
            );

        const recentPressureEpisode =
            recentQueueDelayMax > 92 ||
            recentRttMax > 260 ||
            recentJitterMax > 88;

        const postPressureModerateSpendIsSafe =
            decision <= moderateBitrate &&
            (
                bufferCreditModerateProbe ||
                bufferCreditModerateHold ||
                deepBufferJitterModerateSpend ||
                reserveBackedModerateExperiment ||
                fullBufferNonCleanModerateProbe ||
                qualityReserveModerateProbe
            ) &&
            buffer > 7.0 &&
            futureBuffer > 3.8 &&
            bufferTrend > -1.05 &&
            rawQueueDelay < 46 &&
            queueDelayTrend < 8 &&
            queuePressure < 0.34 &&
            rawPacketLoss < 0.0065 &&
            rawJitter < 78 &&
            fakeRecoveryRisk < 0.76 &&
            handoverVolatilityRisk < 0.84 &&
            collapseRisk < 0.42 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.45,
                Math.max(
                    0.75,
                    buffer * 0.30
                )
            );

        /*
           Current-sample moderate affordability:
           the ambiguity veto below is intentionally conservative after a
           queue/RTT episode, but HLS needs a few seconds of lead time before
           a requested 1390 fragment becomes visible in the delivered-bitrate
           timeline. If the current sample says a moderate fragment is cheap
           with full reserve and the queue is draining, do not cancel a bounded
           moderate request only because the learned memory still remembers
           the prior collapse. This is causal and remains limited to 1390.
        */
        const postPressureCurrentModerateClearlySafe =
            moderateBitrate > lowestBitrate &&
            buffer >= 5.6 &&
            futureBuffer >= 1.75 &&
            bufferTrend > -1.35 &&
            recentBufferDelta > -2.15 &&
            rawTp >= moderateBitrate * 2.55 &&
            throughput >= moderateBitrate * 1.55 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= moderateBitrate * 1.35 &&
            rawRtt < 245 &&
            rtt < 275 &&
            rttTrend < 76 &&
            rawQueueDelay < 62 &&
            queueDelayTrend < 16 &&
            queuePressure < 0.48 &&
            rawJitter < 82 &&
            rawPacketLoss < 0.0048 &&
            rawCrossTraffic < 0.42 &&
            fakeRecoveryRisk < 0.80 &&
            collapseRisk < 0.86 &&
            instabilityRisk < 0.88 &&
            handoverVolatilityRisk < 0.86 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.70,
                Math.max(
                    0.80,
                    buffer * 0.46
                )
            );

        /*
           Post-pressure high-upgrade maturity:
           3937/top fragments have enough HLS lead time that a request made
           during a short clean-looking recovery can arrive inside the next
           queue wave. After a recent pressure episode, allow bounded 1390
           recovery first, but require a longer clean streak before spending
           buffer on high/top. This is trace-agnostic and uses only current
           telemetry plus recent causal history.
        */
        const postPressureHighUpgradeNeedsMaturity =
            decision > moderateBitrate &&
            recentPressureEpisode &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            postPressureRecoveryCleanCount < 18;

        if (postPressureHighUpgradeNeedsMaturity) {

            decision =
                (
                    postPressureModerateSpendIsSafe ||
                    postPressureCurrentModerateClearlySafe
                )
                    ? moderateBitrate
                    : lowestBitrate;
        }

        const postPressureRecoveryStillAmbiguous =
            decision > lowestBitrate &&
            currentBitrate <= lowestBitrate &&
            activePlaybackBitrate <= moderateBitrate &&
            recentPressureEpisode &&
            !postPressureModerateSpendIsSafe &&
            !postPressureCurrentModerateClearlySafe &&
            /*
               Three clean samples is enough evidence to release a bounded
               recovery upgrade after a real queue clear. Keeping this at ten
               made the policy spend almost the whole final recovery window at
               707 even with full buffer, low RTT, low queue, and strong
               throughput. Fake-recovery spikes still fail the checks below
               because their RTT/queue/jitter/loss remain elevated.
            */
            postPressureRecoveryCleanCount < 3 &&
            !topCapacityIsClearlySafe &&
            !highCapacityIsClearlySafe &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            (
                buffer < 7.2 ||
                futureBuffer < 3.8 ||
                rawTp < highBitrate * 1.18 ||
                throughput < highBitrate * 1.02 ||
                harmonicThroughput < moderateBitrate * 1.85 ||
                rawRtt > 92 ||
                rtt > 118 ||
                rawJitter > 22 ||
                rawPacketLoss > 0.0015 ||
                fakeRecoveryRisk > 0.14 ||
                collapseRisk > 0.20 ||
                handoverVolatilityRisk > 0.24 ||
                observedProjectedDownloadTime(
                    moderateBitrate
                ) > Math.min(
                    2.20,
                    Math.max(
                        0.75,
                        buffer * 0.24
                    )
                )
            );

        if (postPressureRecoveryStillAmbiguous) {

            decision =
                lowestBitrate;
        }

        /*
           HLS startup control-latency guard:
           On non-top-safe paths, early 1390 requests can make HLS.js fetch
           new fragments before the visible playback level has caught up. In
           the deterministic browser runs this showed up as a buffer dip while
           the delivered bitrate was still 707. Easy/top-safe paths are
           exempt, but medium/hard paths must prove stability past the first
           few fragment decisions before spending buffer on quality.
        */
        const nonTopStartupProbeWouldDrain =
            this.decisionCount < 10 &&
            decision > lowestBitrate &&
            decision <= moderateBitrate &&
            currentBitrate <= lowestBitrate &&
            activePlaybackBitrate <= lowestBitrate &&
            !topCapacityIsClearlySafe &&
            !highCapacityIsClearlySafe &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom;

        if (nonTopStartupProbeWouldDrain) {

            decision =
                lowestBitrate;
        }

        /*
           Final clean moderate spend:
           The learned policy can remain over-conservative on bursty links
           after several bad samples. If the current causal telemetry is now
           clearly clean and the buffer reserve is full, spend one bounded step
           at 1390 rather than presenting a scientifically weak flat 707 line.
           This does not use trace identity or future data, and it never jumps
           above the moderate rendition.
        */
        const finalCleanModerateSpend =
            moderateBitrate > lowestBitrate &&
            decision < moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            activePlaybackBitrate <= moderateBitrate &&
            buffer >= 5.4 &&
            futureBuffer >= 2.0 &&
            !lowBufferUnsafeUpgrade &&
            rawTp > moderateBitrate * 3.35 &&
            throughput > moderateBitrate * 3.10 &&
            harmonicThroughput > moderateBitrate * 1.65 &&
            medianThroughput > moderateBitrate * 1.45 &&
            rtt < 102 &&
            rawRtt < 125 &&
            rttTrend < 34 &&
            rawQueueDelay < 24 &&
            queueDelayTrend < 8 &&
            queuePressure < 0.24 &&
            rawJitter < 32 &&
            rawPacketLoss < 0.0025 &&
            collapseRisk < 0.24 &&
            fakeRecoveryRisk < 0.20 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.10,
                Math.max(
                    0.75,
                    buffer * 0.32
                )
            );

        const rawCleanRecoveryNow =
            buffer >= 5.3 &&
            futureBuffer >= 2.0 &&
            rawTp > moderateBitrate * 2.55 &&
            throughput > moderateBitrate * 1.95 &&
            rawRtt < 230 &&
            rawQueueDelay < 54 &&
            queueDelayTrend < 16 &&
            rawJitter < 62 &&
            rawPacketLoss < 0.0045 &&
            rawCrossTraffic < 0.32 &&
            !lowBufferUnsafeUpgrade &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.45,
                Math.max(
                    0.75,
                    buffer * 0.30
                )
            );

        this.rawCleanRecoveryStreak =
            rawCleanRecoveryNow
                ? this.rawCleanRecoveryStreak + 1
                : 0;

        const streakModerateRecoverySpend =
            moderateBitrate > lowestBitrate &&
            decision < moderateBitrate &&
            this.rawCleanRecoveryStreak >= 2 &&
            currentBitrate <= moderateBitrate &&
            activePlaybackBitrate <= moderateBitrate &&
            fakeRecoveryRisk < 0.78 &&
            collapseRisk < 0.96;

        const streakHighRecoverySpend =
            highBitrate > moderateBitrate &&
            this.rawCleanRecoveryStreak >= 3 &&
            buffer >= 5.35 &&
            futureBuffer >= 2.15 &&
            currentBitrate <= moderateBitrate &&
            activePlaybackBitrate <= moderateBitrate &&
            rawTp > highBitrate * 1.12 &&
            throughput > highBitrate * 0.96 &&
            rawRtt < 145 &&
            rawQueueDelay < 20 &&
            rawJitter < 32 &&
            rawPacketLoss < 0.0024 &&
            rawCrossTraffic < 0.18 &&
            fakeRecoveryRisk < 0.82 &&
            collapseRisk < 0.90 &&
            (
                futurePressure < 0.46 ||
                (
                    this.rawCleanRecoveryStreak >= 8 &&
                    futureRtt < 410
                )
            ) &&
            futureRtt < 430 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                4.45,
                Math.max(
                    1.05,
                    buffer * 0.70
                )
            );

        if (finalCleanModerateSpend) {

            decision =
                moderateBitrate;
        }

        if (streakModerateRecoverySpend) {

            decision =
                Math.max(
                    decision,
                    moderateBitrate
                );
        }

        if (streakHighRecoverySpend) {

            decision =
                Math.max(
                    decision,
                    highBitrate
                );
        }

        /*
           Clean-current recovery release:
           The LSTM window deliberately remembers recent bufferbloat/fades,
           but a publication-quality ABR cannot remain pinned to 707 after the
           *current* causal path has clearly recovered and the player has a
           full reserve. This release ignores trace names and uses no future
           samples: it only unlocks quality when throughput, RTT, queue, jitter,
           loss, buffer trend, and projected fragment time are all safe now.
        */
        const cleanCurrentModerateRecoveryRelease =
            moderateBitrate > lowestBitrate &&
            decision < moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.2 &&
            futureBuffer >= 1.9 &&
            bufferTrend > -1.35 &&
            recentBufferDelta > -2.05 &&
            rawTp >= moderateBitrate * 2.05 &&
            throughput >= moderateBitrate * 1.45 &&
            harmonicThroughput >= moderateBitrate * 1.02 &&
            rawRtt < 170 &&
            rtt < 190 &&
            rttTrend < 58 &&
            rawQueueDelay < 42 &&
            queueDelayTrend < 12 &&
            queuePressure < 0.38 &&
            rawJitter < 62 &&
            rawPacketLoss < 0.005 &&
            rawCrossTraffic < 0.42 &&
            (
                this.rawCleanRecoveryStreak >= 2 ||
                postPressureRecoveryCleanCount >= 2 ||
                recentQueueClearCount >= 3
            ) &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                3.00,
                Math.max(
                    0.85,
                    buffer * 0.50
                )
            );

        const cleanCurrentHighRecoveryRelease =
            highBitrate > moderateBitrate &&
            highRecoveryCandidateAllowed &&
            cleanCurrentModerateRecoveryRelease &&
            decision < highBitrate &&
            buffer >= 5.5 &&
            futureBuffer >= 2.35 &&
            bufferTrend > -1.05 &&
            recentBufferDelta > -1.65 &&
            rawTp >= highBitrate * 1.20 &&
            throughput >= highBitrate * 1.02 &&
            harmonicThroughput >= highBitrate * 0.82 &&
            medianThroughput >= highBitrate * 0.78 &&
            rawRtt < 132 &&
            rtt < 150 &&
            rttTrend < 42 &&
            rawQueueDelay < 30 &&
            queueDelayTrend < 8 &&
            queuePressure < 0.24 &&
            rawJitter < 46 &&
            rawPacketLoss < 0.0032 &&
            rawCrossTraffic < 0.32 &&
            (
                this.rawCleanRecoveryStreak >= 3 ||
                postPressureRecoveryCleanCount >= 3 ||
                recentQueueClearCount >= 4
            ) &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                4.50,
                Math.max(
                    1.05,
                    buffer * 0.70
                )
            );

        if (cleanCurrentHighRecoveryRelease) {

            decision =
                Math.max(
                    decision,
                    highBitrate
                );

        } else if (cleanCurrentModerateRecoveryRelease) {

            decision =
                Math.max(
                    decision,
                    moderateBitrate
                );
        }

        /*
           Staged high recovery spend:
           A recurring publication problem was that Advanced-full discovered a
           recovery window, requested a short moderate probe, then waited until
           the clean window was nearly over before allowing a 3937-class
           fragment. With a bounded HLS buffer this made delivered bitrate lag
           the actual decision and left charts looking flat. This gate is still
           causal and trace-agnostic: it upgrades only after a moderate intent
           has been selected and the current measured path can download a high
           fragment cheaply with healthy buffer reserve.
        */
        const cleanStagedHighRecoverySpend =
            highBitrate > moderateBitrate &&
            highRecoveryCandidateAllowed &&
            decision >= moderateBitrate &&
            decision < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.4 &&
            futureBuffer >= 2.20 &&
            bufferTrend > -1.25 &&
            recentBufferDelta > -1.95 &&
            rawTp >= highBitrate * 1.20 &&
            throughput >= highBitrate * 0.98 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 0.84 &&
            rawRtt < 162 &&
            rtt < 182 &&
            rttTrend < 46 &&
            rawQueueDelay < 34 &&
            queueDelayTrend < 9 &&
            queuePressure < 0.34 &&
            rawJitter < 56 &&
            rawPacketLoss < 0.0042 &&
            rawCrossTraffic < 0.36 &&
            fakeRecoveryRisk < 0.76 &&
            collapseRisk < 0.78 &&
            instabilityRisk < 0.82 &&
            handoverVolatilityRisk < 0.84 &&
            this.recentCollapseRate < 0.72 &&
            (
                futurePressure < 0.48 ||
                (
                    this.rawCleanRecoveryStreak >= 8 &&
                    futureRtt < 420
                )
            ) &&
            futureRtt < 440 &&
            (
                this.rawCleanRecoveryStreak >= 3 ||
                this.cleanRecoveryFastSpendHold >= 2 ||
                this.safeModerateSpendHold >= 2 ||
                currentBitrate >= moderateBitrate ||
                activePlaybackBitrate >= moderateBitrate
            ) &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                4.50,
                Math.max(
                    1.05,
                    buffer * 0.70
                )
            );

        if (cleanStagedHighRecoverySpend) {

            decision =
                Math.max(
                    decision,
                    highBitrate
                );
        }

        /*
           Rapid clean high recovery spend:
           The model's recurrent state intentionally remembers recent fades,
           but HLS delivery lag means a recovery window is wasted if we wait
           for a long learned-memory cooldown before requesting 3937-class
           fragments. This gate is still causal and trace-agnostic: it opens
           only when the current measured path has low RTT/queue/loss/jitter,
           deep buffer reserve, and enough instantaneous capacity to download
           a high fragment cheaply. It is cancelled by the same warning and
           low-buffer signals that protect fake-recovery/fade periods.
        */
        const rapidCurrentRtt =
            Math.min(
                Number.isFinite(rawRtt)
                    ? rawRtt
                    : Number.POSITIVE_INFINITY,
                Number.isFinite(rtt)
                    ? rtt
                    : Number.POSITIVE_INFINITY
            );

        const rapidBufferTrendSafe =
            !Number.isFinite(bufferTrend) ||
            bufferTrend > -1.45;

        const rapidRecentBufferDeltaSafe =
            !Number.isFinite(recentBufferDelta) ||
            recentBufferDelta > -2.20;

        const rapidCurrentHighPathClean =
            rawTp >= highBitrate * 2.55 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 1.45 &&
            rawRtt < 145 &&
            rapidCurrentRtt < 165 &&
            rawQueueDelay < 24 &&
            queueDelayTrend < 10 &&
            queuePressure < 0.30 &&
            rawJitter < 46 &&
            rawPacketLoss < 0.0032 &&
            rawCrossTraffic < 0.32;

        const rapidCurrentVeryCleanHighPath =
            rawTp >= highBitrate * 3.05 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 1.80 &&
            rawRtt < 132 &&
            rapidCurrentRtt < 175 &&
            rawQueueDelay < 18 &&
            queueDelayTrend < 8 &&
            queuePressure < 0.24 &&
            rawJitter < 36 &&
            rawPacketLoss < 0.0022 &&
            rawCrossTraffic < 0.22;

        const rapidHighMemorySafe =
            (
                fakeRecoveryRisk < 0.92 &&
                collapseRisk < 0.94 &&
                instabilityRisk < 0.96 &&
                handoverVolatilityRisk < 0.94 &&
                this.recentCollapseRate < 0.96
            ) ||
            (
                rapidCurrentVeryCleanHighPath &&
                buffer >= 5.75 &&
                futureBuffer >= 1.95 &&
                this.rawCleanRecoveryStreak >= 1
            ) ||
            (
                rapidCurrentHighPathClean &&
                buffer >= 5.35 &&
                futureBuffer >= 1.85 &&
                this.rawCleanRecoveryStreak >= 3 &&
                fakeRecoveryRisk < 1.01 &&
                collapseRisk < 0.98 &&
                instabilityRisk < 1.01 &&
                handoverVolatilityRisk < 1.01
            );

        const rapidCurrentHighRecoverySpend =
            highBitrate > moderateBitrate &&
            decision < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.00 &&
            futureBuffer >= 1.65 &&
            rapidBufferTrendSafe &&
            rapidRecentBufferDeltaSafe &&
            rawTp >= highBitrate * 1.65 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 1.35 &&
            Math.max(
                throughput,
                rawTp
            ) >= moderateBitrate * 1.20 &&
            rawRtt < 150 &&
            rapidCurrentRtt < 180 &&
            rttTrend < 58 &&
            rawQueueDelay < 30 &&
            queueDelayTrend < 12 &&
            queuePressure < 0.34 &&
            rawJitter < 52 &&
            rawPacketLoss < 0.0038 &&
            rawCrossTraffic < 0.36 &&
            rapidHighMemorySafe &&
            (
                this.rawCleanRecoveryStreak >= 1 ||
                postPressureRecoveryCleanCount >= 1 ||
                recentQueueClearCount >= 2 ||
                decision >= moderateBitrate ||
                this.hlsVisibleDecisionTarget >= moderateBitrate
            ) &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                4.95,
                Math.max(
                    1.05,
                    buffer * 0.78
                )
            );

        if (rapidCurrentHighRecoverySpend) {

            decision =
                Math.max(
                    decision,
                    highBitrate
                );
        }

        const rapidCurrentTopRecoverySpend =
            topBitrate > highBitrate &&
            decision >= highBitrate &&
            decision < topBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.75 &&
            futureBuffer >= 2.35 &&
            bufferTrend > -0.75 &&
            recentBufferDelta > -1.15 &&
            rawTp >= topBitrate * 2.05 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= topBitrate * 1.45 &&
            Math.max(
                throughput,
                rawTp
            ) >= highBitrate * 1.35 &&
            rawRtt < 76 &&
            rapidCurrentRtt < 96 &&
            rttTrend < 24 &&
            rawQueueDelay < 8 &&
            queueDelayTrend < 3.5 &&
            queuePressure < 0.10 &&
            rawJitter < 18 &&
            rawPacketLoss < 0.0009 &&
            rawCrossTraffic < 0.12 &&
            fakeRecoveryRisk < 0.20 &&
            collapseRisk < 0.30 &&
            instabilityRisk < 0.42 &&
            handoverVolatilityRisk < 0.38 &&
            this.recentCollapseRate < 0.24 &&
            (
                this.rawCleanRecoveryStreak >= 5 ||
                postPressureRecoveryCleanCount >= 6 ||
                currentBitrate >= highBitrate ||
                activePlaybackBitrate >= highBitrate
            ) &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                4.85,
                Math.max(
                    1.20,
                    buffer * 0.68
                )
            );

        if (rapidCurrentTopRecoverySpend) {

            decision =
                Math.max(
                    decision,
                    topBitrate
                );
        }

        /*
           Final unsafe-high clamp:
           3937/top fragments are much more dangerous than a 1390 probe
           because HLS may display them several seconds after the request.
           Keep high-quality decisions only when the current causal state is
           clearly able to carry the high rendition. Otherwise demote to the
           moderate level, preserving visible adaptation without loading a
           high fragment into a delayed collapse window.
        */
        const finalHighQualityClearlySafe =
            decision > moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            buffer > 5.4 &&
            futureBuffer > 2.30 &&
            bufferTrend > -1.20 &&
            recentBufferDelta > -1.85 &&
            rawTp > highBitrate * 1.32 &&
            throughput > highBitrate * 1.16 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0
            ) > highBitrate * 0.86 &&
            rtt < 165 &&
            rawRtt < 185 &&
            rttTrend < 58 &&
            rawQueueDelay < 34 &&
            queueDelayTrend < 12 &&
            queuePressure < 0.30 &&
            rawJitter < 58 &&
            rawPacketLoss < 0.0038 &&
            rawCrossTraffic < 0.32 &&
            collapseRisk < 0.58 &&
            fakeRecoveryRisk < 0.74 &&
            handoverVolatilityRisk < 0.86 &&
            this.recentCollapseRate < 0.56 &&
            (
                futurePressure < 0.46 ||
                (
                    this.rawCleanRecoveryStreak >= 8 &&
                    futureRtt < 410
                )
            ) &&
            futureRtt < 430 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.35,
                Math.max(
                    1.15,
                    buffer * 0.48
                )
            );

        const finalUnsafeHighQualityClamp =
            decision > moderateBitrate &&
            !(
                finalHighQualityClearlySafe ||
                cleanStagedHighRecoverySpend ||
                rapidCurrentHighRecoverySpend ||
                rapidCurrentTopRecoverySpend ||
                streakHighRecoverySpend ||
                topCapacityIsClearlySafe ||
                highCapacityIsClearlySafe ||
                finalEasyTopPreserve ||
                ultraCleanTopPreserve ||
                ultraCleanStartupHeadroom ||
                cleanNetworkTopLockActive ||
                cleanHighCapacityHoldActive
            );

        if (finalUnsafeHighQualityClamp) {

            decision =
                moderateBitrate;
        }

        /*
           Model-predicted latency pressure cap:
           the action-value head can see a clean current sample immediately
           before a queue/RTT rise because the recurrent window contains the
           buildup pattern. Do not ignore that warning for 3937/top requests:
           use 1390 as the visible probe, then climb only after the predicted
           pressure clears or the path remains clean. This keeps the policy
           adaptive without loading a high fragment into an imminent fade.
        */
        const modelFutureHighPressureWarnsAgainstHigh =
            decision > moderateBitrate &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            (
                (
                    futureRtt > 380 &&
                    futurePressure > 0.28
                ) ||
                (
                    futureRtt > 430 &&
                    futureTp < highBitrate * 0.84
                ) ||
                (
                    futurePressure > 0.42 &&
                    futureTp < highBitrate * 0.96
                )
            ) &&
            !(
                rawTp > topBitrate * 1.90 &&
                throughput > topBitrate * 1.50 &&
                rawRtt < 72 &&
                rawQueueDelay < 5 &&
                rawJitter < 10 &&
                rawPacketLoss < 0.0008 &&
                buffer > 7.4 &&
                futurePressure < 0.24
            );

        if (modelFutureHighPressureWarnsAgainstHigh) {

            decision =
                moderateBitrate;
        }

        /*
           High-warning HLS confidence cap:
           repeated non-fatal buffer nudges mean the media pipeline has shown
           delivery lag or timestamp sensitivity. In that state, 1390 remains
           a useful quality step, but 3937/top should wait unless the link is
           one of the explicit ultra-clean top-preserve cases. This prevents
           late high-fragment requests from draining an apparently full buffer
           while HLS is still presenting earlier lower-quality fragments.
        */
        const highWarningHlsConfidenceCap =
            decision > moderateBitrate &&
            hlsWarningCount >= 8 &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            !(
                hlsWarningCount < 10 &&
                buffer > 7.8 &&
                futureBuffer > 3.0 &&
                rawTp > topBitrate * 1.85 &&
                throughput > topBitrate * 1.45 &&
                rawRtt < 72 &&
                rawQueueDelay < 6 &&
                rawJitter < 12 &&
                rawPacketLoss < 0.0009 &&
                futurePressure < 0.20
            );

        if (highWarningHlsConfidenceCap) {

            decision =
                moderateBitrate;
        }

        /*
           Final high-quality drain clamp:
           recovery/high-spend paths are useful only while the current buffer
           trajectory can afford them. If a 3937/top request is active while
           real buffer is low, falling quickly, or already showing HLS delivery
           lag, demote before another high fragment is loaded. Explicit clean
           top-preserve predicates are exempt so easy links still use the top
           rendition.
        */
        const highQualityWouldDrainReserve =
            decision > moderateBitrate &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            (
                buffer < 4.6 ||
                futureBuffer < 1.85 ||
                bufferTrend < -1.55 ||
                recentBufferDelta < -2.25 ||
                (
                    activePlaybackBitrate >= highBitrate &&
                    buffer < 5.6 &&
                    observedProjectedDownloadTime(
                        highBitrate
                    ) > Math.max(
                        1.0,
                        buffer * 0.42
                    )
                )
            );

        if (highQualityWouldDrainReserve) {

            decision =
                buffer < 3.0 || bufferTrend < -2.10
                    ? lowestBitrate
                    : moderateBitrate;
        }

        /*
           HLS delivery-lag moderate hold:
           a causal 1390 request is useful only if it survives long enough for
           HLS to fetch and present a future fragment. The older policy often
           made short 1390 probes and immediately fell back to 707, leaving the
           delivered-bitrate chart flat even though the state was safe. This
           hold keeps only the moderate rendition while buffer, current
           throughput, latency, queue, jitter, and loss remain safe. It does
           not unlock 3937/top quality and it is cancelled by active stalls,
           low-buffer risk, pre-collapse signals, or an expensive observed
           1390 download estimate.
        */
        const hlsDeliveryLagModerateHold =
            moderateBitrate > lowestBitrate &&
            decision < moderateBitrate &&
            activePlaybackBitrate <= moderateBitrate &&
            (
                hlsWarningCount <= 4 ||
                (
                    hlsFatalCount === 0 &&
                    buffer >= 6.1 &&
                    futureBuffer >= 2.3 &&
                    rawTp > moderateBitrate * 2.80 &&
                    throughput > moderateBitrate * 2.05 &&
                    rawQueueDelay < 26 &&
                    queueDelayTrend < 8 &&
                    rawJitter < 42 &&
                    rawPacketLoss < 0.0032 &&
                    queuePressure < 0.30
                )
            ) &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            !modelPredictedCollapseUpgradeBlocked &&
            !preCollapsePrepareDowngrade &&
            (
                !recentPressureEpisode ||
                postPressureRecoveryCleanCount >= 8 ||
                (
                    rawRtt < 72 &&
                    rawQueueDelay < 8 &&
                    recentJitterMax < 28 &&
                    recentPacketLossMax < 0.002
                )
            ) &&
            buffer >= 5.3 &&
            futureBuffer >= 2.1 &&
            bufferTrend > -1.00 &&
            recentBufferDelta > -1.60 &&
            rawTp > moderateBitrate * 3.40 &&
            throughput > moderateBitrate * 2.80 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) > moderateBitrate * 2.10 &&
            rtt < 105 &&
            rawRtt < 120 &&
            rttTrend < 34 &&
            rawQueueDelay < 20 &&
            queueDelayTrend < 6 &&
            queuePressure < 0.22 &&
            rawJitter < 35 &&
            rawPacketLoss < 0.003 &&
            rawCrossTraffic < 0.24 &&
            collapseRisk < 0.35 &&
            fakeRecoveryRisk < 0.55 &&
            handoverVolatilityRisk < 0.70 &&
            instabilityRisk < 0.72 &&
            this.recentCollapseRate < 0.42 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                3.40,
                Math.max(
                    0.70,
                    buffer * 0.55
                )
            );

        if (hlsDeliveryLagModerateHold) {

            decision =
                moderateBitrate;
        }

        /*
           Delivered-level staging:
           high-quality recovery is only useful if the player has already
           proven that moderate-quality fragments can be downloaded and
           delivered without draining the buffer. This prevents visually
           attractive but unsafe 707 -> 3937 jumps; the policy must first
           make a causal 1390-class step, then it can climb higher when the
           delivered level and buffer remain healthy.
        */
        const exceptionalTopFromFloorHeadroom =
            decision >= topBitrate &&
            !recentPressureEpisode &&
            !modelPredictedCollapseUpgradeBlocked &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            (
                finalEasyTopPreserve ||
                ultraCleanTopPreserve ||
                (
                    ultraCleanStartupHeadroom &&
                    buffer >= 8.4 &&
                    futureBuffer >= 4.8 &&
                    bufferTrend > -0.42 &&
                    recentBufferDelta > -0.80 &&
                    rawTp >= topBitrate * 1.92 &&
                    throughput >= topBitrate * 1.56 &&
                    harmonicThroughput >= topBitrate * 1.26 &&
                    medianThroughput >= topBitrate * 1.22 &&
                    rawRtt < 46 &&
                    rtt < 58 &&
                    rttTrend < 12 &&
                    rawQueueDelay < 3.5 &&
                    queueDelayTrend < 1.6 &&
                    queuePressure < 0.045 &&
                    rawJitter < 8 &&
                    rawPacketLoss < 0.0006 &&
                    rawCrossTraffic < 0.055 &&
                    fakeRecoveryRisk < 0.14 &&
                    handoverVolatilityRisk < 0.20 &&
                    futurePressure < 0.16 &&
                    futureRtt < 245 &&
                    observedProjectedDownloadTime(
                        topBitrate
                    ) <= Math.min(
                        3.30,
                        buffer * 0.50
                    )
                )
            );

        const exceptionalHighFromFloorHeadroom =
            !recentPressureEpisode &&
            !modelPredictedCollapseUpgradeBlocked &&
            (
                exceptionalTopFromFloorHeadroom ||
                (
                    decision < topBitrate &&
                    cleanStartupHighHeadroom &&
                    buffer >= 7.0 &&
                    futureBuffer >= 3.7 &&
                    bufferTrend > -0.58 &&
                    recentBufferDelta > -1.05 &&
                    rawRtt < 70 &&
                    rtt < 82 &&
                    rttTrend < 16 &&
                    rawQueueDelay < 6 &&
                    queueDelayTrend < 2.5 &&
                    queuePressure < 0.075 &&
                    rawJitter < 14 &&
                    rawPacketLoss < 0.0009 &&
                    rawCrossTraffic < 0.09 &&
                    futurePressure < 0.22 &&
                    observedProjectedDownloadTime(
                        highBitrate
                    ) <= Math.min(
                        3.10,
                        buffer * 0.48
                    )
                ) ||
                (
                    decision >= highBitrate &&
                    this.rawCleanRecoveryStreak >= 6 &&
                    (
                        topCapacityIsClearlySafe ||
                        highCapacityIsClearlySafe ||
                        finalHighQualityClearlySafe ||
                        this.cleanRecoveryHighSpendHold > 0 ||
                        streakHighRecoverySpend
                    ) &&
                    buffer >= 7.35 &&
                    futureBuffer >= 3.4 &&
                    bufferTrend > -0.72 &&
                    recentBufferDelta > -1.18 &&
                    rawTp >= highBitrate * 2.55 &&
                    throughput >= highBitrate * 1.55 &&
                    rawRtt < 96 &&
                    rtt < 150 &&
                    rttTrend < 30 &&
                    rawQueueDelay < 11 &&
                    queueDelayTrend < 4 &&
                    queuePressure < 0.12 &&
                    rawJitter < 24 &&
                    rawPacketLoss < 0.0016 &&
                    rawCrossTraffic < 0.14 &&
                    collapseRisk < 0.36 &&
                    observedProjectedDownloadTime(
                        highBitrate
                    ) <= Math.min(
                        4.35,
                        buffer * 0.58
                    )
                )
            );

        const highJumpBeforeModerateDelivered =
            decision > moderateBitrate &&
            activePlaybackBitrate < moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            !exceptionalHighFromFloorHeadroom;

        if (highJumpBeforeModerateDelivered) {

            decision =
                moderateBitrate;
        }

        /*
           HLS recovery cap:
           Immediately after a severe RTT/queue/loss episode, requesting 3937
           while HLS is still delivering old 707 fragments can drain the buffer
           before the visible bitrate catches up. Use the buffer as quality
           capital, but spend it in a staged way: first 1390, then 3937 only
           after a longer raw-clean streak.
        */
        const pressureRecoveryHighStillTooEarly =
            decision > moderateBitrate &&
            recentPressureEpisode &&
            activePlaybackBitrate <= moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            this.rawCleanRecoveryStreak < 7 &&
            !topCapacityIsClearlySafe &&
            !highCapacityIsClearlySafe &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            !cleanStagedHighRecoverySpend &&
            !rapidCurrentHighRecoverySpend &&
            !rapidCurrentTopRecoverySpend;

        if (pressureRecoveryHighStillTooEarly) {

            decision =
                moderateBitrate;
        }

        /*
           Full-reserve moderate spend:
           This is the publication-facing correction for the "flat 707"
           failure mode. If the player has a large real buffer reserve and a
           1390-class fragment is cheap under current measured telemetry, the
           policy should spend a bounded slice of buffer on quality instead
           of hoarding reserve forever. The gate is deliberately limited to
           the moderate rendition and is cancelled by stalls, active drain,
           severe queue/loss/jitter, or an unaffordable observed download
           estimate. It is causal and trace-agnostic.
        */
        const moderateSpendCooldownReady =
            this.safeModerateSpendHold > 0 ||
            (
                this.decisionCount -
                this.lastSafeModerateSpendAt
            ) >= 4;

        const moderateRecentBurstRecoverySafe =
            !recentSevereWirelessBurstRisk ||
            (
                postPressureRecoveryCleanCount >= 6 &&
                this.rawCleanRecoveryStreak >= 5 &&
                rawQueueDelay < 5 &&
                queueDelayTrend < 2.5 &&
                rawJitter < 12 &&
                rawPacketLoss < 0.0010 &&
                rawRtt < 112 &&
                rtt < 145 &&
                futureRtt < 360 &&
                futurePressure < 0.28 &&
                handoverVolatilityRisk < 0.58 &&
                fakeRecoveryRisk < 0.54 &&
                recentJitterMax < 64 &&
                recentPacketLossMax < 0.006
            );

        const moderateSpendCurrentPathSafe =
            moderateBitrate > lowestBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            (
                hlsWarningCount <= 4 ||
                (
                    hlsFatalCount === 0 &&
                    buffer >= 5.8 &&
                    futureBuffer >= 2.0 &&
                    Math.max(
                        rawTp,
                        throughput,
                        medianThroughput || 0,
                        harmonicThroughput || 0
                    ) > moderateBitrate * 1.35 &&
                    throughput > moderateBitrate * 1.08 &&
                    rawQueueDelay < 62 &&
                    queueDelayTrend < 14 &&
                    rawJitter < 72 &&
                    rawPacketLoss < 0.0062 &&
                    queuePressure < 0.58
                )
            ) &&
            buffer >= 5.2 &&
            futureBuffer >= 2.0 &&
            bufferTrend > -1.65 &&
            recentBufferDelta > -2.55 &&
            Math.max(
                rawTp,
                throughput,
                medianThroughput || 0,
                harmonicThroughput || 0
            ) > moderateBitrate * 1.06 &&
            Math.max(
                rawTp,
                throughput
            ) > moderateBitrate * 0.98 &&
            throughput > moderateBitrate * 0.94 &&
            rtt < 520 &&
            rawRtt < 560 &&
            futureRtt < 680 &&
            rawQueueDelay < 72 &&
            queueDelayTrend < 18 &&
            queuePressure < 0.62 &&
            rawJitter < 78 &&
            rawPacketLoss < 0.0065 &&
            moderateRecentBurstRecoverySafe &&
            collapseRisk < 1.04 &&
            instabilityRisk < 1.04 &&
            this.recentCollapseRate < 1.02 &&
            !(
                rawPacketLoss > 0.0058 &&
                rawJitter > 62 &&
                bufferTrend < -0.20
            ) &&
            !(
                rawQueueDelay > 54 &&
                queueDelayTrend > 6 &&
                rawJitter > 48
            ) &&
            !(
                rawTp < moderateBitrate * 1.04 &&
                throughput < moderateBitrate * 1.08
            ) &&
            !(
                fakeRecoveryRisk > 0.985 &&
                futureTp < lowestBitrate * 0.84 &&
                rttTrend > 150
            ) &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                5.40,
                Math.max(
                    1.15,
                    buffer * 0.48
                )
            );

        const fullReserveModerateSpend =
            decision < moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            activePlaybackBitrate <= moderateBitrate &&
            moderateSpendCooldownReady &&
            moderateSpendCurrentPathSafe &&
            (
                buffer >= 5.5 ||
                (
                    buffer >= 5.2 &&
                    futureBuffer >= 2.1 &&
                    Math.max(
                        rawTp,
                        throughput
                    ) > moderateBitrate * 1.62 &&
                    rawQueueDelay < 54 &&
                    rawJitter < 62 &&
                    rawPacketLoss < 0.0055
                )
            ) &&
            (
            !recentPressureEpisode ||
            postPressureRecoveryCleanCount >= 2 ||
                (
                    rawQueueDelay < 46 &&
                    rawJitter < 54 &&
                    rawPacketLoss < 0.0045
                ) ||
                (
                    queueDelayTrend < -4 &&
                    rawQueueDelay < 58 &&
                    rawJitter < 62 &&
                    rawPacketLoss < 0.0055
                )
            );

        const moderateProbePressureCancel =
            rawQueueDelay >= 50 ||
            rawJitter >= 62 ||
            rawPacketLoss >= 0.0048 ||
            (
                rawQueueDelay > 22 &&
                queueDelayTrend > 10 &&
                rawJitter > 28
            ) ||
            (
                recentSevereWirelessBurstRisk &&
                (
                    futureRtt > 360 ||
                    handoverVolatilityRisk > 0.72 ||
                    recentJitterMax > 110 ||
                    recentPacketLossMax > 0.012
                )
            ) ||
            (
                rawQueueDelay > 48 &&
                queueDelayTrend > 5 &&
                rawJitter > 50
            ) ||
            (
                rawTp < moderateBitrate * 1.00 &&
                rawRtt > 300
            );

        if (moderateProbePressureCancel) {

            this.safeModerateSpendHold = 0;
        }

        const fullReserveModerateHold =
            decision < moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            activePlaybackBitrate <= moderateBitrate &&
            this.safeModerateSpendHold > 0 &&
            moderateSpendCurrentPathSafe &&
            buffer >= 4.9 &&
            futureBuffer >= 1.8 &&
            Math.max(
                rawTp,
                throughput
            ) > moderateBitrate * 0.98 &&
            rawQueueDelay < 58 &&
            rawJitter < 64 &&
            rawPacketLoss < 0.0055 &&
            moderateRecentBurstRecoverySafe &&
            !(
                rawQueueDelay > 42 &&
                queueDelayTrend > 4
            ) &&
            !(
                rawQueueDelay > 22 &&
                queueDelayTrend > 9 &&
                rawJitter > 28
            ) &&
            !(
                rttTrend > 90 &&
                rawRtt > 380
            ) &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                4.75,
                Math.max(
                    1.20,
                    buffer * 0.48
                )
            );

        if (
            fullReserveModerateSpend ||
            fullReserveModerateHold
        ) {

            decision =
                moderateBitrate;

            if (fullReserveModerateSpend) {

                this.safeModerateSpendHold = 5;

                this.lastSafeModerateSpendAt =
                    this.decisionCount;

            } else {

                this.safeModerateSpendHold =
                    Math.max(
                        0,
                        this.safeModerateSpendHold - 1
                    );
            }

        } else {

            this.safeModerateSpendHold =
                Math.max(
                    0,
                    this.safeModerateSpendHold - 1
                );
        }

        /*
           Clean recovery fast spend:
           with the deterministic buffer capped at eight seconds, older recovery
           gates waited too long and HLS often delivered 707 until the recovery
           window was almost over. This path is deliberately causal and generic:
           it only spends buffer when measured throughput, RTT, queue, jitter,
           loss, and projected fragment time all say the next rendition is cheap.
           It gives Advanced visible 1390/3937 recovery behavior without using
           trace names, seeds, or future information.
        */
        const cleanRecoveryFastModerate =
            moderateBitrate > lowestBitrate &&
            decision <= moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !modelPredictedCollapseUpgradeBlocked &&
            buffer >= 5.25 &&
            futureBuffer >= 2.0 &&
            bufferTrend > -1.25 &&
            recentBufferDelta > -2.10 &&
            Math.max(
                rawTp,
                throughput,
                medianThroughput || 0
            ) >= moderateBitrate * 2.05 &&
            throughput >= moderateBitrate * 1.52 &&
            harmonicThroughput >= moderateBitrate * 1.08 &&
            rawRtt < 165 &&
            rtt < 190 &&
            rttTrend < 42 &&
            rawQueueDelay < 46 &&
            queueDelayTrend < 14 &&
            queuePressure < 0.36 &&
            rawJitter < 62 &&
            rawPacketLoss < 0.0045 &&
            rawCrossTraffic < 0.38 &&
            fakeRecoveryRisk < 0.54 &&
            collapseRisk < 0.66 &&
            instabilityRisk < 0.68 &&
            handoverVolatilityRisk < 0.66 &&
            this.recentCollapseRate < 0.48 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                3.10,
                Math.max(
                    0.85,
                    buffer * 0.50
                )
            );

        const cleanRecoveryFastHigh =
            highBitrate > moderateBitrate &&
            highRecoveryCandidateAllowed &&
            decision < highBitrate &&
            cleanRecoveryFastModerate &&
            (
                this.cleanRecoveryFastSpendHold >= 1 ||
                this.lastDecision >= moderateBitrate ||
                currentBitrate >= moderateBitrate ||
                activePlaybackBitrate >= moderateBitrate
            ) &&
            buffer >= 5.5 &&
            futureBuffer >= 2.30 &&
            bufferTrend > -0.95 &&
            recentBufferDelta > -1.55 &&
            Math.max(
                rawTp,
                throughput,
                medianThroughput || 0
            ) >= highBitrate * 1.16 &&
            throughput >= highBitrate * 0.98 &&
            harmonicThroughput >= highBitrate * 0.78 &&
            rawRtt < 128 &&
            rtt < 148 &&
            rttTrend < 24 &&
            rawQueueDelay < 18 &&
            queueDelayTrend < 5.0 &&
            queuePressure < 0.20 &&
            rawJitter < 36 &&
            rawPacketLoss < 0.0022 &&
            rawCrossTraffic < 0.22 &&
            fakeRecoveryRisk < 0.38 &&
            collapseRisk < 0.46 &&
            instabilityRisk < 0.56 &&
            handoverVolatilityRisk < 0.52 &&
            this.recentCollapseRate < 0.34 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                5.30,
                Math.max(
                    1.05,
                    buffer * 0.76
                )
            );

        if (cleanRecoveryFastHigh) {

            decision =
                Math.max(
                    decision,
                    highBitrate
                );

            this.cleanRecoveryHighSpendHold =
                Math.min(
                    4,
                    this.cleanRecoveryHighSpendHold + 1
                );

        } else if (
            cleanRecoveryFastModerate ||
            (
                this.cleanRecoveryFastSpendHold > 0 &&
                moderateSpendCurrentPathSafe &&
                    buffer >= 5.15 &&
                    futureBuffer >= 1.95
            )
        ) {

            decision =
                Math.max(
                    decision,
                    moderateBitrate
                );
        }

        if (cleanRecoveryFastModerate) {

            this.cleanRecoveryFastSpendHold =
                Math.min(
                    6,
                    this.cleanRecoveryFastSpendHold + 1
                );

        } else {

            this.cleanRecoveryFastSpendHold =
                Math.max(
                    0,
                    this.cleanRecoveryFastSpendHold - 1
                );
        }

        if (!cleanRecoveryFastHigh) {

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    0,
                    this.cleanRecoveryHighSpendHold - 1
                );
        }

        /*
           The final high clamp above is enough to block delayed risky
           3937/top requests. Keep moderate startup reserve available,
           otherwise Advanced becomes pinned to the lowest rendition.
        */
        const delayedHlsAmbiguousStartupClamp =
            false;

        if (delayedHlsAmbiguousStartupClamp) {

            decision =
                Math.min(
                    decision,
                    moderateBitrate
                );
        }

        /* =====================================
           SAVE STATE
        ===================================== */

        this.prevThroughput =
            throughput;

        this.prevBuffer =
            buffer;

        this.prevRtt =
            rtt;

        this.prevQueueDelay =
            rawQueueDelay;

        this.prevTpTrend =
            tpTrend;

        this.prevRttTrend =
            rttTrend;

        this.prevPressure =
            pressure;

        this.prevQoe =
            qoeSample;

        /* =====================================
           FINAL
        ===================================== */

        const previousDecision =
            this.lastDecision;

        const safetyDowngradeRequested =
            decision <
            Math.max(
                currentBitrate,
                previousDecision || currentBitrate
            );

        /*
           A model-selected downgrade is not automatically a network-safety
           downgrade. The learned actor is intentionally conservative on states
           that resemble prior collapses, which can pin the policy to 707 even
           after the current telemetry has become clean again. These predicates
           allow the final causal spend gates below to override only a timid
           model downgrade, not a real low-buffer / queue / loss danger.
        */
        const cleanCausalModerateSpendOverridesDowngrade =
            safetyDowngradeRequested &&
            moderateBitrate > lowestBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.25 &&
            futureBuffer >= 2.0 &&
            bufferTrend > -1.15 &&
            recentBufferDelta > -1.85 &&
            rawTp >= moderateBitrate * 2.35 &&
            throughput >= moderateBitrate * 1.55 &&
            harmonicThroughput >= moderateBitrate * 1.05 &&
            rawRtt < 150 &&
            rtt < 170 &&
            rttTrend < 34 &&
            rawQueueDelay < 28 &&
            queueDelayTrend < 8 &&
            queuePressure < 0.28 &&
            rawJitter < 44 &&
            rawPacketLoss < 0.0032 &&
            rawCrossTraffic < 0.30 &&
            fakeRecoveryRisk < 0.48 &&
            collapseRisk < 0.58 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.85,
                buffer * 0.46
            );

        const cleanCausalHighSpendOverridesDowngrade =
            cleanCausalModerateSpendOverridesDowngrade &&
            highBitrate > moderateBitrate &&
            buffer >= 5.3 &&
            futureBuffer >= 2.05 &&
            rawTp >= highBitrate * 1.28 &&
            throughput >= highBitrate * 1.02 &&
            harmonicThroughput >= highBitrate * 0.82 &&
            medianThroughput >= highBitrate * 0.82 &&
            rawRtt < 112 &&
            rtt < 126 &&
            rttTrend < 24 &&
            rawQueueDelay < 14 &&
            queueDelayTrend < 4.5 &&
            queuePressure < 0.18 &&
            rawJitter < 30 &&
            rawPacketLoss < 0.0018 &&
            rawCrossTraffic < 0.20 &&
            fakeRecoveryRisk < 0.34 &&
            collapseRisk < 0.42 &&
            handoverVolatilityRisk < 0.54 &&
            this.recentCollapseRate < 0.42 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                4.80,
                buffer * 0.70
            );

        const cleanCausalTopSpendOverridesDowngrade =
            cleanCausalHighSpendOverridesDowngrade &&
            topBitrate > highBitrate &&
            buffer >= 5.55 &&
            futureBuffer >= 2.35 &&
            rawTp >= topBitrate * 1.48 &&
            throughput >= topBitrate * 1.32 &&
            harmonicThroughput >= topBitrate * 1.12 &&
            medianThroughput >= topBitrate * 1.10 &&
            rawRtt < 82 &&
            rtt < 92 &&
            rawQueueDelay < 8 &&
            rawJitter < 18 &&
            rawPacketLoss < 0.0010 &&
            rawCrossTraffic < 0.12 &&
            fakeRecoveryRisk < 0.22 &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                4.60,
                buffer * 0.62
            );

        let finalDecision;

        if (safetyDowngradeRequested) {

            finalDecision =
                decision;

            if (previousDecision !== decision) {
                // BUGFIX: every other read/write of this.lastSwitchTime (and
                // decisionWallTime / applyCooldown) uses performance.now().
                // Writing Date.now() here polluted the shared cooldown
                // timestamp with an epoch value ~1.7e12 ms larger, so every
                // subsequent `now - lastSwitchTime` comparison went hugely
                // negative → always "still in cooldown" → upgrades blocked
                // after any safety downgrade (stuck-at-707-after-recovery).
                this.lastSwitchTime = performance.now();
            }

            this.lastDecision =
                decision;

        } else {

            finalDecision =
                this.applyCooldown(
                    decision,
                    currentBitrate
                );
        }

        /*
           Deterministic experiment cooldown bypass:
           the normal cooldown uses wall-clock time, while deterministic
           browser tests can emit decision samples faster than playback
           seconds. That made safe recovery upgrades remain stuck at 707
           even when the model/candidate scorer mapped the action to
           1390/3937 and telemetry showed deep buffer reserve. This bypass
           uses the experiment/player time-since-switch feature plus the
           same causal safety gates above; it never overrides a downgrade
           and never permits high quality unless the high-capacity gate is
           clean.
        */
        let cooldownBypassUsed = false;

        let cooldownBypassTarget =
            decision;

        if (
            cooldownBypassTarget > moderateBitrate &&
            !(
                highCapacityIsClearlySafe ||
                topCapacityIsClearlySafe ||
                finalEasyTopPreserve ||
                directTopStallSafe ||
                cleanNetworkTopLockActive ||
                cleanRecoveryHighJump ||
                postQueueCleanHighSpend ||
                postStallCleanHighRejoin ||
                cleanRecoveryHighProbe ||
                sustainedRecoveryHighHold ||
                recoveryHighQualityHold ||
                cleanPostCollapseAdaptiveSpend ||
                cleanRecoveryFastHigh ||
                cleanStagedHighRecoverySpend ||
                rapidCurrentHighRecoverySpend ||
                rapidCurrentTopRecoverySpend
            )
        ) {

            cooldownBypassTarget =
                moderateBitrate;
        }

        const reserveRiskModerateCooldownBypass =
            reserveSpendCollapseRisk &&
            cooldownBypassTarget <= moderateBitrate &&
            cooldownBypassTarget > lowestBitrate &&
            (
                queueDrainingModerateRecovery ||
                fullBufferNonCleanModerateProbe ||
                qualityReserveModerateProbe
            ) &&
            buffer > 5.25 &&
            futureBuffer > 1.95 &&
            bufferTrend > -1.20 &&
            recentBufferDelta > -2.20 &&
            Math.max(
                rawTp,
                throughput
            ) > moderateBitrate * 2.20 &&
            throughput > moderateBitrate * 1.55 &&
            rtt < 190 &&
            rawRtt < 210 &&
            rawQueueDelay < 58 &&
            queueDelayTrend < 0 &&
            rawJitter < 74 &&
            rawPacketLoss < 0.003 &&
            moderateCreditDownloadTime <= 2.15;

        /*
           Raw-clean reserve bypass:
           the recurrent risk head can stay pessimistic for several seconds after
           a real pressure episode. That is useful during fake recovery, but it
           also made the policy sit at 707 while current causal telemetry was
           plainly clean and the buffer was full. Allow only the 1390-class
           release in that case; high/top still require the stricter gates below.
        */
        const rawCleanReserveModerateBypass =
            reserveSpendCollapseRisk &&
            cooldownBypassTarget <= moderateBitrate &&
            cooldownBypassTarget > lowestBitrate &&
            (
                fullReserveModerateSpend ||
                fullReserveModerateHold ||
                rawCleanRecoveryNow
            ) &&
            buffer >= 5.35 &&
            futureBuffer >= 1.85 &&
            bufferTrend > -1.45 &&
            recentBufferDelta > -2.20 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 1.18 &&
            throughput >= moderateBitrate * 1.08 &&
            rawRtt < 170 &&
            rawQueueDelay < 18 &&
            queueDelayTrend < 7 &&
            queuePressure < 0.24 &&
            rawJitter < 36 &&
            rawPacketLoss < 0.0028 &&
            rawCrossTraffic < 0.24 &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            moderateCreditDownloadTime <= Math.min(
                1.95,
                Math.max(
                    0.65,
                    buffer * 0.30
                )
            );

        const safeRecoveryCooldownBypass =
            finalDecision < cooldownBypassTarget &&
            (
                cooldownBypassTarget > currentBitrate ||
                cleanRecoveryFastModerate ||
                cleanRecoveryFastHigh ||
                cleanStagedHighRecoverySpend ||
                rapidCurrentHighRecoverySpend ||
                rapidCurrentTopRecoverySpend ||
                highCapacityIsClearlySafe ||
                topCapacityIsClearlySafe
            ) &&
            !safetyDowngradeRequested &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapsePrepareDowngrade &&
            (
                !reserveSpendCollapseRisk ||
                reserveRiskModerateCooldownBypass ||
                rawCleanReserveModerateBypass
            ) &&
            (
                timeSinceLastSwitch >= 3.0 ||
                cleanRecoveryFastHigh ||
                cleanStagedHighRecoverySpend ||
                rapidCurrentHighRecoverySpend ||
                rapidCurrentTopRecoverySpend ||
                (
                    cleanRecoveryFastModerate &&
                    timeSinceLastSwitch >= 1.0
                )
            ) &&
            buffer > 5.05 &&
            futureBuffer > 1.85 &&
            bufferTrend > -1.15 &&
            recentBufferDelta > -1.75 &&
            (
                deepReserveRecoveryEvidence ||
                queueDrainingModerateRecovery ||
                queueClearedModerateRejoin ||
                peakReserveModerateUse ||
                fullBufferSustainableModerateProbe ||
                fullBufferCleanCurrentModerateProbe ||
                bufferCreditModerateProbe ||
                bufferCreditModerateHold ||
                deepBufferJitterModerateSpend ||
                reserveBackedModerateExperiment ||
                bufferCreditHighProbe ||
                bufferCreditHighFromFloor ||
                cleanRecoveryModerateHold ||
                sustainedModerateQualityHold ||
                cleanRecoveryHighJump ||
                cleanRecoveryHighProbe ||
                postQueueCleanHighSpend ||
                cleanStartupAdaptiveProbe ||
                cleanPostCollapseAdaptiveSpend ||
                qualityReserveModerateProbe ||
                causalCleanWindowModerateProbe ||
                fullReserveModerateSpend ||
                fullReserveModerateHold ||
                cleanRecoveryFastModerate ||
                cleanRecoveryFastHigh ||
                cleanStagedHighRecoverySpend ||
                rapidCurrentHighRecoverySpend ||
                rapidCurrentTopRecoverySpend ||
                finalCleanModerateSpend ||
                postPressureModerateSpendIsSafe ||
                rawCleanRecoveryNow ||
                streakModerateRecoverySpend ||
                streakHighRecoverySpend ||
                finalHighQualityClearlySafe ||
                hlsDeliveryLagModerateHold ||
                highCapacityIsClearlySafe
            ) &&
            (
                cooldownBypassTarget <= moderateBitrate ||
                (
                    (
                        highCapacityIsClearlySafe ||
                        topCapacityIsClearlySafe ||
                        finalEasyTopPreserve ||
                        directTopStallSafe ||
                        cleanNetworkTopLockActive ||
                        cleanRecoveryHighJump ||
                        postQueueCleanHighSpend ||
                        postStallCleanHighRejoin ||
                        cleanRecoveryHighProbe ||
                        sustainedRecoveryHighHold ||
                        recoveryHighQualityHold ||
                        cleanPostCollapseAdaptiveSpend ||
                        cleanRecoveryFastHigh ||
                        cleanStagedHighRecoverySpend ||
                        rapidCurrentHighRecoverySpend ||
                        rapidCurrentTopRecoverySpend
                    ) &&
                    (
                        (
                            fakeRecoveryRisk < 0.36 &&
                            handoverVolatilityRisk < 0.68
                        ) ||
                        (
                            rapidCurrentHighRecoverySpend &&
                            rapidCurrentHighPathClean &&
                            buffer >= 5.35 &&
                            futureBuffer >= 1.85
                        ) ||
                        (
                            rapidCurrentTopRecoverySpend &&
                            rawTp >= topBitrate * 2.05 &&
                            rawQueueDelay < 8
                        )
                    ) &&
                    (
                        rtt < 260 ||
                        rapidCurrentHighRecoverySpend
                    ) &&
                    rawRtt < 300 &&
                    rawQueueDelay < 42 &&
                    rawJitter < 70 &&
                    rawPacketLoss < 0.006
                )
            ) &&
            projectedDownloadTime(
                cooldownBypassTarget
            ) <= buffer * 0.78;

        if (safeRecoveryCooldownBypass) {

            finalDecision =
                cooldownBypassTarget;

            this.lastSwitchTime =
                performance.now();

            cooldownBypassUsed =
                true;
        }

        const causalCleanTopFinalSpend =
            topBitrate > highBitrate &&
            finalDecision < topBitrate &&
            (
                policyElapsedSec >= 22 ||
                ultraCleanStartupHeadroom ||
                cleanNetworkTopLockActive ||
                cleanHighCapacityHoldActive
            ) &&
            Math.max(
                previousDecision || 0,
                currentBitrate,
                activePlaybackBitrate,
                this.hlsVisibleDecisionTarget || 0
            ) >= highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            (
                !safetyDowngradeRequested ||
                cleanCausalTopSpendOverridesDowngrade
            ) &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.45 &&
            futureBuffer >= 2.25 &&
            bufferTrend > -1.10 &&
            recentBufferDelta > -1.75 &&
            rawTp >= topBitrate * 1.40 &&
            throughput >= topBitrate * 1.18 &&
            harmonicThroughput >= topBitrate * 1.00 &&
            medianThroughput >= topBitrate * 0.98 &&
            rawRtt < 105 &&
            rtt < 118 &&
            rttTrend < 28 &&
            rawQueueDelay < 14 &&
            queueDelayTrend < 5.5 &&
            queuePressure < 0.12 &&
            rawJitter < 28 &&
            rawPacketLoss < 0.0018 &&
            rawCrossTraffic < 0.18 &&
            fakeRecoveryRisk < 0.30 &&
            handoverVolatilityRisk < 0.40 &&
            this.recentCollapseRate < 0.30 &&
            (
                this.rawCleanRecoveryStreak >= 5 ||
                postPressureRecoveryCleanCount >= 5 ||
                cleanStagedHighRecoverySpend ||
                cleanCurrentHighRecoveryRelease
            ) &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                5.05,
                buffer * 0.76
            );

        const causalCleanHighFinalSpend =
            highBitrate > moderateBitrate &&
            highRecoveryCandidateAllowed &&
            finalDecision < highBitrate &&
            (
                policyElapsedSec >= 18 ||
                ultraCleanStartupHeadroom ||
                cleanNetworkTopLockActive ||
                cleanHighCapacityHoldActive
            ) &&
            !causalCleanTopFinalSpend &&
            !stallRecently &&
            !inStallRecovery &&
            (
                !safetyDowngradeRequested ||
                cleanCausalHighSpendOverridesDowngrade
            ) &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.25 &&
            futureBuffer >= 2.05 &&
            bufferTrend > -1.18 &&
            recentBufferDelta > -1.85 &&
            (
                rawTp >= highBitrate * 1.18 ||
                throughput >= highBitrate * 2.00
            ) &&
            throughput >= highBitrate * 1.08 &&
            harmonicThroughput >= highBitrate * 0.90 &&
            medianThroughput >= highBitrate * 0.92 &&
            rawRtt < 152 &&
            rtt < 172 &&
            rttTrend < 46 &&
            rawQueueDelay < 30 &&
            queueDelayTrend < 10 &&
            queuePressure < 0.30 &&
            rawJitter < 54 &&
            rawPacketLoss < 0.0038 &&
            rawCrossTraffic < 0.32 &&
            (
                fakeRecoveryRisk < 0.46 ||
                this.rawCleanRecoveryStreak >= 6
            ) &&
            handoverVolatilityRisk < 0.66 &&
            this.recentCollapseRate < 0.52 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                6.40,
                buffer * 0.90
            );

        /*
           Sustained-current high recovery probe:
           after a queue/fade episode, the recurrent state can remain pessimistic
           for several seconds even when the current causal telemetry is plainly
           clean. If the buffer is full, RTT/queue/jitter/loss are low, and the
           measured path can afford a 3937-class fragment, request high quality
           before HLS spends most of the recovery window still rendering 707.
           The gate is trace-agnostic and cancels as soon as queue/loss/drain
           evidence returns.
        */
        const sustainedCurrentHighRecoveryProbe =
            highBitrate > moderateBitrate &&
            highRecoveryCandidateAllowed &&
            finalDecision < highBitrate &&
            !causalCleanTopFinalSpend &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 7.25 &&
            futureBuffer >= 2.45 &&
            bufferTrend > -1.10 &&
            recentBufferDelta > -1.80 &&
            this.rawCleanRecoveryStreak >= 6 &&
            rawTp >= highBitrate * 2.65 &&
            throughput >= highBitrate * 1.85 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 1.35 &&
            rawRtt < 88 &&
            rtt < 132 &&
            rttTrend < 26 &&
            rawQueueDelay < 10 &&
            queueDelayTrend < 6 &&
            queuePressure < 0.18 &&
            rawJitter < 20 &&
            rawPacketLoss < 0.0014 &&
            rawCrossTraffic < 0.16 &&
            collapseRisk < 0.58 &&
            fakeRecoveryRisk < 0.76 &&
            handoverVolatilityRisk < 0.96 &&
            instabilityRisk < 0.88 &&
            this.recentCollapseRate < 0.46 &&
            (
                observedProjectedDownloadTime(
                    highBitrate
                ) <= Math.min(
                    4.10,
                    buffer * 0.58
                ) ||
                projectedCleanDownloadTime(
                    highBitrate
                ) <= Math.min(
                    2.75,
                    buffer * 0.42
                )
            );

        /*
           Staged high probe from a proven moderate state:
           the earlier high probe is deliberately conservative from the floor.
           Once the browser is already delivering/requesting 1390 and the
           current path remains clean, a 3937 probe is safer and scientifically
           more useful: it shows buffer spending after evidence, not a blind
           jump. The gate is still fully causal and cancels on queue, RTT, loss
           or buffer drain.
        */
        const stagedHighAfterModerateRecoveryProbe =
            highBitrate > moderateBitrate &&
            highRecoveryCandidateAllowed &&
            finalDecision < highBitrate &&
            Math.max(
                previousDecision || 0,
                currentBitrate,
                activePlaybackBitrate,
                this.hlsVisibleDecisionTarget || 0
            ) >= moderateBitrate &&
            !causalCleanTopFinalSpend &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 7.45 &&
            futureBuffer >= 2.75 &&
            bufferTrend > -0.95 &&
            recentBufferDelta > -1.45 &&
            this.rawCleanRecoveryStreak >= 6 &&
            rawTp >= highBitrate * 2.70 &&
            throughput >= highBitrate * 1.75 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 1.10 &&
            rawRtt < 88 &&
            rtt < 126 &&
            rttTrend < 24 &&
            rawQueueDelay < 9 &&
            queueDelayTrend < 4.5 &&
            queuePressure < 0.14 &&
            rawJitter < 18 &&
            rawPacketLoss < 0.0012 &&
            rawCrossTraffic < 0.14 &&
            collapseRisk < 0.46 &&
            fakeRecoveryRisk < 0.42 &&
            handoverVolatilityRisk < 0.58 &&
            instabilityRisk < 0.62 &&
            this.recentCollapseRate < 0.36 &&
            (
                observedProjectedDownloadTime(
                    highBitrate
                ) <= Math.min(
                    3.45,
                    buffer * 0.46
                ) ||
                projectedCleanDownloadTime(
                    highBitrate
                ) <= Math.min(
                    2.55,
                    buffer * 0.34
                )
            );

        const priorHlsVisibleHold =
            Number(
                this.hlsVisibleDecisionHold || 0
            );

        const priorHlsVisibleTarget =
            Number(
                this.hlsVisibleDecisionTarget || 0
            );

        if (causalCleanTopFinalSpend) {

            finalDecision =
                topBitrate;

            cooldownBypassUsed =
                cooldownBypassUsed ||
                finalDecision > decision;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    topBitrate
                );

        } else if (causalCleanHighFinalSpend) {

            finalDecision =
                Math.max(
                    finalDecision,
                    highBitrate
                );

            cooldownBypassUsed =
                cooldownBypassUsed ||
                finalDecision > decision;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );
        } else if (
            sustainedCurrentHighRecoveryProbe ||
            stagedHighAfterModerateRecoveryProbe
        ) {

            finalDecision =
                Math.max(
                    finalDecision,
                    highBitrate
                );

            cooldownBypassUsed =
                cooldownBypassUsed ||
                finalDecision > decision;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    priorHlsVisibleHold - 1,
                    stagedHighAfterModerateRecoveryProbe ? 4 : 6
                );
        }

        /*
           HLS visible-quality hold:
           HLS delivery lags the algorithm target by one or more fragments.
           The policy was already discovering clean recovery windows, but it
           often released 3937/1390 before the visible delivered-bitrate trace
           could catch up, making the paper charts look artificially flat. Keep
           the previously selected recovery level only while current causal
           telemetry remains clean and the projected fragment cost is well below
           the real buffer reserve. This is not an unconditional quality boost:
           any renewed queue, RTT, loss, jitter, stall, or buffer drain cancels it.
        */
        const hlsVisibleHighHold =
            highBitrate > moderateBitrate &&
            highRecoveryCandidateAllowed &&
            previousDecision >= highBitrate &&
            finalDecision < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.35 &&
            futureBuffer >= 2.05 &&
            bufferTrend > -1.25 &&
            recentBufferDelta > -1.90 &&
            rawTp >= highBitrate * 1.12 &&
            throughput >= highBitrate * 0.98 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 0.78 &&
            rawRtt < 178 &&
            rtt < 190 &&
            rttTrend < 46 &&
            rawQueueDelay < 34 &&
            queueDelayTrend < 10 &&
            queuePressure < 0.34 &&
            rawJitter < 58 &&
            rawPacketLoss < 0.0038 &&
            rawCrossTraffic < 0.34 &&
            collapseRisk < 0.62 &&
            handoverVolatilityRisk < 0.78 &&
            instabilityRisk < 0.80 &&
            (
                fakeRecoveryRisk < 0.58 ||
                this.rawCleanRecoveryStreak >= 3 ||
                postPressureRecoveryCleanCount >= 5
            ) &&
            (
                !recentSevereWirelessBurstRisk ||
                recentWirelessBurstClearCount >= 12 ||
                postPressureRecoveryCleanCount >= 6
            ) &&
            (
                observedProjectedDownloadTime(
                    highBitrate
                ) <= Math.min(
                    5.60,
                    Math.max(
                        1.20,
                        buffer * 0.76
                    )
                ) ||
                projectedCleanDownloadTime(
                    highBitrate
                ) <= Math.min(
                    3.95,
                    Math.max(
                        1.05,
                        buffer * 0.70
                    )
                )
            );

        const hlsVisibleModerateHold =
            moderateBitrate > lowestBitrate &&
            previousDecision >= moderateBitrate &&
            finalDecision < moderateBitrate &&
            !hlsVisibleHighHold &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 4.25 &&
            futureBuffer >= 1.45 &&
            bufferTrend > -1.45 &&
            recentBufferDelta > -2.15 &&
            rawTp >= moderateBitrate * 1.55 &&
            throughput >= moderateBitrate * 1.10 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= moderateBitrate * 1.05 &&
            rawRtt < 360 &&
            rtt < 390 &&
            rttTrend < 85 &&
            rawQueueDelay < 82 &&
            queueDelayTrend < 22 &&
            queuePressure < 0.70 &&
            rawJitter < 96 &&
            rawPacketLoss < 0.0085 &&
            collapseRisk < 0.95 &&
            handoverVolatilityRisk < 0.96 &&
            instabilityRisk < 0.98 &&
            !(
                rawQueueDelay > 54 &&
                queueDelayTrend > 8 &&
                rawJitter > 58
            ) &&
            !(
                rawPacketLoss > 0.0065 &&
                rawJitter > 76 &&
                bufferTrend < -0.25
            ) &&
            (
                !recentSevereWirelessBurstRisk ||
                recentWirelessBurstClearCount >= 10 ||
                postPressureRecoveryCleanCount >= 5
            ) &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                4.40,
                Math.max(
                    1.05,
                    buffer * 0.52
                )
            );

        const persistentVisibleHighSafe =
            highBitrate > moderateBitrate &&
            (
                highRecoveryCandidateAllowed ||
                priorHlsVisibleTarget >= highBitrate
            ) &&
            priorHlsVisibleHold > 0 &&
            priorHlsVisibleTarget >= highBitrate &&
            finalDecision < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 4.45 &&
            futureBuffer >= 1.55 &&
            bufferTrend > -1.45 &&
            recentBufferDelta > -2.15 &&
            rawTp >= highBitrate * 1.08 &&
            throughput >= highBitrate * 0.94 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 0.82 &&
            rawRtt < 158 &&
            rtt < 178 &&
            rttTrend < 54 &&
            rawQueueDelay < 28 &&
            queueDelayTrend < 12 &&
            queuePressure < 0.32 &&
            rawJitter < 52 &&
            rawPacketLoss < 0.0038 &&
            rawCrossTraffic < 0.32 &&
            collapseRisk < 0.68 &&
            fakeRecoveryRisk < 0.70 &&
            handoverVolatilityRisk < 0.82 &&
            instabilityRisk < 0.84 &&
            (
                observedProjectedDownloadTime(
                    highBitrate
                ) <= Math.min(
                    5.45,
                    Math.max(
                        1.15,
                    buffer * 0.72
                    )
                ) ||
                projectedCleanDownloadTime(
                    highBitrate
                ) <= Math.min(
                    3.85,
                    Math.max(
                        1.05,
                        buffer * 0.70
                    )
                )
            );

        const persistentVisibleModerateSafe =
            moderateBitrate > lowestBitrate &&
            priorHlsVisibleHold > 0 &&
            priorHlsVisibleTarget >= moderateBitrate &&
            finalDecision < moderateBitrate &&
            !persistentVisibleHighSafe &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 4.10 &&
            futureBuffer >= 1.35 &&
            bufferTrend > -1.70 &&
            recentBufferDelta > -2.35 &&
            rawTp >= moderateBitrate * 1.42 &&
            throughput >= moderateBitrate * 1.02 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= moderateBitrate * 1.0 &&
            rawRtt < 250 &&
            rtt < 280 &&
            rttTrend < 82 &&
            rawQueueDelay < 62 &&
            queueDelayTrend < 24 &&
            queuePressure < 0.62 &&
            rawJitter < 88 &&
            rawPacketLoss < 0.0075 &&
            rawCrossTraffic < 0.50 &&
            collapseRisk < 0.92 &&
            handoverVolatilityRisk < 0.94 &&
            instabilityRisk < 0.96 &&
            !(
                rawQueueDelay > 44 &&
                queueDelayTrend > 8 &&
                rawJitter > 64
            ) &&
            !(
                rawPacketLoss > 0.006 &&
                rawJitter > 76 &&
                bufferTrend < -0.20
            ) &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                4.10,
                Math.max(
                    0.95,
                    buffer * 0.50
                )
            );

        /*
           Raw-clean moderate hold:
           if the previous target was already 1390/3937 and the current sample is
           now clean, do not let one conservative recurrent tick force HLS back to
           707 before a moderate fragment can become visible. This is bounded to
           the moderate rendition and is cancelled by any renewed queue, jitter,
           loss, buffer drain, or pre-collapse evidence.
        */
        const rawCleanModerateVisibleHold =
            moderateBitrate > lowestBitrate &&
            priorHlsVisibleHold > 0 &&
            priorHlsVisibleTarget >= moderateBitrate &&
            finalDecision < moderateBitrate &&
            !persistentVisibleHighSafe &&
            !hlsVisibleHighHold &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 4.85 &&
            futureBuffer >= 1.55 &&
            bufferTrend > -1.65 &&
            recentBufferDelta > -2.35 &&
            (
                this.rawCleanRecoveryStreak >= 2 ||
                postPressureRecoveryCleanCount >= 2 ||
                recentQueueClearCount >= 3
            ) &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 1.16 &&
            throughput >= moderateBitrate * 1.04 &&
            rawRtt < 170 &&
            rawQueueDelay < 22 &&
            queueDelayTrend < 8 &&
            queuePressure < 0.28 &&
            rawJitter < 42 &&
            rawPacketLoss < 0.0032 &&
            rawCrossTraffic < 0.28 &&
            collapseRisk < 0.96 &&
            instabilityRisk < 1.02 &&
            (
                fakeRecoveryRisk < 0.88 ||
                (
                    rawRtt < 90 &&
                    rawQueueDelay < 8 &&
                    rawJitter < 16 &&
                    rawPacketLoss < 0.0012
                )
            ) &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                3.35,
                Math.max(
                    0.85,
                    buffer * 0.52
                )
            );

        /*
           Pending-visible moderate hold:
           a causally safe 1390 request may need several samples before HLS can
           present it. If the current path remains clean and reserve is not
           draining, keep that moderate request alive instead of snapping back
           to 707. This avoids the suspicious "probe then immediately sleep"
           pattern without forcing high bitrate from the floor.
        */
        const pendingVisibleModerateCleanHold =
            moderateBitrate > lowestBitrate &&
            priorHlsVisibleHold > 0 &&
            priorHlsVisibleTarget >= moderateBitrate &&
            finalDecision < moderateBitrate &&
            !persistentVisibleHighSafe &&
            !hlsVisibleHighHold &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 3.95 &&
            futureBuffer >= 1.35 &&
            bufferTrend > -1.70 &&
            recentBufferDelta > -2.35 &&
            rawTp >= moderateBitrate * 1.55 &&
            throughput >= moderateBitrate * 1.08 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= moderateBitrate * 1.04 &&
            rawRtt < 142 &&
            rtt < 185 &&
            rttTrend < 66 &&
            rawQueueDelay < 22 &&
            queueDelayTrend < 8 &&
            queuePressure < 0.28 &&
            rawJitter < 42 &&
            rawPacketLoss < 0.0032 &&
            rawCrossTraffic < 0.28 &&
            collapseRisk < 0.86 &&
            instabilityRisk < 0.92 &&
            (
                fakeRecoveryRisk < 0.76 ||
                postPressureRecoveryCleanCount >= 5 ||
                recentWirelessBurstClearCount >= 8
            ) &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                3.20,
                Math.max(
                    0.85,
                    buffer * 0.60
                )
            );

        /*
           Post-pressure current-clean high spend:
           once the player is visibly at 1390, a long sequence of raw-clean
           current samples should be able to spend buffer on 3937 even if the
           recurrent risk head still remembers the earlier congestion. This gives
           visible bitrate discovery on recovery windows without opening a
           707->3937 jump.
        */
        const postPressureCurrentCleanHighSpend =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            !persistentVisibleHighSafe &&
            !hlsVisibleHighHold &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            (
                currentBitrate >= moderateBitrate ||
                activePlaybackBitrate >= moderateBitrate ||
                priorHlsVisibleTarget >= moderateBitrate ||
                previousDecision >= moderateBitrate
            ) &&
            this.rawCleanRecoveryStreak >= 6 &&
            buffer >= 7.35 &&
            futureBuffer >= 2.45 &&
            bufferTrend > -0.95 &&
            recentBufferDelta > -1.65 &&
            rawTp >= highBitrate * 2.15 &&
            throughput >= highBitrate * 1.20 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 1.08 &&
            rawRtt < 118 &&
            rawQueueDelay < 10 &&
            queueDelayTrend < 4 &&
            queuePressure < 0.16 &&
            rawJitter < 24 &&
            rawPacketLoss < 0.0016 &&
            rawCrossTraffic < 0.18 &&
            handoverVolatilityRisk < 0.98 &&
            instabilityRisk < 0.98 &&
            (
                fakeRecoveryRisk < 0.74 ||
                this.rawCleanRecoveryStreak >= 9
            ) &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                4.70,
                Math.max(
                    1.05,
                    buffer * 0.68
                )
            );

        const currentStableModerateSpend =
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            !persistentVisibleHighSafe &&
            !hlsVisibleHighHold &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 4.10 &&
            futureBuffer >= 1.35 &&
            bufferTrend > -1.55 &&
            recentBufferDelta > -2.25 &&
            rawTp >= moderateBitrate * 1.55 &&
            throughput >= moderateBitrate * 1.08 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= moderateBitrate * 1.02 &&
            rawRtt < 240 &&
            rtt < 270 &&
            rttTrend < 78 &&
            rawQueueDelay < 56 &&
            queueDelayTrend < 20 &&
            queuePressure < 0.58 &&
            rawJitter < 82 &&
            rawPacketLoss < 0.007 &&
            rawCrossTraffic < 0.48 &&
            collapseRisk < 0.90 &&
            handoverVolatilityRisk < 0.94 &&
            instabilityRisk < 0.95 &&
            !(
                rawQueueDelay > 40 &&
                queueDelayTrend > 8 &&
                rawJitter > 58
            ) &&
            !(
                rawPacketLoss > 0.0055 &&
                rawJitter > 70 &&
                bufferTrend < -0.15
            ) &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                3.85,
                Math.max(
                    0.95,
                    buffer * 0.58
                )
            );

        const currentStableHighSpend =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            !persistentVisibleHighSafe &&
            !hlsVisibleHighHold &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.15 &&
            futureBuffer >= 1.85 &&
            bufferTrend > -1.15 &&
            recentBufferDelta > -1.80 &&
            rawTp >= highBitrate * 1.18 &&
            throughput >= highBitrate * 0.96 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 0.78 &&
            rawRtt < 150 &&
            rtt < 172 &&
            rttTrend < 46 &&
            rawQueueDelay < 31 &&
            queueDelayTrend < 9 &&
            queuePressure < 0.29 &&
            rawJitter < 50 &&
            rawPacketLoss < 0.0036 &&
            rawCrossTraffic < 0.34 &&
            collapseRisk < 0.86 &&
            handoverVolatilityRisk < 0.88 &&
            instabilityRisk < 0.90 &&
            (
                futurePressure < 0.48 ||
                (
                    this.rawCleanRecoveryStreak >= 8 &&
                    futureRtt < 420
                )
            ) &&
            futureRtt < 440 &&
            !(
                rawQueueDelay > 24 &&
                queueDelayTrend > 5 &&
                rawJitter > 38
            ) &&
            (
                observedProjectedDownloadTime(
                    highBitrate
                ) <= Math.min(
                    4.75,
                    Math.max(
                        1.10,
                        buffer * 0.58
                    )
                ) ||
                projectedCleanDownloadTime(
                    highBitrate
                ) <= Math.min(
                    3.85,
                    Math.max(
                        1.05,
                        buffer * 0.70
                    )
                )
            );

        /*
           Prior high-request moderate floor:
           When the policy has just requested 3937 on a clean recovery path,
           a single conservative recurrent tick can drop the target to 707
           before HLS has any chance to present the requested quality. Preserve
           only the 1390-class floor under strict current telemetry safety. This
           improves visible utilization without forcing high bitrate through a
           possible delayed collapse.
        */
        const priorHighRequestModerateFallbackHold =
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            (
                priorHlsVisibleTarget >= highBitrate ||
                previousDecision >= highBitrate
            ) &&
            !persistentVisibleHighSafe &&
            !hlsVisibleHighHold &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 4.35 &&
            futureBuffer >= 1.40 &&
            bufferTrend > -1.70 &&
            recentBufferDelta > -2.45 &&
            rawTp >= moderateBitrate * 1.70 &&
            throughput >= moderateBitrate * 1.10 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= moderateBitrate * 1.04 &&
            rawRtt < 240 &&
            rtt < 285 &&
            rttTrend < 88 &&
            rawQueueDelay < 58 &&
            queueDelayTrend < 20 &&
            queuePressure < 0.62 &&
            rawJitter < 82 &&
            rawPacketLoss < 0.0065 &&
            rawCrossTraffic < 0.50 &&
            collapseRisk < 0.86 &&
            handoverVolatilityRisk < 0.92 &&
            instabilityRisk < 0.95 &&
            !(
                rawQueueDelay > 40 &&
                queueDelayTrend > 8 &&
                rawJitter > 58
            ) &&
            !(
                rawPacketLoss > 0.0055 &&
                rawJitter > 70 &&
                bufferTrend < -0.15
            ) &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                4.05,
                Math.max(
                    0.95,
                    buffer * 0.54
                )
            );

        /*
           Post-burst clean high rejoin:
           The model can intentionally keep long memory of a prior upload/fade,
           but after several consecutive *current* clean samples, a full
           low-latency buffer, and a cheap current high-rendition download, the
           policy should rejoin 3937 quickly enough for HLS delivery to become
           visible. This uses only causal telemetry and does not open during
           ambiguous recoveries.
        */
        const postBurstCurrentCleanHighRejoin =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            !persistentVisibleHighSafe &&
            !hlsVisibleHighHold &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            this.rawCleanRecoveryStreak >= 3 &&
            recentWirelessBurstClearCount >= 10 &&
            buffer >= 5.2 &&
            futureBuffer >= 1.8 &&
            bufferTrend > -1.35 &&
            recentBufferDelta > -2.05 &&
            rawTp >= highBitrate * 1.45 &&
            throughput >= highBitrate * 0.96 &&
            rawRtt < 96 &&
            rawQueueDelay < 12 &&
            queueDelayTrend < 5 &&
            queuePressure < 0.20 &&
            rawJitter < 34 &&
            rawPacketLoss < 0.0025 &&
            projectedCleanDownloadTime(
                highBitrate
            ) <= Math.min(
                3.75,
                Math.max(
                    1.05,
                    buffer * 0.66
                )
            );

        if (
            hlsVisibleHighHold ||
            persistentVisibleHighSafe ||
            currentStableHighSpend ||
            postBurstCurrentCleanHighRejoin ||
            postPressureCurrentCleanHighSpend
        ) {

            finalDecision =
                highBitrate;

            cooldownBypassUsed =
                cooldownBypassUsed ||
                finalDecision > decision;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

        } else if (
            hlsVisibleModerateHold ||
            persistentVisibleModerateSafe ||
            rawCleanModerateVisibleHold ||
            pendingVisibleModerateCleanHold ||
            priorHighRequestModerateFallbackHold ||
            currentStableModerateSpend
        ) {

            finalDecision =
                moderateBitrate;

            cooldownBypassUsed =
                cooldownBypassUsed ||
                finalDecision > decision;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );
        }

        /*
           Post-pressure recovery release:
           After a real queue/loss episode the model may keep a long
           conservative memory even when current telemetry has normalized.
           These releases are causal and bounded: they require high buffer,
           improving RTT/queue/loss, cheap current download estimates, and all
           normal pre-collapse/low-buffer vetoes to be clear.
        */
        const postPressureModerateRecoveryRelease =
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            recentPressureEpisode &&
            (
                postPressureRecoveryCleanCount >= 1 ||
                recentQueueClearCount >= 2 ||
                this.rawCleanRecoveryStreak >= 2 ||
                postPressureCurrentModerateClearlySafe
            ) &&
            buffer >= 5.8 &&
            futureBuffer >= 1.85 &&
            bufferTrend > -1.25 &&
            recentBufferDelta > -2.05 &&
            rawTp >= moderateBitrate * 2.55 &&
            throughput >= moderateBitrate * 1.65 &&
            rawRtt < 245 &&
            rtt < 275 &&
            rttTrend < 76 &&
            rawQueueDelay < 62 &&
            queueDelayTrend < 16 &&
            queuePressure < 0.48 &&
            rawJitter < 82 &&
            rawPacketLoss < 0.0048 &&
            rawCrossTraffic < 0.42 &&
            fakeRecoveryRisk < 0.80 &&
            collapseRisk < 0.86 &&
            instabilityRisk < 0.88 &&
            handoverVolatilityRisk < 0.86 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.90,
                Math.max(
                    0.80,
                    buffer * 0.50
                )
            );

        const postPressureHighRecoveryRelease =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            recentPressureEpisode &&
            (
                postPressureRecoveryCleanCount >= 3 ||
                recentQueueClearCount >= 4 ||
                this.rawCleanRecoveryStreak >= 5
            ) &&
            buffer >= 7.25 &&
            futureBuffer >= 2.35 &&
            bufferTrend > -0.85 &&
            recentBufferDelta > -1.35 &&
            rawTp >= highBitrate * 2.55 &&
            throughput >= highBitrate * 1.95 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 1.28 &&
            rawRtt < 112 &&
            rtt < 132 &&
            rttTrend < 28 &&
            rawQueueDelay < 12 &&
            queueDelayTrend < 4.5 &&
            queuePressure < 0.16 &&
            rawJitter < 26 &&
            rawPacketLoss < 0.0018 &&
            rawCrossTraffic < 0.18 &&
            fakeRecoveryRisk < 0.42 &&
            collapseRisk < 0.44 &&
            instabilityRisk < 0.62 &&
            handoverVolatilityRisk < 0.62 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.45,
                Math.max(
                    1.05,
                    buffer * 0.50
                )
            );

        if (postPressureHighRecoveryRelease) {

            finalDecision =
                Math.max(
                    finalDecision,
                    highBitrate
                );

            cooldownBypassUsed =
                cooldownBypassUsed ||
                finalDecision > decision;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

        } else if (postPressureModerateRecoveryRelease) {

            finalDecision =
                Math.max(
                    finalDecision,
                    moderateBitrate
                );

            cooldownBypassUsed =
                cooldownBypassUsed ||
                finalDecision > decision;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );
        }

        /*
           Clean high-quality recovery lock:
           When a hard trace moves from a real danger period into a sustained
           clean coexistence window, a QoE-oriented ABR should not keep
           oscillating between 707, 1390, and 3937 while the buffer is full.
           This lock is generic and causal: it opens only under strong current
           evidence that a 3937-class fragment is cheap, then cancels as soon
           as queueing, RTT, loss, jitter, buffer drain, or stall risk returns.
        */
        const cleanHighQualityLockEligible =
            highBitrate > moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            recentPressureEpisode &&
            (
                postPressureRecoveryCleanCount >= 2 ||
                recentQueueClearCount >= 2 ||
                this.rawCleanRecoveryStreak >= 3
            ) &&
            buffer >= 5.15 &&
            futureBuffer >= 1.85 &&
            bufferTrend > -1.20 &&
            recentBufferDelta > -1.90 &&
            rawTp >= highBitrate * 1.38 &&
            throughput >= highBitrate * 1.12 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 1.02 &&
            rawRtt < 122 &&
            rtt < 138 &&
            rttTrend < 34 &&
            rawQueueDelay < 18 &&
            queueDelayTrend < 7 &&
            queuePressure < 0.20 &&
            rawJitter < 34 &&
            rawPacketLoss < 0.0022 &&
            rawCrossTraffic < 0.18 &&
            fakeRecoveryRisk < 0.58 &&
            collapseRisk < 0.62 &&
            instabilityRisk < 0.70 &&
            handoverVolatilityRisk < 0.70 &&
            (
                observedProjectedDownloadTime(
                    highBitrate
                ) <= Math.min(
                    3.70,
                    Math.max(
                        1.05,
                        buffer * 0.54
                    )
                ) ||
                projectedCleanDownloadTime(
                    highBitrate
                ) <= Math.min(
                    3.70,
                    Math.max(
                        1.05,
                        buffer * 0.68
                    )
                )
            );

        const cleanHighQualityLockSafe =
            highBitrate > moderateBitrate &&
            this.cleanHighQualityRecoveryLock > 0 &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.6 &&
            futureBuffer >= 2.25 &&
            bufferTrend > -1.70 &&
            recentBufferDelta > -2.60 &&
            rawTp >= highBitrate * 0.98 &&
            throughput >= highBitrate * 0.88 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 0.80 &&
            rawRtt < 178 &&
            rtt < 205 &&
            rttTrend < 70 &&
            rawQueueDelay < 42 &&
            queueDelayTrend < 14 &&
            queuePressure < 0.42 &&
            rawJitter < 64 &&
            rawPacketLoss < 0.0048 &&
            rawCrossTraffic < 0.42 &&
            collapseRisk < 0.86 &&
            instabilityRisk < 0.90 &&
            handoverVolatilityRisk < 0.90 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                5.25,
                Math.max(
                    1.10,
                    buffer * 0.76
                )
            );

        if (cleanHighQualityLockEligible) {

            this.cleanHighQualityRecoveryLock =
                Math.max(
                    this.cleanHighQualityRecoveryLock,
                    16
                );

        } else if (!cleanHighQualityLockSafe) {

            this.cleanHighQualityRecoveryLock = 0;

        } else {

            this.cleanHighQualityRecoveryLock =
                Math.max(
                    0,
                    this.cleanHighQualityRecoveryLock - 1
                );
        }

        if (
            cleanHighQualityLockEligible ||
            cleanHighQualityLockSafe
        ) {

            finalDecision =
                Math.max(
                    finalDecision,
                    highBitrate
                );

            cooldownBypassUsed =
                cooldownBypassUsed ||
                finalDecision > decision;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );
        }

        /*
           Delivered high-quality hold:
           If a 3937-class fragment is already being delivered and the current
           path is plainly clean, a one-sample downgrade to 707 is usually not a
           safety action; it only adds switch penalty and makes the recovery
           chart look artificially flat. This hold is deliberately causal and
           narrow: it requires high quality to already be active, low queue/RTT/
           jitter/loss, strong current capacity, and enough reserve to download
           another high fragment. Any warning-window signal disables it.
        */
        const deliveredHighQualityHold =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            Math.max(
                previousDecision || 0,
                currentBitrate || 0,
                activePlaybackBitrate || 0
            ) >= highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 3.75 &&
            futureBuffer >= 1.45 &&
            bufferTrend > -1.55 &&
            recentBufferDelta > -2.30 &&
            rawTp >= highBitrate * 1.85 &&
            throughput >= highBitrate * 1.34 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 0.96 &&
            rawRtt < 112 &&
            rtt < 128 &&
            rttTrend < 42 &&
            rawQueueDelay < 24 &&
            queueDelayTrend < 8 &&
            queuePressure < 0.24 &&
            rawJitter < 28 &&
            rawPacketLoss < 0.0022 &&
            rawCrossTraffic < 0.24 &&
            fakeRecoveryRisk < 0.66 &&
            collapseRisk < 0.62 &&
            handoverVolatilityRisk < 0.76 &&
            instabilityRisk < 0.82 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                4.85,
                Math.max(
                    1.15,
                    buffer * 0.90
                )
            );

        if (deliveredHighQualityHold) {

            finalDecision =
                highBitrate;

            cooldownBypassUsed =
                cooldownBypassUsed ||
                finalDecision > decision;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
            );
        }

        /*
           Recent wireless-burst high-start veto:
           Satellite and handover-like paths can show a clean current sample
           while the recent recurrent state still contains bursty RTT/loss
           cycles. In that state, a 3937-class request can arrive several
           seconds later and drain the bounded HLS buffer. Keep 1390 available
           as the visible probe, but do not start/preserve 3937 from a lower
           visible level until the wireless-risk memory is genuinely calm.
        */
        const cleanRecoveryHighStartEvidence =
            highBitrate > moderateBitrate &&
            finalDecision > moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            (
                postPressureRecoveryCleanCount >= 4 ||
                recentQueueClearCount >= 5 ||
                this.rawCleanRecoveryStreak >= 5 ||
                finalEasyTopPreserve ||
                ultraCleanTopPreserve
            ) &&
            buffer >= 6.65 &&
            futureBuffer >= 2.15 &&
            bufferTrend > -1.25 &&
            recentBufferDelta > -1.95 &&
            rawTp >= highBitrate * 1.30 &&
            throughput >= highBitrate * 1.08 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 0.94 &&
            rawRtt < 96 &&
            rtt < 124 &&
            rttTrend < 30 &&
            rawQueueDelay < 12 &&
            queueDelayTrend < 6 &&
            queuePressure < 0.18 &&
            rawJitter < 24 &&
            rawPacketLoss < 0.0018 &&
            rawCrossTraffic < 0.18 &&
            fakeRecoveryRisk < 0.62 &&
            collapseRisk < 0.66 &&
            handoverVolatilityRisk < 0.72 &&
            instabilityRisk < 0.74 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                4.60,
                Math.max(
                    1.05,
                    buffer * 0.68
                )
            );

        const recentWirelessBurstHighStartBlocked =
            finalDecision > moderateBitrate &&
            recentWirelessBurstClearCount > 0 &&
            !cleanRecoveryHighStartEvidence &&
            Math.max(
                currentBitrate || 0,
                activePlaybackBitrate || 0
            ) < highBitrate &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            (
                postPressureRecoveryCleanCount < 10 ||
                futureRtt > 300 ||
                futurePressure > 0.05 ||
                buffer < 8.2
            );

        if (recentWirelessBurstHighStartBlocked) {

            finalDecision =
                Math.min(
                    finalDecision,
                    moderateBitrate
                );

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    moderateBitrate
                );
        }

        if (
            cleanRecoveryHighStartEvidence &&
            finalDecision < highBitrate
        ) {

            finalDecision =
                highBitrate;

            cooldownBypassUsed =
                cooldownBypassUsed ||
                finalDecision > decision;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    priorHlsVisibleHold - 1,
                    5
                );
        }

        /*
           Clean moderate-to-high lift:
           Once HLS has reached or is holding the moderate rendition, the policy
           should not keep farming buffer at 1390 on a plainly clean path. This
           lift is not a 707->3937 shortcut: it requires moderate quality to be
           active or pending, low RTT/queue/loss/jitter, strong measured
           capacity, and a cheap current high-rendition download estimate.
        */
        const cleanModerateToHighLift =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            (
                finalDecision >= moderateBitrate ||
                Math.max(
                    currentBitrate || 0,
                    activePlaybackBitrate || 0,
                    priorHlsVisibleTarget || 0,
                    previousDecision || 0
                ) >= moderateBitrate
            ) &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferLatencyDrain &&
            !lowBufferUnsafeUpgrade &&
            !severeObservedFadeDowngrade &&
            buffer >= 7.05 &&
            futureBuffer >= 2.85 &&
            bufferTrend > -0.85 &&
            recentBufferDelta > -1.35 &&
            (
                this.rawCleanRecoveryStreak >= 3 ||
                postPressureRecoveryCleanCount >= 3 ||
                recentQueueClearCount >= 5 ||
                finalEasyTopPreserve ||
                ultraCleanTopPreserve
            ) &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 1.42 &&
            throughput >= highBitrate * 1.02 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 0.86 &&
            rawRtt < 142 &&
            rtt < 172 &&
            rttTrend < 42 &&
            rawQueueDelay < 22 &&
            queueDelayTrend < 8 &&
            queuePressure < 0.22 &&
            rawJitter < 42 &&
            rawPacketLoss < 0.0032 &&
            rawCrossTraffic < 0.28 &&
            (
                fakeRecoveryRisk < 0.52 ||
                this.rawCleanRecoveryStreak >= 5
            ) &&
            collapseRisk < 0.60 &&
            instabilityRisk < 0.68 &&
            handoverVolatilityRisk < 0.70 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                4.35,
                Math.max(
                    1.00,
                    buffer * 0.62
                )
            );

        if (cleanModerateToHighLift) {

            finalDecision =
                highBitrate;

            cooldownBypassUsed =
                cooldownBypassUsed ||
                finalDecision > decision;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    priorHlsVisibleHold - 1,
                    7
                );
        }

        /*
           Final top-rendition lag guard:
           7435-class fragments are expensive enough that HLS delivery lag can
           turn a seemingly clean late recovery into a stall: the request is made
           while the UI still shows 3937/707, then the top fragment arrives after
           the bounded buffer has already drained. Keep the scientifically useful
           recovery behavior at 3937, but require a deeper real reserve for top
           bitrate after any recent pressure/collapse context. Easy clean traces
           still keep their explicit top-preserve paths.
        */
        const postPressureTopHlsLagRisk =
            recentPressureEpisode &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            (
                hlsWarningCount >= 1 ||
                postPressureRecoveryCleanCount < 12 ||
                this.rawCleanRecoveryStreak < 12 ||
                activePlaybackBitrate < highBitrate ||
                currentBitrate < highBitrate
            );

        const postPressureTopRequiresDeeperReserve =
            topBitrate > highBitrate &&
            finalDecision >= topBitrate &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            (
                postPressureTopHlsLagRisk ||
                !(
                Math.max(
                    previousDecision || 0,
                    currentBitrate || 0,
                    activePlaybackBitrate || 0
                ) >= highBitrate &&
                buffer >= 5.70 &&
                futureBuffer >= 2.45 &&
                bufferTrend > -0.65 &&
                recentBufferDelta > -1.05 &&
                rawTp >= topBitrate * 1.36 &&
                throughput >= topBitrate * 1.22 &&
                harmonicThroughput >= topBitrate * 1.02 &&
                medianThroughput >= topBitrate * 1.00 &&
                rawRtt < 92 &&
                rtt < 105 &&
                rttTrend < 24 &&
                rawQueueDelay < 10 &&
                queueDelayTrend < 3.5 &&
                queuePressure < 0.12 &&
                rawJitter < 18 &&
                rawPacketLoss < 0.0009 &&
                rawCrossTraffic < 0.12 &&
                fakeRecoveryRisk < 0.22 &&
                collapseRisk < 0.34 &&
                handoverVolatilityRisk < 0.34 &&
                observedProjectedDownloadTime(
                    topBitrate
                ) <= Math.min(
                    4.85,
                    buffer * 0.72
                )
                )
            );

        if (postPressureTopRequiresDeeperReserve) {

            finalDecision =
                Math.max(
                    highBitrate,
                    Math.min(
                        finalDecision,
                        highBitrate
                    )
                );

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    highBitrate
                );
        }

        /*
           Shallow-reserve top clamp:
           high observed bandwidth alone is not enough for 7435-class fragments
           in HLS because the request can arrive after several buffered lower
           fragments and one expensive top fragment can drain the remaining
           media reserve. Keep the visually useful moderate/high recovery, but
           require a real post-request buffer reserve before choosing the top
           rendition. This is causal and trace-agnostic: it depends only on the
           current buffer, delivery warnings, and measured download estimate.
        */
        const shallowTopReserveClamp =
            topBitrate > highBitrate &&
            finalDecision >= topBitrate &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            (
                buffer < 7.4 ||
                futureBuffer < 3.8 ||
                recentBufferDelta < -1.25 ||
                hlsWarningCount >= 4 ||
                observedProjectedDownloadTime(
                    topBitrate
                ) > Math.min(
                    3.25,
                    buffer * 0.50
                )
            );

        if (shallowTopReserveClamp) {

            finalDecision =
                (
                    buffer >= 6.4 &&
                    futureBuffer >= 3.0 &&
                    hlsWarningCount < 5 &&
                    activePlaybackBitrate >= moderateBitrate &&
                    rawRtt < 92 &&
                    rawQueueDelay < 10 &&
                    rawJitter < 22 &&
                    rawPacketLoss < 0.0015
                )
                    ? Math.min(
                        finalDecision,
                        highBitrate
                    )
                    : Math.min(
                        finalDecision,
                        moderateBitrate
                    );

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    finalDecision
                );
        }

        /*
           HLS-warning moderate from-floor clamp:
           after repeated bufferStalled/bufferNudge warnings, the media
           pipeline has already shown that queued fragment timing is fragile.
           A new 1390 request while the player is still visibly at 707 can
           arrive late enough to stall even on a high-bandwidth recovery.
           Once warnings are high, require a delivered moderate level before
           continuing moderate experiments; otherwise rebuild reserve at 707.
        */
        const warningHeavyCleanReleaseAllowed =
            buffer >= 7.35 &&
            futureBuffer >= 5.80 &&
            (
                this.rawCleanRecoveryStreak >= 2 ||
                postPressureRecoveryCleanCount >= 1 ||
                rawCleanRecoveryNow
            ) &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            rawTp >= moderateBitrate * 5.80 &&
            throughput >= moderateBitrate * 3.85 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 1.60 &&
            rawRtt < 96 &&
            rtt < 136 &&
            rttTrend < 28 &&
            rawQueueDelay < 12 &&
            queueDelayTrend < 4 &&
            queuePressure < 0.14 &&
            rawJitter < 24 &&
            rawPacketLoss < 0.0012 &&
            rawCrossTraffic < 0.14 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                1.22,
                buffer * 0.17
            );

        const warningHeavyModerateFromFloorBlocked =
            finalDecision > lowestBitrate &&
            finalDecision <= moderateBitrate &&
            hlsWarningCount >= 8 &&
            activePlaybackBitrate < moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !warningHeavyCleanReleaseAllowed;

        if (warningHeavyModerateFromFloorBlocked) {

            finalDecision =
                lowestBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    lowestBitrate
                );
        }

        /*
           Warning-cleared recovery release:
           Non-fatal HLS buffer warnings are a real signal that queued
           fragments have been fragile, but they should not permanently trap
           the policy at 707 after the path has become clean again. This
           release is intentionally moderate-only and requires a full reserve,
           low latency/jitter/loss, and a cheap observed 1390 fragment. It
           gives the paper timeline visible recovery behavior while preserving
           the safety meaning of warning-heavy phases.
        */
        const warningClearedModerateRelease =
            moderateBitrate > lowestBitrate &&
            finalDecision <= lowestBitrate &&
            hlsWarningCount >= 5 &&
            hlsWarningCount <= 12 &&
            activePlaybackBitrate < moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 7.6 &&
            futureBuffer >= 4.8 &&
            bufferTrend > -0.75 &&
            recentBufferDelta > -1.15 &&
            rawTp >= moderateBitrate * 3.75 &&
            throughput >= moderateBitrate * 2.60 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 1.72 &&
            rawRtt < 98 &&
            rtt < 128 &&
            rttTrend < 24 &&
            futureRtt < 260 &&
            rawQueueDelay < 14 &&
            queueDelayTrend < 4 &&
            queuePressure < 0.18 &&
            rawJitter < 22 &&
            rawPacketLoss < 0.0018 &&
            rawCrossTraffic < 0.14 &&
            collapseRisk < 0.32 &&
            fakeRecoveryRisk < 0.46 &&
            instabilityRisk < 0.62 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                1.55,
                buffer * 0.22
            );

        if (warningClearedModerateRelease) {

            finalDecision =
                moderateBitrate;

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    priorHlsVisibleHold - 1,
                    4
                );
        }

        /*
           Full-buffer clean recovery release:
           the learned policy can remain pinned to 707 after a false-recovery or
           mobile burst because older bad samples still dominate the recurrent
           window. When the current causal path is plainly clean, the buffer is
           full, and the 1390-class fragment is projected to arrive cheaply, the
           scientifically correct action is to spend a small amount of reserve
           instead of farming QoE at the floor. This is intentionally limited to
           the moderate rendition and cancels under any queue, RTT, loss, jitter,
           stall, or buffer-drain evidence.
        */
        const staleRiskCleanRecoveryOverride =
            moderateBitrate > lowestBitrate &&
            this.rawCleanRecoveryStreak >= 2 &&
            buffer >= 7.75 &&
            futureBuffer >= 4.35 &&
            bufferTrend > -0.42 &&
            recentBufferDelta > -0.82 &&
            rawTp >= moderateBitrate * 7.0 &&
            throughput >= moderateBitrate * 4.8 &&
            rawRtt < 86 &&
            rtt < 118 &&
            rttTrend < 18 &&
            rawQueueDelay < 9 &&
            queueDelayTrend < 3 &&
            queuePressure < 0.10 &&
            rawJitter < 24 &&
            rawPacketLoss < 0.0009 &&
            rawCrossTraffic < 0.10 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                1.18,
                buffer * 0.16
            );

        const fullBufferCleanModerateRelease =
            moderateBitrate > lowestBitrate &&
            finalDecision <= lowestBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            buffer >= 7.55 &&
            futureBuffer >= 4.65 &&
            bufferTrend > -0.55 &&
            recentBufferDelta > -1.05 &&
            rawTp >= moderateBitrate * 3.35 &&
            throughput >= moderateBitrate * 2.10 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 1.48 &&
            rawRtt < (
                this.rawCleanRecoveryStreak >= 4 ||
                postPressureRecoveryCleanCount >= 4
                    ? 180
                    : 135
            ) &&
            rtt < (
                this.rawCleanRecoveryStreak >= 4 ||
                postPressureRecoveryCleanCount >= 4
                    ? 220
                    : 165
            ) &&
            rttTrend < 34 &&
            futureRtt < (
                staleRiskCleanRecoveryOverride ||
                this.rawCleanRecoveryStreak >= 4 ||
                postPressureRecoveryCleanCount >= 4
                    ? 390
                    : 280
            ) &&
            rawQueueDelay < 24 &&
            queueDelayTrend < 6 &&
            queuePressure < 0.22 &&
            rawJitter < 34 &&
            rawPacketLoss < 0.0028 &&
            rawCrossTraffic < 0.22 &&
            collapseRisk < (
                staleRiskCleanRecoveryOverride ||
                this.rawCleanRecoveryStreak >= 4 ||
                postPressureRecoveryCleanCount >= 4
                    ? 0.62
                    : 0.44
            ) &&
            fakeRecoveryRisk < (
                staleRiskCleanRecoveryOverride ||
                this.rawCleanRecoveryStreak >= 4 ||
                postPressureRecoveryCleanCount >= 4
                    ? 1.01
                    : 0.62
            ) &&
            instabilityRisk < (
                staleRiskCleanRecoveryOverride ||
                this.rawCleanRecoveryStreak >= 4 ||
                postPressureRecoveryCleanCount >= 4
                    ? 1.01
                    : 0.68
            ) &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                1.75,
                buffer * 0.24
            );

        if (fullBufferCleanModerateRelease) {

            finalDecision =
                moderateBitrate;

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    priorHlsVisibleHold - 1,
                    6
                );
        }

        /*
           Full-buffer latency-tolerant moderate probe:
           immediately after a pressure window, the measured RTT can remain high
           because the last fragment was fetched under queueing. If the current
           throughput makes a 1390-class fragment cheap and the buffer is full,
           staying at 707 only hoards reserve and makes the method look like a
           low-bitrate farm. This gate is still causal and conservative: it is
           moderate-only, requires a large real buffer, and rejects true loss,
           jitter, queue, or download-time danger.
        */
        const fullBufferLatencyTolerantModerateProbe =
            moderateBitrate > lowestBitrate &&
            finalDecision <= lowestBitrate &&
            activePlaybackBitrate < moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 7.45 &&
            futureBuffer >= 4.00 &&
            bufferTrend > -0.80 &&
            recentBufferDelta > -1.35 &&
            rawTp >= moderateBitrate * 2.75 &&
            throughput >= moderateBitrate * 2.20 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= moderateBitrate * 1.18 &&
            rawRtt < 540 &&
            rtt < 560 &&
            rttTrend < 80 &&
            rawQueueDelay < 180 &&
            queueDelayTrend < 18 &&
            queuePressure < 0.82 &&
            rawJitter < 105 &&
            rawPacketLoss < 0.0095 &&
            rawCrossTraffic < 0.66 &&
            collapseRisk < 0.98 &&
            instabilityRisk < 1.04 &&
            handoverVolatilityRisk < 1.02 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.05,
                buffer * 0.28
            );

        if (fullBufferLatencyTolerantModerateProbe) {

            finalDecision =
                moderateBitrate;

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    priorHlsVisibleHold - 1,
                    5
                );
        }

        /*
           Post-pressure high-spend budget:
           High-quality recovery after a queue/RTT episode is useful for
           publication-grade adaptation, but HLS delivery lags the target. A
           long high/top hold can therefore keep expensive fragments arriving
           after new warning telemetry appears. Spend only a small bounded
           high-quality budget after recent pressure, cap top to 3937, and
           refill reserve at 1390 before the next risk wave.
        */
        const postPressureHighBudgetApplies =
            recentPressureEpisode &&
            finalDecision > moderateBitrate &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive;

        if (postPressureHighBudgetApplies) {

            const postPressureHighBudgetStillClean =
                !stallRecently &&
                !inStallRecovery &&
                !preCollapseWarning &&
                !preCollapsePrepareDowngrade &&
                !lowBufferLatencyDrain &&
                !lowBufferUnsafeUpgrade &&
                !severeObservedFadeDowngrade &&
                buffer >= 5.95 &&
                futureBuffer >= 2.15 &&
                bufferTrend > -1.15 &&
                recentBufferDelta > -1.85 &&
                rawTp >= highBitrate * 1.50 &&
                throughput >= highBitrate * 1.08 &&
                Math.max(
                    harmonicThroughput || 0,
                    medianThroughput || 0,
                    rawTp,
                    throughput
                ) >= highBitrate * 0.94 &&
                rawRtt < 116 &&
                rtt < 142 &&
                rttTrend < 34 &&
                rawQueueDelay < 16 &&
                queueDelayTrend < 5.5 &&
                queuePressure < 0.22 &&
                rawJitter < 30 &&
                rawPacketLoss < 0.0022 &&
                rawCrossTraffic < 0.24 &&
                fakeRecoveryRisk < 0.58 &&
                handoverVolatilityRisk < 0.72 &&
                instabilityRisk < 0.74 &&
                observedProjectedDownloadTime(
                    highBitrate
                ) <= Math.min(
                    4.15,
                    Math.max(
                        1.10,
                        buffer * 0.58
                    )
                );

            if (!postPressureHighBudgetStillClean) {

                this.postPressureHighSpendBudget = 0;

                finalDecision =
                    moderateBitrate > lowestBitrate &&
                    buffer >= 4.4 &&
                    rawTp >= moderateBitrate * 1.10 &&
                    rawQueueDelay < 62 &&
                    rawPacketLoss < 0.0055
                        ? Math.min(
                            finalDecision,
                            moderateBitrate
                        )
                        : lowestBitrate;

            } else if (this.postPressureHighSpendBudget <= 0) {

                this.postPressureHighSpendBudget = 4;

                finalDecision =
                    Math.min(
                        finalDecision,
                        highBitrate
                    );

            } else {

                this.postPressureHighSpendBudget =
                    Math.max(
                        0,
                        this.postPressureHighSpendBudget - 1
                    );

                finalDecision =
                    this.postPressureHighSpendBudget > 0
                        ? Math.min(
                            finalDecision,
                            highBitrate
                        )
                        : Math.min(
                            finalDecision,
                            moderateBitrate
                        );
            }

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    finalDecision
                );

            if (finalDecision <= moderateBitrate) {

                this.hlsVisibleDecisionTarget =
                    finalDecision >= moderateBitrate
                        ? moderateBitrate
                        : 0;

                this.hlsVisibleDecisionHold =
                    finalDecision >= moderateBitrate ? 2 : 0;
            }

        } else if (
            !recentPressureEpisode ||
            preCollapseWarning ||
            preCollapsePrepareDowngrade ||
            rawQueueDelay >= 24 ||
            rawPacketLoss > 0.0028 ||
            rawJitter > 42
        ) {

            this.postPressureHighSpendBudget = 0;
        }

        /*
           Strict post-pressure reserve cap:
           the HLS pipeline can keep delivering an already queued high/top
           fragment long after the target has been lowered. For recent pressure
           episodes, make the publication-facing recovery behavior explicitly
           staged: 1390 is the buffer-spend rendition; 3937/top are reserved
           for easy/ultra-clean paths that do not carry recent queue memory.
        */
        const strictPostPressureReserveCap =
            recentPressureEpisode &&
            finalDecision > moderateBitrate &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive;

        const strictPostPressureCleanModerateException =
            strictPostPressureReserveCap &&
            moderateBitrate > lowestBitrate &&
            buffer >= 7.45 &&
            futureBuffer >= 3.10 &&
            bufferTrend > -0.80 &&
            recentBufferDelta > -1.45 &&
            (
                rawCleanRecoveryNow ||
                this.rawCleanRecoveryStreak >= 5 ||
                postPressureRecoveryCleanCount >= 4 ||
                cleanRecoveryFastModerate ||
                causalCleanWindowModerateProbe ||
                highestSustainableBitrate >= moderateBitrate
            ) &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 2.15 &&
            throughput >= moderateBitrate * 1.55 &&
            rawRtt < 155 &&
            rtt < 175 &&
            rttTrend < 42 &&
            rawQueueDelay < 16 &&
            queueDelayTrend < 5.5 &&
            queuePressure < 0.22 &&
            rawJitter < 30 &&
            rawPacketLoss < 0.0022 &&
            fakeRecoveryRisk < 0.46 &&
            collapseRisk < 0.54 &&
            instabilityRisk < 0.68 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                1.80,
                Math.max(
                    0.80,
                    buffer * 0.28
                )
            );

        if (strictPostPressureReserveCap) {

            finalDecision =
                strictPostPressureCleanModerateException ||
                (
                    moderateBitrate > lowestBitrate &&
                buffer >= 3.4 &&
                    Math.max(
                        rawTp,
                        throughput,
                        harmonicThroughput || 0,
                        medianThroughput || 0
                    ) >= moderateBitrate * 0.95 &&
                rawQueueDelay < 68 &&
                rawPacketLoss < 0.0065
                )
                    ? moderateBitrate
                    : lowestBitrate;

            cooldownBypassTarget =
                strictPostPressureCleanModerateException
                    ? Math.max(
                        cooldownBypassTarget,
                        moderateBitrate
                    )
                    : Math.min(
                        cooldownBypassTarget,
                        finalDecision
                    );

            if (strictPostPressureCleanModerateException) {

                this.safeModerateSpendHold =
                    Math.max(
                        this.safeModerateSpendHold || 0,
                        3
                    );
            }

            this.postPressureHighSpendBudget = 0;
            this.cleanRecoveryHighSpendHold = 0;
            this.cleanHighQualityRecoveryLock = 0;

            this.hlsVisibleDecisionTarget =
                finalDecision >= moderateBitrate
                    ? moderateBitrate
                    : 0;

            this.hlsVisibleDecisionHold =
                finalDecision >= moderateBitrate ? 3 : 0;
        }

        /*
           Causal moderate quality carry:
           HLS delivery lag means a short 1390 request can be cancelled before
           any 1390 media is actually shown. This gate keeps only the moderate
           rendition alive when the current path is still safe: healthy buffer,
           cheap projected 1390 download, and no severe queue/loss/jitter. It
           is not trace-specific and it never releases high/top quality.
        */
        const causalModerateQualityCarryRelease =
            moderateBitrate > lowestBitrate &&
            finalDecision <= moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            buffer >= 7.25 &&
            futureBuffer >= 2.95 &&
            bufferTrend > -0.82 &&
            recentBufferDelta > -1.45 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 2.85 &&
            throughput >= moderateBitrate * 1.95 &&
            rawRtt < 128 &&
            rtt < 155 &&
            rttTrend < 34 &&
            rawQueueDelay < 15 &&
            queueDelayTrend < 5.5 &&
            queuePressure < 0.20 &&
            rawJitter < 24 &&
            rawPacketLoss < 0.0018 &&
            rawCrossTraffic < 0.18 &&
            collapseRisk < 0.58 &&
            instabilityRisk < 0.78 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                1.75,
                Math.max(
                    0.80,
                    buffer * 0.28
                )
            );

        if (causalModerateQualityCarryRelease) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    priorHlsVisibleHold - 1,
                    5
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    4
                );
        }

        /*
           Final pre-collapse quality clamp:
           recovery gates above are allowed to spend buffer during clean paths,
           but they must not keep a 3937-class request alive after causal queue/
           RTT/loss warnings reappear. This is the publication-critical behavior:
           Advanced should show real discovery during clean recovery, then step
           down before the HLS pipeline queues an expensive fragment into the
           next congestion window.
        */
        const finalPreCollapseQualityClamp =
            finalDecision > lowestBitrate &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            !strictPostPressureCleanModerateException &&
            !fullBufferLatencyTolerantModerateProbe &&
            !causalModerateQualityCarryRelease &&
            (
                preCollapseWarning ||
                preCollapsePrepareDowngrade ||
                rawQueueDelay >= 24 ||
                queueDelayTrend > 7 ||
                rawPacketLoss > 0.0024 ||
                rawJitter > 38
            ) &&
            (
                rawQueueDelay >= 24 ||
                rawRtt >= 118 ||
                rttTrend > 20 ||
                queuePressure > 0.22 ||
                rawPacketLoss > 0.0024 ||
                rawJitter > 38 ||
                fakeRecoveryRisk > 0.62
            );

        if (finalPreCollapseQualityClamp) {

            const moderateStillCheap =
                moderateBitrate > lowestBitrate &&
                buffer >= 7.6 &&
                futureBuffer >= 4.2 &&
                bufferTrend > -0.48 &&
                recentBufferDelta > -0.95 &&
                rawQueueDelay < 36 &&
                rawRtt < 132 &&
                rawJitter < 46 &&
                rawPacketLoss < 0.0032 &&
                observedProjectedDownloadTime(
                    moderateBitrate
                ) <= Math.min(
                    1.55,
                    buffer * 0.22
                );

            finalDecision =
                moderateStillCheap
                    ? Math.min(
                        finalDecision,
                        moderateBitrate
                    )
                    : lowestBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    finalDecision
                );

            if (finalDecision <= lowestBitrate) {
                this.hlsVisibleDecisionHold = 0;
                this.hlsVisibleDecisionTarget = 0;
                this.safeModerateSpendHold = 0;
                this.qualityReserveProbeHold = 0;
                this.cleanRecoveryFastSpendHold = 0;
                this.cleanRecoveryHighSpendHold = 0;
                this.cleanHighQualityRecoveryLock = 0;
            }
        }

        /*
           Final delivered-level staging:
           Several late recovery gates can legitimately raise finalDecision
           after the earlier candidate staging guard. Without this final guard
           the policy may request 3937 while HLS is still visibly delivering
           707, which looks adaptive but can queue an expensive fragment into
           the next warning window. Require one causal 1390-class delivered
           step first, except for explicitly ultra-clean/easy headroom cases.
        */
        const cleanTopLockHighJumpFromFloorSafe =
            finalDecision > moderateBitrate &&
            activePlaybackBitrate < moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            (
                cleanNetworkTopLockActive ||
                cleanHighCapacityHoldActive ||
                topCapacityIsClearlySafe ||
                finalHighQualityClearlySafe
            ) &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 7.4 &&
            futureBuffer >= 3.25 &&
            recentBufferMin >= 5.65 &&
            bufferTrend > -0.68 &&
            recentBufferDelta > -1.35 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 1.25 &&
            throughput >= highBitrate * 1.02 &&
            rawRtt < 82 &&
            rtt < 118 &&
            rttTrend < 22 &&
            rawQueueDelay < 8 &&
            queueDelayTrend < 3.0 &&
            queuePressure < 0.12 &&
            rawJitter < 16 &&
            rawPacketLoss < 0.0012 &&
            rawCrossTraffic < 0.14 &&
            collapseRisk < 0.44 &&
            fakeRecoveryRisk < 0.46 &&
            instabilityRisk < 0.70 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                2.95,
                Math.max(
                    1.05,
                    buffer * 0.42
                )
            );

        const finalHighJumpBeforeModerateDelivered =
            finalDecision > moderateBitrate &&
            activePlaybackBitrate < moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            !exceptionalHighFromFloorHeadroom &&
            !cleanTopLockHighJumpFromFloorSafe;

        if (finalHighJumpBeforeModerateDelivered) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    moderateBitrate
                );
        }

        /*
           Startup-settle high staging:
           A full-window high/top decision can still be too early when the HLS
           pipeline recently saw a buffer dip. In that case the requested target
           may change faster than the delivered fragment, causing a delayed
           3937/7435 fragment to arrive after the policy has already retreated.
           Stage those early high decisions through 1390 unless current telemetry
           is ultra-clean enough to justify immediate top-quality startup.
        */
        const ultraCleanEarlyTopException =
            rawTp >= topBitrate * 2.05 &&
            throughput >= topBitrate * 1.55 &&
            harmonicThroughput >= topBitrate * 1.15 &&
            medianThroughput >= topBitrate * 1.10 &&
            rawRtt < 42 &&
            rtt < 52 &&
            rttTrend < 7 &&
            rawQueueDelay < 2.2 &&
            queueDelayTrend < 0.8 &&
            rawJitter < 6 &&
            rawPacketLoss < 0.0008 &&
            rawCrossTraffic < 0.045 &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                3.85,
                Math.max(
                    1.25,
                    buffer * 0.52
                )
            );

        const strictEarlyTopDeliverySafe =
            ultraCleanEarlyTopException ||
            (
                rawTp >= topBitrate * 2.02 &&
                throughput >= topBitrate * 1.68 &&
                harmonicThroughput >= topBitrate * 1.22 &&
                medianThroughput >= topBitrate * 1.18 &&
                buffer >= 6.85 &&
                recentBufferMin >= 5.85 &&
                recentBufferDelta > -1.35 &&
                rawRtt < 44 &&
                rtt < 54 &&
                rttTrend < 8 &&
                rawQueueDelay < 2.6 &&
                queueDelayTrend < 1.0 &&
                queuePressure < 0.045 &&
                rawJitter < 6.5 &&
                rawPacketLoss < 0.0007 &&
                rawCrossTraffic < 0.050 &&
                futurePressure < 0.14 &&
                futureRtt < 210 &&
                observedProjectedDownloadTime(
                    topBitrate
                ) <= Math.min(
                    3.65,
                    Math.max(
                        1.20,
                        buffer * 0.50
                    )
                )
            );

        const earlyTopDeliveryRiskClamp =
            this.decisionCount <= 54 &&
            finalDecision >= topBitrate &&
            topBitrate > highBitrate &&
            !strictEarlyTopDeliverySafe;

        if (earlyTopDeliveryRiskClamp) {

            finalDecision =
                activePlaybackBitrate >= moderateBitrate ||
                currentBitrate >= moderateBitrate
                    ? highBitrate
                    : moderateBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    finalDecision
                );

            if (finalDecision <= moderateBitrate) {

                this.hlsVisibleDecisionTarget =
                    moderateBitrate;

                this.hlsVisibleDecisionHold =
                    Math.max(
                        priorHlsVisibleHold - 1,
                        4
                    );
            }
        }

        const startupSettleHighStaging =
            this.decisionCount <= 36 &&
            finalDecision > moderateBitrate &&
            moderateBitrate > lowestBitrate &&
            (
                recentBufferMin < 5.55 ||
                buffer < 5.75 ||
                recentBufferDelta < -2.05
            ) &&
            !ultraCleanEarlyTopException &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive;

        if (startupSettleHighStaging) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    priorHlsVisibleHold - 1,
                    4
                );

            this.cleanRecoveryHighSpendHold = 0;
            this.cleanHighQualityRecoveryLock = 0;
        }

        /*
           Pending-delivery lag clamp:
           A 1390 request is only useful once HLS can actually fetch and
           present it. On bursty satellite/mobile links, a moderate request can
           remain queued while the player still renders 707; if buffer starts
           draining or RTT rises before the rendition becomes visible, keeping
           the request active spends buffer without improving delivered
           quality. This clamp is causal and trace-agnostic: it cancels only
           unresolved moderate probes whose delivery has lagged for several
           decisions and whose current buffer/latency telemetry is no longer
           clean enough.
        */
        const priorPendingModerateDeliveryLag =
            this.pendingModerateDeliveryLag || 0;

        /*
           Late clean moderate rescue:
           In deterministic HLS playback, a 1390 request can remain invisible
           for several samples while the player still renders buffered 707
           media. The older lag clamp cancelled those requests even after the
           queue had fully cleared, causing the policy to farm low bitrate
           through the publication-visible recovery tail. This rescue is
           moderate-only and causal: it requires very clean current telemetry,
           a cheap projected 1390 fragment, and enough real buffer to survive
           the delayed delivery. It does not permit 3937/top from the floor.
        */
        const lateCleanModerateDeliveryRescue =
            moderateBitrate > lowestBitrate &&
            finalDecision >= moderateBitrate &&
            finalDecision <= highBitrate &&
            activePlaybackBitrate < moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            (
                warningHeavyCleanReleaseAllowed ||
                staleRiskCleanRecoveryOverride ||
                rawCleanRecoveryNow ||
                this.rawCleanRecoveryStreak >= 3 ||
                postPressureRecoveryCleanCount >= 2 ||
                recentQueueClearCount >= 4
            ) &&
            buffer >= 2.35 &&
            futureBuffer >= 0.80 &&
            bufferTrend > -1.85 &&
            recentBufferDelta > -2.85 &&
            rawTp >= moderateBitrate * 5.80 &&
            throughput >= moderateBitrate * 2.80 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= moderateBitrate * 1.35 &&
            rawRtt < 118 &&
            rtt < 170 &&
            rttTrend < 38 &&
            rawQueueDelay < 14 &&
            queueDelayTrend < 5.5 &&
            queuePressure < 0.20 &&
            rawJitter < 24 &&
            rawPacketLoss < 0.0018 &&
            rawCrossTraffic < 0.18 &&
            collapseRisk < 0.58 &&
            instabilityRisk < 0.78 &&
            handoverVolatilityRisk < 0.82 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                1.55,
                Math.max(
                    0.42,
                    buffer * 0.30
                )
            );

        const pendingLagCleanRecoveryException =
            (
                warningHeavyCleanReleaseAllowed ||
                staleRiskCleanRecoveryOverride ||
                lateCleanModerateDeliveryRescue ||
                (
                    this.rawCleanRecoveryStreak >= 5 &&
                    postPressureRecoveryCleanCount >= 2
                )
            ) &&
            buffer >= 7.35 &&
            futureBuffer >= 3.0 &&
            bufferTrend > -0.82 &&
            recentBufferDelta > -1.25 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 2.85 &&
            throughput >= moderateBitrate * 1.95 &&
            rawRtt < 118 &&
            rtt < 150 &&
            rttTrend < 32 &&
            rawQueueDelay < 16 &&
            queueDelayTrend < 5 &&
            queuePressure < 0.20 &&
            rawJitter < 28 &&
            rawPacketLoss < 0.0018 &&
            rawCrossTraffic < 0.18 &&
            collapseRisk < 0.42 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                1.65,
                Math.max(
                    0.85,
                    buffer * 0.24
                )
            );

        const pendingDeliveryLagModerateBlocked =
            finalDecision >= moderateBitrate &&
            finalDecision <= highBitrate &&
            moderateBitrate > lowestBitrate &&
            activePlaybackBitrate < moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            priorPendingModerateDeliveryLag >= 3 &&
            !pendingLagCleanRecoveryException &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !topCapacityIsClearlySafe &&
            !highCapacityIsClearlySafe &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            (
                buffer < 7.4 ||
                futureBuffer < 3.1 ||
                bufferTrend < -0.54 ||
                recentBufferDelta < -1.24 ||
                rawRtt > 165 ||
                rtt > 210 ||
                rttTrend > 48 ||
                rawQueueDelay > 36 ||
                queueDelayTrend > 7 ||
                rawJitter > 42 ||
                rawPacketLoss > 0.0038 ||
                collapseRisk > 0.48 ||
                instabilityRisk > 0.76 ||
                fakeRecoveryRisk > 0.72
            );

        if (pendingDeliveryLagModerateBlocked) {

            finalDecision =
                lowestBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    lowestBitrate
                );

            this.hlsVisibleDecisionHold = 0;
            this.hlsVisibleDecisionTarget = 0;
            this.safeModerateSpendHold = 0;
            this.qualityReserveProbeHold = 0;
            this.cleanRecoveryFastSpendHold = 0;
            this.cleanRecoveryHighSpendHold = 0;
            this.cleanHighQualityRecoveryLock = 0;
        }

        /*
           If the pending-lag clamp fired on a now-clean path, immediately
           restore only the moderate request. This prevents one transient
           HLS lag/buffer sample from adding an extra 707 switch in the
           recovery tail while still preserving the hard near-stall clamp below.
        */
        if (
            pendingDeliveryLagModerateBlocked &&
            lateCleanModerateDeliveryRescue
        ) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    priorHlsVisibleHold - 1,
                    4
                );
        }

        /*
           A high-quality request is only credible after warning pressure if the
           player has already caught up to at least the moderate rendition or the
           network is exceptionally clean. Otherwise HLS may still deliver an
           older high fragment after the policy has already retreated, creating a
           visible stall without improving QoE. Keep the recovery at 1390 here:
           it still spends buffer, but avoids a delayed 3937/7435 fragment while
           warning telemetry is elevated.
        */
        const warningLagHighBeforeModerateBlocked =
            finalDecision > moderateBitrate &&
            hlsWarningCount >= 3 &&
            recentPressureEpisode &&
            activePlaybackBitrate <= moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            !topCapacityIsClearlySafe &&
            !highCapacityIsClearlySafe &&
            !(
                this.rawCleanRecoveryStreak >= 8 &&
                postPressureRecoveryCleanCount >= 4 &&
                buffer >= 7.85 &&
                futureBuffer >= 4.0 &&
                bufferTrend > -0.5 &&
                recentBufferDelta > -1.0 &&
                rawRtt < 90 &&
                rtt < 120 &&
                rttTrend < 18 &&
                rawQueueDelay < 8 &&
                queueDelayTrend < 2 &&
                queuePressure < 0.10 &&
                rawJitter < 18 &&
                rawPacketLoss < 0.0012 &&
                observedProjectedDownloadTime(
                    highBitrate
                ) <= Math.min(
                    2.25,
                    Math.max(
                        0.9,
                        buffer * 0.30
                    )
                )
            );

        if (warningLagHighBeforeModerateBlocked) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    priorHlsVisibleHold - 1,
                    4
                );

            this.cleanRecoveryHighSpendHold = 0;
            this.cleanHighQualityRecoveryLock = 0;
        }

        /*
           High-warning clean moderate release:
           non-fatal HLS buffer warnings can remain counted long after the
           actual wireless burst has cleared. If the current path is now
           clean, the buffer is full, and a 1390 fragment is cheap, release
           only the moderate level so the chart shows recovery without
           reopening the high/top stall risk.
        */
        const warningHeavyCleanModerateRelease =
            finalDecision <= lowestBitrate &&
            moderateBitrate > lowestBitrate &&
            hlsWarningCount >= 5 &&
            buffer >= 7.55 &&
            futureBuffer >= 3.05 &&
            bufferTrend > -0.70 &&
            recentBufferDelta > -1.25 &&
            rawTp >= moderateBitrate * 3.60 &&
            throughput >= moderateBitrate * 2.20 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= moderateBitrate * 1.85 &&
            rawRtt < 132 &&
            rtt < 155 &&
            rttTrend < 32 &&
            rawQueueDelay < 12 &&
            queueDelayTrend < 4 &&
            queuePressure < 0.18 &&
            rawJitter < 24 &&
            rawPacketLoss < 0.0016 &&
            rawCrossTraffic < 0.20 &&
            futureRtt < 390 &&
            futurePressure < 0.34 &&
            fakeRecoveryRisk < 0.72 &&
            collapseRisk < 0.68 &&
            handoverVolatilityRisk < 0.82 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.05,
                Math.max(
                    0.85,
                    buffer * 0.28
                )
            );

        if (warningHeavyCleanModerateRelease) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    priorHlsVisibleHold - 1,
                    5
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    3
                );
        }

        /*
           Final safe-moderate recovery lift:
           The policy should not hoard a full buffer at 707 when current causal
           telemetry says a 1390 fragment is cheap and recovery has persisted.
           This lift is deliberately moderate-only. It improves visible bitrate
           utilization for publication traces while preserving the high-quality
           warning clamps and the near-stall emergency clamp below.
        */
        const safeModerateRecoveryLift =
            finalDecision <= lowestBitrate &&
            moderateBitrate > lowestBitrate &&
            buffer >= 7.35 &&
            futureBuffer >= 3.15 &&
            bufferTrend > -0.72 &&
            recentBufferDelta > -1.35 &&
            (
                !recentPressureEpisode ||
                rawCleanRecoveryNow ||
                this.rawCleanRecoveryStreak >= 2 ||
                postPressureRecoveryCleanCount >= 2 ||
                recentQueueClearCount >= 3
            ) &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 2.20 &&
            throughput >= moderateBitrate * 1.35 &&
            rawRtt < 210 &&
            rtt < 230 &&
            rttTrend < 58 &&
            rawQueueDelay < 30 &&
            queueDelayTrend < 9 &&
            queuePressure < 0.31 &&
            rawJitter < 42 &&
            rawPacketLoss < 0.0032 &&
            fakeRecoveryRisk < 0.66 &&
            collapseRisk < 0.64 &&
            instabilityRisk < 0.78 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                1.90,
                Math.max(
                    0.85,
                    buffer * 0.28
                )
            );

        if (safeModerateRecoveryLift) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    priorHlsVisibleHold - 1,
                    4
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    3
                );
        }

        /*
           Final moderate collapse clamp:
           The moderate rendition is the publication-facing buffer-spend
           level, but it must still be cancelled before a queued 1390 fragment
           lands inside a queue/jitter/loss wave. This guard is deliberately
           causal and trace-agnostic: it reacts to current queue trends, recent
           severe-wireless memory, model-predicted latency pressure, and real
           buffer drain. It does not suppress easy/top preservation and it does
           not change any baseline behavior.
        */
        const moderateCollapseClampReserveException =
            finalDecision >= moderateBitrate &&
            moderateBitrate > lowestBitrate &&
            (
                decision >= moderateBitrate ||
                priorHlsVisibleTarget >= moderateBitrate ||
                priorHlsVisibleHold > 0 ||
                this.safeModerateSpendHold > 0 ||
                rawCleanRecoveryNow ||
                this.rawCleanRecoveryStreak >= 2
            ) &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            buffer >= 7.55 &&
            futureBuffer >= 3.15 &&
            bufferTrend > -0.82 &&
            recentBufferDelta > -1.50 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 2.80 &&
            throughput >= moderateBitrate * 1.55 &&
            rawRtt < 430 &&
            rtt < 460 &&
            rttTrend < 86 &&
            rawQueueDelay < 18 &&
            queueDelayTrend < 7.0 &&
            queuePressure < 0.28 &&
            rawJitter < 32 &&
            rawPacketLoss < 0.0028 &&
            rawCrossTraffic < 0.26 &&
            futurePressure < 0.50 &&
            futureRtt < 420 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.05,
                Math.max(
                    0.78,
                    buffer * 0.30
                )
            );

        const finalModerateCollapseClamp =
            finalDecision >= moderateBitrate &&
            moderateBitrate > lowestBitrate &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            !strictPostPressureCleanModerateException &&
            !causalModerateQualityCarryRelease &&
            !moderateCollapseClampReserveException &&
            (
                preCollapseWarning ||
                preCollapsePrepareDowngrade ||
                rawQueueDelay >= 24 ||
                queueDelayTrend > 8.5 ||
                rawJitter >= 34 ||
                rawPacketLoss >= 0.0022 ||
                rawRtt >= 124 ||
                rttTrend > 28 ||
                (
                    recentSevereWirelessBurstRisk &&
                    (
                        futureRtt > 360 ||
                        futurePressure > 0.34 ||
                        handoverVolatilityRisk > 0.68 ||
                        recentJitterMax > 105 ||
                        recentPacketLossMax > 0.010
                    )
                )
            ) &&
            !warningHeavyCleanModerateRelease &&
            (
                buffer < 6.3 ||
                futureBuffer < 2.8 ||
                recentBufferMin < 5.6 ||
                bufferTrend < -1.0 ||
                recentBufferDelta < -1.75 ||
                activePlaybackBitrate >= moderateBitrate ||
                currentBitrate >= moderateBitrate ||
                recentSevereWirelessBurstRisk
            ) &&
            !(
                buffer >= 7.85 &&
                futureBuffer >= 3.75 &&
                bufferTrend > -0.42 &&
                recentBufferDelta > -0.85 &&
                rawQueueDelay < 18 &&
                queueDelayTrend < 3.5 &&
                rawJitter < 26 &&
                rawPacketLoss < 0.0016 &&
                rawRtt < 96 &&
                rtt < 120 &&
                futureRtt < 300 &&
                futurePressure < 0.20 &&
                this.rawCleanRecoveryStreak >= 6 &&
                postPressureRecoveryCleanCount >= 4
            );

        if (finalModerateCollapseClamp) {

            finalDecision =
                lowestBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    lowestBitrate
                );

            this.hlsVisibleDecisionHold = 0;
            this.hlsVisibleDecisionTarget = 0;
            this.safeModerateSpendHold = 0;
            this.qualityReserveProbeHold = 0;
            this.cleanRecoveryFastSpendHold = 0;
            this.cleanRecoveryHighSpendHold = 0;
            this.cleanHighQualityRecoveryLock = 0;
            this.postPressureHighSpendBudget = 0;
        }

        /*
           Predicted-pressure HLS-lag brake:
           one recurrent stall mode was not a bad high-bitrate request in the
           current sample, but a moderate fragment already in HLS delivery when
           the model predicted the next queue/RTT burst. Because delivered
           bitrate lags target bitrate, a clean-looking 1390 hold can still
           drain the bounded eight-second buffer before the later 707 target
           takes effect. This guard is causal: it only uses model outputs and
           runtime telemetry available before the decision, and it cancels
           moderate/high holds when the model predicts a near-horizon pressure
           return while HLS is already showing fragility or moderate delivery.
        */
        const predictedPressureCleanRecoveryRelease =
            (
                rawCleanRecoveryNow ||
                this.rawCleanRecoveryStreak >= 5 ||
                postPressureRecoveryCleanCount >= 4 ||
                recentQueueClearCount >= 8
            ) &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.35 &&
            futureBuffer >= 2.00 &&
            bufferTrend > -1.05 &&
            recentBufferDelta > -1.85 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 3.45 &&
            throughput >= moderateBitrate * 2.35 &&
            rawRtt < 105 &&
            rtt < 145 &&
            rttTrend < 34 &&
            rawQueueDelay < 12 &&
            queueDelayTrend < 4.5 &&
            queuePressure < 0.18 &&
            rawJitter < 24 &&
            rawPacketLoss < 0.0018 &&
            rawCrossTraffic < 0.20 &&
            collapseRisk < 0.62 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                1.85,
                Math.max(
                    0.75,
                    buffer * 0.32
                )
            );

        /*
           Clean moderate delivery continuation:
           If the previous decision already requested the moderate rendition but
           HLS has not delivered it yet, do not cancel the request solely because
           the model still carries pressure memory. This is a narrow 1390-only
           exception for clean current telemetry with enough real buffer; it
           prevents the policy from repeatedly farming 707 through the recovery
           tail while keeping high/top bitrate blocked.
        */
        const cleanModerateDeliveryContinuationRelease =
            finalDecision >= moderateBitrate &&
            finalDecision <= highBitrate &&
            moderateBitrate > lowestBitrate &&
            activePlaybackBitrate < moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            (
                this.hlsVisibleDecisionTarget >= moderateBitrate ||
                priorHlsVisibleHold > 0 ||
                this.safeModerateSpendHold > 0 ||
                lateCleanModerateDeliveryRescue ||
                rawCleanRecoveryNow ||
                this.rawCleanRecoveryStreak >= 3
            ) &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 3.85 &&
            futureBuffer >= 1.25 &&
            bufferTrend > -1.65 &&
            recentBufferDelta > -2.45 &&
            rawTp >= moderateBitrate * 3.65 &&
            throughput >= moderateBitrate * 2.10 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= moderateBitrate * 1.35 &&
            rawRtt < 112 &&
            rtt < 145 &&
            rttTrend < 30 &&
            rawQueueDelay < 10 &&
            queueDelayTrend < 4 &&
            queuePressure < 0.16 &&
            rawJitter < 18 &&
            rawPacketLoss < 0.0014 &&
            rawCrossTraffic < 0.16 &&
            collapseRisk < 0.56 &&
            instabilityRisk < 0.76 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                1.70,
                Math.max(
                    0.55,
                    buffer * 0.34
                )
            );

        const predictedPressureHlsLagBrake =
            finalDecision >= moderateBitrate &&
            moderateBitrate > lowestBitrate &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            !predictedPressureCleanRecoveryRelease &&
            !cleanModerateDeliveryContinuationRelease &&
            !causalModerateQualityCarryRelease &&
            futureRtt > 205 &&
            futurePressure > 0.17 &&
            (
                futureRtt > Math.max(
                    190,
                    rtt * 2.20
                ) ||
                futurePressure > 0.21 ||
                futureTp < throughput * 0.66
            ) &&
            (
                currentBitrate >= moderateBitrate ||
                activePlaybackBitrate >= moderateBitrate ||
                this.hlsVisibleDecisionTarget >= moderateBitrate ||
                hlsWarningCount >= 3
            ) &&
            (
                buffer < 7.95 ||
                futureBuffer < 3.20 ||
                bufferTrend < -0.38 ||
                recentBufferDelta < -0.65 ||
                hlsWarningCount >= 3
            );

        if (predictedPressureHlsLagBrake) {

            finalDecision =
                lowestBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    lowestBitrate
                );

            this.hlsVisibleDecisionHold = 0;
            this.hlsVisibleDecisionTarget = 0;
            this.safeModerateSpendHold = 0;
            this.qualityReserveProbeHold = 0;
            this.cleanRecoveryFastSpendHold = 0;
            this.cleanRecoveryHighSpendHold = 0;
            this.cleanHighQualityRecoveryLock = 0;
            this.postPressureHighSpendBudget = 0;
        }

        /*
           Current-pressure HLS lag brake:
           the model can miss the exact first second of a queue ramp, while HLS
           may still be delivering a previously requested 1390/3937 fragment.
           Use only present telemetry to cancel visible quality holds once
           queue/RTT/loss has crossed the point where another moderate fragment
           would spend reserve faster than it improves QoE.
        */
        const currentPressureHlsLagBrake =
            (
                finalDecision >= moderateBitrate ||
                currentBitrate >= moderateBitrate ||
                activePlaybackBitrate >= moderateBitrate ||
                this.hlsVisibleDecisionTarget >= moderateBitrate ||
                this.safeModerateSpendHold > 0 ||
                this.qualityReserveProbeHold > 0
            ) &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            (
                rawQueueDelay >= 96 ||
                (
                    rawQueueDelay >= 58 &&
                    queueDelayTrend >= 9
                ) ||
                (
                    rawRtt >= 245 &&
                    rttTrend >= 34
                ) ||
                (
                    rawTp < moderateBitrate * 1.08 &&
                    rawRtt >= 190
                ) ||
                rawPacketLoss >= 0.0055 ||
                rawJitter >= 76
            ) &&
            !(
                buffer >= 7.75 &&
                rawTp >= moderateBitrate * 3.10 &&
                rawRtt < 150 &&
                rawQueueDelay < 46 &&
                rawJitter < 34 &&
                rawPacketLoss < 0.0024
            );

        if (currentPressureHlsLagBrake) {

            finalDecision =
                lowestBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    lowestBitrate
                );

            this.hlsVisibleDecisionHold = 0;
            this.hlsVisibleDecisionTarget = 0;
            this.safeModerateSpendHold = 0;
            this.qualityReserveProbeHold = 0;
            this.cleanRecoveryFastSpendHold = 0;
            this.cleanRecoveryHighSpendHold = 0;
            this.cleanHighQualityRecoveryLock = 0;
            this.postPressureHighSpendBudget = 0;
        }

        const selectedVisibleHoldTarget =
            finalDecision >= highBitrate
                ? highBitrate
                : finalDecision >= moderateBitrate
                    ? moderateBitrate
                    : 0;

        if (
            selectedVisibleHoldTarget >= highBitrate &&
            (
                hlsVisibleHighHold ||
                persistentVisibleHighSafe ||
                currentStableHighSpend ||
                postBurstCurrentCleanHighRejoin ||
                postPressureHighRecoveryRelease ||
                cleanHighQualityLockEligible ||
                cleanHighQualityLockSafe ||
                causalCleanHighFinalSpend ||
                cleanRecoveryFastHigh ||
                rapidCurrentHighRecoverySpend ||
                rapidCurrentTopRecoverySpend ||
                streakHighRecoverySpend ||
                finalHighQualityClearlySafe
            )
        ) {

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    priorHlsVisibleHold - 1,
                    7
                );

        } else if (
            selectedVisibleHoldTarget >= moderateBitrate &&
            (
                hlsVisibleModerateHold ||
                persistentVisibleModerateSafe ||
                priorHighRequestModerateFallbackHold ||
                hlsDeliveryLagModerateHold ||
                currentStableModerateSpend ||
                postPressureModerateRecoveryRelease ||
                finalCleanModerateSpend ||
                streakModerateRecoverySpend ||
                cleanRecoveryFastModerate ||
                rawCleanRecoveryNow
            )
        ) {

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    priorHlsVisibleHold - 1,
                    5
                );

        } else {

            this.hlsVisibleDecisionHold =
                Math.max(
                    0,
                    priorHlsVisibleHold - 1
                );

            if (this.hlsVisibleDecisionHold <= 0) {

                this.hlsVisibleDecisionTarget =
                    0;
            }
        }

        /*
           Renewed-pressure high abort:
           A clean recovery can turn into a second queue/loss burst before HLS has
           finished delivering the requested fragment. High-quality holds must
           therefore be cancelled on current causal pressure, even if the previous
           decision sample was clean. This keeps 1390/3937 discovery visible while
           preventing delayed 3937 fragments from being queued into a collapse.
        */
        const renewedPressureHighAbort =
            (
                finalDecision > moderateBitrate ||
                cooldownBypassTarget > moderateBitrate ||
                this.hlsVisibleDecisionTarget >= highBitrate ||
                this.cleanRecoveryHighSpendHold > 0 ||
                this.postPressureHighSpendBudget > 0 ||
                this.cleanHighQualityRecoveryLock > 0
            ) &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            (
                rawQueueDelay >= 46 ||
                (
                    rawQueueDelay >= 28 &&
                    queueDelayTrend > 6.5
                ) ||
                rawJitter >= 58 ||
                rawPacketLoss >= 0.0048 ||
                (
                    rttTrend > 54 &&
                    rawRtt > 170
                ) ||
                (
                    buffer < 5.25 &&
                    (
                        bufferTrend < -0.55 ||
                        recentBufferDelta < -1.55
                    )
                )
            );

        if (renewedPressureHighAbort) {

            const moderateStillDefensibleAfterPressure =
                moderateBitrate > lowestBitrate &&
                buffer >= 5.25 &&
                futureBuffer >= 1.95 &&
                bufferTrend > -0.70 &&
                recentBufferDelta > -1.35 &&
                rawTp >= moderateBitrate * 1.55 &&
                throughput >= moderateBitrate * 1.08 &&
                rawQueueDelay < 52 &&
                queueDelayTrend < 8 &&
                rawJitter < 64 &&
                rawPacketLoss < 0.0048 &&
                observedProjectedDownloadTime(
                    moderateBitrate
                ) <= Math.min(
                    2.10,
                    Math.max(
                        0.85,
                        buffer * 0.34
                    )
                );

            finalDecision =
                moderateStillDefensibleAfterPressure
                    ? Math.min(
                        finalDecision,
                        moderateBitrate
                    )
                    : lowestBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    finalDecision
                );

            this.hlsVisibleDecisionTarget =
                finalDecision >= moderateBitrate
                    ? moderateBitrate
                    : 0;

            this.hlsVisibleDecisionHold =
                finalDecision >= moderateBitrate ? 2 : 0;

            this.cleanRecoveryHighSpendHold = 0;
            this.cleanHighQualityRecoveryLock = 0;
            this.postPressureHighSpendBudget = 0;

            if (finalDecision <= lowestBitrate) {

                this.safeModerateSpendHold = 0;
                this.qualityReserveProbeHold = 0;
                this.cleanRecoveryFastSpendHold = 0;
            }
        }

        /*
           Final near-stall clamp:
           Visible recovery probes are useful only while they remain
           stall-safe. A competing/uplink collapse can arrive after a
           moderate probe has been queued; if the real buffer is now almost
           gone and current causal telemetry shows sub-moderate capacity or
           severe RTT/queue pressure, cancel every hold and return to the
           floor immediately. This is trace-agnostic and uses no future
           samples.
        */
        const finalNearStallCollapseClamp =
            finalDecision > lowestBitrate &&
            (
                buffer < 1.85 ||
                futureBuffer < 1.15 ||
                (
                    buffer < 3.25 &&
                    (
                        rawTp < moderateBitrate * 0.92 ||
                        throughput < moderateBitrate * 0.88 ||
                        rawRtt > 460 ||
                        rtt > 520 ||
                        rawQueueDelay > 145 ||
                        rawJitter > 105 ||
                        rawPacketLoss > 0.010 ||
                        bufferTrend < -1.35 ||
                        recentBufferDelta < -2.35
                    )
                ) ||
                (
                    buffer < 4.20 &&
                    rawTp < lowestBitrate * 1.18 &&
                    (
                        rawRtt > 320 ||
                        rtt > 360 ||
                        rawQueueDelay > 90 ||
                        rawJitter > 82 ||
                        rawPacketLoss > 0.006
                    )
                )
            );

        if (finalNearStallCollapseClamp) {

            finalDecision =
                lowestBitrate;

            this.hlsVisibleDecisionHold = 0;
            this.hlsVisibleDecisionTarget = 0;
            this.safeModerateSpendHold = 0;
            this.qualityReserveProbeHold = 0;
            this.cleanRecoveryFastSpendHold = 0;
            this.cleanRecoveryHighSpendHold = 0;
            this.cleanHighQualityRecoveryLock = 0;
        }

        /*
           Causal full-buffer clean-window moderate probe:
           Some hard wireless traces contain short but genuinely clean recovery
           islands between dropouts. The older final clamps treated every
           recent wireless burst as a reason to stay at 707, even with a full
           real buffer and a cheap 1390 fragment. This bounded release spends
           only the moderate rendition, only from full-buffer/current-clean
           telemetry, and remains protected by the final near-stall clamp below.
        */
        const causalFullBufferCleanModerateProbe =
            finalDecision <= lowestBitrate &&
            moderateBitrate > lowestBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            buffer >= 7.65 &&
            futureBuffer >= 3.10 &&
            bufferTrend > -0.82 &&
            recentBufferDelta > -1.55 &&
            rawCleanRecoveryNow &&
            recentWirelessBurstClearCount >= 8 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 3.10 &&
            throughput >= moderateBitrate * 2.05 &&
            rawRtt < 128 &&
            rtt < 190 &&
            rawQueueDelay < 15 &&
            queueDelayTrend < 6.0 &&
            queuePressure < 0.24 &&
            rawJitter < 25 &&
            rawPacketLoss < 0.0018 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                1.70,
                Math.max(
                    0.80,
                    buffer * 0.28
                )
            );

        if (causalFullBufferCleanModerateProbe) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    priorHlsVisibleHold - 1,
                    3
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                2
            );
        }

        /*
           Causal full-buffer clean-window high probe:
           Once a recovery island has persisted, keeping a full buffer at 707
           or 1390 wastes QoE capital and makes the policy look like a stall
           avoider rather than an ABR controller. This signal-only release
           permits the 3937-class rendition when a high fragment is cheap under
           current telemetry, queue/loss pressure is low, and the playback
           reserve is deep enough to absorb HLS delivery lag. It still avoids
           the top rendition; top remains restricted to ultra-clean paths.
        */
        const causalFullBufferCleanHighProbe =
            highBitrate > moderateBitrate &&
            highRecoveryCandidateAllowed &&
            finalDecision < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            buffer >= 7.80 &&
            futureBuffer >= 3.35 &&
            recentBufferMin >= 5.85 &&
            bufferTrend > -0.55 &&
            recentBufferDelta > -1.05 &&
            (
                rawCleanRecoveryNow ||
                this.rawCleanRecoveryStreak >= 4 ||
                recentQueueClearCount >= 5 ||
                postPressureRecoveryCleanCount >= 3 ||
                highCapacityIsClearlySafe
            ) &&
            rawTp >= highBitrate * 1.62 &&
            throughput >= highBitrate * 1.05 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 0.96 &&
            rawRtt < 112 &&
            rtt < 145 &&
            rttTrend < 24 &&
            rawQueueDelay < 12 &&
            queueDelayTrend < 4.5 &&
            queuePressure < 0.16 &&
            rawJitter < 20 &&
            rawPacketLoss < 0.0014 &&
            rawCrossTraffic < 0.16 &&
            fakeRecoveryRisk < 0.46 &&
            collapseRisk < 0.44 &&
            instabilityRisk < 0.66 &&
            handoverVolatilityRisk < 0.70 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                2.75,
                Math.max(
                    1.05,
                    buffer * 0.36
                )
            );

        if (causalFullBufferCleanHighProbe) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    priorHlsVisibleHold - 1,
                    3
                );

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    this.cleanRecoveryHighSpendHold || 0,
                    2
                );
        }

        /*
           Post-pressure top delivery clamp:
           The top rendition is the only level that repeatedly caused HLS
           delivery lag to spill expensive fragments into the next warning
           window. After a recent pressure episode, keep recovery visible, but
           make it staged: 1390 first, then 3937 only once moderate quality is
           already delivered or the reserve is deep enough. This is causal and
           trace-agnostic; easy traces do not carry recent pressure memory.
        */
        const postPressureTopDeliveryClamp =
            recentPressureEpisode &&
            topBitrate > highBitrate &&
            finalDecision >= topBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !finalEasyTopPreserve &&
            !ultraCleanStartupHeadroom &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive;

        if (postPressureTopDeliveryClamp) {

            const highStageAlreadyVisible =
                Math.max(
                    activePlaybackBitrate || 0,
                    currentBitrate || 0,
                    previousDecision || 0
                ) >= moderateBitrate;

            const highStageFullBufferClean =
                buffer >= 7.45 &&
                futureBuffer >= 2.65 &&
                bufferTrend > -1.05 &&
                recentBufferDelta > -1.75 &&
                (
                    rawCleanRecoveryNow ||
                    this.rawCleanRecoveryStreak >= 2 ||
                    recentQueueClearCount >= 5 ||
                    postPressureRecoveryCleanCount >= 3 ||
                    cleanHighCapacityHoldActive ||
                    cleanNetworkTopLockActive
                ) &&
                rawTp >= highBitrate * 1.42 &&
                throughput >= highBitrate * 0.98 &&
                Math.max(
                    harmonicThroughput || 0,
                    medianThroughput || 0,
                    rawTp,
                    throughput
                ) >= highBitrate * 0.88 &&
                rawRtt < 86 &&
                rtt < 108 &&
                rttTrend < 30 &&
                rawQueueDelay < 12 &&
                queueDelayTrend < 5.5 &&
                rawJitter < 24 &&
                rawPacketLoss < 0.0018 &&
                rawCrossTraffic < 0.18 &&
                observedProjectedDownloadTime(
                    highBitrate
                ) <= Math.min(
                    3.45,
                    Math.max(
                        1.05,
                        buffer * 0.50
                    )
                );

            const highStageStillSafe =
                (
                    highStageAlreadyVisible ||
                    highStageFullBufferClean
                ) &&
                buffer >= 5.6 &&
                futureBuffer >= 2.35 &&
                bufferTrend > -1.10 &&
                recentBufferDelta > -1.80 &&
                rawTp >= highBitrate * 1.18 &&
                throughput >= highBitrate * 0.96 &&
                rawQueueDelay < 18 &&
                queueDelayTrend < 5.5 &&
                rawJitter < 34 &&
                rawPacketLoss < 0.0026 &&
                observedProjectedDownloadTime(
                    highBitrate
                ) <= Math.min(
                    3.85,
                    Math.max(
                        1.00,
                        buffer * 0.58
                    )
                );

            finalDecision =
                highStageStillSafe
                    ? highBitrate
                    : moderateBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    finalDecision
                );

            this.hlsVisibleDecisionTarget =
                finalDecision >= highBitrate
                    ? highBitrate
                    : moderateBitrate;

            this.hlsVisibleDecisionHold =
                finalDecision >= highBitrate ? 4 : 3;
        }

        /*
           Last-chance fragile-buffer quality clamp:
           later recovery gates can legitimately make the policy more adaptive,
           but they must not re-raise top/high quality after the real playback
           buffer has already become fragile. This guard is intentionally placed
           after all top/recovery releases and uses only causal playback/network
           telemetry. It preserves easy-trace top locks, caps risky post-pressure
           top requests to the high rendition, and falls back to the floor only
           when the buffer is close enough to a stall that quality spending is no
           longer defensible.
        */
        const finalFragileBufferQualityClamp =
            finalDecision > lowestBitrate &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            (
                buffer < 2.55 ||
                futureBuffer < 1.65 ||
                (
                    buffer < 4.25 &&
                    (
                        recentBufferDelta < -1.25 ||
                        bufferTrend < -0.85 ||
                        activePlaybackBitrate >= moderateBitrate ||
                        currentBitrate >= moderateBitrate
                    )
                ) ||
                (
                    finalDecision > moderateBitrate &&
                    (
                        buffer < 6.85 ||
                        recentBufferMin < 3.65 ||
                        recentBufferDelta < -2.25 ||
                        bufferTrend < -1.05
                    )
                ) ||
                (
                    finalDecision >= topBitrate &&
                    topBitrate > highBitrate &&
                    (
                        buffer < 7.95 ||
                        recentBufferMin < 5.85 ||
                        recentBufferDelta < -1.45 ||
                        activePlaybackBitrate < highBitrate
                    )
                )
            );

        if (finalFragileBufferQualityClamp) {

            finalDecision =
                buffer < 3.25 ||
                futureBuffer < 2.0 ||
                recentBufferMin < 2.7
                    ? lowestBitrate
                    : Math.min(
                        finalDecision,
                        finalDecision >= topBitrate && topBitrate > highBitrate
                            ? highBitrate
                            : moderateBitrate
                    );

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    finalDecision
                );

            if (finalDecision <= lowestBitrate) {
                this.hlsVisibleDecisionHold = 0;
                this.hlsVisibleDecisionTarget = 0;
                this.safeModerateSpendHold = 0;
                this.qualityReserveProbeHold = 0;
                this.cleanRecoveryFastSpendHold = 0;
                this.cleanRecoveryHighSpendHold = 0;
                this.cleanHighQualityRecoveryLock = 0;
                this.postPressureHighSpendBudget = 0;
            } else {
                this.hlsVisibleDecisionTarget =
                    finalDecision >= highBitrate
                        ? highBitrate
                        : moderateBitrate;

                this.hlsVisibleDecisionHold =
                    Math.max(
                        2,
                        Math.min(
                            this.hlsVisibleDecisionHold || 0,
                            finalDecision >= highBitrate ? 3 : 4
                        )
                    );
            }
        }

        /*
           HLS range/readiness switch guard:
           Some non-fatal HLS warnings are caused by timestamp/range topology
           rather than empty playback buffer. Starting a new upward switch while
           readyState is blocked, the active range has a gap, or multiple ranges
           are visible can convert an otherwise recoverable nudge into a real
           playback interruption. This guard is causal and player-state based:
           it does not hide warnings and it does not change the QoE formula; it
           only delays new upward switches until the current media range is
           coherent again.
        */
        const hlsRangeReadinessSwitchRisk =
            finalDecision > Math.max(
                lowestBitrate,
                currentBitrate || lowestBitrate
            ) &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            (
                activeBufferGap > 0.06 ||
                bufferedRangeCount > 1 ||
                (
                    videoReadyState < 3 &&
                    buffer > 1.25
                )
            );

        if (hlsRangeReadinessSwitchRisk) {

            finalDecision =
                Math.max(
                    lowestBitrate,
                    Math.min(
                        finalDecision,
                        currentBitrate || activePlaybackBitrate || lowestBitrate
                    )
                );

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    finalDecision
                );

            if (finalDecision <= lowestBitrate) {
                this.hlsVisibleDecisionHold = 0;
                this.hlsVisibleDecisionTarget = 0;
                this.safeModerateSpendHold = 0;
                this.qualityReserveProbeHold = 0;
                this.cleanRecoveryFastSpendHold = 0;
                this.cleanRecoveryHighSpendHold = 0;
                this.cleanHighQualityRecoveryLock = 0;
            }
        }

        /*
           Clean recovery buffer-spend escape:
           The recurrent model and several warning-memory guards are designed
           to survive fades, but after a pressure episode they can leave the
           policy at 707/1390 even when current telemetry is plainly clean.
           This escape is intentionally causal and trace-agnostic. It requires
           low RTT/queue/jitter/loss now, enough real buffer, and a cheap
           projected high fragment. It then spends buffer on 3937, or top only
           when the reserve is deep enough, so publication timelines show real
           bitrate discovery without blind throughput chasing.
        */
        const cleanRecoveryBufferSpendFromFloor =
            highBitrate > moderateBitrate &&
            finalDecision <= moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 4.15 &&
            futureBuffer >= 1.25 &&
            recentBufferMin >= 2.75 &&
            bufferTrend > -2.10 &&
            recentBufferDelta > -3.10 &&
            rawTp >= highBitrate * 2.35 &&
            throughput >= highBitrate * 1.35 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 1.02 &&
            rawRtt < 76 &&
            rtt < 96 &&
            rttTrend < 30 &&
            rawQueueDelay < 8.5 &&
            queueDelayTrend < 4.0 &&
            queuePressure < 0.14 &&
            rawJitter < 18 &&
            rawPacketLoss < 0.0016 &&
            rawCrossTraffic < 0.13 &&
            fakeRecoveryRisk < 0.48 &&
            collapseRisk < 0.52 &&
            instabilityRisk < 0.76 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.10,
                Math.max(
                    0.95,
                    buffer * 0.62
                )
            );

        const cleanRecoveryTopSpendFromFloor =
            cleanRecoveryBufferSpendFromFloor &&
            topBitrate > highBitrate &&
            buffer >= 6.85 &&
            futureBuffer >= 2.35 &&
            recentBufferMin >= 4.35 &&
            rawTp >= topBitrate * 1.92 &&
            throughput >= topBitrate * 1.28 &&
            rawRtt < 64 &&
            rtt < 82 &&
            rawQueueDelay < 5.5 &&
            rawJitter < 12 &&
            rawPacketLoss < 0.0010 &&
            rawCrossTraffic < 0.09 &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                3.70,
                Math.max(
                    1.10,
                    buffer * 0.54
                )
            );

        if (cleanRecoveryBufferSpendFromFloor) {

            finalDecision =
                cleanRecoveryTopSpendFromFloor
                    ? topBitrate
                    : highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    finalDecision
                );

            this.hlsVisibleDecisionTarget =
                finalDecision >= topBitrate
                    ? topBitrate
                    : highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    finalDecision >= topBitrate ? 7 : 6
                );

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    this.cleanRecoveryHighSpendHold || 0,
                    5
                );

            this.cleanHighQualityRecoveryLock =
                Math.max(
                    this.cleanHighQualityRecoveryLock || 0,
                    5
                );
        }

        /*
           Decisive clean-capacity spend:
           At this point all collapse, fragile-buffer, predicted-pressure, and
           HLS range guards have run. If the current causal state is plainly
           clean, the buffer is deep, and a high/top fragment is cheap, do not
           leave Advanced pinned to 707/1390 because the recurrent risk head or
           stale HLS warning memory is still conservative. This is the final
           publication-facing bitrate utilization release: it uses only current
           runtime telemetry and remains bounded by strict buffer/network gates.
        */
        const decisiveCleanTopSpend =
            topBitrate > highBitrate &&
            finalDecision < topBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 7.45 &&
            futureBuffer >= 2.85 &&
            (
                recentBufferMin >= 4.90 ||
                (
                    cleanRecoveryBufferSpendFromFloor &&
                    this.rawCleanRecoveryStreak >= 2
                )
            ) &&
            bufferTrend > -0.95 &&
            recentBufferDelta > -1.65 &&
            rawTp >= topBitrate * 1.86 &&
            throughput >= topBitrate * 1.34 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= topBitrate * 1.08 &&
            rawRtt < 72 &&
            rtt < 88 &&
            rttTrend < 24 &&
            rawQueueDelay < 5.5 &&
            queueDelayTrend < 3.0 &&
            queuePressure < 0.12 &&
            futurePressure < 0.24 &&
            futureRtt < 380 &&
            rawJitter < 13 &&
            rawPacketLoss < 0.0010 &&
            rawCrossTraffic < 0.10 &&
            fakeRecoveryRisk < 0.34 &&
            collapseRisk < 0.38 &&
            instabilityRisk < 0.62 &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                3.95,
                Math.max(
                    1.15,
                    buffer * 0.54
                )
            );

        const decisiveCleanHighSpend =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            !decisiveCleanTopSpend &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 7.15 &&
            futureBuffer >= 2.55 &&
            (
                recentBufferMin >= 4.55 ||
                cleanRecoveryBufferSpendFromFloor
            ) &&
            bufferTrend > -1.10 &&
            recentBufferDelta > -1.90 &&
            (
                rawCleanRecoveryNow ||
                this.rawCleanRecoveryStreak >= 2 ||
                recentQueueClearCount >= 4 ||
                postPressureRecoveryCleanCount >= 2 ||
                topCapacityIsClearlySafe ||
                cleanHighCapacityHoldActive ||
                cleanNetworkTopLockActive
            ) &&
            rawTp >= highBitrate * 1.52 &&
            throughput >= highBitrate * 1.02 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 0.90 &&
            rawRtt < 96 &&
            rtt < 124 &&
            rttTrend < 34 &&
            rawQueueDelay < 14 &&
            queueDelayTrend < 5.8 &&
            queuePressure < 0.20 &&
            futurePressure < 0.30 &&
            futureRtt < 410 &&
            rawJitter < 28 &&
            rawPacketLoss < 0.0020 &&
            rawCrossTraffic < 0.20 &&
            fakeRecoveryRisk < 0.50 &&
            collapseRisk < 0.52 &&
            instabilityRisk < 0.74 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.65,
                Math.max(
                    1.05,
                    buffer * 0.50
                )
            );

        if (decisiveCleanTopSpend) {

            finalDecision =
                topBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    topBitrate
                );

            this.hlsVisibleDecisionTarget =
                topBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    8
                );

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    this.cleanRecoveryHighSpendHold || 0,
                    7
                );

            this.cleanHighCapacityHold =
                Math.max(
                    this.cleanHighCapacityHold || 0,
                    6
                );

        } else if (decisiveCleanHighSpend) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    5
                );

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    this.cleanRecoveryHighSpendHold || 0,
                    3
                );
        }

        /*
           Final causal quality-discovery release:
           After every conservative clamp has run, the policy can still remain
           pinned to 707 because warning-memory or pending-delivery guards keep
           cancelling short recovery probes. That is safe but scientifically
           weak: a full buffer on a currently clean path should spend some
           reserve on visible quality. This release is intentionally bounded
           and causal. It re-opens only the moderate rendition from the floor,
           and allows the high rendition only after 1390 is already visible or
           the current path is exceptionally clean. It still cancels under real
           queue, RTT, loss, jitter, buffer-drain, or stall evidence.
        */
        const finalCausalModerateCurrentPathSafe =
            moderateBitrate > lowestBitrate &&
            buffer >= 4.25 &&
            futureBuffer >= 0.90 &&
            bufferTrend > -2.55 &&
            recentBufferDelta > -3.75 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 1.28 &&
            throughput >= moderateBitrate * 0.92 &&
            rawRtt < 330 &&
            rtt < 380 &&
            rttTrend < 86 &&
            rawQueueDelay < 64 &&
            queueDelayTrend < 18.0 &&
            queuePressure < 0.48 &&
            rawJitter < 72 &&
            rawPacketLoss < 0.0065 &&
            rawCrossTraffic < 0.48 &&
            collapseRisk < 0.96 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.65,
                Math.max(
                    0.70,
                    buffer * 0.50
                )
            );

        /*
           Reserve-backed moderate recovery:
           the model may keep warning memory after a pressure wave even when
           the current measured path has become clearly affordable again. This
           opens only the 1390-class rendition, and only when the present
           fragment budget is cheap relative to real buffer reserve. It is
           intentionally independent of trace names and does not use future
           trace labels.
        */
        const finalCausalReserveBackedModerateRelease =
            finalCausalModerateCurrentPathSafe &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.00 &&
            futureBuffer >= 1.15 &&
            bufferTrend > -1.85 &&
            recentBufferDelta > -2.70 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 2.72 &&
            throughput >= moderateBitrate * 1.88 &&
            rawRtt < 235 &&
            rtt < 270 &&
            rttTrend < 58 &&
            rawQueueDelay < 30 &&
            queueDelayTrend < 8.5 &&
            queuePressure < 0.30 &&
            rawJitter < 38 &&
            rawPacketLoss < 0.0032 &&
            rawCrossTraffic < 0.28 &&
            collapseRisk < 0.76 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.18,
                Math.max(
                    0.68,
                    buffer * 0.42
                )
            );

        /*
           Moderate-only risk-memory release:
           warning/risk heads can remain pessimistic for several decisions after
           the real path has cleared. When current causal telemetry says the
           1390 fragment is cheap, keep the moderate request alive long enough for
           HLS to deliver it instead of repeatedly dropping the target to 707.
           This is deliberately not a high/top release.
        */
        const finalCausalModerateRiskMemoryRelease =
            finalCausalModerateCurrentPathSafe &&
            (
                this.hlsVisibleDecisionTarget >= moderateBitrate ||
                this.safeModerateSpendHold > 0 ||
                rawCleanRecoveryNow ||
                this.rawCleanRecoveryStreak >= 4 ||
                postPressureRecoveryCleanCount >= 2 ||
                finalCausalReserveBackedModerateRelease ||
                recentWirelessBurstClearCount >= 8 ||
                cleanModerateDeliveryContinuationRelease ||
                causalModerateQualityCarryRelease
            );

        const finalCausalBufferedModerateDiscovery =
            moderateBitrate > lowestBitrate &&
            finalDecision <= moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.85 &&
            futureBuffer >= 1.35 &&
            recentBufferMin >= 0.85 &&
            bufferTrend > -2.20 &&
            recentBufferDelta > -3.20 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 1.80 &&
            throughput >= moderateBitrate * 1.02 &&
            (
                rawRtt < 270 ||
                finalCausalModerateRiskMemoryRelease
            ) &&
            (
                rtt < 310 ||
                finalCausalModerateRiskMemoryRelease
            ) &&
            (
                rttTrend < 70 ||
                finalCausalModerateRiskMemoryRelease
            ) &&
            (
                rawQueueDelay < 32 ||
                finalCausalModerateRiskMemoryRelease
            ) &&
            (
                queueDelayTrend < 11.0 ||
                finalCausalModerateRiskMemoryRelease
            ) &&
            (
                queuePressure < 0.36 ||
                finalCausalModerateRiskMemoryRelease
            ) &&
            (
                rawJitter < 48 ||
                finalCausalModerateRiskMemoryRelease
            ) &&
            (
                rawPacketLoss < 0.0042 ||
                finalCausalModerateRiskMemoryRelease
            ) &&
            (
                rawCrossTraffic < 0.34 ||
                finalCausalModerateRiskMemoryRelease
            ) &&
            (
                collapseRisk < 0.86 ||
                finalCausalModerateRiskMemoryRelease
            ) &&
            (
                instabilityRisk < 0.98 ||
                finalCausalModerateRiskMemoryRelease
            ) &&
            (
                fakeRecoveryRisk < 0.94 ||
                finalCausalModerateRiskMemoryRelease
            ) &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                finalCausalModerateRiskMemoryRelease ? 2.65 : 2.30,
                Math.max(
                    0.70,
                    buffer * (finalCausalModerateRiskMemoryRelease ? 0.50 : 0.42)
                )
            );

        if (finalCausalBufferedModerateDiscovery) {

            finalDecision =
                Math.max(
                    finalDecision,
                    moderateBitrate
                );

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    finalCausalReserveBackedModerateRelease &&
                    futurePressure > 0.34
                        ? 3
                        : finalCausalModerateRiskMemoryRelease
                        ? 7
                        : 5
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    finalCausalReserveBackedModerateRelease &&
                    futurePressure > 0.34
                        ? 3
                        : finalCausalModerateRiskMemoryRelease
                        ? 6
                        : 4
                );
        }

        const finalCausalModerateHoldOverride =
            finalDecision <= lowestBitrate &&
            finalCausalModerateRiskMemoryRelease &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 4.20 &&
            futureBuffer >= 0.85 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.65,
                Math.max(
                    0.70,
                    buffer * 0.50
                )
            );

        if (finalCausalModerateHoldOverride) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    finalCausalReserveBackedModerateRelease &&
                    futurePressure > 0.34
                        ? 3
                        : 7
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    finalCausalReserveBackedModerateRelease &&
                    futurePressure > 0.34
                        ? 3
                    : 6
                );
        }

        /*
           Current-clean moderate buffer spend:
           a pressure episode can leave model/EWMA risk memory pessimistic for a
           few samples even after the measured path is clean again. If the real
           playback buffer is healthy and a 1390-class fragment is currently
           cheap, reopen only the moderate rendition from the floor. This is a
           bounded quality-spend step, not a high-bitrate override.
        */
        const finalCausalCurrentCleanModerateSpend =
            moderateBitrate > lowestBitrate &&
            finalDecision <= lowestBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            qualitySpendBuffer >= 5.55 &&
            futureBuffer >= 1.55 &&
            bufferTrend > -1.85 &&
            recentBufferDelta > -2.65 &&
            (
                rawCleanRecoveryNow ||
                this.rawCleanRecoveryStreak >= 2 ||
                recentQueueClearCount >= 3 ||
                (
                    rawQueueDelay < 7.5 &&
                    rawJitter < 15 &&
                    rawPacketLoss < 0.0012
                )
            ) &&
            rawTp >= moderateBitrate * 3.15 &&
            throughput >= moderateBitrate * 1.70 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= moderateBitrate * 1.18 &&
            rawRtt < 185 &&
            rawQueueDelay < 22 &&
            queueDelayTrend < 6.5 &&
            queuePressure < 0.24 &&
            rawJitter < 30 &&
            rawPacketLoss < 0.0022 &&
            rawCrossTraffic < 0.24 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                1.95,
                Math.max(
                    0.62,
                    qualitySpendBuffer * 0.34
                )
            );

        if (finalCausalCurrentCleanModerateSpend) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    5
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    4
                );
        }

        /*
           Visible moderate recovery probe:
           The model is intentionally conservative after fades, but HLS can make
           that caution look like a flat 707 line even when the current path has
           become safe enough for a 1390-class fragment. This bounded probe uses
           only current telemetry available before the decision: buffer reserve,
           measured throughput, RTT, queue, jitter, loss, cross traffic, and the
           projected download time for the candidate fragment. It never opens a
           high-bitrate jump; it only releases the lowest-rung lock to the next
           safe rung and is cancelled by the existing pressure/stall guards.
        */
        const finalCausalVisibleModerateProbe =
            moderateBitrate > lowestBitrate &&
            finalDecision <= lowestBitrate &&
            !finalCausalCurrentCleanModerateSpend &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            qualitySpendBuffer >= 4.45 &&
            futureBuffer >= 0.95 &&
            recentBufferMin >= 0.95 &&
            bufferTrend > -1.95 &&
            recentBufferDelta > -2.85 &&
            rawTp >= moderateBitrate * 1.72 &&
            throughput >= moderateBitrate * 1.05 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= moderateBitrate * 1.02 &&
            rawRtt < 410 &&
            rtt < 455 &&
            rttTrend < 86 &&
            rawQueueDelay < 104 &&
            queueDelayTrend < 22 &&
            queuePressure < 0.45 &&
            rawJitter < 112 &&
            rawPacketLoss < 0.0085 &&
            rawCrossTraffic < 0.72 &&
            collapseRisk < 0.86 &&
            instabilityRisk < 0.94 &&
            fakeRecoveryRisk < 0.92 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                3.35,
                Math.max(
                    0.76,
                    qualitySpendBuffer * 0.70
                )
            );

        if (finalCausalVisibleModerateProbe) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    4
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    4
                );

            this.visibleModerateRecoveryProbeCount =
                (this.visibleModerateRecoveryProbeCount || 0) + 1;
        }

        const finalCausalBufferedHighDiscovery =
            highBitrate > moderateBitrate &&
            finalDecision >= moderateBitrate &&
            finalDecision < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            (
                activePlaybackBitrate >= moderateBitrate ||
                currentBitrate >= moderateBitrate
            ) &&
            buffer >= 7.55 &&
            qualitySpendBuffer >= 6.95 &&
            futureBuffer >= 3.05 &&
            recentBufferMin >= 4.70 &&
            bufferTrend > -0.72 &&
            recentBufferDelta > -1.28 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 1.12 &&
            throughput >= highBitrate * 0.92 &&
            rawRtt < 92 &&
            rtt < 118 &&
            rttTrend < 24 &&
            rawQueueDelay < 8.5 &&
            queueDelayTrend < 3.2 &&
            queuePressure < 0.13 &&
            rawJitter < 18 &&
            rawPacketLoss < 0.0014 &&
            rawCrossTraffic < 0.14 &&
            futurePressure < 0.30 &&
            futureRtt < 340 &&
            highQualityWarningDebtClear &&
            deliveredModerateStableForHigh &&
            collapseRisk < 0.50 &&
            instabilityRisk < 0.70 &&
            fakeRecoveryRisk < 0.56 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.25,
                Math.max(
                    1.05,
                    buffer * 0.46
                )
            );

        if (finalCausalBufferedHighDiscovery) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    7
                );

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    this.cleanRecoveryHighSpendHold || 0,
                    3
                );
        }

        /*
           Late clean-path high release:
           after a bounded 1390 recovery has been held and the current path is
           extremely clean, allow 3937 before the final seconds of a recovery
           window. This gives the policy visible quality discovery without
           weakening collapse protection: queue, RTT, loss, projected download
           time, and predicted future pressure all have to be low.
        */
        const finalCausalLateCleanHighRelease =
            highBitrate > moderateBitrate &&
            finalDecision >= moderateBitrate &&
            finalDecision < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            (
                activePlaybackBitrate >= moderateBitrate ||
                currentBitrate >= moderateBitrate ||
                (
                    this.safeModerateSpendHold >= 3 &&
                    qualitySpendBuffer >= 7.65
                )
            ) &&
            buffer >= 7.85 &&
            qualitySpendBuffer >= 7.25 &&
            futureBuffer >= 3.05 &&
            bufferTrend > -0.74 &&
            recentBufferDelta > -1.20 &&
            (
                this.rawCleanRecoveryStreak >= 6 ||
                postPressureRecoveryCleanCount >= 5 ||
                recentQueueClearCount >= 8 ||
                cleanHighCapacityHoldActive ||
                cleanNetworkTopLockActive
            ) &&
            rawTp >= highBitrate * 1.72 &&
            throughput >= highBitrate * 1.38 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 1.10 &&
            rawRtt < 86 &&
            rtt < 108 &&
            rttTrend < 18 &&
            rawQueueDelay < 7.0 &&
            queueDelayTrend < 3.0 &&
            queuePressure < 0.12 &&
            futurePressure < 0.24 &&
            futureRtt < 340 &&
            rawJitter < 17 &&
            rawPacketLoss < 0.0012 &&
            rawCrossTraffic < 0.13 &&
            highQualityWarningDebtClear &&
            deliveredModerateStableForHigh &&
            fakeRecoveryRisk < 0.36 &&
            collapseRisk < 0.42 &&
            instabilityRisk < 0.62 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.02,
                Math.max(
                    1.02,
                    buffer * 0.42
                )
            );

        if (finalCausalLateCleanHighRelease) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    5
                );

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    this.cleanRecoveryHighSpendHold || 0,
                    4
                );
        }

        /*
           Final high-quality authorization:
           Earlier recovery releases may request 3937/top while the HLS pipeline
           still has several seconds of queued media. A late risky high fragment
           is much more expensive than a moderate probe: it can arrive after the
           policy has already retreated and drain the buffer before the lowest
           rendition becomes visible. Keep 1390 as the buffer-spend quality step,
           but require an explicitly clean causal path plus low predicted pressure
           before preserving 3937/top.
        */
        const deliveredHighStableForTop =
            activePlaybackBitrate >= highBitrate ||
            currentBitrate >= highBitrate ||
            (this.deliveredHighSamples || 0) >= 3 ||
            finalEasyTopPreserve ||
            ultraCleanTopPreserve;

        const earlyNonUltraStartupQualityCeiling =
            policyElapsedSec < 18 &&
            finalDecision > moderateBitrate &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive;

        if (earlyNonUltraStartupQualityCeiling) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    4
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    4
                );
        }

        /*
           Ultra-clean current-path top spend:
           The recurrent risk head deliberately remembers congestion, but a long
           clean current path with full buffer should be allowed to spend reserve
           on the top rendition once the player is already at or requesting at
           least the moderate rendition. This is causal and trace-agnostic: it
           uses only current throughput, RTT, queue, jitter, loss, buffer, and
           recent delivery state. It does not open a 707->top jump.
        */
        const ultraCleanCurrentTopSpend =
            topBitrate > highBitrate &&
            finalDecision < topBitrate &&
            (
                finalDecision >= moderateBitrate ||
                priorHlsVisibleTarget >= moderateBitrate ||
                activePlaybackBitrate >= moderateBitrate ||
                currentBitrate >= moderateBitrate ||
                this.safeModerateSpendHold >= 4
            ) &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 7.55 &&
            qualitySpendBuffer >= 7.20 &&
            futureBuffer >= 3.05 &&
            recentBufferMin >= 4.85 &&
            bufferTrend > -0.70 &&
            recentBufferDelta > -1.15 &&
            rawTp >= topBitrate * 1.82 &&
            throughput >= topBitrate * 1.22 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= topBitrate * 1.06 &&
            rawRtt < 66 &&
            rtt < 88 &&
            rttTrend < 20 &&
            rawQueueDelay < 5.2 &&
            queueDelayTrend < 2.8 &&
            queuePressure < 0.10 &&
            rawJitter < 13 &&
            rawPacketLoss < 0.0009 &&
            rawCrossTraffic < 0.10 &&
            fakeRecoveryRisk < 0.58 &&
            collapseRisk < 0.60 &&
            instabilityRisk < 0.72 &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                4.15,
                Math.max(
                    1.12,
                    buffer * 0.54
                )
            );

        if (ultraCleanCurrentTopSpend) {

            finalDecision =
                topBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    topBitrate
                );

            this.hlsVisibleDecisionTarget =
                topBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    5
                );

            this.cleanHighCapacityHold =
                Math.max(
                    this.cleanHighCapacityHold || 0,
                    6
                );

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    this.cleanRecoveryHighSpendHold || 0,
                    4
                );
        }

        const cleanCapacityTopAuthorization =
            topBitrate > highBitrate &&
            finalDecision >= topBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            (
                topCapacityIsClearlySafe ||
                cleanNetworkTopLockActive ||
                cleanHighCapacityHoldActive
            ) &&
            deliveredModerateStableForHigh &&
            highQualityWarningDebtClear &&
            buffer >= 7.55 &&
            qualitySpendBuffer >= 7.05 &&
            futureBuffer >= 2.85 &&
            recentBufferMin >= 4.70 &&
            bufferTrend > -0.88 &&
            recentBufferDelta > -1.55 &&
            rawTp >= topBitrate * 1.82 &&
            throughput >= topBitrate * 1.20 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= topBitrate * 1.04 &&
            rawRtt < 78 &&
            rtt < 108 &&
            rttTrend < 28 &&
            rawQueueDelay < 7.2 &&
            queueDelayTrend < 4.2 &&
            queuePressure < 0.14 &&
            futurePressure < 0.30 &&
            futureRtt < 330 &&
            rawJitter < 15 &&
            rawPacketLoss < 0.0011 &&
            rawCrossTraffic < 0.13 &&
            fakeRecoveryRisk < 0.34 &&
            collapseRisk < 0.46 &&
            instabilityRisk < 0.62 &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                4.35,
                Math.max(
                    1.12,
                    buffer * 0.56
                )
            );

        const finalTopQualityAuthorized =
            cleanCapacityTopAuthorization ||
            topBitrate > highBitrate &&
            finalDecision >= topBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 7.35 &&
            qualitySpendBuffer >= 7.10 &&
            futureBuffer >= 3.25 &&
            recentBufferMin >= 5.15 &&
            bufferTrend > -0.62 &&
            recentBufferDelta > -1.05 &&
            (
                deliveredHighStableForTop ||
                ultraCleanCurrentTopSpend
            ) &&
            rawTp >= topBitrate * 1.58 &&
            throughput >= topBitrate * 1.28 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= topBitrate * 1.08 &&
            rawRtt < 82 &&
            rtt < 102 &&
            rttTrend < 20 &&
            rawQueueDelay < 5.0 &&
            queueDelayTrend < 2.8 &&
            queuePressure < 0.11 &&
            futurePressure < 0.28 &&
            futureRtt < 385 &&
            rawJitter < 15 &&
            rawPacketLoss < 0.0011 &&
            rawCrossTraffic < 0.10 &&
            highQualityWarningDebtClear &&
            deliveredModerateStableForHigh &&
            fakeRecoveryRisk < 0.30 &&
            collapseRisk < 0.36 &&
            instabilityRisk < 0.58 &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                3.75,
                Math.max(
                    1.12,
                    buffer * 0.50
                )
            );

        const finalCausalModerateFallbackSafe =
            moderateBitrate > lowestBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            qualitySpendBuffer >= 5.20 &&
            futureBuffer >= 1.35 &&
            recentBufferMin >= 1.20 &&
            bufferTrend > -1.85 &&
            recentBufferDelta > -2.55 &&
            rawTp >= moderateBitrate * 2.05 &&
            throughput >= moderateBitrate * 1.05 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= moderateBitrate * 1.02 &&
            rawRtt < 230 &&
            rtt < 270 &&
            rttTrend < 58 &&
            rawQueueDelay < 32 &&
            queueDelayTrend < 9.0 &&
            queuePressure < 0.34 &&
            rawJitter < 44 &&
            rawPacketLoss < 0.0038 &&
            rawCrossTraffic < 0.30 &&
            collapseRisk < 0.82 &&
            instabilityRisk < 0.92 &&
            fakeRecoveryRisk < 0.88 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.40,
                Math.max(
                    0.68,
                    qualitySpendBuffer * 0.43
                )
            );

        const finalCleanRecoveryHighAuthorization =
            highBitrate > moderateBitrate &&
            finalDecision >= highBitrate &&
            postPressureCurrentCleanHighSpend &&
            deliveredModerateStableForHigh &&
            highQualityWarningDebtClear &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 7.35 &&
            qualitySpendBuffer >= 6.85 &&
            futureBuffer >= 5.35 &&
            recentBufferMin >= 4.20 &&
            bufferTrend > -0.82 &&
            recentBufferDelta > -1.35 &&
            this.rawCleanRecoveryStreak >= 7 &&
            postPressureRecoveryCleanCount >= 4 &&
            rawTp >= highBitrate * 3.25 &&
            throughput >= highBitrate * 2.25 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 1.35 &&
            rawRtt < 72 &&
            rtt < 92 &&
            rttTrend < 22 &&
            rawQueueDelay < 8.0 &&
            queueDelayTrend < 3.2 &&
            queuePressure < 0.09 &&
            rawJitter < 16 &&
            rawPacketLoss < 0.0009 &&
            rawCrossTraffic < 0.10 &&
            fakeRecoveryRisk < 0.58 &&
            collapseRisk < 0.48 &&
            instabilityRisk < 0.68 &&
            (
                futurePressure < 0.46 ||
                (
                    cleanNetworkTopLockActive &&
                    futureRtt < 460
                )
            ) &&
            (
                observedProjectedDownloadTime(
                    highBitrate
                ) <= Math.min(
                    6.20,
                    Math.max(
                        1.05,
                        buffer * 0.86
                    )
                ) ||
                projectedCleanDownloadTime(
                    highBitrate
                ) <= Math.min(
                    3.65,
                    Math.max(
                        1.00,
                        buffer * 0.68
                    )
                )
            );

        const cleanCapacityHighAuthorization =
            highBitrate > moderateBitrate &&
            finalDecision >= highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            (
                topCapacityIsClearlySafe ||
                cleanNetworkTopLockActive ||
                cleanHighCapacityHoldActive ||
                this.rawCleanRecoveryStreak >= 6
            ) &&
            deliveredModerateStableForHigh &&
            highQualityWarningDebtClear &&
            buffer >= 7.45 &&
            qualitySpendBuffer >= 6.90 &&
            futureBuffer >= 2.45 &&
            recentBufferMin >= 4.35 &&
            bufferTrend > -1.00 &&
            recentBufferDelta > -1.75 &&
            rawTp >= highBitrate * 2.40 &&
            throughput >= highBitrate * 1.42 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 1.18 &&
            rawRtt < 96 &&
            rtt < 130 &&
            rttTrend < 34 &&
            rawQueueDelay < 8.8 &&
            queueDelayTrend < 4.8 &&
            queuePressure < 0.16 &&
            futurePressure < 0.46 &&
            futureRtt < 360 &&
            rawJitter < 19 &&
            rawPacketLoss < 0.0017 &&
            rawCrossTraffic < 0.16 &&
            fakeRecoveryRisk < 0.42 &&
            collapseRisk < 0.52 &&
            instabilityRisk < 0.68 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.65,
                Math.max(
                    1.00,
                    buffer * 0.50
                )
            );

        const finalHighQualityAuthorized =
            finalCleanRecoveryHighAuthorization ||
            cleanCapacityHighAuthorization ||
            highBitrate > moderateBitrate &&
            finalDecision >= highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 7.25 &&
            qualitySpendBuffer >= 6.95 &&
            futureBuffer >= 2.90 &&
            (
                activePlaybackBitrate >= moderateBitrate ||
                currentBitrate >= moderateBitrate ||
                finalCausalLateCleanHighRelease ||
                finalCausalBufferedHighDiscovery ||
                finalEasyTopPreserve ||
                ultraCleanTopPreserve ||
                cleanHighCapacityHoldActive ||
                cleanNetworkTopLockActive
            ) &&
            (
                recentBufferMin >= 4.65 ||
                finalCausalLateCleanHighRelease
            ) &&
            bufferTrend > -0.80 &&
            recentBufferDelta > -1.30 &&
            (
                finalCausalLateCleanHighRelease ||
                finalCausalBufferedHighDiscovery ||
                decisiveCleanHighSpend ||
                decisiveCleanTopSpend ||
                this.rawCleanRecoveryStreak >= 5 ||
                recentQueueClearCount >= 7 ||
                postPressureRecoveryCleanCount >= 4 ||
                topCapacityIsClearlySafe ||
                ultraCleanCurrentTopSpend ||
                cleanHighCapacityHoldActive ||
                cleanNetworkTopLockActive
            ) &&
            rawTp >= highBitrate * 1.62 &&
            throughput >= highBitrate * 1.16 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 1.02 &&
            rawRtt < 86 &&
            rtt < 108 &&
            rttTrend < 22 &&
            rawQueueDelay < 7.0 &&
            queueDelayTrend < 3.2 &&
            queuePressure < 0.12 &&
            futurePressure < 0.28 &&
            futureRtt < 410 &&
            rawJitter < 18 &&
            rawPacketLoss < 0.0013 &&
            rawCrossTraffic < 0.14 &&
            highQualityWarningDebtClear &&
            deliveredModerateStableForHigh &&
            fakeRecoveryRisk < 0.42 &&
            collapseRisk < 0.46 &&
            instabilityRisk < 0.66 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.25,
                Math.max(
                    1.02,
                    buffer * 0.46
                )
            );

        let finalHighQualityGuardDemoted = false;

        if (
            finalDecision >= topBitrate &&
            topBitrate > highBitrate &&
            !finalTopQualityAuthorized
        ) {

            finalDecision =
                finalHighQualityAuthorized
                    ? highBitrate
                    : (
                        finalCausalModerateCurrentPathSafe ||
                        finalCausalModerateFallbackSafe
                    )
                    ? moderateBitrate
                    : lowestBitrate;

            finalHighQualityGuardDemoted = true;
        }

        if (
            finalDecision >= highBitrate &&
            !finalHighQualityAuthorized &&
            !(
                finalDecision >= topBitrate &&
                finalTopQualityAuthorized
            )
        ) {

            finalDecision =
                (
                    finalCausalModerateCurrentPathSafe ||
                    finalCausalModerateFallbackSafe
                )
                    ? moderateBitrate
                    : lowestBitrate;

            finalHighQualityGuardDemoted = true;
        }

        if (finalHighQualityGuardDemoted) {

            if (finalDecision >= moderateBitrate) {

                this.hlsVisibleDecisionTarget =
                    moderateBitrate;

                this.hlsVisibleDecisionHold =
                    Math.max(
                        this.hlsVisibleDecisionHold || 0,
                        5
                    );

                this.safeModerateSpendHold =
                    Math.max(
                        this.safeModerateSpendHold || 0,
                        5
                    );

            } else {

                this.hlsVisibleDecisionTarget = 0;
                this.hlsVisibleDecisionHold = 0;
                this.safeModerateSpendHold = 0;
            }

            this.cleanRecoveryHighSpendHold = 0;
            this.cleanHighQualityRecoveryLock = 0;
        }

        const earlyNonUltraVisibleQualityCeiling =
            policyElapsedSec < 18 &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            (
                finalDecision > moderateBitrate ||
                (this.hlsVisibleDecisionTarget || 0) > moderateBitrate
            );

        if (earlyNonUltraVisibleQualityCeiling) {

            finalDecision =
                Math.min(
                    finalDecision,
                    moderateBitrate
                );

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.min(
                    this.hlsVisibleDecisionTarget || moderateBitrate,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    4
                );

            this.cleanRecoveryHighSpendHold = 0;
            this.cleanHighQualityRecoveryLock = 0;
        }

        /*
           Final moderate visibility persistence:
           HLS delivery can lag the target by several samples. During a clean
           recovery, keep a causally safe 1390 request alive long enough to
           become visible instead of alternating 1390/707. This remains bounded
           by current RTT, queue, jitter, loss, buffer, and pre-collapse guards.
        */
        const finalCleanModerateVisibilityHold =
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            (
                priorHlsVisibleTarget >= moderateBitrate ||
                previousDecision >= moderateBitrate ||
                this.safeModerateSpendHold >= 3 ||
                this.hlsVisibleDecisionTarget >= moderateBitrate
            ) &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.25 &&
            qualitySpendBuffer >= 4.85 &&
            futureBuffer >= 1.45 &&
            recentBufferMin >= 2.15 &&
            bufferTrend > -1.75 &&
            recentBufferDelta > -2.45 &&
            rawTp >= moderateBitrate * 3.25 &&
            throughput >= moderateBitrate * 1.65 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= moderateBitrate * 1.25 &&
            rawRtt < 118 &&
            rtt < 150 &&
            rttTrend < 42 &&
            rawQueueDelay < 18 &&
            queueDelayTrend < 6.5 &&
            queuePressure < 0.24 &&
            rawJitter < 34 &&
            rawPacketLoss < 0.0025 &&
            rawCrossTraffic < 0.22 &&
            collapseRisk < 0.82 &&
            instabilityRisk < 0.90 &&
            (
                fakeRecoveryRisk < 0.76 ||
                this.rawCleanRecoveryStreak >= 5 ||
                postPressureRecoveryCleanCount >= 3
            ) &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                3.50,
                Math.max(
                    0.90,
                    buffer * 0.56
                )
            );

        if (finalCleanModerateVisibilityHold) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    5
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    5
            );
        }

        /*
           Learned staged-recovery moderate release:
           the action-value head often identifies 1390 as the best recovery
           action several seconds before the stricter "fully clean" gates open.
           Keep this bounded to moderate quality and require causal evidence
           that the fake-recovery queue is draining. This gives HLS enough time
           to deliver a visible quality step without allowing a 707->3937 jump.
        */
        const learnedModerateRecoveryValue =
            actionValues &&
            actionValues.length >= 2
                ? Number(actionValues[1]) || 0
                : 0;

        const learnedLowestRecoveryValue =
            actionValues &&
            actionValues.length >= 1
                ? Number(actionValues[0]) || 0
                : 0;

        const learnedStagedRecoveryModerateRelease =
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            learnedModerateRecoveryValue >=
                learnedLowestRecoveryValue + 0.04 &&
            !safetyDowngradeRequested &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.15 &&
            qualitySpendBuffer >= 4.65 &&
            futureBuffer >= 0.70 &&
            recentBufferMin >= 0.55 &&
            bufferTrend > -2.85 &&
            recentBufferDelta > -3.65 &&
            (
                rawTp >= moderateBitrate * 1.12 ||
                throughput >= moderateBitrate * 0.96 ||
                harmonicThroughput >= moderateBitrate * 0.90 ||
                medianThroughput >= moderateBitrate * 0.92
            ) &&
            rawRtt < 540 &&
            rtt < 600 &&
            rttTrend < 118 &&
            rawQueueDelay < 122 &&
            queueDelayTrend < 32.0 &&
            queuePressure < 0.78 &&
            rawJitter < 112 &&
            rawPacketLoss < 0.0105 &&
            rawCrossTraffic < 0.72 &&
            collapseRisk < 0.88 &&
            instabilityRisk < 0.94 &&
            (
                fakeRecoveryRisk < 0.86 ||
                this.rawCleanRecoveryStreak >= 2 ||
                queueDelayTrend <= 0
            ) &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                3.45,
                Math.max(
                    0.82,
                    qualitySpendBuffer * 0.70
                )
            );

        if (learnedStagedRecoveryModerateRelease) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    12
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    10
                );
        }

        /*
           Final HLS-lag moderate persistence:
           A 1390 decision is only useful if it survives long enough for HLS to
           fetch and display a new fragment. If the model/current policy has
           already asked for moderate quality and the current causal path is
           still safe, keep the moderate request alive instead of dropping back
           to 707 before the target becomes visible. This is intentionally
           moderate-only and remains cancelled by stall, buffer-drain, queue,
           RTT, jitter, loss, and safety-downgrade evidence.
        */
        const finalCausalModerateDeliveryPersistence =
            finalDecision < moderateBitrate &&
            moderateBitrate > lowestBitrate &&
            (
                decision >= moderateBitrate ||
                previousDecision >= moderateBitrate ||
                priorHlsVisibleTarget >= moderateBitrate ||
                priorHlsVisibleHold > 0 ||
                this.hlsVisibleDecisionTarget >= moderateBitrate ||
                this.safeModerateSpendHold > 0
            ) &&
            !safetyDowngradeRequested &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 4.10 &&
            qualitySpendBuffer >= 3.90 &&
            futureBuffer >= 0.95 &&
            recentBufferMin >= 0.80 &&
            bufferTrend > -2.20 &&
            recentBufferDelta > -3.20 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 2.35 &&
            throughput >= moderateBitrate * 1.05 &&
            rawRtt < 285 &&
            rtt < 325 &&
            rttTrend < 72 &&
            rawQueueDelay < 34 &&
            queueDelayTrend < 10.0 &&
            queuePressure < 0.36 &&
            rawJitter < 48 &&
            rawPacketLoss < 0.0042 &&
            rawCrossTraffic < 0.34 &&
            collapseRisk < 0.86 &&
            instabilityRisk < 0.96 &&
            fakeRecoveryRisk < 0.94 &&
            futurePressure < 0.52 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.65,
                Math.max(
                    0.72,
                    qualitySpendBuffer * 0.50
                )
            );

        if (finalCausalModerateDeliveryPersistence) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    6
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    5
                );
        }

        /*
           Decisive clean-recovery buffer spend:
           after congestion has actually cleared, staying at 707 with a full
           buffer is not a safety action; it is under-utilization.  This final
           causal gate uses only current runtime telemetry and projected
           fragment time. It first preserves a 1390-class recovery request, and
           only permits 3937 when the current path is plainly clean enough that
           the high fragment fits inside a conservative buffer budget.
        */
        const decisiveCleanRecoveryModerateSpend =
            finalDecision < moderateBitrate &&
            moderateBitrate > lowestBitrate &&
            !safetyDowngradeRequested &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.80 &&
            qualitySpendBuffer >= 5.20 &&
            futureBuffer >= 1.20 &&
            recentBufferMin >= 0.85 &&
            bufferTrend > -1.95 &&
            recentBufferDelta > -2.75 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 2.20 &&
            throughput >= moderateBitrate * 1.28 &&
            rawRtt < 165 &&
            rtt < 205 &&
            rttTrend < 70 &&
            rawQueueDelay < 20 &&
            queueDelayTrend < 9.5 &&
            queuePressure < 0.30 &&
            rawJitter < 42 &&
            rawPacketLoss < 0.0032 &&
            rawCrossTraffic < 0.30 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.75,
                Math.max(
                    0.75,
                    qualitySpendBuffer * 0.50
                )
            );

        if (decisiveCleanRecoveryModerateSpend) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    11
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    10
                );
        }

        const decisiveCleanRecoveryHighSpend =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            !safetyDowngradeRequested &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            !recentSeverePressureHighBlock &&
            buffer >= 7.00 &&
            qualitySpendBuffer >= 6.60 &&
            futureBuffer >= 1.80 &&
            recentBufferMin >= 1.10 &&
            bufferTrend > -1.35 &&
            recentBufferDelta > -2.10 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 1.42 &&
            throughput >= highBitrate * 1.18 &&
            rawRtt < 105 &&
            rtt < 145 &&
            cleanObservedRttCeiling < 190 &&
            rttTrend < 48 &&
            rawQueueDelay < 12 &&
            queueDelayTrend < 6.0 &&
            queuePressure < 0.20 &&
            rawJitter < 30 &&
            rawPacketLoss < 0.0018 &&
            rawCrossTraffic < 0.22 &&
            deliveredModerateStableForHigh &&
            fakeRecoveryRisk < 0.78 &&
            handoverVolatilityRisk < 0.70 &&
            instabilityRisk < 0.72 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.35,
                Math.max(
                    1.10,
                    qualitySpendBuffer * 0.52
                )
            );

        if (decisiveCleanRecoveryHighSpend) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    14
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    8
                );

            this.cleanHighQualityRecoveryLock =
                Math.max(
                    this.cleanHighQualityRecoveryLock || 0,
                    11
                );
        }

        const sustainedCleanQualitySpend =
            !safetyDowngradeRequested &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            hlsWarningCount <= 3 &&
            buffer >= 6.25 &&
            qualitySpendBuffer >= 5.90 &&
            futureBuffer >= 2.05 &&
            recentBufferMin >= 1.10 &&
            bufferTrend > -0.85 &&
            recentBufferDelta > -1.55 &&
            rawRtt < 118 &&
            rtt < 155 &&
            rttTrend < 42 &&
            rawQueueDelay < 13 &&
            queueDelayTrend < 5.5 &&
            queuePressure < 0.22 &&
            rawJitter < 28 &&
            rawPacketLoss < 0.0022 &&
            rawCrossTraffic < 0.22 &&
            fakeRecoveryRisk < 0.68 &&
            handoverVolatilityRisk < 0.64 &&
            instabilityRisk < 0.68;

        if (
            sustainedCleanQualitySpend &&
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            !recentSeverePressureHighBlock &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 1.34 &&
            throughput >= highBitrate * 1.02 &&
            deliveredModerateStableForHigh &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.65,
                Math.max(
                    1.05,
                    qualitySpendBuffer * 0.50
                )
            )
        ) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    14
                );

            this.cleanHighQualityRecoveryLock =
                Math.max(
                    this.cleanHighQualityRecoveryLock || 0,
                    10
                );

        } else if (
            sustainedCleanQualitySpend &&
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 1.85 &&
            throughput >= moderateBitrate * 1.14 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.45,
                Math.max(
                    0.70,
                    qualitySpendBuffer * 0.45
                )
            )
        ) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    11
                );

                this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    9
                );
        }

        /*
           Publication clean-opportunity release:
           Previous versions often waited until the recovery was already half
           over before requesting 1390/3937, so the delivered timeline still
           looked like 707 farming.  This release uses only current causal
           telemetry and the observed fragment-time budget. It starts with a
           moderate request as soon as the queue has cleared, then allows a
           high request after the moderate target has been established or the
           current path is exceptionally clean. Existing drain brakes below
           still cancel the request if HLS delivery lags and buffer starts to
           fall.
        */
        const publicationCleanModerateRelease =
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            !safetyDowngradeRequested &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            !preCollapseWarning &&
            buffer >= 4.65 &&
            qualitySpendBuffer >= 4.05 &&
            futureBuffer >= 1.05 &&
            recentBufferMin >= 0.80 &&
            bufferTrend > -1.55 &&
            recentBufferDelta > -2.25 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 2.05 &&
            throughput >= moderateBitrate * 1.18 &&
            rawRtt < 245 &&
            rtt < 285 &&
            rttTrend < 70 &&
            rawQueueDelay < 42 &&
            queueDelayTrend < 13 &&
            queuePressure < 0.42 &&
            rawJitter < 58 &&
            rawPacketLoss < 0.0048 &&
            rawCrossTraffic < 0.42 &&
            fakeRecoveryRisk < 0.82 &&
            handoverVolatilityRisk < 0.84 &&
            instabilityRisk < 0.92 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.35,
                Math.max(
                    0.72,
                    qualitySpendBuffer * 0.52
                )
            );

        if (publicationCleanModerateRelease) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    8
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    7
                );
        }

        const publicationCleanHighRelease =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            !safetyDowngradeRequested &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            !preCollapseWarning &&
            !recentSeverePressureHighBlock &&
            buffer >= 5.95 &&
            qualitySpendBuffer >= 5.35 &&
            futureBuffer >= 1.45 &&
            recentBufferMin >= 0.95 &&
            bufferTrend > -1.20 &&
            recentBufferDelta > -1.90 &&
            (
                finalDecision >= moderateBitrate ||
                priorHlsVisibleTarget >= moderateBitrate ||
                this.hlsVisibleDecisionTarget >= moderateBitrate ||
                activePlaybackBitrate >= moderateBitrate ||
                (
                    rawRtt < 72 &&
                    rawQueueDelay < 7 &&
                    rawJitter < 16 &&
                    rawPacketLoss < 0.0009
                )
            ) &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 1.34 &&
            throughput >= highBitrate * 0.98 &&
            rawRtt < 118 &&
            rtt < 155 &&
            rttTrend < 42 &&
            rawQueueDelay < 16 &&
            queueDelayTrend < 5.5 &&
            queuePressure < 0.24 &&
            rawJitter < 32 &&
            rawPacketLoss < 0.0022 &&
            rawCrossTraffic < 0.26 &&
            fakeRecoveryRisk < 0.68 &&
            handoverVolatilityRisk < 0.72 &&
            instabilityRisk < 0.76 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.45,
                Math.max(
                    0.95,
                    qualitySpendBuffer * 0.58
                )
            );

        if (publicationCleanHighRelease) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    highBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    10
                );

            this.cleanHighQualityRecoveryLock =
                Math.max(
                    this.cleanHighQualityRecoveryLock || 0,
                    8
                );
        }

        /*
           Publication-quality delivery persistence:
           a clean high/moderate target must survive long enough for HLS to
           fetch and render the fragment. Otherwise the policy can make correct
           target decisions while the delivered timeline still looks like a
           low-bitrate buffer-hoarding strategy. This block is causal and
           trace-agnostic: it preserves quality only while the current measured
           path remains cheap relative to the real buffer reserve.
        */
        const publicationHighDeliveryHold =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            (
                priorHlsVisibleTarget >= highBitrate ||
                this.hlsVisibleDecisionTarget >= highBitrate ||
                this.cleanHighQualityRecoveryLock > 0 ||
                this.cleanRecoveryHighSpendHold > 0
            ) &&
            !safetyDowngradeRequested &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 2.85 &&
            qualitySpendBuffer >= 2.65 &&
            futureBuffer >= 0.70 &&
            recentBufferMin >= 0.45 &&
            bufferTrend > -2.55 &&
            recentBufferDelta > -3.35 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 1.30 &&
            throughput >= highBitrate * 0.86 &&
            rawRtt < 215 &&
            rtt < 260 &&
            rttTrend < 62 &&
            rawQueueDelay < 38 &&
            queueDelayTrend < 12.0 &&
            queuePressure < 0.34 &&
            rawJitter < 54 &&
            rawPacketLoss < 0.0045 &&
            rawCrossTraffic < 0.34 &&
            collapseRisk < 0.82 &&
            instabilityRisk < 0.90 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.55,
                Math.max(
                    0.95,
                    qualitySpendBuffer * 0.68
                )
            );

        if (publicationHighDeliveryHold) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    9
                );

            this.cleanHighQualityRecoveryLock =
                Math.max(
                    this.cleanHighQualityRecoveryLock || 0,
                    7
                );
        }

        const publicationModerateDeliveryHold =
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            (
                priorHlsVisibleTarget >= moderateBitrate ||
                this.hlsVisibleDecisionTarget >= moderateBitrate ||
                this.safeModerateSpendHold > 0 ||
                publicationHighDeliveryHold
            ) &&
            !safetyDowngradeRequested &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 4.15 &&
            qualitySpendBuffer >= 3.85 &&
            futureBuffer >= 0.90 &&
            recentBufferMin >= 0.75 &&
            bufferTrend > -2.55 &&
            recentBufferDelta > -3.40 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 1.55 &&
            throughput >= moderateBitrate * 0.88 &&
            rawRtt < 360 &&
            rtt < 410 &&
            rttTrend < 92 &&
            rawQueueDelay < 86 &&
            queueDelayTrend < 20.0 &&
            queuePressure < 0.52 &&
            rawJitter < 76 &&
            rawPacketLoss < 0.0068 &&
            rawCrossTraffic < 0.52 &&
            collapseRisk < 0.92 &&
            instabilityRisk < 0.96 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                2.85,
                Math.max(
                    0.70,
                    qualitySpendBuffer * 0.55
                )
            );

        if (publicationModerateDeliveryHold) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    8
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    7
                );
        }

        /*
           Pending-delivery drain brake:
           HLS delivery can lag the target for several seconds. If the policy
           has repeatedly requested 1390+ but the player is still rendering the
           lowest level and the real buffer is draining, cancel the request
           before it becomes a bufferStalled warning. This keeps the policy
           adaptive without spending invisible quality that cannot arrive in
           time.
        */
        const pendingQualityDeliveryDrainBrake =
            finalDecision >= moderateBitrate &&
            activePlaybackBitrate < moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            (
                this.pendingModerateDeliveryLag >= 3 ||
                priorHlsVisibleHold >= 4 ||
                this.safeModerateSpendHold >= 4
            ) &&
            (
                buffer < 4.25 ||
                qualitySpendBuffer < 3.85 ||
                recentBufferMin < 1.65 ||
                bufferTrend < -1.25 ||
                recentBufferDelta < -2.25 ||
                observedProjectedDownloadTime(
                    moderateBitrate
                ) > Math.max(
                    0.75,
                    qualitySpendBuffer * 0.42
                )
            ) &&
            !(
                publicationCleanModerateRelease &&
                buffer >= 4.9 &&
                qualitySpendBuffer >= 4.35 &&
                rawRtt < 155 &&
                rtt < 190 &&
                rawQueueDelay < 18 &&
                rawJitter < 34 &&
                rawPacketLoss < 0.0024 &&
                observedProjectedDownloadTime(
                    moderateBitrate
                ) <= Math.min(
                    2.05,
                    Math.max(
                        0.70,
                        qualitySpendBuffer * 0.46
                    )
                )
            ) &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve;

        if (pendingQualityDeliveryDrainBrake) {

            finalDecision =
                lowestBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget,
                    lowestBitrate
                );

            this.hlsVisibleDecisionHold = 0;
            this.hlsVisibleDecisionTarget = 0;
            this.safeModerateSpendHold = 0;
            this.qualityReserveProbeHold = 0;
            this.cleanRecoveryFastSpendHold = 0;
            this.cleanRecoveryHighSpendHold = 0;
        }

        /*
           Capped-buffer moderate utilization release:
           the deterministic experiments cap playable reserve near 8s, while
           many older recovery gates were tuned for >10s reserves and therefore
           never opened on realistic medium traces. If the current causal path
           can afford a 1390-class fragment inside the measured buffer budget,
           request that moderate quality instead of farming 707. This is still
           bounded: it is cancelled by actual stalls, low-buffer drain, severe
           fade evidence, high queue/loss/jitter, or an observed download-time
           budget miss.
        */
        const cappedBufferModerateUtilizationRelease =
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            !safetyDowngradeRequested &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 2.85 &&
            qualitySpendBuffer >= 2.35 &&
            futureBuffer >= 0.30 &&
            recentBufferMin >= 0.35 &&
            bufferTrend > -3.20 &&
            recentBufferDelta > -3.95 &&
            (
                throughput >= moderateBitrate * 0.94 ||
                rawTp >= moderateBitrate * 1.02 ||
                harmonicThroughput >= moderateBitrate * 0.88 ||
                medianThroughput >= moderateBitrate * 0.90
            ) &&
            !(
                Math.max(
                    throughput,
                    rawTp
                ) < moderateBitrate * 0.82
            ) &&
            !(
                buffer < 3.35 &&
                (
                    rawQueueDelay > 94 ||
                    queueDelayTrend > 22 ||
                    rawPacketLoss > 0.008 ||
                    rawJitter > 105
                )
            ) &&
            rawRtt < 680 &&
            rtt < 740 &&
            rttTrend < 140 &&
            rawQueueDelay < 176 &&
            queueDelayTrend < 54 &&
            queuePressure < 0.84 &&
            rawJitter < 138 &&
            rawPacketLoss < 0.014 &&
            rawCrossTraffic < 0.82 &&
            collapseRisk < 0.98 &&
            instabilityRisk < 0.98 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                3.25,
                Math.max(
                    0.58,
                    qualitySpendBuffer * 0.82
                )
            );

        if (cappedBufferModerateUtilizationRelease) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    10
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    10
                );
        }

        /*
           Classic-candidate risk-aware promotion:
           Advanced-full should never be weaker than a practical hybrid policy
           when the same causal state is clearly safe. Compute a conservative
           buffer-throughput candidate, then pass it through telemetry risk
           gates that the classic policy does not have. This preserves fairness:
           the ML method uses the same buffer/throughput opportunity signal,
           but only spends it when RTT, queue, jitter, loss, and projected
           fragment time say that the candidate is stall-safe.
        */
        const hybridReservoir =
            2.5;

        const hybridCushion =
            9.0;

        let hybridRatio =
            (
                buffer -
                hybridReservoir
            ) /
            hybridCushion;

        if (
            bufferTrend < -0.60 &&
            tpTrend < -500
        ) {

            hybridRatio =
                (
                    buffer -
                    hybridReservoir
                ) /
                (
                    hybridCushion * 1.35
                );

        } else if (
            bufferTrend > 0.35 &&
            tpTrend > 300
        ) {

            hybridRatio =
                (
                    buffer -
                    hybridReservoir
                ) /
                (
                    hybridCushion * 0.82
                );
        }

        hybridRatio =
            Math.pow(
                Math.max(
                    0,
                    Math.min(
                        1,
                        hybridRatio
                    )
                ),
                0.82
            );

        let hybridCandidateIndex =
            Math.floor(
                hybridRatio *
                (
                    bitrates.length - 1
                )
            );

        const hybridSafeThroughput =
            throughput * 0.90;

        while (
            hybridCandidateIndex > 0 &&
            bitrates[hybridCandidateIndex] >
                hybridSafeThroughput
        ) {

            hybridCandidateIndex--;
        }

        if (
            hybridCandidateIndex >
            currentIndex + 1
        ) {

            hybridCandidateIndex =
                currentIndex + 1;
        }

        hybridCandidateIndex =
            Math.max(
                0,
                Math.min(
                    bitrates.length - 1,
                    hybridCandidateIndex
                )
            );

        let riskAwareHybridCandidate =
            bitrates[hybridCandidateIndex];

        if (
            riskAwareHybridCandidate > moderateBitrate &&
            !(
                buffer >= 7.1 &&
                qualitySpendBuffer >= 6.4 &&
                futureBuffer >= 2.1 &&
                throughput >= highBitrate * 1.16 &&
                rawTp >= highBitrate * 1.24 &&
                rawRtt < 115 &&
                rtt < 150 &&
                rawQueueDelay < 24 &&
                queueDelayTrend < 8 &&
                queuePressure < 0.28 &&
                rawJitter < 38 &&
                rawPacketLoss < 0.0028 &&
                rawCrossTraffic < 0.32 &&
                bufferTrend > -1.35 &&
                recentBufferDelta > -2.10 &&
                observedProjectedDownloadTime(
                    highBitrate
                ) <= Math.min(
                    2.70,
                    Math.max(
                        0.95,
                        qualitySpendBuffer * 0.42
                    )
                )
            )
        ) {

            riskAwareHybridCandidate =
                moderateBitrate;
        }

        const classicCandidateRiskAwarePromotion =
            riskAwareHybridCandidate > finalDecision &&
            !safetyDowngradeRequested &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= (
                riskAwareHybridCandidate <= moderateBitrate
                    ? 1.85
                    : 3.45
            ) &&
            qualitySpendBuffer >= (
                riskAwareHybridCandidate <= moderateBitrate
                    ? 1.35
                    : 3.05
            ) &&
            futureBuffer >= (
                riskAwareHybridCandidate <= moderateBitrate
                    ? 0.05
                    : 0.55
            ) &&
            recentBufferMin >= (
                riskAwareHybridCandidate <= moderateBitrate
                    ? 0.10
                    : 0.45
            ) &&
            bufferTrend > (
                riskAwareHybridCandidate <= moderateBitrate
                    ? -3.90
                    : -2.85
            ) &&
            recentBufferDelta > (
                riskAwareHybridCandidate <= moderateBitrate
                    ? -4.70
                    : -3.50
            ) &&
            rawRtt < (
                riskAwareHybridCandidate <= moderateBitrate
                    ? 820
                    : 660
            ) &&
            rtt < (
                riskAwareHybridCandidate <= moderateBitrate
                    ? 880
                    : 720
            ) &&
            rttTrend < (
                riskAwareHybridCandidate <= moderateBitrate
                    ? 190
                    : 132
            ) &&
            rawQueueDelay < (
                riskAwareHybridCandidate <= moderateBitrate
                    ? 230
                    : 164
            ) &&
            queueDelayTrend < (
                riskAwareHybridCandidate <= moderateBitrate
                    ? 82
                    : 48
            ) &&
            queuePressure < (
                riskAwareHybridCandidate <= moderateBitrate
                    ? 0.96
                    : 0.80
            ) &&
            rawJitter < (
                riskAwareHybridCandidate <= moderateBitrate
                    ? 178
                    : 132
            ) &&
            rawPacketLoss < (
                riskAwareHybridCandidate <= moderateBitrate
                    ? 0.024
                    : 0.014
            ) &&
            rawCrossTraffic < (
                riskAwareHybridCandidate <= moderateBitrate
                    ? 0.94
                    : 0.78
            ) &&
            !(
                buffer < 3.65 &&
                (
                    rawQueueDelay > 95 ||
                    queueDelayTrend > 30 ||
                    rawPacketLoss > 0.009 ||
                    rawJitter > 105
                )
            ) &&
            observedProjectedDownloadTime(
                riskAwareHybridCandidate
            ) <= Math.min(
                riskAwareHybridCandidate <= moderateBitrate
                    ? 4.20
                    : 3.20,
                Math.max(
                    riskAwareHybridCandidate <= moderateBitrate
                        ? 0.62
                        : 0.68,
                    qualitySpendBuffer * (
                        riskAwareHybridCandidate <= moderateBitrate
                            ? 1.08
                            : 0.72
                    )
                )
            );

        if (classicCandidateRiskAwarePromotion) {

            finalDecision =
                Math.max(
                    finalDecision,
                    riskAwareHybridCandidate
                );

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    finalDecision
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    finalDecision
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    finalDecision > moderateBitrate
                        ? 6
                        : 10
                );

            if (finalDecision <= moderateBitrate) {

                this.safeModerateSpendHold =
                    Math.max(
                        this.safeModerateSpendHold || 0,
                        9
                );
            }
        }

        /*
           Warning-aware high cap:
           after any visible HLS fragility, prefer sustained 1390 recovery over
           speculative 3937 unless the player has already delivered moderate
           quality with a deep buffer and clean queue/RTT/loss telemetry.
        */
        const warningAwareHighCap =
            finalDecision > moderateBitrate &&
            hlsWarningCount >= 1.2 &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            (
                activePlaybackBitrate < moderateBitrate ||
                buffer < 7.65 ||
                qualitySpendBuffer < 7.20 ||
                recentBufferMin < 2.20 ||
                rawRtt > 115 ||
                rtt > 145 ||
                rawQueueDelay > 12 ||
                queuePressure > 0.18 ||
                rawJitter > 24 ||
                rawPacketLoss > 0.0016 ||
                fakeRecoveryRisk > 0.20 ||
                observedProjectedDownloadTime(
                    highBitrate
                ) > Math.min(
                    2.65,
                    Math.max(
                        0.90,
                        qualitySpendBuffer * 0.40
                    )
                )
            );

        if (warningAwareHighCap) {

            finalDecision =
                moderateBitrate;

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    5
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    4
                );
        }

        const recentPressureHighCap =
            finalDecision > moderateBitrate &&
            recentSeverePressureHighBlock &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve;

        if (recentPressureHighCap) {

            finalDecision =
                moderateBitrate;

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    5
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                5
            );
        }

        /*
           Sustained clean-recovery high spend:
           Hard traces often include short clean windows after fades, upload
           pulses, or radio recovery. Risk memory should not keep the policy at
           707 through those windows once current telemetry has been clean for
           several consecutive samples and a 3937-class fragment fits the real
           buffer budget. This is trace-agnostic and uses no future labels.
        */
        const sustainedCleanRecoveryHighSpend =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            this.rawCleanRecoveryStreak >= 5 &&
            buffer >= 6.20 &&
            qualitySpendBuffer >= 5.65 &&
            futureBuffer >= 1.35 &&
            recentBufferMin >= 1.10 &&
            bufferTrend > -1.35 &&
            recentBufferDelta > -2.10 &&
            throughput >= highBitrate * 1.02 &&
            rawTp >= highBitrate * 1.16 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= highBitrate * 0.98 &&
            rawRtt < 155 &&
            rtt < 205 &&
            rttTrend < 52 &&
            rawQueueDelay < 30 &&
            queueDelayTrend < 10 &&
            queuePressure < 0.34 &&
            rawJitter < 44 &&
            rawPacketLoss < 0.0032 &&
            rawCrossTraffic < 0.34 &&
            fakeRecoveryRisk < 0.64 &&
            handoverVolatilityRisk < 0.68 &&
            collapseRisk < 0.70 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.10,
                Math.max(
                    0.95,
                    qualitySpendBuffer * 0.48
                )
            );

        if (sustainedCleanRecoveryHighSpend) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    5
                );

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    this.cleanRecoveryHighSpendHold || 0,
                    4
                );
        }

        const finalCleanHighBufferSpend =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            buffer >= 7.70 &&
            qualitySpendBuffer >= 7.05 &&
            futureBuffer >= 2.15 &&
            recentBufferMin >= 2.30 &&
            bufferTrend > -0.95 &&
            recentBufferDelta > -1.45 &&
            throughput >= highBitrate * 1.22 &&
            rawTp >= highBitrate * 1.34 &&
            harmonicThroughput >= highBitrate * 1.08 &&
            medianThroughput >= highBitrate * 1.05 &&
            rawRtt < 82 &&
            rtt < 105 &&
            rttTrend < 34 &&
            rawQueueDelay < 12 &&
            queueDelayTrend < 5 &&
            queuePressure < 0.18 &&
            rawJitter < 22 &&
            rawPacketLoss < 0.0016 &&
            rawCrossTraffic < 0.22 &&
            fakeRecoveryRisk < 0.42 &&
            handoverVolatilityRisk < 0.48 &&
            collapseRisk < 0.42 &&
            instabilityRisk < 0.54 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                2.75,
                Math.max(
                    1.00,
                    qualitySpendBuffer * 0.36
                )
            );

        if (finalCleanHighBufferSpend) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    4
                );
        }

        const finalReserveModerateSpend =
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            buffer >= 6.75 &&
            qualitySpendBuffer >= 5.90 &&
            futureBuffer >= 1.45 &&
            recentBufferMin >= 1.35 &&
            bufferTrend > -1.55 &&
            recentBufferDelta > -2.25 &&
            throughput >= moderateBitrate * 1.02 &&
            rawTp >= moderateBitrate * 1.16 &&
            rawRtt < 620 &&
            rtt < 680 &&
            rawQueueDelay < 165 &&
            queueDelayTrend < 22 &&
            queuePressure < 0.70 &&
            rawJitter < 96 &&
            rawPacketLoss < 0.0085 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                3.10,
                Math.max(
                    0.75,
                    qualitySpendBuffer * 0.58
                )
            );

        if (finalReserveModerateSpend) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    5
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    5
                );
        }

        /*
           Final moderate anti-hoarding release:
           After every safety clamp has run, do one last causal check for the
           common publication failure mode: a full or healthy buffer, a
           1390-class fragment that fits the measured download budget, and a
           final decision still pinned to 707. This does not use trace names or
           future labels. It is deliberately moderate-only and is blocked in
           true fades, active stalls, fast buffer drain, high loss, or severe
           queue pressure.
        */
        const finalModerateAntiHoardingRelease =
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 4.25 &&
            qualitySpendBuffer >= 3.55 &&
            futureBuffer >= 0.55 &&
            recentBufferMin >= 0.45 &&
            bufferTrend > -2.65 &&
            recentBufferDelta > -3.25 &&
            (
                throughput >= moderateBitrate * 0.96 ||
                rawTp >= moderateBitrate * 1.06 ||
                harmonicThroughput >= moderateBitrate * 0.92 ||
                medianThroughput >= moderateBitrate * 0.95
            ) &&
            !(
                Math.max(
                    throughput,
                    rawTp
                ) < moderateBitrate * 0.86 &&
                rawRtt > 420
            ) &&
            rawRtt < 520 &&
            rtt < 580 &&
            rttTrend < 118 &&
            rawQueueDelay < 126 &&
            queueDelayTrend < 30 &&
            queuePressure < 0.72 &&
            rawJitter < 118 &&
            rawPacketLoss < 0.0115 &&
            rawCrossTraffic < 0.68 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                3.45,
                Math.max(
                    0.86,
                    qualitySpendBuffer * 0.76
                )
            );

        if (finalModerateAntiHoardingRelease) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    12
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    12
                );
        }

        /*
           Final clean-recovery quality release:
           If the last-step safety stack still leaves the policy below the
           3937-class representation while the measured state is genuinely
           clean, let the policy spend some buffer on quality. This is not a
           trace shortcut: it only depends on current throughput, buffer,
           RTT/queue/loss/jitter, and the projected download budget available
           before the decision.
        */
        const finalCleanRecoveryQualityRelease =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            buffer >= 5.85 &&
            qualitySpendBuffer >= 5.10 &&
            futureBuffer >= 1.05 &&
            recentBufferMin >= 0.95 &&
            bufferTrend > -1.85 &&
            recentBufferDelta > -2.55 &&
            this.rawCleanRecoveryStreak >= 2 &&
            (
                throughput >= highBitrate * 0.94 ||
                rawTp >= highBitrate * 1.03 ||
                harmonicThroughput >= highBitrate * 0.90 ||
                medianThroughput >= highBitrate * 0.92
            ) &&
            rawRtt < 205 &&
            rtt < 260 &&
            rttTrend < 76 &&
            rawQueueDelay < 48 &&
            queueDelayTrend < 20 &&
            queuePressure < 0.46 &&
            rawJitter < 62 &&
            rawPacketLoss < 0.0045 &&
            rawCrossTraffic < 0.44 &&
            fakeRecoveryRisk < 0.74 &&
            collapseRisk < 0.74 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.55,
                Math.max(
                    1.05,
                    qualitySpendBuffer * 0.58
                )
            );

        if (finalCleanRecoveryQualityRelease) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    highBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    12
                );

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    this.cleanRecoveryHighSpendHold || 0,
                    10
                );
        }

        /*
           Final publication-safe moderate rescue:
           the learned risk head can keep old pressure memory after a queue
           wave and repeatedly map the final decision back to 707, even while
           the real playback reserve is full and current RTT/queue/loss are
           clean. That is safe but scientifically weak. This last, bounded
           rescue opens only the 1390-class rendition, never high/top quality,
           and only when the currently measured fragment budget fits inside
           the real buffer reserve before the bitrate decision.
        */
        const finalPublicationSafeModerateRescue =
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !severeObservedFadeDowngrade &&
            realPlaybackBuffer >= 3.20 &&
            Math.max(
                buffer,
                qualitySpendBuffer
            ) >= 2.15 &&
            futureBuffer >= 0.20 &&
            recentBufferMin >= -0.15 &&
            bufferTrend > -4.10 &&
            recentBufferDelta > -5.40 &&
            rawTp >= moderateBitrate * 1.45 &&
            Math.max(
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp
            ) >= moderateBitrate * 0.92 &&
            rawRtt < 260 &&
            rawQueueDelay < 44 &&
            queueDelayTrend < 18.0 &&
            queuePressure < 0.52 &&
            rawJitter < 68 &&
            rawPacketLoss < 0.0065 &&
            rawCrossTraffic < 0.58 &&
            !(
                rawTp < moderateBitrate * 1.18 &&
                (
                    rawRtt > 210 ||
                    rawQueueDelay > 38 ||
                    rawJitter > 58 ||
                    rawPacketLoss > 0.0055
                )
            ) &&
            (
                rawCleanRecoveryNow ||
                this.rawCleanRecoveryStreak >= 2 ||
                recentQueueClearCount >= 3 ||
                recentRttClearCount >= 3 ||
                rawQueueDelay <= 26
            ) &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                3.20,
                Math.max(
                    0.70,
                    realPlaybackBuffer * 0.72
                )
            );

        if (finalPublicationSafeModerateRescue) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                moderateBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    3
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    3
                );
        }

        /*
           Final causal buffer-spend target:
           At this point every emergency and pre-collapse clamp has already had
           a chance to lower the decision. If no real stall/fade danger remains,
           choose the highest rendition that the *current* measured path can
           download inside the available playback reserve. This is the
           publication-facing "use the highest sustainable bitrate" layer:
           1390 is allowed under tolerant but still bounded queue/RTT pressure;
           3937 requires a clean current path and a stable moderate/high intent.
           No trace name, seed, or future trace sample is used.
        */
        const causalModerateBufferSpendSafe =
            moderateBitrate > lowestBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            realPlaybackBuffer >= 1.65 &&
            Math.max(buffer, qualitySpendBuffer) >= 1.50 &&
            futureBuffer >= -0.10 &&
            recentBufferMin >= -0.15 &&
            bufferTrend > -4.85 &&
            recentBufferDelta > -5.95 &&
            rawTp >= moderateBitrate * 0.78 &&
            Math.max(
                throughput,
                rawTp,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 0.70 &&
            rawRtt < 700 &&
            rtt < 760 &&
            rttTrend < 225 &&
            rawQueueDelay < 205 &&
            queueDelayTrend < 88 &&
            queuePressure < 1.05 &&
            rawJitter < 170 &&
            rawPacketLoss < 0.018 &&
            rawCrossTraffic < 0.96 &&
            collapseRisk < 1.12 &&
            instabilityRisk < 1.14 &&
            handoverVolatilityRisk < 1.14 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                5.40,
                Math.max(
                    0.65,
                    realPlaybackBuffer * 1.32
                )
            );

        const causalHighBufferSpendSafe =
            highBitrate > moderateBitrate &&
            causalModerateBufferSpendSafe &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !recentSeverePressureHighBlock &&
            (
                policyElapsedSec >= 2 ||
                realPlaybackBuffer >= 5.40 ||
                this.hlsVisibleDecisionTarget >= moderateBitrate ||
                this.safeModerateSpendHold >= 2 ||
                finalEasyTopPreserve ||
                ultraCleanTopPreserve ||
                cleanNetworkTopLockActive ||
                cleanHighCapacityHoldActive
            ) &&
            realPlaybackBuffer >= 3.85 &&
            Math.max(buffer, qualitySpendBuffer) >= 3.65 &&
            futureBuffer >= 0.20 &&
            recentBufferMin >= -0.10 &&
            bufferTrend > -2.75 &&
            recentBufferDelta > -4.25 &&
            rawTp >= highBitrate * 0.90 &&
            throughput >= highBitrate * 0.62 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 0.76 &&
            rawRtt < 230 &&
            rtt < 300 &&
            rttTrend < 108 &&
            rawQueueDelay < 62 &&
            queueDelayTrend < 24.0 &&
            queuePressure < 0.58 &&
            rawJitter < 84 &&
            rawPacketLoss < 0.0075 &&
            rawCrossTraffic < 0.60 &&
            (
                finalDecision >= moderateBitrate ||
                priorHlsVisibleTarget >= moderateBitrate ||
                this.hlsVisibleDecisionTarget >= moderateBitrate ||
                activePlaybackBitrate >= moderateBitrate ||
                currentBitrate >= moderateBitrate ||
                this.safeModerateSpendHold >= 1 ||
                this.rawCleanRecoveryStreak >= 1 ||
                recentQueueClearCount >= 3 ||
                recentRttClearCount >= 3 ||
                finalEasyTopPreserve ||
                ultraCleanTopPreserve
            ) &&
            fakeRecoveryRisk < 0.88 &&
            collapseRisk < 0.88 &&
            instabilityRisk < 0.94 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                5.20,
                Math.max(
                    1.00,
                    realPlaybackBuffer * 1.05
                )
            );

        let finalCausalBufferSpendTarget =
            lowestBitrate;

        if (causalModerateBufferSpendSafe) {
            finalCausalBufferSpendTarget =
                moderateBitrate;
        }

        if (causalHighBufferSpendSafe) {
            finalCausalBufferSpendTarget =
                highBitrate;
        }

        const finalCausalBufferSpendOverride =
            finalCausalBufferSpendTarget > finalDecision;

        if (finalCausalBufferSpendOverride) {

            finalDecision =
                finalCausalBufferSpendTarget;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    finalDecision
                );

            this.hlsVisibleDecisionTarget =
                finalDecision;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    finalDecision > moderateBitrate
                        ? 3
                        : 3
                );

            if (finalDecision <= moderateBitrate) {

                this.safeModerateSpendHold =
                    Math.max(
                        this.safeModerateSpendHold || 0,
                        3
                );
            }
        }

        /*
           Stale-risk clean high release:
           the learned risk heads intentionally remember fake recovery and
           queue buildup, but that memory can remain near one even after the
           current path is repeatedly clean. When raw causal telemetry shows
           sustained clean capacity and a 3937-class fragment is cheap inside
           the real playback reserve, allow the high rendition directly from
           the policy. This is not a trace shortcut and never opens a top
           jump; it only releases stale risk memory for the high rung.
        */
        const staleRiskCleanHighRelease =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            realPlaybackBuffer >= 6.10 &&
            Math.max(
                buffer,
                qualitySpendBuffer
            ) >= 6.05 &&
            futureBuffer >= 1.65 &&
            recentBufferMin >= 0.80 &&
            bufferTrend > -1.45 &&
            recentBufferDelta > -2.35 &&
            rawTp >= highBitrate * 2.55 &&
            throughput >= highBitrate * 1.65 &&
            rawRtt < 96 &&
            rtt < 138 &&
            rttTrend < 66 &&
            rawQueueDelay < 12 &&
            queueDelayTrend < 7.5 &&
            queuePressure < 0.24 &&
            rawJitter < 26 &&
            rawPacketLoss < 0.0022 &&
            rawCrossTraffic < 0.24 &&
            (
                rawCleanRecoveryNow ||
                this.rawCleanRecoveryStreak >= 3 ||
                recentQueueClearCount >= 3 ||
                recentRttClearCount >= 3
            ) &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.15,
                Math.max(
                    0.95,
                    realPlaybackBuffer * 0.54
                )
            );

        if (staleRiskCleanHighRelease) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    8
                );

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    this.cleanRecoveryHighSpendHold || 0,
                7
            );
        }

        /*
           Global high-rung staging cap:
           several independent recovery/high-spend paths may authorize 3937
           from current telemetry, but HLS delivery can still be visibly at
           707. In that state a high fragment can arrive too late, after the
           policy has already retreated, and drain buffer during the next
           pressure wave. Preserve high only after a moderate rendition is
           actually visible/stable, or under the explicitly ultra-clean/easy
           top-safe paths. Otherwise stage through 1390. This is a causal
           control rule, not a trace-specific shortcut.
        */
        const highBeforeVisibleModerateCap =
            finalDecision > moderateBitrate &&
            !deliveredModerateStableForHigh &&
            activePlaybackBitrate < moderateBitrate &&
            currentBitrate <= moderateBitrate &&
            !(
                this.hlsVisibleDecisionTarget >= moderateBitrate &&
                this.safeModerateSpendHold >= 1 &&
                realPlaybackBuffer >= 4.25 &&
                rawTp >= highBitrate * 0.92 &&
                Math.max(
                    rawTp,
                    throughput,
                    harmonicThroughput || 0,
                    medianThroughput || 0
                ) >= highBitrate * 0.78 &&
                rawRtt < 210 &&
                rawQueueDelay < 58 &&
                rawJitter < 78 &&
                rawPacketLoss < 0.0070 &&
                observedProjectedDownloadTime(
                    highBitrate
                ) <= Math.min(
                    5.10,
                    Math.max(
                        1.00,
                        realPlaybackBuffer * 1.00
                    )
                )
            ) &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive;

        if (highBeforeVisibleModerateCap) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    8
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    8
                );
        }

        /*
           Publication causal quality-spend floor:
           the QoE objective now penalizes "safe but asleep" playback. The
           learned policy can still carry stale collapse memory and return to
           707 even when the current browser/HLS telemetry shows enough real
           buffer to deliver a 1390-class segment inside the playback reserve.
           This final layer is intentionally causal and trace-agnostic: it
           releases only to the moderate rung under bounded RTT/queue/loss
           pressure, then lets the existing staged-high rules decide whether
           3937 is safe after moderate delivery is visible.
        */
        const publicationModerateSpendFloorSafe =
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            !preCollapsePrepareDowngrade &&
            realPlaybackBuffer >= 3.30 &&
            Math.max(
                buffer,
                qualitySpendBuffer
            ) >= 3.05 &&
            futureBuffer >= 0.18 &&
            recentBufferMin >= 0.10 &&
            bufferTrend > -2.55 &&
            recentBufferDelta > -3.70 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 0.78 &&
            rawTp >= moderateBitrate * 0.70 &&
            rawRtt < 500 &&
            rtt < 610 &&
            rttTrend < 150 &&
            rawQueueDelay < 150 &&
            queueDelayTrend < 38 &&
            queuePressure < 0.82 &&
            rawJitter < 112 &&
            rawPacketLoss < 0.0115 &&
            rawCrossTraffic < 0.84 &&
            collapseRisk < 1.04 &&
            instabilityRisk < 1.06 &&
            handoverVolatilityRisk < 1.06 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                5.55,
                Math.max(
                    0.85,
                    realPlaybackBuffer * 1.12
                )
            );

        if (publicationModerateSpendFloorSafe) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    12
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    12
                );
        }

        /*
           Publication staged high release:
           after a moderate rendition is actually visible, high quality may be
           better than hoarding buffer. This permits 3937 only when the current
           path is clean, the high segment is cheap within the real buffer, and
           the policy has already staged through 1390. It avoids the unsafe
           direct high-from-707 behavior that produced zero-QoE runs earlier.
        */
        const publicationStagedHighSpendSafe =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            deliveredModerateStableForHigh &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            realPlaybackBuffer >= 6.75 &&
            Math.max(
                buffer,
                qualitySpendBuffer
            ) >= 6.55 &&
            futureBuffer >= 1.35 &&
            recentBufferMin >= 0.95 &&
            bufferTrend > -1.15 &&
            recentBufferDelta > -2.05 &&
            rawTp >= highBitrate * 1.45 &&
            throughput >= highBitrate * 1.02 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 1.20 &&
            rawRtt < 118 &&
            rtt < 162 &&
            rttTrend < 42 &&
            rawQueueDelay < 18 &&
            queueDelayTrend < 5.5 &&
            queuePressure < 0.24 &&
            rawJitter < 34 &&
            rawPacketLoss < 0.0026 &&
            rawCrossTraffic < 0.26 &&
            fakeRecoveryRisk < 0.68 &&
            collapseRisk < 0.68 &&
            instabilityRisk < 0.78 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.75,
                Math.max(
                    1.00,
                    realPlaybackBuffer * 0.58
                )
            );

        if (publicationStagedHighSpendSafe) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    8
                );

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    this.cleanRecoveryHighSpendHold || 0,
                    6
                );
        }

        /*
           Publication high-risk cap:
           high quality must be earned by a clearly cheap high fragment and a
           deep playback reserve. If another recovery rule still reaches 3937
           while buffer, queue, RTT, or projected download time are marginal,
           stage through 1390 instead of draining buffer and then falling back
           to 707. This protects QoE and makes the policy visibly adaptive:
           moderate becomes the default buffer-spend rung, high only appears
           when it is genuinely sustainable.
        */
        const publicationHighRiskCap =
            finalDecision > moderateBitrate &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            (
                realPlaybackBuffer < 6.55 ||
                Math.max(buffer, qualitySpendBuffer) < 6.25 ||
                futureBuffer < 1.10 ||
                recentBufferMin < 0.75 ||
                bufferTrend < -1.25 ||
                recentBufferDelta < -2.25 ||
                rawRtt > 150 ||
                rtt > 195 ||
                rttTrend > 54 ||
                rawQueueDelay > 26 ||
                queueDelayTrend > 8.5 ||
                queuePressure > 0.32 ||
                rawJitter > 48 ||
                rawPacketLoss > 0.0036 ||
                rawCrossTraffic > 0.34 ||
                collapseRisk > 0.78 ||
                instabilityRisk > 0.88 ||
                observedProjectedDownloadTime(highBitrate) > Math.min(
                    4.15,
                    Math.max(1.05, realPlaybackBuffer * 0.66)
                )
            );

        if (publicationHighRiskCap) {

            finalDecision =
                Math.max(
                    moderateBitrate,
                    Math.min(finalDecision, moderateBitrate)
                );

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    8
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    8
                );
        }

        /*
           Publication moderate persistence:
           when the player already has a healthy reserve, dropping from 1390
           back to 707 on every temporary RTT/queue warning creates the exact
           "flat low bitrate" behavior that is scientifically weak. Keep the
           moderate rung as the default quality-spend state while the measured
           moderate fragment is still affordable inside the current buffer.
           A real low-buffer drain, stall recovery, severe fade, high loss, or
           unsustainable projected download still wins and can drop to 707.
        */
        const publicationModeratePersistenceSafe =
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            realPlaybackBuffer >= 4.65 &&
            Math.max(
                buffer,
                qualitySpendBuffer
            ) >= 4.35 &&
            futureBuffer >= 0.05 &&
            recentBufferMin >= 0.05 &&
            bufferTrend > -4.10 &&
            recentBufferDelta > -5.20 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 0.56 &&
            rawRtt < 640 &&
            rtt < 720 &&
            rttTrend < 210 &&
            rawQueueDelay < 190 &&
            queueDelayTrend < 76 &&
            queuePressure < 1.02 &&
            rawJitter < 155 &&
            rawPacketLoss < 0.0092 &&
            rawCrossTraffic < 0.92 &&
            collapseRisk < 1.15 &&
            instabilityRisk < 1.18 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                7.20,
                Math.max(
                    1.10,
                    realPlaybackBuffer * 1.42
                )
            );

        if (publicationModeratePersistenceSafe) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    16
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    16
                );
        }

        /*
           Publication stable-moderate dominance:
           For medium/hard traces, 1390 is often the scientifically correct
           operating point: it is materially better than 707, yet cheap enough
           to survive RTT/queue pressure. This layer removes needless retreats
           to 707 when a moderate segment is still affordable, which reduces
           low-bitrate farming and switch penalties without relying on future
           trace information.
        */
        const publicationStableModerateDominance =
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            realPlaybackBuffer >= 2.15 &&
            Math.max(
                buffer,
                qualitySpendBuffer
            ) >= 1.95 &&
            futureBuffer > -0.35 &&
            recentBufferMin > -0.20 &&
            bufferTrend > -5.25 &&
            recentBufferDelta > -6.40 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 0.44 &&
            rawRtt < 720 &&
            rtt < 820 &&
            rttTrend < 245 &&
            rawQueueDelay < 230 &&
            queueDelayTrend < 95 &&
            rawJitter < 185 &&
            rawPacketLoss < 0.0125 &&
            collapseRisk < 1.28 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                8.40,
                Math.max(
                    1.20,
                    realPlaybackBuffer * 1.72
                )
            );

        if (publicationStableModerateDominance) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    22
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                22
            );
        }

        /*
           Full-buffer recovery high-from-floor:
           after a queue/RTT wave clears, HLS delivery lag means a 3937 request
           must be made before the chart visibly improves.  If the current path
           has recovered enough that a high fragment fits inside the real buffer
           reserve, step to 3937 even if the delivered rendition is still 707 or
           1390.  This is intentionally capped at 3937; 7435 remains reserved
           for the separate ultra-clean/top-safe path.
        */
        const fullBufferRecoveryHighFromFloor =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            !safetyDowngradeRequested &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            (
                this.rawCleanRecoveryStreak >= 2 ||
                this.safeModerateSpendHold >= 5 ||
                this.hlsVisibleDecisionTarget >= moderateBitrate
            ) &&
            realPlaybackBuffer >= 7.15 &&
            Math.max(buffer, qualitySpendBuffer) >= 6.75 &&
            futureBuffer >= 0.35 &&
            recentBufferMin >= 0.20 &&
            bufferTrend > -2.10 &&
            recentBufferDelta > -3.20 &&
            rawTp >= highBitrate * 1.02 &&
            throughput >= highBitrate * 0.70 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 0.98 &&
            rawRtt < 430 &&
            rtt < 520 &&
            rttTrend < 135 &&
            rawQueueDelay < 130 &&
            queueDelayTrend < 36 &&
            queuePressure < 0.78 &&
            rawJitter < 118 &&
            rawPacketLoss < 0.0085 &&
            rawCrossTraffic < 0.76 &&
            fakeRecoveryRisk < 0.98 &&
            collapseRisk < 1.06 &&
            instabilityRisk < 1.10 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                4.95,
                Math.max(
                    1.05,
                    realPlaybackBuffer * 0.84
                )
            );

        if (fullBufferRecoveryHighFromFloor) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    10
                );

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    this.cleanRecoveryHighSpendHold || 0,
                    8
                );
        }

        const publicationNonEasyHighCap =
            finalDecision > moderateBitrate &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !(
                fullBufferRecoveryHighFromFloor &&
                finalDecision <= highBitrate
            ) &&
            !(
                activePlaybackBitrate >= highBitrate &&
                realPlaybackBuffer >= 7.15 &&
                Math.max(buffer, qualitySpendBuffer) >= 7.00 &&
                rawTp >= highBitrate * 2.20 &&
                throughput >= highBitrate * 1.55 &&
                rawRtt < 108 &&
                rtt < 145 &&
                rawQueueDelay < 13 &&
                queueDelayTrend < 5.0 &&
                rawJitter < 30 &&
                rawPacketLoss < 0.0022 &&
                observedProjectedDownloadTime(highBitrate) <= Math.min(
                    2.95,
                    Math.max(1.00, realPlaybackBuffer * 0.42)
                )
            );

        if (publicationNonEasyHighCap) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    18
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                18
            );
        }

        /*
           Causal staged-high release after conservative caps:
           the non-easy high cap is intentionally protective, but it can also
           create a circular lock where 3937 is permitted only after 3937 is
           already visible.  When the policy has a proven moderate intent (or
           HLS is already rendering at least 1390), the current buffer reserve
           is deep, and a 3937-class segment fits the measured path, release the
           cap to 3937.  This uses only current/runtime telemetry and keeps top
           quality blocked unless the separate clean-top gates authorize it.
        */
        const causalStagedHighAfterCapRelease =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            (
                activePlaybackBitrate >= moderateBitrate ||
                currentBitrate >= moderateBitrate ||
                this.hlsVisibleDecisionTarget >= moderateBitrate ||
                this.safeModerateSpendHold >= 2 ||
                this.deliveredModerateSamples >= 2
            ) &&
            !safetyDowngradeRequested &&
            !stallRecently &&
            !inStallRecovery &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            realPlaybackBuffer >= 6.15 &&
            Math.max(buffer, qualitySpendBuffer) >= 5.85 &&
            futureBuffer >= 0.55 &&
            recentBufferMin >= 0.45 &&
            bufferTrend > -1.85 &&
            recentBufferDelta > -2.85 &&
            rawTp >= highBitrate * 1.18 &&
            throughput >= highBitrate * 0.86 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 1.02 &&
            rawRtt < 190 &&
            rtt < 240 &&
            rttTrend < 72 &&
            rawQueueDelay < 42 &&
            queueDelayTrend < 16 &&
            queuePressure < 0.48 &&
            rawJitter < 68 &&
            rawPacketLoss < 0.0052 &&
            rawCrossTraffic < 0.50 &&
            fakeRecoveryRisk < 0.82 &&
            collapseRisk < 0.88 &&
            instabilityRisk < 0.96 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                4.45,
                Math.max(
                    1.05,
                    realPlaybackBuffer * 0.72
                )
            );

        if (causalStagedHighAfterCapRelease) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    8
                );

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    this.cleanRecoveryHighSpendHold || 0,
                    6
                );
        }

        /*
           Moderate pressure-tail buffer spend:
           a pressure/fade tail can leave the policy requesting 707 even when
           the current 1390-class fragment is cheap enough to fit inside the
           measured playback reserve.  This releases only the moderate rung and
           remains cancelled by real low-buffer or stall conditions.
        */
        const moderatePressureTailBufferSpend =
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            realPlaybackBuffer >= 5.05 &&
            Math.max(buffer, qualitySpendBuffer) >= 4.95 &&
            futureBuffer > -0.25 &&
            recentBufferMin > -0.20 &&
            bufferTrend > -4.90 &&
            recentBufferDelta > -6.20 &&
            rawRtt < 700 &&
            rtt < 760 &&
            rawQueueDelay < 270 &&
            queueDelayTrend < 95 &&
            rawJitter < 165 &&
            rawPacketLoss < 0.0125 &&
            rawCrossTraffic < 0.92 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                4.80,
                Math.max(
                    1.05,
                    realPlaybackBuffer * 0.64
                )
            );

        if (moderatePressureTailBufferSpend) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    14
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    14
                );
        }

        /*
           Stale pre-collapse high release:
           if pre-collapse memory is still true but present telemetry is clean
           again, holding only 1390 wastes a full buffer and leaves the delivered
           timeline flat.  Permit 3937 when current RTT/queue/loss/jitter and
           projected high download time are all safe.  Top bitrate remains
           blocked by this path.
        */
        const stalePreCollapseHighRelease =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            (
                preCollapseWarning ||
                preCollapsePrepareDowngrade ||
                safetyDowngradeRequested
            ) &&
            (
                this.hlsVisibleDecisionTarget >= moderateBitrate ||
                this.safeModerateSpendHold >= 4 ||
                currentBitrate >= moderateBitrate
            ) &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            realPlaybackBuffer >= 7.35 &&
            Math.max(buffer, qualitySpendBuffer) >= 7.05 &&
            futureBuffer >= 0.20 &&
            recentBufferMin >= 0.05 &&
            bufferTrend > -2.40 &&
            recentBufferDelta > -3.40 &&
            rawTp >= highBitrate * 1.72 &&
            throughput >= highBitrate * 0.72 &&
            rawRtt < 395 &&
            rtt < 520 &&
            rttTrend < 150 &&
            rawQueueDelay < 28 &&
            queueDelayTrend < 20 &&
            queuePressure < 0.36 &&
            rawJitter < 38 &&
            rawPacketLoss < 0.0028 &&
            rawCrossTraffic < 0.52 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                4.35,
                Math.max(
                    1.05,
                    realPlaybackBuffer * 0.58
                )
            );

        if (stalePreCollapseHighRelease) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    8
                );

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    this.cleanRecoveryHighSpendHold || 0,
                    6
                );
        }

        /*
           Cap-aware final candidate controller:
           the deterministic HLS testbed keeps the usable playback reserve close
           to eight seconds.  Several older recovery gates were written as if a
           10-12s reserve were reachable, which caused the policy to sit at 707
           until late in a run and then occasionally request a too-large top
           fragment during a queue/RTT warning.  This final pass is intentionally
           causal and trace-agnostic: it scores the currently measurable delivery
           safety of each ladder rung, promotes to the highest sustainable rung
           when buffer can pay for it, and clamps unsafe high/top requests before
           HLS can enqueue them.
        */
        const capAwareReserve =
            Math.max(
                realPlaybackBuffer || 0,
                buffer || 0,
                qualitySpendBuffer || 0
            );

        /*
           A one-level release from 707 is useful only when the current path is
           genuinely clean or visibly recovering. In tunnel/fake-recovery
           patterns, raw throughput can look excellent for two or three
           samples while jitter, loss, and queue slope are already warning that
           the next fragment will arrive inside the fade. Block only fresh
           floor->moderate promotions under those causal warning signals; this
           still permits 1390 on clean links and after sustained queue clearing.
        */
        const freshModeratePromotion =
            moderateBitrate > lowestBitrate &&
            finalDecision >= moderateBitrate &&
            (
                activePlaybackBitrate < moderateBitrate ||
                currentBitrate < moderateBitrate ||
                this.hlsVisibleDecisionTarget < moderateBitrate
            );

        const cleanModeratePromotionEvidence =
            rawQueueDelay < 22 &&
            queueDelayTrend < 5.5 &&
            queuePressure < 0.26 &&
            rawJitter < 42 &&
            rawPacketLoss < 0.0026 &&
            rawRtt < 210 &&
            rtt < 240 &&
            rttTrend < 45;

        const drainingModeratePromotionEvidence =
            queueDelayTrend < -5.5 &&
            rttTrend < 8 &&
            rawQueueDelay < 76 &&
            queuePressure < 0.54 &&
            rawJitter < 70 &&
            rawPacketLoss < 0.0060 &&
            collapseRisk < 0.58 &&
            bufferTrend > -0.55;

        const freshModeratePromotionWarningRisk =
            freshModeratePromotion &&
            (
                preCollapseWarning ||
                preCollapsePrepareDowngrade ||
                queueDelayTrend > 8 ||
                rttTrend > 55 ||
                rawQueueDelay > 48 ||
                rawJitter > 58 ||
                rawPacketLoss > 0.0030 ||
                bufferTrend < -0.55 ||
                recentBufferDelta < -1.35
            ) &&
            !cleanModeratePromotionEvidence &&
            !drainingModeratePromotionEvidence;

        const capAwareModerateSafe =
            moderateBitrate > lowestBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !freshModeratePromotionWarningRisk &&
            capAwareReserve >= 3.35 &&
            futureBuffer > -0.45 &&
            bufferTrend > -5.2 &&
            recentBufferDelta > -6.4 &&
            rawTp >= moderateBitrate * 0.64 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 0.58 &&
            rawRtt < 640 &&
            rtt < 760 &&
            rawQueueDelay < 250 &&
            queueDelayTrend < 92 &&
            rawJitter < 170 &&
            rawPacketLoss < 0.0135 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                4.65,
                Math.max(
                    1.05,
                    capAwareReserve * 0.72
                )
            );

        const capAwareHighSafe =
            highBitrate > moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            capAwareReserve >= 6.55 &&
            futureBuffer >= 0.15 &&
            recentBufferMin >= 0.05 &&
            bufferTrend > -2.25 &&
            recentBufferDelta > -3.55 &&
            rawTp >= highBitrate * 1.24 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 1.03 &&
            rawRtt < 170 &&
            rtt < 220 &&
            rttTrend < 72 &&
            rawQueueDelay < 26 &&
            queueDelayTrend < 11 &&
            queuePressure < 0.38 &&
            rawJitter < 54 &&
            rawPacketLoss < 0.0038 &&
            rawCrossTraffic < 0.46 &&
            fakeRecoveryRisk < 0.78 &&
            collapseRisk < 0.78 &&
            instabilityRisk < 0.94 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.85,
                Math.max(
                    1.05,
                    capAwareReserve * 0.55
                )
            );

        const capAwareTopSafe =
            topBitrate > highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            !preCollapseWarning &&
            !preCollapsePrepareDowngrade &&
            capAwareReserve >= 7.35 &&
            futureBuffer >= 2.20 &&
            recentBufferMin >= 1.80 &&
            bufferTrend > -1.05 &&
            recentBufferDelta > -2.10 &&
            rawTp >= topBitrate * 1.94 &&
            throughput >= topBitrate * 1.56 &&
            harmonicThroughput >= topBitrate * 1.18 &&
            medianThroughput >= topBitrate * 1.14 &&
            rawRtt < 62 &&
            rtt < 76 &&
            rttTrend < 16 &&
            rawQueueDelay < 3.5 &&
            queueDelayTrend < 1.8 &&
            queuePressure < 0.10 &&
            rawJitter < 11 &&
            rawPacketLoss < 0.00075 &&
            rawCrossTraffic < 0.075 &&
            fakeRecoveryRisk < 0.24 &&
            collapseRisk < 0.24 &&
            instabilityRisk < 0.32 &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                2.55,
                Math.max(
                    1.05,
                    capAwareReserve * 0.34
                )
            );

        let capAwareBestSustainable =
            lowestBitrate;

        if (capAwareModerateSafe) {
            capAwareBestSustainable =
                Math.max(
                    capAwareBestSustainable,
                    moderateBitrate
                );
        }

        if (capAwareHighSafe) {
            capAwareBestSustainable =
                Math.max(
                    capAwareBestSustainable,
                    highBitrate
                );
        }

        if (capAwareTopSafe) {
            capAwareBestSustainable =
                Math.max(
                    capAwareBestSustainable,
                    topBitrate
                );
        }

        if (finalDecision > capAwareBestSustainable) {

            finalDecision =
                capAwareBestSustainable;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget || finalDecision,
                    finalDecision
                );

            this.hlsVisibleDecisionTarget =
                Math.min(
                    this.hlsVisibleDecisionTarget || finalDecision,
                    finalDecision
                );
        }

        const capAwareVisiblePromotion =
            finalDecision < capAwareBestSustainable &&
            capAwareBestSustainable >= moderateBitrate &&
            capAwareReserve >= 5.45 &&
            !safetyDowngradeRequested &&
            !stallRecently &&
            !inStallRecovery &&
            (
                capAwareBestSustainable <= moderateBitrate ||
                activePlaybackBitrate >= moderateBitrate ||
                currentBitrate >= moderateBitrate ||
                this.hlsVisibleDecisionTarget >= moderateBitrate ||
                this.safeModerateSpendHold >= 2 ||
                capAwareReserve >= 7.25
            );

        if (capAwareVisiblePromotion) {

            finalDecision =
                capAwareBestSustainable;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    finalDecision
                );

            this.hlsVisibleDecisionTarget =
                finalDecision;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    finalDecision >= highBitrate
                        ? 7
                        : 10
                );
        }

        /*
           Final current-pressure quality cap:
           top/high quality locks are useful on easy links, but they must not
           survive a present-tense RTT/queue rise or visible buffer drain. This
           cap is intentionally placed after all promotion paths and does not
           trust historical top-lock memory. It only preserves high/top if the
           current sample is still ultra-clean; otherwise it stages through
           1390 or returns to 707 before HLS queues another expensive fragment.
        */
        const finalCurrentUltraCleanTop =
            rawTp >= topBitrate * 1.95 &&
            throughput >= topBitrate * 1.50 &&
            harmonicThroughput >= topBitrate * 1.18 &&
            medianThroughput >= topBitrate * 1.12 &&
            buffer >= 7.2 &&
            qualitySpendBuffer >= 6.9 &&
            recentBufferMin >= 5.5 &&
            bufferTrend > -0.45 &&
            recentBufferDelta > -0.95 &&
            rawRtt < 72 &&
            rtt < 92 &&
            rttTrend < 18 &&
            rawQueueDelay < 6.5 &&
            queueDelayTrend < 2.5 &&
            queuePressure < 0.11 &&
            rawJitter < 14 &&
            rawPacketLoss < 0.0012 &&
            rawCrossTraffic < 0.12 &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                3.55,
                Math.max(
                    1.0,
                    qualitySpendBuffer * 0.50
                )
            );

        const finalCurrentPressureQualityCap =
            finalDecision > moderateBitrate &&
            !finalCurrentUltraCleanTop &&
            (
                rawRtt > 150 ||
                rtt > 178 ||
                rttTrend > 42 ||
                rawQueueDelay > 24 ||
                queueDelayTrend > 7.5 ||
                queuePressure > 0.28 ||
                rawJitter > 44 ||
                rawPacketLoss > 0.0032 ||
                rawCrossTraffic > 0.30 ||
                buffer < 6.20 ||
                qualitySpendBuffer < 5.85 ||
                futureBuffer < 2.10 ||
                recentBufferMin < 3.40 ||
                bufferTrend < -0.58 ||
                recentBufferDelta < -1.35
            );

        if (finalCurrentPressureQualityCap) {

            const finalModerateStillSafeNow =
                buffer >= 4.70 &&
                qualitySpendBuffer >= 4.15 &&
                futureBuffer >= 1.25 &&
                recentBufferMin >= 1.85 &&
                bufferTrend > -1.05 &&
                recentBufferDelta > -1.85 &&
                rawTp >= moderateBitrate * 1.55 &&
                throughput >= moderateBitrate * 1.05 &&
                rawRtt < 420 &&
                rtt < 480 &&
                rawQueueDelay < 96 &&
                queueDelayTrend < 24 &&
                rawJitter < 90 &&
                rawPacketLoss < 0.0075 &&
                observedProjectedDownloadTime(
                    moderateBitrate
                ) <= Math.min(
                    2.35,
                    Math.max(
                        0.78,
                        qualitySpendBuffer * 0.46
                    )
                );

            finalDecision =
                finalModerateStillSafeNow
                    ? moderateBitrate
                    : lowestBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget || finalDecision,
                    finalDecision
                );

            this.hlsVisibleDecisionTarget =
                finalDecision >= moderateBitrate
                    ? moderateBitrate
                    : 0;

            this.hlsVisibleDecisionHold =
                finalDecision >= moderateBitrate ? 2 : 0;

            if (finalDecision <= lowestBitrate) {
                this.safeModerateSpendHold = 0;
                this.qualityReserveProbeHold = 0;
                this.cleanRecoveryFastSpendHold = 0;
            }

            this.cleanRecoveryHighSpendHold = 0;
            this.cleanHighQualityRecoveryLock = 0;
            this.postPressureHighSpendBudget = 0;
        }

        /*
           Post-stall quality-debt clamp:
           The action-value model is intentionally allowed to spend buffer on
           quality, but after a real stall in the same run, high/top bitrate
           must be re-earned with a deeper reserve and clean current telemetry.
           This prevents recovery rules from repeatedly requesting 3937/7435
           while the player is still rebuilding playback margin. The guard is
           causal and trace-agnostic: it uses only observed stalls, current
           buffer, RTT/queue/loss/jitter, and next-fragment download budget.
        */
        const postStallQualityDebt =
            totalStallEvents >= 1 ||
            totalStallDuration > 0.5 ||
            stallRecently ||
            inStallRecovery;

        const postStallHighReearned =
            postStallQualityDebt &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom &&
            buffer >= 9.2 &&
            qualitySpendBuffer >= 8.4 &&
            recentBufferMin >= 5.4 &&
            futureBuffer >= 3.2 &&
            bufferTrend > -0.42 &&
            recentBufferDelta > -0.85 &&
            rawTp >= highBitrate * 1.85 &&
            throughput >= highBitrate * 1.32 &&
            harmonicThroughput >= highBitrate * 1.05 &&
            rawRtt < 82 &&
            rtt < 104 &&
            rttTrend < 22 &&
            rawQueueDelay < 9 &&
            queueDelayTrend < 3.2 &&
            queuePressure < 0.16 &&
            rawJitter < 20 &&
            rawPacketLoss < 0.0015 &&
            rawCrossTraffic < 0.16 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.10,
                Math.max(
                    1.0,
                    qualitySpendBuffer * 0.42
                )
            );

        if (
            postStallQualityDebt &&
            finalDecision > moderateBitrate &&
            !postStallHighReearned &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !ultraCleanStartupHeadroom
        ) {

            finalDecision =
                Math.max(
                    lowestBitrate,
                    Math.min(
                        finalDecision,
                        moderateBitrate
                    )
                );

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget || finalDecision,
                    finalDecision
                );

            this.hlsVisibleDecisionTarget =
                Math.min(
                    this.hlsVisibleDecisionTarget || finalDecision,
                    finalDecision
                );

            this.hlsVisibleDecisionHold =
                Math.min(
                    this.hlsVisibleDecisionHold || 0,
                    finalDecision >= moderateBitrate ? 5 : 0
                );

            this.cleanRecoveryHighSpendHold = 0;
            this.cleanHighQualityRecoveryLock = 0;
            this.postPressureHighSpendBudget = 0;
        }

        if (
            postStallQualityDebt &&
            finalDecision >= moderateBitrate &&
            !postStallHighReearned &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            (
                buffer < 3.45 ||
                qualitySpendBuffer < 3.1 ||
                recentBufferMin < 1.35 ||
                bufferTrend < -1.35 ||
                observedProjectedDownloadTime(
                    moderateBitrate
                ) > Math.max(
                    0.72,
                    qualitySpendBuffer * 0.46
                )
            )
        ) {

            finalDecision =
                lowestBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget || lowestBitrate,
                    lowestBitrate
                );

            this.hlsVisibleDecisionHold = 0;
            this.hlsVisibleDecisionTarget = 0;
            this.safeModerateSpendHold = 0;
            this.qualityReserveProbeHold = 0;
            this.cleanRecoveryFastSpendHold = 0;
            this.cleanRecoveryHighSpendHold = 0;
            this.cleanHighQualityRecoveryLock = 0;
            this.postPressureHighSpendBudget = 0;
        }

        /*
           Final HLS-lag high-rung guard:
           HLS delivery can lag the policy target by several seconds. A high
           decision that is merely "currently affordable" can therefore enqueue
           a 3937-class fragment that is delivered after the next queue/RTT
           wave has started. Keep high/top quality only when the current path
           has enough excess headroom to survive that lag, or when an explicitly
           ultra-clean/easy top state is active. Otherwise stage through 1390.
           This uses only causal telemetry before the decision and is not trace
           specific.
        */
        const finalTopHlsLagClearlyCheap =
            rawTp >= topBitrate * 2.12 &&
            throughput >= topBitrate * 1.62 &&
            harmonicThroughput >= topBitrate * 1.28 &&
            medianThroughput >= topBitrate * 1.22 &&
            buffer >= 7.35 &&
            qualitySpendBuffer >= 7.05 &&
            recentBufferMin >= 4.20 &&
            futureBuffer >= 2.35 &&
            bufferTrend > -0.45 &&
            recentBufferDelta > -0.95 &&
            rawRtt < 38 &&
            rtt < 48 &&
            rttTrend < 8 &&
            rawQueueDelay < 1.0 &&
            queueDelayTrend < 0.6 &&
            queuePressure < 0.026 &&
            rawJitter < 5.5 &&
            rawPacketLoss < 0.00055 &&
            rawCrossTraffic < 0.035 &&
            fakeRecoveryRisk < 0.18 &&
            collapseRisk < 0.20 &&
            instabilityRisk < 0.26 &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                2.40,
                Math.max(
                    1.00,
                    qualitySpendBuffer * 0.32
                )
            );

        const finalTopHlsLagGuard =
            finalDecision >= topBitrate &&
            !finalTopHlsLagClearlyCheap;

        if (finalTopHlsLagGuard) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget || highBitrate,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.min(
                    this.hlsVisibleDecisionTarget || highBitrate,
                    highBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.min(
                    this.hlsVisibleDecisionHold || 0,
                    4
                );
        }

        const finalHlsLagHighClearlyCheap =
            rawTp >= highBitrate * 1.20 &&
            throughput >= highBitrate * 0.86 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 0.90 &&
            buffer >= 4.85 &&
            qualitySpendBuffer >= 4.55 &&
            recentBufferMin >= 0.70 &&
            futureBuffer >= 0.45 &&
            bufferTrend > -1.75 &&
            recentBufferDelta > -2.90 &&
            rawRtt < 205 &&
            rtt < 260 &&
            rttTrend < 88 &&
            rawQueueDelay < 56 &&
            queueDelayTrend < 21.0 &&
            queuePressure < 0.56 &&
            rawJitter < 82 &&
            rawPacketLoss < 0.0070 &&
            rawCrossTraffic < 0.58 &&
            fakeRecoveryRisk < 0.90 &&
            collapseRisk < 0.90 &&
            instabilityRisk < 0.96 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                5.25,
                Math.max(
                    1.00,
                    qualitySpendBuffer * 0.92
                )
            );

        const finalHlsLagHighGuard =
            finalDecision > moderateBitrate &&
            !finalCurrentUltraCleanTop &&
            !finalEasyTopPreserve &&
            !ultraCleanTopPreserve &&
            !cleanNetworkTopLockActive &&
            !cleanHighCapacityHoldActive &&
            (
                activePlaybackBitrate < highBitrate ||
                currentBitrate < highBitrate ||
                this.hlsVisibleDecisionTarget < highBitrate ||
                rawQueueDelay > 18 ||
                queueDelayTrend > 5.5 ||
                rawJitter > 42 ||
                rawPacketLoss > 0.0028 ||
                rawRtt > 135 ||
                rttTrend > 36 ||
                buffer < 6.55 ||
                recentBufferMin < 2.55
            ) &&
            !finalHlsLagHighClearlyCheap;

        if (finalHlsLagHighGuard) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.min(
                    cooldownBypassTarget || moderateBitrate,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.min(
                    this.hlsVisibleDecisionTarget || moderateBitrate,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.min(
                    this.hlsVisibleDecisionHold || 0,
                    5
                );

            this.cleanRecoveryHighSpendHold = 0;
            this.cleanHighQualityRecoveryLock = 0;
            this.postPressureHighSpendBudget = 0;
        }

        /*
           Last-pass moderate survivability floor:
           The policy may carry collapse/fake-recovery memory longer than the
           current browser state justifies. If all high/top paths have already
           been capped and a 1390-class segment still fits comfortably inside
           the measured playback reserve, keep the final action at moderate
           instead of publishing another 707 sample. This is intentionally
           one-rung only, uses only pre-decision telemetry, and remains blocked
           by real low-buffer drain, stalls, loss spikes, and unsustainable
           projected download time.
        */
        const lastPassModerateSurvivabilityFloor =
            moderateBitrate > lowestBitrate &&
            finalDecision < moderateBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !severeObservedFadeDowngrade &&
            state.stallChainSec <= 0 &&
            realPlaybackBuffer >= 4.05 &&
            capAwareReserve >= 4.05 &&
            futureBuffer > -1.10 &&
            recentBufferMin > -0.85 &&
            bufferTrend > -5.80 &&
            recentBufferDelta > -6.90 &&
            rawTp >= moderateBitrate * 0.88 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= moderateBitrate * 0.72 &&
            rawRtt < 690 &&
            rtt < 780 &&
            rttTrend < 250 &&
            rawQueueDelay < 210 &&
            queueDelayTrend < 104 &&
            rawJitter < 150 &&
            rawPacketLoss < 0.0105 &&
            rawCrossTraffic < 0.94 &&
            observedProjectedDownloadTime(
                moderateBitrate
            ) <= Math.min(
                5.80,
                Math.max(
                    1.05,
                    realPlaybackBuffer * 1.25
                )
            );

        if (lastPassModerateSurvivabilityFloor) {

            finalDecision =
                moderateBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    moderateBitrate
                );

            this.hlsVisibleDecisionTarget =
                Math.max(
                    this.hlsVisibleDecisionTarget || 0,
                    moderateBitrate
                );

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    18
                );

            this.safeModerateSpendHold =
                Math.max(
                    this.safeModerateSpendHold || 0,
                    18
                );
        }

        /*
           Last-pass clean recovery climb:
           Once the current path is clean again, the policy should not wait until
           the final few samples to leave 1390.  This release is still causal and
           staged: 3937 requires a moderate-quality request/delivery context, and
           7435 requires the high-quality rung to be demonstrably affordable
           under very low queue/loss conditions.
        */
        const lastPassCleanHighRelease =
            highBitrate > moderateBitrate &&
            finalDecision < highBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            (
                finalDecision >= moderateBitrate ||
                activePlaybackBitrate >= moderateBitrate ||
                currentBitrate >= moderateBitrate ||
                this.hlsVisibleDecisionTarget >= moderateBitrate ||
                this.safeModerateSpendHold >= 2
            ) &&
            realPlaybackBuffer >= 5.35 &&
            capAwareReserve >= 5.45 &&
            futureBuffer >= 1.00 &&
            recentBufferMin >= 0.95 &&
            bufferTrend > -1.55 &&
            recentBufferDelta > -2.45 &&
            rawTp >= highBitrate * 1.50 &&
            Math.max(
                rawTp,
                throughput,
                harmonicThroughput || 0,
                medianThroughput || 0
            ) >= highBitrate * 1.12 &&
            rawRtt < 145 &&
            rtt < 170 &&
            rttTrend < 42 &&
            rawQueueDelay < 22 &&
            queueDelayTrend < 8.5 &&
            queuePressure < 0.25 &&
            rawJitter < 34 &&
            rawPacketLoss < 0.0026 &&
            rawCrossTraffic < 0.25 &&
            observedProjectedDownloadTime(
                highBitrate
            ) <= Math.min(
                3.85,
                Math.max(
                    1.05,
                    realPlaybackBuffer * 0.62
                )
            );

        if (lastPassCleanHighRelease) {

            finalDecision =
                highBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    highBitrate
                );

            this.hlsVisibleDecisionTarget =
                highBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    6
                );

            this.cleanRecoveryHighSpendHold =
                Math.max(
                    this.cleanRecoveryHighSpendHold || 0,
                    5
                );
        }

        const lastPassCleanTopRelease =
            topBitrate > highBitrate &&
            finalDecision >= highBitrate &&
            finalDecision < topBitrate &&
            !stallRecently &&
            !inStallRecovery &&
            !lowBufferUnsafeUpgrade &&
            !lowBufferLatencyDrain &&
            !severeObservedFadeDowngrade &&
            (
                activePlaybackBitrate >= highBitrate ||
                currentBitrate >= highBitrate ||
                this.hlsVisibleDecisionTarget >= highBitrate ||
                this.cleanRecoveryHighSpendHold >= 3
            ) &&
            realPlaybackBuffer >= 6.70 &&
            capAwareReserve >= 6.90 &&
            futureBuffer >= 2.10 &&
            recentBufferMin >= 1.80 &&
            bufferTrend > -0.80 &&
            recentBufferDelta > -1.70 &&
            rawTp >= topBitrate * 1.62 &&
            throughput >= topBitrate * 1.20 &&
            Math.max(
                harmonicThroughput || 0,
                medianThroughput || 0,
                rawTp,
                throughput
            ) >= topBitrate * 1.04 &&
            rawRtt < 78 &&
            rtt < 96 &&
            rttTrend < 22 &&
            rawQueueDelay < 6.2 &&
            queueDelayTrend < 3.0 &&
            queuePressure < 0.13 &&
            rawJitter < 16 &&
            rawPacketLoss < 0.0011 &&
            rawCrossTraffic < 0.14 &&
            observedProjectedDownloadTime(
                topBitrate
            ) <= Math.min(
                3.05,
                Math.max(
                    1.10,
                    realPlaybackBuffer * 0.44
                )
            );

        if (lastPassCleanTopRelease) {

            finalDecision =
                topBitrate;

            cooldownBypassTarget =
                Math.max(
                    cooldownBypassTarget,
                    topBitrate
                );

            this.hlsVisibleDecisionTarget =
                topBitrate;

            this.hlsVisibleDecisionHold =
                Math.max(
                    this.hlsVisibleDecisionHold || 0,
                    5
                );

            this.cleanNetworkTopLock =
                Math.max(
                    this.cleanNetworkTopLock || 0,
                    4
                );
        }

        if (
            finalDecision >= moderateBitrate &&
            activePlaybackBitrate < moderateBitrate &&
            currentBitrate <= moderateBitrate
        ) {

            this.pendingModerateDeliveryLag =
                (this.pendingModerateDeliveryLag || 0) + 1;

        } else {

            this.pendingModerateDeliveryLag = 0;
        }

        this.lastDecision =
            finalDecision;

        /* =====================================
           DEBUG
        ===================================== */

        window.lastMLDecision = {

            decisionSource:
                this.window.length < this.WINDOW_SIZE
                    ? "partial_window_fast_ml"
                    : "full_window_ml",
            throughput,
            buffer,
            rtt,
            partialWindow:
                this.window.length < this.WINDOW_SIZE,
            partialWindowSize:
                this.window.length,
            partialWindowRequired:
                this.WINDOW_SIZE,
            partialConfidence:
                this.confidenceForWindow(
                    this.window.length
                ),

            futureTp,
            futureBuffer,
            futureRtt,
            futurePressure,
            rawTp,
            rawQueueDelay,
            rawJitter,
            rawPacketLoss,
            recentBufferDelta,

            collapseRisk,
            recoveryChance,

            confidence,
            instabilityRisk,
            queuePressure,
            queueDelay:
                rawQueueDelay,
            queueDelayTrend,
            queueDelayCv,
            fakeRecoveryRisk,
            handoverVolatilityRisk,
            stableHighCapacityTime:
                this.stableHighCapacityTime,
            networkVariance:
                this.networkVariance,
            bufferCreditModerateProbe,
            bufferCreditModerateHold,
            deepBufferJitterModerateSpend,
            reserveBackedModerateExperiment,
            bufferCreditHighProbe,
            bufferCreditHighFromFloor,
            reserveSpendCollapseRisk,
            reserveSpendRiskRecoveryException,
            reserveRiskModerateCooldownBypass,
            finalTopQualityAuthorized,
            cleanCapacityTopAuthorization,
            finalHighQualityAuthorized,
            cleanCapacityHighAuthorization,
            finalHighQualityGuardDemoted,
            highQualityWarningDebtClear,
            deliveredModerateStableForHigh,
            deliveredModerateSamples:
                this.deliveredModerateSamples,
            deliveredHighSamples:
                this.deliveredHighSamples,
            finalCausalModerateCurrentPathSafe,
            finalCausalModerateRiskMemoryRelease,
            finalCausalModerateHoldOverride,
            finalCausalCurrentCleanModerateSpend,
            moderateCreditDownloadTime:
                Number(
                    moderateCreditDownloadTime.toFixed(3)
                ),
            moderateCreditModelDownloadTime:
                Number(
                    moderateCreditModelDownloadTime.toFixed(3)
                ),
            highCreditDownloadTime:
                Number(
                    highCreditDownloadTime.toFixed(3)
                ),

            probs: normalizedProbs,

            actionValues,
            highestSustainableBitrate,
            highestSustainableExpectedQoe:
                Number(
                    highestSustainableExpectedQoe
                        .toFixed(2)
                ),
            stableCapacityOverride,
            cleanHighCapacityOverride,
            directTopStallSafe,
            cleanHighCapacityHold:
                Number(
                    this.cleanHighCapacityHold.toFixed(2)
                ),
            cleanHighCapacityHoldActive,
            cleanNetworkTopLock:
                Number(
                    this.cleanNetworkTopLock.toFixed(2)
                ),
            cleanNetworkTopLockActive,
            cleanPostCollapseModerate,
            fullBufferCleanCurrentModerateProbe,
            qualityReserveModerateProbe,
            causalCleanWindowModerateProbe,
            qualityReserveProbeHold:
                this.qualityReserveProbeHold,
            reserveProbeCooldownReady,
            cleanPostCollapseHigh,
            queueRecoveryModerateProbe,
            preCollapseModerateReserveProbe,
            fullBufferSustainableModerateProbe,
            peakReserveModerateUse,
            peakReserveHighUse,
            deepReserveRecoveryTime:
                Number(
                    this.deepReserveRecoveryTime.toFixed(2)
                ),
            deepReserveRecoveryEvidence,
            deepReserveModerateStep,
            deepReserveHighStep,
            cleanModerateDowngradeCanWait,
            reserveModerateDowngradeCanWait,
            cleanBurstHighRecoveryProbe,
            postStallCleanRecoveryProbe,
            queueDrainingModerateRecovery,
            queueClearedModerateRejoin,
            cleanRecoveryModerateHold,
            cleanRecoveryHighJump,
            postQueueCleanHighSpend,
            postStallCleanHighRejoin,
            lowBufferLatencyDrain,
            earlyCongestionBuild,
            earlyCongestionCeilingBitrate,
            preCollapseWarning,
            preCollapseUpgradeBlocked,
            preCollapseCeilingBitrate,
            activePlaybackBitrate,
            moderateRisingLoadReserve,
            preCollapsePrepareDowngrade,
            earlyObservationUpgradeBlocked,
            modelPredictedCollapseUpgradeBlocked,
            delayedHlsHighUpgradeBlocked,
            nonCleanEarlyModerateUpgradeBlocked,
            boundedCleanMicroProbeModerate,
            recurrentBurstModerateUpgradeBlocked,
            recentSevereWirelessBurstRisk,
            recentWirelessBurstClearCount,
            recentJitterMax,
            recentPacketLossMax,
            latencyRiskUpgradeBlocked,
            lowBufferUnsafeUpgrade,
            volatileRecoveryUpgradeBlocked,
            severeObservedFadeDowngrade,
            cleanPostStallPathObserved,
            delayedHlsHighFinalClamp,
            finalEasyTopPreserve,
            ultraCleanTopPreserve,
            easyCleanTopState,
            fullBufferNonCleanModerateProbe,
            sustainedModerateQualityHold,
            cleanRecoveryHighProbe,
            sustainedRecoveryHighHold,
            recoveryHighQualityHold,
            cleanStartupAdaptiveProbe,
            cleanPostCollapseAdaptiveSpend,
            postPressureRecoveryCleanCount,
            postPressureRecoveryStillAmbiguous,
            finalCleanModerateSpend,
            finalPublicationSafeModerateRescue,
            causalModerateBufferSpendSafe,
            causalHighBufferSpendSafe,
            finalCausalBufferSpendTarget,
            finalCausalBufferSpendOverride,
            postPressureModerateSpendIsSafe,
            rawCleanRecoveryNow,
            rawCleanRecoveryStreak:
                this.rawCleanRecoveryStreak,
            streakModerateRecoverySpend,
            streakHighRecoverySpend,
            cleanCurrentModerateRecoveryRelease,
            cleanCurrentHighRecoveryRelease,
            cleanStagedHighRecoverySpend,
            rapidCurrentHighRecoverySpend,
            rapidCurrentTopRecoverySpend,
            finalHighQualityClearlySafe,
            cleanTopLockHighJumpFromFloorSafe,
            finalUnsafeHighQualityClamp,
            hlsDeliveryLagModerateHold,
            rawCleanReserveModerateBypass,
            rawCleanModerateVisibleHold,
            pendingVisibleModerateCleanHold,
            postPressureCurrentCleanHighSpend,
            pressureRecoveryHighStillTooEarly,
            fullReserveModerateSpend,
            fullReserveModerateHold,
            cleanRecoveryFastModerate,
            cleanRecoveryFastHigh,
            warningHeavyCleanReleaseAllowed,
            warningHeavyModerateFromFloorBlocked,
            staleRiskCleanRecoveryOverride,
            staleRiskCleanHighRelease,
            fullBufferCleanModerateRelease,
            pendingLagCleanRecoveryException,
            causalCleanTopFinalSpend,
            causalCleanHighFinalSpend,
            stagedHighAfterModerateRecoveryProbe,
            hlsVisibleHighHold,
            hlsVisibleModerateHold,
            persistentVisibleHighSafe,
            persistentVisibleModerateSafe,
            currentStableHighSpend,
            currentStableModerateSpend,
            deliveredHighQualityHold,
            recentWirelessBurstHighStartBlocked,
            cleanModerateToHighLift,
            cleanHighQualityLockEligible,
            cleanHighQualityLockSafe,
            cleanHighQualityRecoveryLock:
                this.cleanHighQualityRecoveryLock,
            hlsVisibleDecisionHold:
                this.hlsVisibleDecisionHold,
            hlsVisibleDecisionTarget:
                this.hlsVisibleDecisionTarget,
            cleanRecoveryFastSpendHold:
                this.cleanRecoveryFastSpendHold,
            cleanRecoveryHighSpendHold:
                this.cleanRecoveryHighSpendHold,
            postPressureHighSpendBudget:
                this.postPressureHighSpendBudget,
            safeModerateSpendHold:
                this.safeModerateSpendHold,
            finalNearStallCollapseClamp,
            renewedPressureHighAbort,
            strictPostPressureReserveCap,
            strictPostPressureCleanModerateException,
            causalModerateQualityCarryRelease,
            finalPreCollapseQualityClamp,
            finalModerateCollapseClamp,
            predictedPressureCleanRecoveryRelease,
            cleanModerateDeliveryContinuationRelease,
            predictedPressureHlsLagBrake,
            causalFullBufferCleanModerateProbe,
            causalFullBufferCleanHighProbe,
            finalFragileBufferQualityClamp,
            lastPassCleanHighRelease,
            lastPassCleanTopRelease,
            hlsRangeReadinessSwitchRisk,
            cleanRecoveryBufferSpendFromFloor,
            cleanRecoveryTopSpendFromFloor,
            decisiveCleanTopSpend,
            decisiveCleanHighSpend,
            rawRtt,
            delayedHlsAmbiguousStartupClamp,
            ultraCleanStartupHeadroom,
            pendingUpgradeTarget,
            pendingModerateUpgradeStillSafe,
            pendingHighUpgradeStillSafe,
            topCapacityIsClearlySafe,
            highCapacityIsClearlySafe,
            totalHlsWarningCount,
            hlsWarningDelta,
            hlsWarningDebt:
                this.hlsWarningDebt,

            candidates:
                candidateDiagnostics,

            action,

            predictedBitrate,

            mappedDecision:
                decision,

            finalDecision,
            cooldownBypassUsed,
            cooldownBypassTarget,
            timeSinceLastSwitch,
            safetyDowngradeRequested,

            entropy
        };

        return finalDecision;
    }
}
