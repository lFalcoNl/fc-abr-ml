const {
    QOE_OBJECTIVE_VERSION,
    summarizeQoE
} = require("../experiments/qoe");

const BITRATE_LADDER =
    [200, 400, 800, 1500, 3000, 6000, 10000, 16000];

class TelemetryManager {

    constructor () {

        this.sessions = new Map();

        this.MAX_SESSION_AGE =
            1000 * 60 * 10;

        this.MAX_SAMPLES =
            50000;

        this.cleanupInterval =
            setInterval(() => {

                this.cleanup();

            }, 60 * 1000);
    }

    /* =====================================================
       SANITIZE
    ===================================================== */

    sanitizeMetric(
        value,
        fallback = 0
    ) {

        const n = Number(value);

        if (!isFinite(n)) {
            return fallback;
        }

        return n;
    }

    sanitizeJsonObject(value, maxChars = 12000) {

        if (
            !value ||
            typeof value !== "object"
        ) {

            return null;
        }

        try {

            const encoded =
                JSON.stringify(value);

            if (encoded.length > maxChars) {

                return {
                    truncated: true,
                    bytes: encoded.length
                };
            }

            return JSON.parse(encoded);

        } catch {

            return null;
        }
    }

    sanitizePayload(data = {}) {

        return {

            schema_version:
                this.sanitizeMetric(
                    data.schema_version,
                    3
                ),

            experiment_id:
                String(
                    data.experiment_id || ""
                ),

            t:
                this.sanitizeMetric(
                    data.t
                ),

            trace_index:
                this.sanitizeMetric(
                    data.trace_index
                ),

            trace_elapsed_sec:
                this.sanitizeMetric(
                    data.trace_elapsed_sec ??
                    data.t
                ),

            throughput:
                this.sanitizeMetric(
                    data.throughput
                ),

            trace_bw:
                this.sanitizeMetric(
                    data.trace_bw
                ),

            trace_latency:
                this.sanitizeMetric(
                    data.trace_latency
                ),

            queue_delay_ms:
                this.sanitizeMetric(
                    data.queue_delay_ms
                ),

            jitter_ms:
                this.sanitizeMetric(
                    data.jitter_ms
                ),

            packet_loss:
                this.sanitizeMetric(
                    data.packet_loss
                ),

            cross_traffic:
                this.sanitizeMetric(
                    data.cross_traffic
                ),

            bandwidth_est:
                this.sanitizeMetric(
                    data.bandwidth_est
                ),

            buffer_s:
                this.sanitizeMetric(
                    data.buffer_s
                ),

            raw_buffer_s:
                this.sanitizeMetric(
                    data.raw_buffer_s ??
                    data.buffer_s
                ),

            rtt_ms:
                this.sanitizeMetric(
                    data.rtt_ms
                ),

            bitrate:
                this.sanitizeMetric(
                    data.bitrate
                ),

            delivered_bitrate:
                this.sanitizeMetric(
                    data.delivered_bitrate ??
                    data.bitrate
                ),

            current_bitrate:
                this.sanitizeMetric(
                    data.current_bitrate ??
                    data.bitrate
                ),

            target_bitrate:
                this.sanitizeMetric(
                    data.target_bitrate
                ),

            algorithm_target_bitrate:
                this.sanitizeMetric(
                    data.algorithm_target_bitrate ??
                    data.target_bitrate
                ),

            target_delivered_gap_kbps:
                this.sanitizeMetric(
                    data.target_delivered_gap_kbps
                ),

            switches:
                this.sanitizeMetric(
                    data.switches
                ),

            total_stall_events:
                this.sanitizeMetric(
                    data.total_stall_events
                ),

            total_stall_duration_s:
                this.sanitizeMetric(
                    data.total_stall_duration_s
                ),

            current_stall_chain_s:
                this.sanitizeMetric(
                    data.current_stall_chain_s
                ),

            cpu_percent:
                this.sanitizeMetric(
                    data.cpu_percent
                ),

            ram_percent:
                this.sanitizeMetric(
                    data.ram_percent
                ),

            inference_latency_ms:
                this.sanitizeMetric(
                    data.inference_latency_ms
                ),

            tp_trend:
                this.sanitizeMetric(
                    data.tp_trend
                ),

            buffer_trend:
                this.sanitizeMetric(
                    data.buffer_trend
                ),

            rtt_trend:
                this.sanitizeMetric(
                    data.rtt_trend
                ),

            qoe:
                this.sanitizeMetric(
                    data.qoe
                ),

            qoe_rolling_5s:
                this.sanitizeMetric(
                    data.qoe_rolling_5s
                ),

            qoe_trend:
                this.sanitizeMetric(
                    data.qoe_trend
                ),

            active_buffer_gap_s:
                this.sanitizeMetric(
                    data.active_buffer_gap_s
                ),

            buffered_range_count:
                this.sanitizeMetric(
                    data.buffered_range_count
                ),

            video_ready_state:
                this.sanitizeMetric(
                    data.video_ready_state
                ),

            startup_completed:
                data.startup_completed ? 1 : 0,

            hls_warning_count:
                this.sanitizeMetric(
                    data.hls_warning_count
                ),

            hls_fatal_count:
                this.sanitizeMetric(
                    data.hls_fatal_count
                ),

            hls_emergency_recovery_count:
                this.sanitizeMetric(
                    data.hls_emergency_recovery_count
                ),

            hls_default_abr_override_count:
                this.sanitizeMetric(
                    data.hls_default_abr_override_count
                ),

            hls_level_drift_guard_count:
                this.sanitizeMetric(
                    data.hls_level_drift_guard_count
                ),

            hls_manual_level_drift_count:
                this.sanitizeMetric(
                    data.hls_manual_level_drift_count
                ),

            hls_auto_level_enabled:
                this.sanitizeMetric(
                    data.hls_auto_level_enabled
                ),

            hls_manual_level:
                this.sanitizeMetric(
                    data.hls_manual_level
                ),

            hls_load_level:
                this.sanitizeMetric(
                    data.hls_load_level
                ),

            hls_next_load_level:
                this.sanitizeMetric(
                    data.hls_next_load_level
                ),

            hls_current_level:
                this.sanitizeMetric(
                    data.hls_current_level
                ),

            last_algorithm_level:
                this.sanitizeMetric(
                    data.last_algorithm_level
                ),

            last_algorithm_bitrate:
                this.sanitizeMetric(
                    data.last_algorithm_bitrate
                ),

            last_algorithm_decision_source:
                String(
                    data.last_algorithm_decision_source || ""
                ),

            last_advanced_policy_bitrate:
                this.sanitizeMetric(
                    data.last_advanced_policy_bitrate
                ),

            last_advanced_policy_level:
                this.sanitizeMetric(
                    data.last_advanced_policy_level
                ),

            last_advanced_projected_download_time:
                this.sanitizeMetric(
                    data.last_advanced_projected_download_time
                ),

            client_send_time:
                this.sanitizeMetric(
                    data.client_send_time
                ),

            sample_timestamp:
                this.sanitizeMetric(
                    data.sample_timestamp ??
                    data.client_send_time
                ),

            client_monotonic_ms:
                this.sanitizeMetric(
                    data.client_monotonic_ms ??
                    data.telemetry_sample_perf_ms
                ),

            telemetry_sample_perf_ms:
                this.sanitizeMetric(
                    data.telemetry_sample_perf_ms
                ),

            playback_progress_rate:
                this.sanitizeMetric(
                    data.playback_progress_rate,
                    1
                ),

            active_buffer_start:
                this.sanitizeMetric(
                    data.active_buffer_start
                ),

            active_buffer_end:
                this.sanitizeMetric(
                    data.active_buffer_end
                ),

            video_current_time:
                this.sanitizeMetric(
                    data.video_current_time
                ),

            video_paused:
                this.sanitizeMetric(
                    data.video_paused
                ),

            last_level_switch_source:
                String(
                    data.last_level_switch_source || ""
                ),

            level_switch_source_counts:
                this.sanitizeJsonObject(
                    data.level_switch_source_counts
                ),

            hls_warning_class_counts:
                this.sanitizeJsonObject(
                    data.hls_warning_class_counts
                ),

            last_hls_control_drift:
                this.sanitizeJsonObject(
                    data.last_hls_control_drift
                ),

            advanced_startup_bootstrap:
                this.sanitizeJsonObject(
                    data.advanced_startup_bootstrap
                ),

            server_timestamp:
                this.sanitizeMetric(
                    data.server_timestamp,
                    Date.now()
                ),

            backend_receive_time:
                this.sanitizeMetric(
                    data.backend_receive_time ??
                    data.server_timestamp,
                    Date.now()
                ),

            monotonic_timestamp:
                this.sanitizeMetric(
                    data.monotonic_timestamp
                ),

            ml_decision:
                this.sanitizeJsonObject(
                    data.ml_decision
                )
        };
    }

    /* =====================================================
       START
    ===================================================== */

    startExperiment(id) {

        if (!id) {
            return false;
        }

        this.sessions.set(id, {

            id,

            client: [],

            server: [],

            started_at:
                Date.now(),

            finalized: false,

            lastClientT: -1,

            sampleCount: 0
        });

        console.log(
            `🧪 Experiment started: ${id}`
        );

        return true;
    }

    /* =====================================================
       ADD CLIENT
    ===================================================== */

    addClient(id, data) {

        const session =
            this.sessions.get(id);

        if (!session) {
            return false;
        }

        if (session.finalized) {
            return false;
        }

        if (

            session.sampleCount >=

            this.MAX_SAMPLES

        ) {

            console.warn(
                `⚠️ Sample limit exceeded for ${id}`
            );

            return false;
        }

        const payload =
            this.sanitizePayload(
                data
            );

        /* =====================================
           DUPLICATE PREVENTION
        ===================================== */

        if (

            payload.t <=
            session.lastClientT

        ) {

            return false;
        }

        session.lastClientT =
            payload.t;

        /* =====================================
           VALIDATION
        ===================================== */

        if (

            payload.t < 0 ||

            payload.t > 100000 ||

            payload.buffer_s < 0 ||

            payload.buffer_s > 100 ||

            payload.bitrate < 0 ||

            payload.bitrate > 100000 ||

            payload.throughput < 0 ||

            payload.throughput > 500000 ||

            payload.rtt_ms < 0 ||

            payload.rtt_ms > 5000 ||

            payload.queue_delay_ms < 0 ||

            payload.queue_delay_ms > 5000 ||

            payload.jitter_ms < 0 ||

            payload.jitter_ms > 5000 ||

            payload.packet_loss < 0 ||

            payload.packet_loss > 100 ||

            payload.cross_traffic < 0 ||

            payload.cross_traffic > 1

        ) {

            console.warn(
                `⚠️ Invalid telemetry rejected (${id})`
            );

            return false;
        }

        session.client.push({

            ...payload,

            server_received:
                Date.now()
        });

        session.sampleCount++;

        return true;
    }

    /* =====================================================
       ADD SERVER
    ===================================================== */

    addServer(id, data) {

        const session =
            this.sessions.get(id);

        if (!session) {
            return false;
        }

        if (session.finalized) {
            return false;
        }

        const payload = {

            timestamp:
                this.sanitizeMetric(
                    data.timestamp
                ),

            duration:
                this.sanitizeMetric(
                    data.duration
                ),

            route:
                String(
                    data.route || ""
                )
        };

        session.server.push(
            payload
        );

        return true;
    }

    /* =====================================================
       STATUS SNAPSHOT
    ===================================================== */

    getStatus() {

        const sessions =
            [...this.sessions.values()].map(session => {

                const latest =
                    session.client[
                        session.client.length - 1
                    ] || null;

                return {

                    id:
                        session.id,

                    started_at:
                        session.started_at,

                    finalized:
                        session.finalized,

                    samples:
                        session.client.length,

                    last_t:
                        session.lastClientT,

                    latest
                };
            });

        return {

            qoe_objective_version:
                QOE_OBJECTIVE_VERSION,

            active_sessions:
                sessions.length,

            sessions
        };
    }

    getSession(id) {

        const session =
            this.sessions.get(id);

        if (!session) {
            return null;
        }

        return {

            id:
                session.id,

            started_at:
                session.started_at,

            finalized:
                session.finalized,

            samples:
                session.client.length,

            last_t:
                session.lastClientT,

            latest:
                session.client[
                    session.client.length - 1
                ] || null
        };
    }

    /* =====================================================
       CLEANUP
    ===================================================== */

    cleanup() {

        const now = Date.now();

        for (const [id, session] of this.sessions.entries()) {

            const age =
                now -
                session.started_at;

            if (

                age >
                this.MAX_SESSION_AGE

            ) {

                console.log(
                    `🧹 Removing stale experiment ${id}`
                );

                this.sessions.delete(id);
            }
        }
    }

    /* =====================================================
       FINALIZE
    ===================================================== */

    finalize(id) {

        const session =
            this.sessions.get(id);

        if (!session) {
            return null;
        }

        if (session.finalized) {
            return null;
        }

        session.finalized = true;

        /* =====================================
           SORT
        ===================================== */

        session.client.sort(
            (a, b) => a.t - b.t
        );

        session.server.sort(
            (a, b) =>
                a.timestamp -
                b.timestamp
        );

        /* =====================================
           TIMELINE
        ===================================== */

        const timeline =
            session.client.map(c => {

                let bestMatch = null;

                let bestDelta =
                    Infinity;

                for (const s of session.server) {

                    const delta =
                        Math.abs(

                            s.timestamp -

                            c.server_timestamp
                        );

                    if (

                        delta < bestDelta &&

                        delta < 250

                    ) {

                        bestDelta =
                            delta;

                        bestMatch = s;
                    }
                }

                return {

                    ...c,

                    expTime:
                        Number(c.t) || 0,

                    traceIndex:
                        Number(c.trace_index) || 0,

                    traceElapsedSec:
                        Number(c.trace_elapsed_sec ?? c.t) || 0,

                    traceBw:
                        Number(c.trace_bw) || 0,

                    traceLatency:
                        Number(c.trace_latency) || 0,

                    queue_delay_ms:
                        Number(c.queue_delay_ms) || 0,

                    jitter_ms:
                        Number(c.jitter_ms) || 0,

                    packet_loss:
                        Number(c.packet_loss) || 0,

                    cross_traffic:
                        Number(c.cross_traffic) || 0,

                    buffer:
                        Number(c.buffer_s) || 0,

                    raw_buffer_s:
                        Number(c.raw_buffer_s ?? c.buffer_s) || 0,

                    rtt_latency:
                        Number(c.rtt_ms) || 0,

                    delivered_bitrate:
                        Number(c.delivered_bitrate ?? c.bitrate) || 0,

                    deliveredBitrate:
                        Number(c.delivered_bitrate ?? c.bitrate) || 0,

                    current_bitrate:
                        Number(c.current_bitrate ?? c.bitrate) || 0,

                    currentBitrate:
                        Number(c.current_bitrate ?? c.bitrate) || 0,

                    target_bitrate:
                        Number(c.target_bitrate) || 0,

                    targetBitrate:
                        Number(c.target_bitrate) || 0,

                    algorithm_target_bitrate:
                        Number(c.algorithm_target_bitrate ?? c.target_bitrate) || 0,

                    algorithmTargetBitrate:
                        Number(c.algorithm_target_bitrate ?? c.target_bitrate) || 0,

                    target_delivered_gap_kbps:
                        Number(c.target_delivered_gap_kbps) || 0,

                    targetDeliveredGapKbps:
                        Number(c.target_delivered_gap_kbps) || 0,

                    playback_progress_rate:
                        Number(c.playback_progress_rate) || 0,

                    activeBufferStart:
                        Number(c.active_buffer_start) || 0,

                    activeBufferEnd:
                        Number(c.active_buffer_end) || 0,

                    activeBufferGap:
                        Number(c.active_buffer_gap_s) || 0,

                    videoTime:
                        Number(c.video_current_time) || 0,

                    video_current_time:
                        Number(c.video_current_time) || 0,

                    videoPaused:
                        Number(c.video_paused) ? 1 : 0,

                    video_paused:
                        Number(c.video_paused) ? 1 : 0,

                    sample_timestamp:
                        Number(c.sample_timestamp ?? c.client_send_time) || 0,

                    client_monotonic_ms:
                        Number(c.client_monotonic_ms) || 0,

                    backend_receive_time:
                        Number(c.backend_receive_time ?? c.server_timestamp) || 0,

                    telemetry_one_way_delay_ms:
                        (
                            Number(c.backend_receive_time ?? c.server_timestamp) || 0
                        ) -
                        (
                            Number(c.client_send_time) || 0
                        ),

                    hlsLoadLevel:
                        Number(c.hls_load_level),

                    hlsNextLoadLevel:
                        Number(c.hls_next_load_level),

                    hlsCurrentLevel:
                        Number(c.hls_current_level),

                    lastAlgorithmLevel:
                        Number(c.last_algorithm_level),

                    lastAlgorithmBitrate:
                        Number(c.last_algorithm_bitrate) || 0,

                    lastAlgorithmDecisionSource:
                        String(c.last_algorithm_decision_source || ""),

                    advancedStartupBootstrap:
                        c.advanced_startup_bootstrap || null,

                    mlDecision:
                        c.ml_decision || null,

                    server_latency:

                        bestMatch?.duration ||

                        0
                };
            });

        /* =====================================
           REMOVE INVALID
        ===================================== */

        const cleanTimeline =
            timeline.filter(x => {

                return (

                    isFinite(x.t) &&
                    isFinite(x.throughput) &&
                    isFinite(x.buffer_s) &&
                    isFinite(x.bitrate) &&
                    isFinite(x.qoe)
                );
            });

        /* =====================================
           SUMMARY
        ===================================== */

        const avg = (arr, key) => {

            if (arr.length === 0)
                return 0;

            return (

                arr.reduce(

                    (a, b) =>

                        a +
                        (b[key] || 0),

                    0
                ) /

                arr.length
            );
        };

        const nearestLadderBitrate = value => {
            const numeric =
                Number(value) || 0;

            return BITRATE_LADDER.reduce(
                (best, candidate) =>
                    Math.abs(candidate - numeric) <
                    Math.abs(best - numeric)
                        ? candidate
                        : best,
                BITRATE_LADDER[0]
            );
        };

        const percentAt = (arr, key, bitrate) => {
            if (arr.length === 0) {
                return 0;
            }

            const count =
                arr.filter(item =>
                    nearestLadderBitrate(item[key]) === bitrate
                ).length;

            return Number(
                ((count / arr.length) * 100).toFixed(4)
            );
        };

        const totalStalls =
            cleanTimeline.length

                ? Math.max(
                    ...cleanTimeline.map(
                        b =>
                            b.total_stall_events || 0
                    )
                )

                : 0;

        const qoeSummary =
            summarizeQoE(
                cleanTimeline.map((item, index) => ({
                    qoe:
                        Number(item.qoe) || 0,
                    bitrate:
                        Number(item.bitrate) || 0,
                    buffer:
                        Number(item.buffer_s) || 0,
                    throughput:
                        Number(item.throughput) || 0,
                    stalls:
                        Number(item.total_stall_events) || 0,
                    switches:
                        Number(item.switches) || 0,
                    stallDuration:
                        Number(item.total_stall_duration_s) || 0,
                    hlsFatalErrors:
                        Number(item.hls_fatal_count ?? item.hlsFatalCount) || 0,
                    hlsAbrOverrides:
                        Number(
                            item.hls_default_abr_override_count ??
                            item.hlsDefaultAbrOverrideCount
                        ) || 0,
                    targetBitrate:
                        Number(item.targetBitrate) || 0,
                    traceBw:
                        Number(item.traceBw) || 0,
                    rtt:
                        Number(item.rtt_latency ?? item.latency) || 0,
                    queue_delay_ms:
                        Number(item.queue_delay_ms) || 0,
                    packet_loss:
                        Number(item.packet_loss) || 0,
                    startupDelay:
                        Number(item.startup_delay_s) || 0,
                    runnerTime:
                        index
                }))
            );

        const meanThroughput =
            avg(
                cleanTimeline,
                "throughput"
            );

        const meanBuffer =
            avg(
                cleanTimeline,
                "buffer_s"
            );

        const meanRtt =
            avg(
                cleanTimeline,
                "rtt_ms"
            );

        const meanQueueDelay =
            avg(
                cleanTimeline,
                "queue_delay_ms"
            );

        const meanJitter =
            avg(
                cleanTimeline,
                "jitter_ms"
            );

        const meanPacketLoss =
            avg(
                cleanTimeline,
                "packet_loss"
            );

        const meanCrossTraffic =
            avg(
                cleanTimeline,
                "cross_traffic"
            );

        const meanInference =
            avg(
                cleanTimeline,
                "inference_latency_ms"
            );

        const meanTelemetryDelay =
            avg(
                cleanTimeline,
                "telemetry_one_way_delay_ms"
            );

        const meanDeliveredBitrate =
            avg(
                cleanTimeline,
                "deliveredBitrate"
            ) ||
            avg(
                cleanTimeline,
                "bitrate"
            );

        const meanTargetBitrate =
            avg(
                cleanTimeline,
                "targetBitrate"
            ) ||
            avg(
                cleanTimeline,
                "target_bitrate"
            );

        const meanTargetDeliveredGap =
            avg(
                cleanTimeline,
                "targetDeliveredGapKbps"
            );

        const switches =
            cleanTimeline.length

                ? Math.max(
                    ...cleanTimeline.map(
                        b =>
                            b.switches || 0
                    )
                )

                : 0;

        /* =====================================
           RESULT
        ===================================== */

        const result = {

            metadata: {

                schema_version: 3,
                qoe_objective_version:
                    QOE_OBJECTIVE_VERSION,

                experiment_id: id,

                started_at:
                    session.started_at,

                finalized_at:
                    Date.now(),

                duration_ms:

                    Date.now() -

                    session.started_at
            },

            timeline:
                cleanTimeline,

            summary: {

                samples:
                    cleanTimeline.length,

                mean_qoe:
                    qoeSummary.mean_qoe,

                final_qoe:
                    qoeSummary.final_qoe,

                session_qoe:
                    qoeSummary.session_qoe,

                mean_interval_qoe:
                    qoeSummary.mean_interval_qoe,

                avgQoe:
                    qoeSummary.mean_interval_qoe,

                qoe_objective_version:
                    QOE_OBJECTIVE_VERSION,

                qoe_penalties:
                    qoeSummary.qoe_penalties,

                ...qoeSummary,

                mean_throughput:
                    meanThroughput,

                mean_buffer:
                    meanBuffer,

                mean_rtt:
                    meanRtt,

                mean_queue_delay_ms:
                    meanQueueDelay,

                mean_jitter_ms:
                    meanJitter,

                mean_packet_loss:
                    meanPacketLoss,

                mean_cross_traffic:
                    meanCrossTraffic,

                mean_inference_latency:
                    meanInference,

                mean_telemetry_one_way_delay_ms:
                    meanTelemetryDelay,

                mean_delivered_bitrate:
                    meanDeliveredBitrate,

                mean_target_bitrate:
                    meanTargetBitrate,

                mean_target_delivered_gap_kbps:
                    meanTargetDeliveredGap,

                // Diagnostic per-rung occupancy. Key names are stable labels
                // meaning lowest / near-lowest / high / top rung; probe values
                // track the 8-rung 144p->4K ladder (lowest=200, near-lowest=400,
                // high=6000, top=16000).
                percent_time_at_707:
                    percentAt(cleanTimeline, "delivered_bitrate", 200),

                percent_time_at_1390:
                    percentAt(cleanTimeline, "delivered_bitrate", 400),

                percent_time_at_3937:
                    percentAt(cleanTimeline, "delivered_bitrate", 6000),

                percent_time_at_7435:
                    percentAt(cleanTimeline, "delivered_bitrate", 16000),

                percent_target_at_707:
                    percentAt(cleanTimeline, "target_bitrate", 200),

                percent_target_at_1390:
                    percentAt(cleanTimeline, "target_bitrate", 400),

                percent_target_at_3937:
                    percentAt(cleanTimeline, "target_bitrate", 6000),

                percent_target_at_7435:
                    percentAt(cleanTimeline, "target_bitrate", 16000),

                total_stalls:
                    qoeSummary.total_stalls,

                total_stall_duration_s:
                    qoeSummary.total_stall_duration_s,

                rebuffer_ratio:
                    qoeSummary.rebuffer_ratio,

                total_switches:
                    qoeSummary.total_switches
            }
        };

        /* =====================================
           DELETE SESSION
        ===================================== */

        this.sessions.delete(id);

        console.log(
            `✅ Finalized experiment ${id} (${cleanTimeline.length} samples)`
        );

        return result;
    }
}

module.exports =
    new TelemetryManager();
