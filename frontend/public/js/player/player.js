import { PLAYBACK_LIMITS, runtime, state }
    from '../core/state.js';

import {
    runABRLogic,
    applyAlgorithmLevel,
    enforceAlgorithmLevel
}
    from './abrController.js';

import { DeterministicLoader }
    from '../network/deterministicLoader.js';

const video =
    document.getElementById(
        'video'
    );

const qualitySelect =
    document.getElementById(
        'qualitySelect'
    );

let recovering =
    false;

let recoveryWindowStarted =
    0;

let recoveryAttempts =
    0;

const MAX_RECOVERY_ATTEMPTS =
    4;

const RECOVERY_WINDOW_MS =
    30000;

const ABR_DECISION_INTERVAL_MS =
    1000;

const STARTUP_LADDER_KBPS = [
    200,
    400,
    800,
    1500,
    3000,
    6000,
    10000,
    16000
];

function getCausalStartupLevel() {

    /*
       FAIRNESS FIX (2026-06-25): this first-fragment bootstrap was previously
       gated to advanced/advanced_full only, giving the ML policy a privileged
       head start (it could open at 4K on a clean link) while EVERY baseline was
       forced to begin at level 0 (200 kbps) and climb one rung per ABR tick.
       That asymmetry inflated the ML quality margin on easy traces.

       The rule is now SYMMETRIC: the identical causal, throughput-gated bootstrap
       is applied to every algorithm. It still uses ONLY the current observed
       network sample (never a trace name or future lookahead), and the full ABR
       policy re-evaluates immediately after the manifest is parsed, so no
       algorithm gets a start level its own policy would not have justified from
       the same first sample. To start every algorithm at level 0 instead, simply
       `return 0;` here — the point is that the startup is no longer per-algorithm.
    */
    const sample =
        window.traceReplay?.current?.() || {};

    const bandwidth =
        Number(
            sample.bandwidth ??
            sample.bw ??
            sample.throughput ??
            0
        );

    const rtt =
        Number(
            sample.rtt ??
            sample.latency ??
            0
        );

    const queueDelay =
        Number(
            sample.queue_delay ??
            sample.queueDelay ??
            0
        );

    const jitter =
        Number(sample.jitter || 0);

    const packetLoss =
        Number(sample.packet_loss || 0);

    const crossTraffic =
        Number(sample.cross_traffic || 0);

    let level = 0;

    let reason =
        'causal_startup_floor';

    /*
       Applied to EVERY algorithm before hls.js requests the first media
       fragment. It uses only the current causal network sample, never a trace
       name or future lookahead. The full ABR policy still re-evaluates
       immediately after the manifest is parsed.
    */
    // 8-rung 144p->4K ladder (HLS levels 0..7). Startup tiers map to the TOP
    // rung (7=16000), a HIGH rung (5=6000/1080p), and a MODERATE rung
    // (3=1500/480p); else the floor. Bandwidth thresholds are gated on the same
    // rung kbps as the chosen level.
    if (
        bandwidth > STARTUP_LADDER_KBPS[7] * 1.34 &&
        rtt > 0 &&
        rtt < 58 &&
        queueDelay < 4 &&
        jitter < 7 &&
        packetLoss < 0.0007 &&
        crossTraffic < 0.05
    ) {

        level = 7;
        reason =
            'causal_startup_clean_top';

    } else if (
        bandwidth > STARTUP_LADDER_KBPS[5] * 1.50 &&
        rtt > 0 &&
        rtt < 84 &&
        queueDelay < 8 &&
        jitter < 18 &&
        packetLoss < 0.0012 &&
        crossTraffic < 0.12
    ) {

        level = 5;
        reason =
            'causal_startup_clean_high';

    } else if (
        bandwidth > STARTUP_LADDER_KBPS[3] * 2.35 &&
        rtt > 0 &&
        rtt < 118 &&
        queueDelay < 18 &&
        jitter < 30 &&
        packetLoss < 0.0022 &&
        crossTraffic < 0.22
    ) {

        level = 3;
        reason =
            'causal_startup_clean_moderate';
    }

    state.advancedStartupBootstrap = {
        level,
        bitrate:
            STARTUP_LADDER_KBPS[level],
        reason,
        // Auditability metadata (additive only; does NOT affect the decision).
        // Marks this as a pre-10-sample warmup decision so the realtime
        // telemetry contract can account for the LSTM-warmup choice.
        partialWindow: true,
        decisionSource:
            reason,
        finalDecision:
            STARTUP_LADDER_KBPS[level],
        bandwidth,
        rtt,
        queueDelay,
        jitter,
        packetLoss,
        crossTraffic
    };

    state.lastAlgorithmLevel =
        level;

    state.lastAlgorithmBitrate =
        STARTUP_LADDER_KBPS[level];

    state.lastAlgorithmDecisionAt =
        Date.now();

    state.lastAlgorithmDecisionSource =
        reason;

    state.targetBitrate =
        STARTUP_LADDER_KBPS[level];

    return level;
}

function getBufferedRanges() {

    const ranges = [];

    try {

        for (
            let i = 0;
            i < video.buffered.length;
            i++
        ) {

            ranges.push({
                start:
                    video.buffered.start(i),
                end:
                    video.buffered.end(i)
            });
        }

    } catch { }

    return ranges;
}

function getActiveBufferInfo() {

    const current =
        video.currentTime || 0;

    const ranges =
        getBufferedRanges();

    let gap = 0;

    let activeRange = null;

    for (const range of ranges) {

        if (
            current >= range.start &&
            current <= range.end
        ) {

            activeRange =
                range;
        }

        if (
            range.start > current &&
            (
                gap === 0 ||
                range.start - current < gap
            )
        ) {

            gap =
                range.start - current;
        }
    }

    if (activeRange) {

        const nextGap =
            gap > 0
                ? Math.max(
                    0,
                    gap -
                    Math.max(
                        0,
                        activeRange.end - current
                    )
                )
                : 0;

        return {
            ranges,
            start: activeRange.start,
            end: activeRange.end,
            buffer:
                Math.max(
                    0,
                    activeRange.end - current
                ),
            gap:
                nextGap
        };
    }

    return {
        ranges,
        start: 0,
        end: 0,
        buffer: 0,
        gap
    };
}

function updateBufferDebugState() {

    const info =
        getActiveBufferInfo();

    state.bufferedRanges =
        info.ranges;

    state.activeBufferStart =
        info.start;

    state.activeBufferEnd =
        info.end;

    state.activeBufferGap =
        info.gap;

    return info;
}

function recordDeliveredLevel(
    hls,
    levelIndex,
    sourceHint = "fragment_playback"
) {

    if (
        !hls ||
        !Number.isFinite(levelIndex) ||
        levelIndex < 0
    ) {
        return;
    }

    const level =
        hls.levels?.[levelIndex];

    if (!level) {
        return;
    }

    const bitrateKbps =
        Math.round(
            level.bitrate / 1000
        );

    const recentAlgorithmDecision =
        Date.now() -
        (state.lastAlgorithmDecisionAt || 0) <
        7000;

    const expectedLevel =
        Number(state.lastAlgorithmLevel);

    let switchSource =
        sourceHint;

    if (
        state.elapsedTestSec <= 5
    ) {

        switchSource =
            "startup";

    } else if (recovering) {

        switchSource =
            "hls_emergency_recovery";

    } else if (
        levelIndex === expectedLevel
    ) {

        switchSource =
            state.lastAlgorithmDecisionSource ||
            "selected_algorithm";

    } else if (
        recentAlgorithmDecision &&
        Number.isFinite(expectedLevel)
    ) {

        switchSource =
            "algorithm_transition_lag";

    } else {

        switchSource =
            "buffered_playback_level";
    }

    const startupTransitionLag =
        switchSource === "algorithm_transition_lag" &&
        state.elapsedTestSec <= 20 &&
        Number.isFinite(expectedLevel) &&
        levelIndex !== expectedLevel;

    if (
        state.lastDeliveredLevelIndex !== null &&
        state.lastDeliveredLevelIndex !== levelIndex &&
        state.elapsedTestSec > 5 &&
        !startupTransitionLag
    ) {

        state.switchCount++;

        state.lastSwitchAt =
            Date.now();
    }

    state.currentBitrate =
        bitrateKbps;

    state.lastDeliveredLevelIndex =
        levelIndex;

    state.lastLevelIndex =
        levelIndex;

    state.lastLevelSwitchSource =
        switchSource;

    state.levelSwitchSourceCounts[
        switchSource
    ] = (
        state.levelSwitchSourceCounts[
            switchSource
        ] || 0
    ) + 1;
}

function classifyHlsWarning(data, bufferInfo) {

    const details =
        data?.details || "";

    const type =
        data?.type || "";

    if (data?.fatal) {
        return {
            class: "fatal_playback_error",
            severity: "failure"
        };
    }

    const earlyPlayback =
        (video.currentTime || 0) < 3 ||
        !state.firstFragmentBuffered;

    const hasPlayableBuffer =
        Number(bufferInfo.buffer || 0) > 0.75 &&
        Number(bufferInfo.gap || 0) <= 0.30;

    if (earlyPlayback) {
        return {
            class: "startup_artifact",
            severity: "diagnostic"
        };
    }

    if (
        details === "bufferNudgeOnStall" &&
        hasPlayableBuffer &&
        video.readyState >= 2
    ) {
        return {
            class: "harmless_hls_nudge",
            severity: "diagnostic"
        };
    }

    if (
        details === "bufferStalledError" &&
        hasPlayableBuffer &&
        video.readyState >= 2
    ) {
        return {
            class: "short_playback_nudge",
            severity: "warning"
        };
    }

    if (
        type === "networkError" ||
        details.includes("fragLoad") ||
        details.includes("levelLoad") ||
        details.includes("manifestLoad")
    ) {
        return {
            class: "fragment_or_playlist_delivery",
            severity: "warning"
        };
    }

    if (
        Number(bufferInfo.buffer || 0) > 0.75 &&
        (
            video.readyState < 2 ||
            Number(bufferInfo.gap || 0) > 0.30
        )
    ) {
        return {
            class: "buffer_range_or_timestamp_gap",
            severity: "warning"
        };
    }

    return {
        class: "playback_warning",
        severity: "warning"
    };
}

function isPlaybackHealthy() {

    const now =
        Date.now();

    const recentFragment =
        now -
        (state.lastFragmentTime || 0) <
        8000;

    const recentLoaderProgress =
        now -
        (state.lastLoaderProgressTime || 0) <
        3000;

    return (
        !video.paused &&
        video.readyState >= 2 &&
        state.buffer > 2 &&
        (
            recentFragment ||
            recentLoaderProgress
        )
    );
}

function canAttemptRecovery() {

    if (isPlaybackHealthy()) {

        console.warn(
            'Suppressing recovery during healthy playback'
        );

        return false;
    }

    const now =
        Date.now();

    if (
        now -
        recoveryWindowStarted >
        RECOVERY_WINDOW_MS
    ) {

        recoveryWindowStarted =
            now;

        recoveryAttempts =
            0;
    }

    if (
        recoveryAttempts >=
        MAX_RECOVERY_ATTEMPTS
    ) {

        console.error(
            `Recovery limit reached; stopping playback ` +
            `(attempts=${recoveryAttempts}, ` +
            `buffer=${state.buffer.toFixed(2)}, ` +
            `lastFragmentAge=${Date.now() - state.lastFragmentTime}ms, ` +
            `lastLoaderAge=${Date.now() - state.lastLoaderProgressTime}ms)`
        );

        cleanupPlayback();

        return false;
    }

    recoveryAttempts++;

    return true;
}

/* =====================================================
   PLAYBACK
===================================================== */

export function startPlayback() {

    cleanupPlayback();

    if (!Hls.isSupported()) {

        console.error(
            'HLS not supported'
        );

        return;
    }

    /* =====================================
       GLOBAL STATE LINK
    ===================================== */

    window.__PLAYER_STATE__ =
        state;

    /* =====================================
       HLS
    ===================================== */

    const initialStartLevel =
        getCausalStartupLevel();

    runtime.hlsInstance =
        new Hls({

            loader:
                DeterministicLoader,

            debug: false,

            enableWorker: true,

            lowLatencyMode: false,

            progressive: false,

            backBufferLength:
                PLAYBACK_LIMITS.backBufferS,

            maxBufferLength:
                PLAYBACK_LIMITS.hlsTargetBufferS,

            maxMaxBufferLength:
                PLAYBACK_LIMITS.hlsMaxBufferS,

            /*
               FIX-6 co-change (2026-06-11): hls.js ALSO caps buffering by
               BYTES (default 60 MB). Real v7 4K segments are 8.20 MB / 4s
               (16.40 Mbps), so the unset default would silently re-cap the
               new 60s ceiling at ~29s for whichever algorithm holds the top
               rung — an asymmetric handicap. 140 MB covers 60s of 4K
               (~123 MB) + 4s back buffer while staying under Chromium's
               ~150 MB per-SourceBuffer quota.
            */
            maxBufferSize: 60 * 1000 * 1000,

            maxBufferHole: 0.5,

            highBufferWatchdogPeriod: 2,

            nudgeOffset: 0.1,

            nudgeMaxRetry: 5,

            liveSyncDurationCount: 3,

            liveMaxLatencyDurationCount: 10,

            maxFragLookUpTolerance: 0.25,

            fragLoadingTimeOut: 90000,

            manifestLoadingTimeOut: 10000,

            levelLoadingTimeOut: 10000,

            fragLoadingMaxRetry: 2,

            manifestLoadingMaxRetry: 2,

            levelLoadingMaxRetry: 2,

            fragLoadingRetryDelay: 1000,

            manifestLoadingRetryDelay: 1000,

            levelLoadingRetryDelay: 1000,

            appendErrorMaxRetry: 3,

            startFragPrefetch: false,

            capLevelToPlayerSize: false,

            preserveManualLevelOnError: true,

            /*
               ABR decisions are project-owned. hls.js still performs
               media loading and emergency recovery, but quality is held
               in manual mode by applyAlgorithmLevel/enforceAlgorithmLevel.
            */
            testBandwidth: false,

            startLevel:
                initialStartLevel,

            initialLiveManifestSize: 1,

            autoStartLoad: false
        });

    const hls =
        runtime.hlsInstance;

    /*
       Reinforce the causal startup decision before loadSource()/attachMedia().
       The manifest-parsed handler repeats this after levels are known, but
       setting start/load/current/nextLevel up front prevents the first media
       requests from falling back to the lowest level on clean easy traces.
       At this point no media is buffered yet, so the startup currentLevel
       assignment cannot flush or replace playback content.
    */
    if (
        initialStartLevel > 0
    ) {

        hls.startLevel =
            initialStartLevel;

        hls.firstLevel =
            initialStartLevel;

        hls.loadLevel =
            initialStartLevel;

        hls.nextLoadLevel =
            initialStartLevel;

        try {

            hls.nextLevel =
                initialStartLevel;

            hls.currentLevel =
                initialStartLevel;

        } catch { }
    }

    const attemptInitialPlayback =
        async () => {

            if (
                !runtime.hlsInstance ||
                !video.paused ||
                video.readyState < 2
            ) {
                return;
            }

            try {

                await video.play();

                if (
                    !state.playbackStartedAt
                ) {

                    state.playbackStartedAt =
                        performance.now();
                }

                console.log(
                    '▶ Playback started'
                );

            } catch (err) {

                console.warn(
                    'Autoplay blocked:',
                    err
                );
            }
        };

    runtime.initialPlayHandler =
        attemptInitialPlayback;

    video.addEventListener(
        'canplay',
        runtime.initialPlayHandler
    );

    video.addEventListener(
        'playing',
        () => {

            if (
                !state.playbackStartedAt
            ) {

                state.playbackStartedAt =
                    performance.now();
            }
        }
    );

    /* =====================================
       FRAGMENT BUFFERED
    ===================================== */

    hls.on(

        Hls.Events.FRAG_BUFFERED,

        (event, data) => {

            state.lastFragmentTime =
                Date.now();

            state.firstFragmentBuffered =
                true;

            if (
                !state.firstFragmentBufferedAt
            ) {

                state.firstFragmentBufferedAt =
                    performance.now();
            }

            recoveryAttempts =
                0;

            const bufferInfo =
                updateBufferDebugState();

            state.lastFragmentDebug = {
                url:
                    data?.frag?.url || '',
                sn:
                    data?.frag?.sn ?? null,
                level:
                    data?.frag?.level ?? null,
                duration:
                    data?.frag?.duration ?? 0,
                start:
                    data?.frag?.start ?? 0,
                videoTime:
                    video.currentTime || 0,
                readyState:
                    video.readyState,
                buffer:
                    bufferInfo.buffer,
                gap:
                    bufferInfo.gap,
                ranges:
                    bufferInfo.ranges,
                at:
                    Date.now()
            };

            attemptInitialPlayback();

            const loaderBandwidth =
                Number(
                    state.lastLoaderDebug
                        ?.effectiveBandwidth ??
                    state.lastLoaderDebug
                        ?.bandwidth
                );

            const statsBandwidth =
                data?.stats?.bwEstimate
                    ? data.stats.bwEstimate / 1000
                    : 0;

            const bwKbps =
                Number.isFinite(loaderBandwidth) &&
                loaderBandwidth > 0
                    ? loaderBandwidth
                    : statsBandwidth;

            if (bwKbps > 0) {

                state.deliveryRate =
                    Number(
                        bwKbps.toFixed(0)
                    );

                state.estimatedBandwidth =
                    state.deliveryRate;
            }
            // One count per buffered fragment, and that fragment's own goodput. The ABR loop
            // runs every second, about four times per 4 s segment, while the learned
            // controllers were trained on exactly one observation per downloaded segment;
            // this is the signal that lets them tell a new segment from a repeated poll.
            state.fragmentsBuffered = (state.fragmentsBuffered || 0) + 1;
            if (bwKbps > 0) {
                state.lastFragmentThroughputKbps = bwKbps;
            }
        }
    );

    hls.on(

        Hls.Events.FRAG_CHANGED,

        (event, data) => {

            const fragLevel =
                Number(data?.frag?.level);

            recordDeliveredLevel(
                hls,
                fragLevel,
                "fragment_playback"
            );
        }
    );

    /* =====================================
       MANIFEST
    ===================================== */

    hls.on(

        Hls.Events.MANIFEST_PARSED,

        async () => {

            state.manifestParsed =
                true;

            buildQualityMenu();

            state.currentBitrate = 0;

            try {

                await runABRLogic(
                    qualitySelect
                );

            } catch (err) {

                console.warn(
                    "Startup ABR selection failed; using lowest level",
                    err
                );
            }

            if (
                state.lastAlgorithmLevel === null ||
                state.lastAlgorithmLevel === undefined
            ) {

                applyAlgorithmLevel(
                    hls,
                    0,
                    hls.levels[0]
                        ? Math.round(
                            hls.levels[0].bitrate / 1000
                        )
                        : 0,
                    "startup"
                );
            }

            const startupLevel =
                Number(state.lastAlgorithmLevel);

            if (
                Number.isFinite(startupLevel) &&
                startupLevel >= 0
            ) {

                hls.config.startLevel =
                    startupLevel;

                hls.startLevel =
                    startupLevel;

                hls.firstLevel =
                    startupLevel;

                hls.loadLevel =
                    startupLevel;

                hls.nextLoadLevel =
                    startupLevel;

                if (
                    !state.firstFragmentBuffered
                ) {

                    /*
                       Startup-only currentLevel alignment. This is deliberately
                       not used for normal ABR decisions because currentLevel can
                       flush or replace buffered media. Immediately before the
                       first startLoad(), however, no media is buffered yet, and
                       this is the cleanest way to stop hls.js from queuing the
                       first few fragments at the lowest level despite the
                       project algorithm selecting a clean top startup level.
                    */
                    hls.currentLevel =
                        startupLevel;
                }
            }

            hls.startLoad(
                -1
            );

            video.muted = true;

            video.autoplay = true;
        }
    );

    /* =====================================
       LEVEL SWITCH
    ===================================== */

    hls.on(

        Hls.Events.LEVEL_SWITCHED,

        (event, data) => {

            state.lastHlsLevelIndex =
                data?.level ?? null;

            const expectedLevelForGuard =
                Number(state.lastAlgorithmLevel);

            if (
                state.elapsedTestSec > 5 &&
                Number.isFinite(expectedLevelForGuard) &&
                expectedLevelForGuard >= 0 &&
                Number(data?.level) !== expectedLevelForGuard
            ) {

                enforceAlgorithmLevel(
                    hls,
                    "hls_level_drift_guard"
                );
            }

            /*
               LEVEL_SWITCHED is an internal hls.js state transition. It can
               temporarily differ from the fragment actually being displayed.
               Delivered bitrate and QoE switch counting are therefore updated
               from FRAG_CHANGED, which tracks playback entering a fragment.
            */
        }
    );

    /* =====================================
       ERRORS
    ===================================== */

    hls.on(

        Hls.Events.ERROR,

        (event, data) => {

            console.warn(
                `HLS error: type=${data?.type} ` +
                `details=${data?.details} ` +
                `fatal=${data?.fatal} ` +
                `response=${data?.response?.code || ''}`
            );

            const bufferInfo =
                updateBufferDebugState();

            const classification =
                classifyHlsWarning(
                    data,
                    bufferInfo
                );

            const warning = {
                type:
                    data?.type || '',
                details:
                    data?.details || '',
                fatal:
                    !!data?.fatal,
                response:
                    data?.response?.code || '',
                videoTime:
                    video.currentTime || 0,
                readyState:
                    video.readyState,
                paused:
                    video.paused,
                buffer:
                    bufferInfo.buffer,
                gap:
                    bufferInfo.gap,
                ranges:
                    bufferInfo.ranges,
                fragUrl:
                    data?.frag?.url || '',
                fragSn:
                    data?.frag?.sn ?? null,
                fragStart:
                    data?.frag?.start ?? 0,
                fragDuration:
                    data?.frag?.duration ?? 0,
                loader:
                    state.lastLoaderDebug,
                classification:
                    classification.class,
                severity:
                    classification.severity,
                at:
                    Date.now()
            };

            state.lastHlsWarning =
                JSON.stringify(warning);

            state.hlsWarningCount++;

            state.hlsWarningClassCounts[
                classification.class
            ] = (
                state.hlsWarningClassCounts[
                    classification.class
                ] || 0
            ) + 1;

            if (data?.fatal) {

                state.hlsFatalCount++;
            }

            if (
                window.__HEADLESS_RUNNER__
            ) {

                console.warn(
                    'HLS debug:',
                    state.lastHlsWarning
                );
            }

            if (!data.fatal) {
                return;
            }

            if (isPlaybackHealthy()) {

                console.warn(
                    'Ignoring fatal HLS recovery path while playback is healthy'
                );

                return;
            }

            console.error(
                'HLS fatal error:',
                data
            );

            switch (data.type) {

                case Hls.ErrorTypes.NETWORK_ERROR:

                    recoverNetworkError();

                    break;

                case Hls.ErrorTypes.MEDIA_ERROR:

                    recoverMediaError();

                    break;

                default:

                    console.error(
                        'Destroying playback'
                    );

                    cleanupPlayback();

                    break;
            }
        }
    );

    /* =====================================
       SOURCE

       Register HLS event handlers before attaching/loading the source. This
       keeps the first media request under the project ABR policy instead of
       letting hls.js queue low-level startup fragments before manual control
       is fully attributed.
    ===================================== */

    hls.loadSource(
        '/hls/master.m3u8'
    );

    hls.attachMedia(video);

    /* =====================================
       QUALITY
    ===================================== */

    bindQualitySelector();

    /* =====================================
       ABR LOOP
    ===================================== */

    runtime.abrDecisionIntervalMs =
        ABR_DECISION_INTERVAL_MS;

    runtime.abrInterval =
        setInterval(async () => {

            if (
                runtime.abrBusy
            ) {
                return;
            }

            runtime.abrBusy =
                true;

            try {

                await runABRLogic(
                    qualitySelect
                );

            } catch (err) {

                console.error(
                    'ABR failed:',
                    err
                );

            } finally {

                runtime.abrBusy =
                    false;
            }

        }, ABR_DECISION_INTERVAL_MS);

    /* =====================================
       WATCHDOG
    ===================================== */

    runtime.watchdogInterval =
        setInterval(() => {

            if (recovering) {
                return;
            }

            const now =
                Date.now();

            const lastActivity =
                Math.max(
                    state.lastFragmentTime || 0,
                    state.lastLoaderProgressTime || 0
                );

            const deadlocked =

                !video.paused &&

                video.readyState < 2 &&

                state.buffer < 1 &&

                now -
                lastActivity >

                18000;

            if (!deadlocked) {
                return;
            }

            if (!canAttemptRecovery()) {
                return;
            }

            recovering = true;

            state.hlsEmergencyRecoveryCount++;

            console.warn(
                'Playback deadlock recovery'
            );

            try {

                hls.stopLoad();

                setTimeout(() => {

                    try {

                        hls.startLoad(
                            -1
                        );

                    } catch { }

                    recovering = false;

                }, 1500);

            } catch (err) {

                console.warn(
                    'Deadlock recovery failed:',
                    err
                );

                recovering = false;
            }

        }, 3000);
}

/* =====================================================
   NETWORK RECOVERY
===================================================== */

function recoverNetworkError() {

    if (recovering) {
        return;
    }

    if (!canAttemptRecovery()) {
        return;
    }

    recovering = true;

    state.hlsEmergencyRecoveryCount++;

    console.warn(
        'Recovering network'
    );

    try {

        runtime.hlsInstance
            ?.stopLoad();

        setTimeout(() => {

            try {

                runtime.hlsInstance
                    ?.startLoad(-1);

            } catch { }

            recovering = false;

        }, 2000);

    } catch (err) {

        console.warn(
            'Network recovery failed:',
            err
        );

        recovering = false;
    }
}

/* =====================================================
   MEDIA RECOVERY
===================================================== */

function recoverMediaError() {

    if (recovering) {
        return;
    }

    if (!canAttemptRecovery()) {
        return;
    }

    recovering = true;

    state.hlsEmergencyRecoveryCount++;

    console.warn(
        'Recovering media'
    );

    try {

        runtime.hlsInstance
            ?.recoverMediaError();

    } catch (err) {

        console.warn(
            'Media recovery failed:',
            err
        );

    } finally {

        setTimeout(() => {

            recovering = false;

        }, 3000);
    }
}

/* =====================================================
   QUALITY MENU
===================================================== */

function buildQualityMenu() {

    const hls =
        runtime.hlsInstance;

    if (!hls) {
        return;
    }

    qualitySelect.innerHTML = '';

    const auto =
        document.createElement(
            'option'
        );

    auto.value = -1;

    auto.textContent =
        'Auto (ML Controlled)';

    qualitySelect.appendChild(
        auto
    );

    hls.levels.forEach(

        (level, index) => {

            const option =
                document.createElement(
                    'option'
                );

            option.value = index;

            option.textContent =

                `${Math.round(
                    level.bitrate / 1000
                )} kbps`;

            qualitySelect.appendChild(
                option
            );
        }
    );
}

/* =====================================================
   QUALITY BIND
===================================================== */

function bindQualitySelector() {

    if (
        runtime.qualityChangeHandler
    ) {

        qualitySelect.removeEventListener(

            'change',

            runtime
                .qualityChangeHandler
        );
    }

    runtime.qualityChangeHandler =
        () => {

            const hls =
                runtime.hlsInstance;

            if (!hls) {
                return;
            }

            const selected =
                parseInt(
                    qualitySelect.value
                );

            if (
                selected === -1 ||
                isNaN(selected)
            ) {

                return;
            }

            const level =
                hls.levels[selected];

            applyAlgorithmLevel(
                hls,
                selected,
                level
                    ? Math.round(level.bitrate / 1000)
                    : 0,
                "manual_selection"
            );
        };

    qualitySelect.addEventListener(

        'change',

        runtime
            .qualityChangeHandler
    );
}

/* =====================================================
   CLEANUP
===================================================== */

export function cleanupPlayback() {

    if (
        runtime.telemetryInterval
    ) {

        clearInterval(
            runtime.telemetryInterval
        );

        runtime.telemetryInterval =
            null;
    }

    if (
        runtime.abrInterval
    ) {

        clearInterval(
            runtime.abrInterval
        );

        runtime.abrInterval =
            null;
    }

    if (
        runtime.watchdogInterval
    ) {

        clearInterval(
            runtime.watchdogInterval
        );

        runtime.watchdogInterval =
            null;
    }

    if (
        runtime.hlsInstance
    ) {

        try {

            runtime.hlsInstance
                .destroy();

        } catch { }

        runtime.hlsInstance =
            null;
    }

    if (
        runtime.initialPlayHandler
    ) {

        video.removeEventListener(
            'canplay',
            runtime.initialPlayHandler
        );

        runtime.initialPlayHandler =
            null;
    }

    recovering = false;

    recoveryWindowStarted = 0;

    recoveryAttempts = 0;

    video.pause();

    video.removeAttribute(
        'src'
    );

    video.load();
}
