import { PLAYBACK_LIMITS, state, runtime }
    from '../core/state.js';

import { UI }
    from '../core/ui.js';

import { computeQoE }
    from '../core/qoe.js';

const video =
    document.getElementById('video');

/* =====================================================
   SAFE BUFFER
===================================================== */

export function getSafeBuffer(video) {

    try {

        if (
            !video ||
            !video.buffered ||
            video.buffered.length === 0
        ) {

            state.rawBuffer = 0;

            return 0;
        }

        const current =
            video.currentTime;

        const ranges = [];

        let nearestFutureStart =
            Infinity;

        let activeStart =
            0;

        let activeEnd =
            0;

        for (
            let i = 0;
            i < video.buffered.length;
            i++
        ) {

            const start =
                video.buffered.start(i);

            const end =
                video.buffered.end(i);

            ranges.push({
                start,
                end
            });

            if (
                current >= start &&
                current <= end
            ) {
                activeStart =
                    start;

                activeEnd =
                    end;
            }

            if (
                start > current &&
                start < nearestFutureStart
            ) {

                nearestFutureStart =
                    start;
            }
        }

        state.bufferedRanges =
            ranges;

        if (activeEnd > activeStart) {

            const rawForwardBuffer =
                Math.max(
                    0,
                    activeEnd - current
                );

            state.activeBufferStart =
                activeStart;

            state.activeBufferEnd =
                activeEnd;

            state.activeBufferGap =
                Number.isFinite(nearestFutureStart)
                    ? Math.max(
                        0,
                        nearestFutureStart - activeEnd
                    )
                    : 0;

            state.rawBuffer =
                rawForwardBuffer;

            return Math.min(
                PLAYBACK_LIMITS.maxForwardBufferS,
                rawForwardBuffer
            );
        }

        state.activeBufferStart = 0;

        state.activeBufferEnd = 0;

        state.activeBufferGap =
            Number.isFinite(nearestFutureStart)
                ? nearestFutureStart - current
                : 0;

        state.rawBuffer = 0;

        return 0;

    } catch (err) {

        console.warn(
            'Buffer calculation failed:',
            err
        );

        return 0;
    }
}

/* =====================================================
   STALL DETECTION
===================================================== */

function updateStallState(deltaSec) {

    const currentTime =
        Number(video.currentTime) || 0;

    const previousTime =
        Number(state.lastVideoCurrentTime) || 0;

    const progressRate =
        deltaSec > 0
            ? Math.max(
                0,
                (currentTime - previousTime) / deltaSec
            )
            : 1;

    state.lastVideoCurrentTime =
        currentTime;

    state.playbackProgressRate =
        Math.max(
            0,
            Math.min(1.5, progressRate)
        );

    const playbackStarted =
        !!state.firstFragmentBuffered &&
        currentTime > 1 &&
        !video.paused;

    const usableBuffer =
        Math.max(
            Number(state.buffer) || 0,
            Number(state.rawBuffer) || 0
        );

    const noUsableBuffer =
        usableBuffer < 0.08;

    const dangerouslyThinBuffer =
        usableBuffer < 0.18;

    const activeGap =
        Number(state.activeBufferGap || 0);

    const readinessBlocked =
        Number(video.readyState) < 2;

    const readinessThinPlayback =
        Number(video.readyState) <= 2 &&
        usableBuffer < 0.25;

    const readinessStarvation =
        readinessBlocked &&
        (
            usableBuffer < 0.75 ||
            activeGap > 0.20
        );

    const playbackNotAdvancing =
        progressRate < 0.08;

    const stallCandidate =
        playbackStarted &&
        playbackNotAdvancing &&
        (
            noUsableBuffer ||
            readinessStarvation ||
            readinessThinPlayback ||
            (
                dangerouslyThinBuffer &&
                activeGap > 0.20
            )
        );

    if (stallCandidate) {
        state.stallCandidateDuration +=
            deltaSec;
    } else {
        state.stallCandidateDuration = 0;
    }

    const stalled =
        state.stallCandidateDuration >= 0.35;

    if (stalled) {

        if (!state.isCurrentlyStalled) {

            state.totalStallEvents++;

            state.isCurrentlyStalled = true;

            state.lastStallAt =
                Date.now();
        }

        state.stallChainSec +=
            deltaSec;

        state.totalStallDuration +=
            deltaSec;

    } else {

        state.isCurrentlyStalled = false;

        state.stallChainSec = 0;
    }
}

/* =====================================================
   BUFFER UPDATE
===================================================== */

function updateBuffer() {

    const rawBuffer =
        getSafeBuffer(video);

    state.buffer =
        Math.max(
            0,
            rawBuffer
        );
}

/* =====================================================
   NETWORK TRENDS
===================================================== */

function computeTrends() {

    const tpTrend =

        state.deliveryRate -
        state.prevTp;

    const bufferTrend =

        state.buffer -
        state.prevBuffer;

    const rttTrend =

        state.rtt -
        state.prevRtt;

    state.prevTp =
        state.deliveryRate;

    state.prevBuffer =
        state.buffer;

    state.prevRtt =
        state.rtt;

    window.__tpTrend =
        tpTrend;

    window.__bufferTrend =
        bufferTrend;

    window.__rttTrend =
        rttTrend;

    return {

        tpTrend,

        bufferTrend,

        rttTrend
    };
}

/* =====================================================
   QOE
===================================================== */

function updateQoE() {

    const deltaStall =

        state.totalStallDuration -

        state.prevTotalStallDuration;

    state.prevTotalStallDuration =
        state.totalStallDuration;

    const startupTransitionLag =
        state.lastLevelSwitchSource === "algorithm_transition_lag" &&
        state.elapsedTestSec <= 20 &&
        Number(state.targetBitrate || 0) >
            Number(state.currentBitrate || 0);

    state.qoe =
        computeQoE({

            bitrate:
                state.currentBitrate,

            prevBitrate:
                startupTransitionLag
                    ? state.currentBitrate
                    : state.prevBitrate,

            stallTime:
                deltaStall,

            buffer:
                state.buffer,

            throughput:
                state.deliveryRate,

            rtt:
                state.rtt
        });

    if (!Array.isArray(state.qoeHistory)) {
        state.qoeHistory = [];
    }

    state.qoeHistory.push(state.qoe);

    if (state.qoeHistory.length > 30) {
        state.qoeHistory.shift();
    }

    state.prevBitrate =
        state.currentBitrate;
}

/* =====================================================
   UI
===================================================== */

function updateUI() {

    UI.bitrate.textContent =
        `${state.currentBitrate} kbps`;

    UI.targetBitrate.textContent =
        `${state.targetBitrate} kbps`;

    UI.buffer.textContent =
        `${state.buffer.toFixed(2)} s`;

    UI.throughput.textContent =
        `${state.deliveryRate.toFixed(0)} kbps`;

    UI.ping.textContent =
        `${state.rtt.toFixed(0)} ms`;

    UI.stalls.textContent =
        `${state.totalStallEvents}`;

    UI.switches.textContent =
        `${state.switchCount}`;

    UI.cpu.textContent =
        `${state.cpu.toFixed(1)} %`;

    UI.ram.textContent =
        `${state.ram.toFixed(1)} %`;

    UI.qoe.textContent =
        `${state.qoe.toFixed(1)}`;

    UI.stallChain.textContent =
        `${state.stallChainSec}s`;

    UI.inference.textContent =
        `${state.inferenceLatency.toFixed(2)} ms`;

    UI.status.textContent =

        state.isCurrentlyStalled

            ? 'STALLING'

            : 'PLAYING';

    UI.status.style.background =

        state.isCurrentlyStalled

            ? '#991b1b'

            : '#166534';
}

/* =====================================================
   SERVER METRICS
===================================================== */

async function fetchServerMetrics() {

    if (
        runtime.metricsRequestBusy
    ) {
        return;
    }

    runtime.metricsRequestBusy =
        true;

    try {

        const controller =
            new AbortController();

        const timeout =
            setTimeout(
                () => controller.abort(),
                1500
            );

        const res =
            await fetch(
                '/api/server-status',
                {
                    signal:
                        controller.signal
                }
            );

        clearTimeout(timeout);

        if (!res.ok) {
            return;
        }

        const stats =
            await res.json();

        state.cpu =
            stats.cpu_percent || 0;

        state.ram =
            stats.ram_percent || 0;

    } catch (err) {

        console.warn(
            'Server metrics failed:',
            err
        );

    } finally {

        runtime.metricsRequestBusy =
            false;
    }
}

/* =====================================================
   TELEMETRY EXPORT
===================================================== */

async function exportTelemetry(
    trends
) {

    if (
        runtime.telemetryExportBusy
    ) {
        return;
    }

    if (!state.sessionId) {

        console.warn(
            'Missing sessionId'
        );

        return;
    }

    runtime.telemetryExportBusy =
        true;

    try {

        const controller =
            new AbortController();

        const timeout =
            setTimeout(
                () => controller.abort(),
                1500
            );

        const traceSample =
            window.traceReplay?.current?.() || {};

        const traceInfo =
            window.traceReplay?.info?.() || {};

        const clientNow =
            Date.now();

        const clientPerfNow =
            performance.now();

        const recentQoe =
            Array.isArray(state.qoeHistory)
                ? state.qoeHistory.slice(-5)
                : [];

        const qoeRolling5 =
            recentQoe.length
                ? recentQoe.reduce(
                    (sum, item) => sum + item,
                    0
                ) / recentQoe.length
                : state.qoe;

        const qoeTrend =
            recentQoe.length >= 2
                ? recentQoe[recentQoe.length - 1] -
                    recentQoe[0]
                : 0;

        const res =
            await fetch(
            '/api/clientMetrics',
            {

                method: 'POST',

                signal:
                    controller.signal,

                headers: {
                    'Content-Type':
                        'application/json'
                },

                body: JSON.stringify({

                    experiment_id:
                        state.sessionId,

                    t:
                        state.elapsedTestSec,

                    sample_timestamp:
                        clientNow,

                    client_send_time:
                        clientNow,

                    client_monotonic_ms:
                        clientPerfNow,

                    telemetry_sample_perf_ms:
                        clientPerfNow,

                    trace_index:
                        traceInfo.index ?? 0,

                    trace_elapsed_sec:
                        traceInfo.elapsed ?? state.elapsedTestSec,

                    throughput:
                        state.deliveryRate,

                    trace_bw:
                        traceSample.bw ??
                        state.deliveryRate,

                    trace_latency:
                        traceSample.latency ??
                        state.rtt,

                    queue_delay_ms:
                        traceSample.queue_delay ??
                        traceSample.queueDelay ??
                        0,

                    jitter_ms:
                        traceSample.jitter ?? 0,

                    packet_loss:
                        traceSample.packet_loss ??
                        traceSample.loss ??
                        0,

                    cross_traffic:
                        traceSample.cross_traffic ?? 0,

                    bandwidth_est:
                        state.estimatedBandwidth,

                    buffer_s:
                        state.buffer,

                    raw_buffer_s:
                        state.rawBuffer,

                    rtt_ms:
                        state.rtt,

                    bitrate:
                        state.currentBitrate,

                    delivered_bitrate:
                        state.currentBitrate,

                    current_bitrate:
                        state.currentBitrate,

                    target_bitrate:
                        state.targetBitrate ||
                        state.lastAlgorithmBitrate ||
                        state.currentBitrate,

                    algorithm_target_bitrate:
                        state.lastAlgorithmBitrate ||
                        state.targetBitrate ||
                        state.currentBitrate,

                    target_delivered_gap_kbps:
                        (
                            state.targetBitrate ||
                            state.lastAlgorithmBitrate ||
                            state.currentBitrate
                        ) -
                        state.currentBitrate,

                    switches:
                        state.switchCount,

                    total_stall_events:
                        state.totalStallEvents,

                    total_stall_duration_s:
                        state.totalStallDuration,

                    current_stall_chain_s:
                        state.stallChainSec,

                    cpu_percent:
                        state.cpu,

                    ram_percent:
                        state.ram,

                    inference_latency_ms:
                        state.inferenceLatency,

                    tp_trend:
                        trends.tpTrend,

                    buffer_trend:
                        trends.bufferTrend,

                    rtt_trend:
                        trends.rttTrend,

                    qoe:
                        state.qoe,

                    qoe_rolling_5s:
                        qoeRolling5,

                    qoe_trend:
                        qoeTrend,

                    active_buffer_gap_s:
                        state.activeBufferGap,

                    active_buffer_start:
                        state.activeBufferStart,

                    active_buffer_end:
                        state.activeBufferEnd,

                    buffered_range_count:
                        Array.isArray(state.bufferedRanges)
                            ? state.bufferedRanges.length
                            : 0,

                    video_current_time:
                        video?.currentTime || 0,

                    video_ready_state:
                        video?.readyState || 0,

                    video_paused:
                        video?.paused ? 1 : 0,

                    startup_completed:
                        !!(
                            state.manifestParsed &&
                            state.firstFragmentBuffered &&
                            state.playbackStartedAt
                        ),

                    playback_progress_rate:
                        state.playbackProgressRate,

                    hls_warning_count:
                        state.hlsWarningCount,

                    hls_fatal_count:
                        state.hlsFatalCount,

                    hls_emergency_recovery_count:
                        state.hlsEmergencyRecoveryCount,

                    hls_default_abr_override_count:
                        state.hlsDefaultAbrOverrideCount,

                    hls_startup_manual_alignment_count:
                        state.hlsStartupManualAlignmentCount || 0,

                    hls_level_drift_guard_count:
                        state.hlsLevelDriftGuardCount,

                    hls_manual_level_drift_count:
                        state.hlsManualLevelDriftCount,

                    urgent_algorithm_downgrade_count:
                        state.urgentAlgorithmDowngradeCount || 0,

                    fast_algorithm_upgrade_count:
                        state.fastAlgorithmUpgradeCount || 0,

                    hls_auto_level_enabled:
                        state.hlsAutoLevelEnabled ? 1 : 0,

                    hls_manual_level:
                        state.hlsManualLevel ?? -2,

                    hls_load_level:
                        runtime.hlsInstance?.loadLevel ?? -2,

                    hls_next_load_level:
                        runtime.hlsInstance?.nextLoadLevel ?? -2,

                    hls_current_level:
                        runtime.hlsInstance?.currentLevel ?? -2,

                    last_algorithm_level:
                        state.lastAlgorithmLevel ?? -2,

                    last_algorithm_bitrate:
                        state.lastAlgorithmBitrate || 0,

                    last_algorithm_decision_source:
                        state.lastAlgorithmDecisionSource,

                    abr_decision_interval_ms:
                        runtime.abrDecisionIntervalMs || 1000,

                    last_algorithm_decision_age_ms:
                        state.lastAlgorithmDecisionAt
                            ? Date.now() - state.lastAlgorithmDecisionAt
                            : -1,

                    last_advanced_policy_bitrate:
                        state.lastAdvancedPolicyBitrate || 0,

                    last_advanced_policy_level:
                        state.lastAdvancedPolicyLevel ?? -2,

                    last_advanced_projected_download_time:
                        state.lastAdvancedProjectedDownloadTime || 0,

                    last_level_switch_source:
                        state.lastLevelSwitchSource,

                    level_switch_source_counts:
                        state.levelSwitchSourceCounts,

                    hls_warning_class_counts:
                        state.hlsWarningClassCounts,

                    last_hls_control_drift:
                        state.lastHlsControlDrift,

                    advanced_startup_bootstrap:
                        state.advancedStartupBootstrap || null,

                    ml_decision:
                        state.mlDecisionDebug
                })
            }
        );

        clearTimeout(timeout);

        if (!res.ok) {

            console.warn(
                'Telemetry export rejected:',
                res.status
            );
        }

    } catch (err) {

        console.warn(
            'Telemetry export failed:',
            err
        );

    } finally {

        runtime.telemetryExportBusy =
            false;
    }
}

/* =====================================================
   TELEMETRY LOOP
===================================================== */

export function startTelemetry() {

    if (
        runtime.telemetryInterval
    ) {

        clearInterval(
            runtime.telemetryInterval
        );
    }

    runtime.telemetryStartedAt =
        performance.now();

    runtime.lastTelemetryAt =
        runtime.telemetryStartedAt;

    runtime.lastTelemetrySecond =
        0;

    runtime.telemetryInterval =
        setInterval(() => {

            if (
                runtime.telemetryBusy
            ) {
                return;
            }

            runtime.telemetryBusy =
                true;

            try {

                const now =
                    performance.now();

                const deltaSec =
                    Math.max(
                        0.25,
                        Math.min(
                            2.5,
                            (
                                now -
                                runtime.lastTelemetryAt
                            ) / 1000
                        )
                    );

                runtime.lastTelemetryAt =
                    now;

                const elapsed =
                    Math.floor(
                        (
                            now -
                            runtime.telemetryStartedAt
                        ) / 1000
                    );

                state.elapsedTestSec =
                    Math.max(
                        runtime.lastTelemetrySecond + 1,
                        elapsed
                    );

                runtime.lastTelemetrySecond =
                    state.elapsedTestSec;

                updateBuffer();

                updateStallState(
                    deltaSec
                );

                updateQoE();

                const trends =
                    computeTrends();

                if (
                    now -
                    (runtime.lastServerMetricsAt || 0) >
                    5000
                ) {
                    runtime.lastServerMetricsAt =
                        now;

                    fetchServerMetrics()
                        .catch(err => {
                            console.warn(
                                'Async server metrics failed:',
                                err
                            );
                        });
                }

                updateUI();

                exportTelemetry(
                    trends
                ).catch(err => {

                    console.warn(
                        'Async telemetry export failed:',
                        err
                    );
                });

            } catch (err) {

                console.error(
                    'Telemetry loop failed:',
                    err
                );

            } finally {

                runtime.telemetryBusy =
                    false;
            }

        }, 1000);
}
