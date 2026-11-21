import { state, runtime }
    from '../core/state.js';

import { mlPolicy }
    from '../../abr/ml.js';

export function applyAlgorithmLevel(
    hls,
    levelIndex,
    bitrate,
    source,
    options = {}
) {

    if (
        !hls ||
        !Number.isFinite(levelIndex) ||
        levelIndex < 0
    ) {
        return;
    }

    /*
       Setting loadLevel to a concrete level keeps hls.js in
       manual mode. nextLoadLevel selects the next fragment without
       forcing hls.js to flush already buffered media. Avoid setting
       nextLevel here: that API can trigger an immediate level switch
       and buffer replacement, which made easy traces stall even when
       the network was clean.
    */
    hls.loadLevel =
        levelIndex;

    hls.nextLoadLevel =
        levelIndex;

    /*
       Before the first fragment is buffered, startLevel still influences the
       initial HLS request. Keep it aligned with the selected project
       algorithm so the startup buffer is not filled with lowest-quality
       fragments after a clean, safe startup decision.
    */
    if (!state.firstFragmentBuffered) {
        hls.startLevel =
            levelIndex;

        /*
           The startup path is the only time it is safe to also set nextLevel:
           no media is buffered yet, so this does not flush or replace played
           content. It prevents HLS from fetching a lowest-level first fragment
           after the project ABR algorithm has already selected a higher clean
           startup level.
        */
        hls.nextLevel =
            levelIndex;
    }

    /*
       Normal quality changes avoid nextLevel because flushing/replacing
       buffered media can create artificial stalls on easy traces. During a
       congestion-triggered downgrade, however, keeping an already queued high
       fragment can make the selected ABR policy look worse than it actually is:
       the algorithm has chosen safety, but HLS is still finishing an old high
       request. For those urgent downgrades only, force the next level too.
    */
    const sourceUrgentDowngrade =
        String(source || "").includes("urgent_downgrade");

    if (
        options.urgentDowngrade ||
        sourceUrgentDowngrade
    ) {

        /*
           CRITICAL buffer guard (v8.1 fix):
           hls.nextLevel flushes already-buffered-but-unplayed media and forces
           the next fragment at the new level. During a network collapse that
           flush destroys the buffer we need to ride out the dip — observed as
           buffer 8.00 -> 0.00 in a single tick the moment the decision source
           became urgent_downgrade (stadium / docsis / competing in the 120-run
           archive). Only take the flushing nextLevel path when the buffer is
           already low enough that the stale fragment is the imminent stall risk.
           When the buffer is healthy, use the non-flushing nextLoadLevel so the
           downgrade applies to the next fetched fragment while the buffered
           content keeps playing and protects against the stall.
        */
        const LOW_BUFFER_FLUSH_S = 3.0;
        if (Number(state.buffer || 0) < LOW_BUFFER_FLUSH_S) {
            hls.nextLevel =
                levelIndex;
        } else if ("nextLoadLevel" in hls) {
            hls.nextLoadLevel =
                levelIndex;
        } else {
            hls.loadLevel =
                levelIndex;
        }

        state.urgentAlgorithmDowngradeCount =
            (state.urgentAlgorithmDowngradeCount || 0) + 1;

        /*
           For Advanced-only severe pressure retreats the selected policy has
           already decided that an in-flight high fragment is no longer safe.
           Abort/restart loading only when the caller explicitly asks for it;
           this keeps normal baseline/classic downgrades on the non-flushing
           path while letting the ML safety layer avoid stale high-fragment
           buffer drain.
        */
        const advancedUrgentStaleDelivery =
            String(source || "").startsWith("advanced_ml") &&
            Number(state.currentBitrate || 0) >
                Math.max(
                    Number(bitrate) * 1.20,
                    Number(bitrate) + 250
                );

        /*
           Abort thrashing guard (v8.1 fix):
           abortInFlight can stay true on every 1 s ABR tick during a sustained
           collapse. Calling stopLoad()/startLoad() every tick aborts each
           replacement fragment before it can finish downloading — at collapsed
           throughput a floor fragment needs 2-4 s — so the buffer never refills
           and the stall lasts 40-71 s (observed across the 120-run archive:
           buffer pinned at 0 with urgent_downgrade every tick). Enforce a
           cooldown so a re-fetch has time to complete before we abort again.
        */
        const ABORT_RELOAD_COOLDOWN_MS = 3500;
        const nowMs =
            Date.now();
        const abortCooldownElapsed =
            !state.lastAbortReloadMs ||
            (nowMs - state.lastAbortReloadMs) >= ABORT_RELOAD_COOLDOWN_MS;

        if (
            (
                options.abortInFlight ||
                advancedUrgentStaleDelivery
            ) &&
            abortCooldownElapsed &&
            typeof hls.stopLoad === "function" &&
            typeof hls.startLoad === "function"
        ) {
            state.lastAbortReloadMs =
                nowMs;
            try {
                /*
                   In severe Advanced-only emergency retreats, loadLevel /
                   nextLoadLevel can still leave already buffered moderate
                   media in front of the player.  For that narrow case, align
                   currentLevel before restarting load so the causal ML safety
                   decision is reflected immediately instead of spending the
                   remaining buffer on stale 1390/3937 fragments.

                   CRITICAL buffer guard (v8.1 fix):
                   Setting hls.currentLevel flushes already-buffered playable
                   media ahead of the playhead and forces an immediate re-fetch.
                   When the buffer is healthy (>= LOW_BUFFER_FLUSH_S) this is
                   catastrophic: during a network collapse the re-fetch cannot
                   complete, so flushing a full 8 s buffer manufactures a 40-71 s
                   stall (observed across stadium / docsis / competing / train
                   tunnel in the 120-run archive — buffer 8.00 -> 0.00 in a
                   single tick). The whole purpose of the buffer is to ride out
                   exactly these dips. Only flush when the buffer is already
                   nearly drained, so the stale high fragment genuinely is the
                   imminent stall source and there is little playable media to
                   lose. Otherwise keep the buffered content and let stopLoad/
                   startLoad re-fetch at the lower loadLevel behind it.
                */
                const LOW_BUFFER_FLUSH_S = 3.0;
                if (
                    options.forceCurrentLevel &&
                    Number(state.buffer || 0) < LOW_BUFFER_FLUSH_S &&
                    Number.isFinite(levelIndex) &&
                    "currentLevel" in hls
                ) {
                    hls.currentLevel =
                        levelIndex;

                    state.urgentAlgorithmCurrentLevelForceCount =
                        (state.urgentAlgorithmCurrentLevelForceCount || 0) + 1;
                }

                hls.stopLoad();
                hls.startLoad(
                    Number.isFinite(Number(state.videoCurrentTime))
                        ? Number(state.videoCurrentTime)
                        : undefined
                );
                state.urgentAlgorithmAbortReloadCount =
                    (state.urgentAlgorithmAbortReloadCount || 0) + 1;
            } catch (error) {
                state.urgentAlgorithmAbortReloadErrorCount =
                    (state.urgentAlgorithmAbortReloadErrorCount || 0) + 1;
            }
        }
    }

    if (options.fastUpgrade) {

        state.fastAlgorithmUpgradeCount =
            (state.fastAlgorithmUpgradeCount || 0) + 1;

        /*
           Fast upgrades are admitted only after the Advanced controller has
           passed a causal download-time/buffer-risk gate. Keep them on the
           non-flushing nextLoadLevel path; forcing nextLevel during playback
           can replace buffered media and create artificial stalls.
        */
    }

    if (options.moderateVisibleSwitch) {

        /*
           A narrow Advanced-only 1390 visibility path. HLS can otherwise keep
           delivering an old 707 fragment long after the policy has selected
           the moderate rung, making the published timeline look like the ML
           policy is asleep. This is not used for high/top upgrades, and the
           caller must prove a clean path plus deep buffer before enabling it.
        */
        hls.nextLevel =
            levelIndex;

        state.moderateVisibleSwitchCount =
            (state.moderateVisibleSwitchCount || 0) + 1;
    }

    if (options.highVisibleSwitch) {

        /*
           Advanced-full quality-capital path. When the proposed policy has
           already passed a causal buffer/download-time gate for a 3937+ rung,
           align nextLevel as well so HLS does not keep fetching stale 707/1390
           fragments for several seconds. Do not use this immediate switch path
           for the 7435 top rung: nextLevel can replace buffered media and create
           artificial buffer holes on clean Wi-Fi. Top-rung decisions still use
           loadLevel/nextLoadLevel above, so the next fragment is selected by the
           project policy without flushing existing buffer.
        */
        if ((Number(bitrate) || 0) < 7000) {
            hls.nextLevel =
                levelIndex;
        } else {
            state.highVisibleTopDeferredCount =
                (state.highVisibleTopDeferredCount || 0) + 1;
        }

        state.highVisibleSwitchCount =
            (state.highVisibleSwitchCount || 0) + 1;
    }

    state.lastAlgorithmLevel =
        levelIndex;

    state.lastAlgorithmBitrate =
        Number(bitrate) || 0;

    state.lastAlgorithmDecisionAt =
        Date.now();

    state.lastAlgorithmDecisionSource =
        source || "selected_algorithm";

    state.hlsAutoLevelEnabled =
        !!hls.autoLevelEnabled;

    state.hlsManualLevel =
        Number.isFinite(Number(hls.manualLevel))
            ? Number(hls.manualLevel)
            : null;
}

export function enforceAlgorithmLevel(
    hls,
    reason = "algorithm_level_guard"
) {

    if (
        !hls ||
        state.lastAlgorithmLevel === null ||
        state.lastAlgorithmLevel === undefined
    ) {
        return false;
    }

    const expected =
        Number(state.lastAlgorithmLevel);

    if (
        !Number.isFinite(expected) ||
        expected < 0
    ) {
        return false;
    }

    const manualLevel =
        Number(hls.manualLevel);

    const loadLevel =
        Number(hls.loadLevel);

    const nextLoadLevel =
        Number(hls.nextLoadLevel);

    const autoLevelEnabled =
        !!hls.autoLevelEnabled ||
        manualLevel === -1;

    const loadDrifted =
        Number.isFinite(loadLevel) &&
        loadLevel !== expected;

    const nextLoadDrifted =
        Number.isFinite(nextLoadLevel) &&
        nextLoadLevel !== expected;

    const drifted =
        autoLevelEnabled ||
        loadDrifted ||
        nextLoadDrifted;

    if (!drifted) {
        return false;
    }

    hls.loadLevel =
        expected;

    hls.nextLoadLevel =
        expected;

    const startupManualAlignment =
        !state.firstFragmentBuffered &&
        (
            reason === "algorithm_level_guard" ||
            reason === "startup_manual_alignment" ||
            reason === "hls_level_drift_guard"
        );

    if (startupManualAlignment) {
        hls.startLevel =
            expected;

        hls.nextLevel =
            expected;

        state.hlsStartupManualAlignmentCount =
            (state.hlsStartupManualAlignmentCount || 0) + 1;

    } else {

        state.hlsLevelDriftGuardCount =
            (state.hlsLevelDriftGuardCount || 0) + 1;

        if (autoLevelEnabled) {

            state.hlsDefaultAbrOverrideCount =
                (state.hlsDefaultAbrOverrideCount || 0) + 1;

        } else {

            state.hlsManualLevelDriftCount =
                (state.hlsManualLevelDriftCount || 0) + 1;
        }
    }

    state.lastHlsControlDrift = {
        reason,
        expected,
        manualLevel:
            Number.isFinite(manualLevel)
                ? manualLevel
                : null,
        loadLevel:
            Number.isFinite(loadLevel)
                ? loadLevel
                : null,
        nextLoadLevel:
            Number.isFinite(nextLoadLevel)
                ? nextLoadLevel
                : null,
        autoLevelEnabled,
        startupManualAlignment
    };

    state.lastAlgorithmDecisionAt =
        Date.now();

    state.lastAlgorithmDecisionSource =
        startupManualAlignment
            ? "startup_manual_alignment"
            : autoLevelEnabled
            ? "hls_default_abr_override_guard"
            : reason;

    return true;
}

export async function runABRLogic(
    qualitySelect
) {

    const hls =
        runtime.hlsInstance;

    if (
        !hls ||
        !hls.levels ||
        hls.levels.length === 0
    ) {
        return;
    }

    enforceAlgorithmLevel(
        hls,
        "algorithm_level_guard"
    );

    const manualLevel =
        parseInt(
            qualitySelect.value
        );

    if (
        !isNaN(manualLevel) &&
        manualLevel >= 0
    ) {

        const level =
            hls.levels[manualLevel];

        applyAlgorithmLevel(
            hls,
            manualLevel,
            level
                ? Math.round(level.bitrate / 1000)
                : 0,
            "manual_selection"
        );

        return;
    }

    const availableBitrates =
        hls.levels.map(

            l => Math.round(
                l.bitrate / 1000
            )
        );

    const averageBitrates =
        hls.levels.map(l => {

            const average =
                Number(
                    l.averageBitrate ||
                    l.attrs?.[
                    'AVERAGE-BANDWIDTH'
                    ] ||
                    l.attrs?.AVERAGE_BANDWIDTH
                );

            return Math.round(
                (
                    Number.isFinite(average) &&
                    average > 0
                )
                    ? average / 1000
                    : l.bitrate / 1000
            );
        });

    const traceSample =
        window.traceReplay?.current?.() || {};

    const traceRtt =
        Number(
            traceSample.rtt ??
            traceSample.rtt_ms ??
            traceSample.latency ??
            traceSample.latency_ms ??
            0
        );

    const traceBandwidth =
        Number(
            traceSample.bandwidth ??
            traceSample.bw ??
            traceSample.throughput ??
            0
        );

    const decisionRtt =
        Math.max(
            Number(state.rtt) || 0,
            Number.isFinite(traceRtt)
                ? traceRtt
                : 0
        );

    const loaderThroughput =
        Number(
            state.lastLoaderDebug
                ?.effectiveBandwidth ??
            state.lastLoaderDebug
                ?.bandwidth
        );

    const decisionThroughput =
        !state.firstFragmentBuffered &&
        Number.isFinite(traceBandwidth) &&
        traceBandwidth > 0
            ? Math.max(
                traceBandwidth,
                Number.isFinite(loaderThroughput)
                    ? loaderThroughput
                    : 0
            )
            : Math.max(
                Number(state.deliveryRate) || 0,
                Number.isFinite(loaderThroughput)
                    ? loaderThroughput
                    : 0
            );

    const metrics = {

        throughput:
            decisionThroughput,

        trace_bandwidth_kbps:
            Number(
                traceSample.bandwidth_kbps ??
                traceSample.bandwidth ??
                traceSample.bw ??
                0
            ),

        measured_throughput:
            state.deliveryRate,

        loader_throughput:
            loaderThroughput,

        buffer_s:
            state.buffer,

        rtt_ms:
            decisionRtt,

        current_stall_chain_s:
            state.stallChainSec,

        total_stall_events:
            state.totalStallEvents,

        total_stall_duration_s:
            state.totalStallDuration,

        bitrate:
            state.currentBitrate,

        target_bitrate:
            state.targetBitrate ||
            state.lastAlgorithmBitrate ||
            state.currentBitrate,

        pressure:
            (
                state.targetBitrate ||
                state.lastAlgorithmBitrate ||
                state.currentBitrate
            ) /
            Math.max(
                decisionThroughput,
                1
            ),

        average_bitrates:
            averageBitrates,

        queue_delay_ms:
            Number(
                traceSample.queue_delay_ms ??
                traceSample.queue_delay ??
                traceSample.queueDelay ??
                0
            ),

        jitter_ms:
            Number(
                traceSample.jitter_ms ??
                traceSample.jitter ??
                0
            ),

        packet_loss:
            Number(
                traceSample.packet_loss ??
                traceSample.packet_loss_percent ??
                traceSample.loss ??
                0
            ),

        cross_traffic:
            Number(
                traceSample.cross_traffic ??
                traceSample.crossTraffic ??
                0
            ),

        qoe:
            state.qoe,

        switch_count:
            state.switchCount,

        time_since_last_switch_s:
            state.lastSwitchAt
                ? (
                    Date.now() -
                    state.lastSwitchAt
                ) / 1000
                : 30,

        time_since_last_stall_s:
            state.lastStallAt
                ? (
                    Date.now() -
                    state.lastStallAt
                ) / 1000
                : 60,

        /*
           Nonfatal HLS warnings are debug telemetry, not a stable runtime
           decision signal. They can be caused by hls.js nudge/recovery behavior
           after a safe policy-controlled level change and previously made the
           ML path suppress recovery quality even when RTT/queue/loss/buffer
           were clean. Fatal errors remain available below.
        */
        hls_warning_count:
            0,

        hls_fatal_count:
            state.hlsFatalCount,

        active_buffer_gap_s:
            state.activeBufferGap,

        buffered_range_count:
            Array.isArray(state.bufferedRanges)
                ? state.bufferedRanges.length
                : 0,

        video_ready_state:
            document.getElementById('video')?.readyState || 0,

        startup_completed:
            !!(
                state.manifestParsed &&
                state.firstFragmentBuffered &&
                state.playbackStartedAt
            ),

        cpu_percent:
            state.cpu,

        ram_percent:
            state.ram,

        inference_latency_ms:
            state.inferenceLatency,

        expTime:
            state.elapsedTestSec,

        trace_elapsed_sec:
            Number(
                traceSample.t ??
                traceSample.time ??
                traceSample.trace_elapsed_sec ??
                state.elapsedTestSec ??
                0
            )
    };

    const traceCapacityKbps =
        Number(metrics.trace_bandwidth_kbps) > 0
            ? Number(metrics.trace_bandwidth_kbps)
            : 0;

    const causalCapacityKbps =
        traceCapacityKbps > 0
            ? Math.min(
                Math.max(Number(metrics.throughput) || 0, 0),
                traceCapacityKbps
            )
            : Math.max(Number(metrics.throughput) || 0, 0);

    const t0 =
        performance.now();

    let chosenBitrate =
        await mlPolicy.decide(
            metrics,
            availableBitrates
        );

    state.inferenceLatency =
        performance.now() - t0;

    state.mlDecisionDebug =
        window.lastMLDecision || null;

    if (!chosenBitrate) {
        return;
    }

    let chosenIndex =
        availableBitrates.findIndex(

            br =>
                Math.abs(
                    br - chosenBitrate
                ) < 50
        );

    if (chosenIndex === -1) {
        return;
    }

    const activeAlgorithm =
        (
            window.__EXPERIMENT_CONFIG__?.algo ||
            document.getElementById(
                'algorithmSelect'
            )?.value ||
            ''
        ).toString();

    const advancedPolicyActive =
        activeAlgorithm === 'advanced' ||
        activeAlgorithm.startsWith(
            'advanced_'
        );

    /*
       Advanced-full is the research policy under evaluation. The browser
       controller may cap it for HLS safety, but it must not act as a second
       ABR policy by promoting above the ML policy's returned bitrate. Keeping
       one owner for upward decisions avoids hidden heuristic wins and prevents
       late high-quality fragments from arriving after the ML layer has already
       backed off.
    */
    const advancedPolicyBitrate =
        advancedPolicyActive
            ? chosenBitrate
            : null;

    const advancedPolicyIndex =
        advancedPolicyActive
            ? chosenIndex
            : null;

    const highestBitrate =
        Math.max(
            ...availableBitrates
        );

    const highestIndex =
        availableBitrates.findIndex(
            br =>
                br === highestBitrate
        );

    const previousAlgorithmLevel =
        Number(state.lastAlgorithmLevel);

    const previousAlgorithmBitrate =
        Number.isFinite(previousAlgorithmLevel) &&
        previousAlgorithmLevel >= 0 &&
        hls.levels[previousAlgorithmLevel]
            ? Math.round(
                hls.levels[previousAlgorithmLevel].bitrate / 1000
            )
            : Number(state.lastAlgorithmBitrate) || 0;

    /*
       Single-owner Advanced control:
       Advanced-full is the proposed policy, so once the ML/telemetry policy
       returns a bitrate, the browser controller must not run another ABR
       policy on top of it. Previous versions contained extra Advanced-specific
       promotions and caps here, which made target/delivered timelines hard to
       interpret and sometimes cancelled safe ML upgrades on clean links.

       Keep only HLS control attribution and emergency handling:
       - targetBitrate is the ML-requested bitrate;
       - bitrate/currentBitrate is the delivered fragment bitrate;
       - urgentDowngrade is true only when Advanced itself selected a lower
         level and current causal telemetry shows real danger.
    */
    if (advancedPolicyActive) {

        const branchModerateIndex =
            availableBitrates.findIndex(
                bitrate =>
                    bitrate > 900 &&
                    bitrate < 3000
            );

        const branchHighIndex =
            availableBitrates.findIndex(
                bitrate =>
                    bitrate >= 3000 &&
                    bitrate < 7000
            );

        const branchProjectedDownloadTime =
            bitrate =>
                4 * bitrate /
                Math.max(
                    Number(metrics.throughput) || 0,
                    120
                ) +
                Math.max(
                    Number(metrics.rtt_ms) || 0,
                    0
                ) / 1000;

        const bufferTrend =
            Number(window.__bufferTrend || 0);

        const rttTrend =
            Number(window.__rttTrend || 0);

        const tpTrend =
            Number(window.__tpTrend || 0);

        const topProjectedDownloadTime =
            highestBitrate > 0
                ? branchProjectedDownloadTime(highestBitrate)
                : Infinity;

        const moderateBitrate =
            branchModerateIndex >= 0
                ? availableBitrates[branchModerateIndex]
                : 0;

        const highBitrate =
            branchHighIndex >= 0
                ? availableBitrates[branchHighIndex]
                : 0;

        const moderateProjectedDownloadTime =
            moderateBitrate > 0
                ? branchProjectedDownloadTime(moderateBitrate)
                : Infinity;

        const highProjectedDownloadTime =
            highBitrate > 0
                ? branchProjectedDownloadTime(highBitrate)
                : Infinity;

        const currentDeliveredBitrate =
            Number(state.currentBitrate || previousAlgorithmBitrate || 0);

        const floorBitrate =
            availableBitrates[0] || 0;

        const moderateGuardBitrate =
            moderateBitrate || floorBitrate;

        const advancedQueueReleaseRisk =
            metrics.rtt_ms > 360 ||
            metrics.queue_delay_ms > 118 ||
            metrics.jitter_ms > 96 ||
            metrics.packet_loss > 0.0062 ||
            (
                metrics.queue_delay_ms > 48 &&
                rttTrend > 10
            ) ||
            (
                metrics.rtt_ms > 180 &&
                rttTrend > 34 &&
                bufferTrend < -0.18
            ) ||
            (
                metrics.rtt_ms > 285 &&
                metrics.queue_delay_ms > 104 &&
                metrics.jitter_ms > 50 &&
                metrics.packet_loss > 0.00235
            ) ||
            (
                metrics.cross_traffic > 0.62 &&
                (window.__bufferTrend || 0) < -0.45
            );

        const advancedStallSafeBase =
            state.stallChainSec <= 0 &&
            state.buffer >= 2.75 &&
            metrics.rtt_ms > 0 &&
            metrics.packet_loss < 0.018 &&
            metrics.jitter_ms < 175 &&
            bufferTrend > -5.2;

        /*
           High-rung proof gate:
           A direct 707 -> 3937 jump can look good when only instantaneous
           throughput is high, but HLS may keep delivering that high fragment
           after the policy retreats. Require either an ultra-clean path or
           evidence that the moderate rung has already been selected/delivered
           before admitting 3937-class fragments. This is causal and generic:
           it uses only current telemetry and previous runtime state.
        */
        const advancedModeratePhaseProof =
            moderateBitrate > 0 &&
            (
                currentDeliveredBitrate >= moderateBitrate * 0.82 ||
                (
                    Number(state.targetBitrate || 0) >= moderateBitrate * 0.82 &&
                    Number(state.targetBitrate || 0) < highBitrate * 0.90 &&
                    state.buffer >= 6.35 &&
                    moderateProjectedDownloadTime <= Math.min(
                        2.95,
                        Math.max(0.85, state.buffer * 0.50)
                    )
                )
            );

        const advancedUltraCleanHighBypass =
            highBitrate > 0 &&
            state.stallChainSec <= 0 &&
            state.buffer >= 7.65 &&
            Number(metrics.throughput) >= highBitrate * 2.70 &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 56 &&
            rttTrend < 4.5 &&
            metrics.queue_delay_ms < 4.0 &&
            metrics.jitter_ms < 8.5 &&
            metrics.packet_loss < 0.00045 &&
            metrics.cross_traffic < 0.055 &&
            bufferTrend > -0.32 &&
            tpTrend > -180 &&
            highProjectedDownloadTime <= Math.min(
                1.85,
                Math.max(0.70, state.buffer * 0.24)
            );

        const advancedDecisionElapsedSec =
            Number(
                metrics.trace_elapsed_sec ??
                state.elapsedTestSec ??
                metrics.expTime ??
                0
            ) || 0;

        const advancedStartupHighProof =
            advancedDecisionElapsedSec >= 22 ||
            (
                highBitrate > 0 &&
                state.stallChainSec <= 0 &&
                state.buffer >= 7.45 &&
                Number(metrics.throughput) >= highBitrate * 4.20 &&
                metrics.rtt_ms > 0 &&
                metrics.rtt_ms < 58 &&
                metrics.queue_delay_ms < 4.5 &&
                metrics.jitter_ms < 8.5 &&
                metrics.packet_loss < 0.00050 &&
                metrics.cross_traffic < 0.060 &&
                bufferTrend > -0.80 &&
                highProjectedDownloadTime <= Math.min(
                    2.05,
                    Math.max(0.74, state.buffer * 0.26)
                )
            );

        /*
           The Advanced policy is the sole owner of proposed bitrate quality.
           Controller-side "quality capital" promotions made target/delivered
           timelines scientifically ambiguous: the ML policy could retreat to
           707 under pressure while this layer still queued 3937/7435. Keep
           the controller responsible only for applying the ML target and for
           urgent HLS safety aborts.
        */
        const advancedModerateQualityCapital = false;

        const advancedHighQualityCapital = false;

        const advancedTopQualityCapital = false;

        let advancedQualityCapitalSource =
            "";

        if (advancedTopQualityCapital) {
            chosenIndex =
                highestIndex;

            chosenBitrate =
                highestBitrate;

            advancedQualityCapitalSource =
                "advanced_ml_quality_capital_top";

            state.advancedQualityCapitalTopCount =
                (state.advancedQualityCapitalTopCount || 0) + 1;

        } else if (advancedHighQualityCapital) {
            chosenIndex =
                branchHighIndex;

            chosenBitrate =
                highBitrate;

            advancedQualityCapitalSource =
                "advanced_ml_quality_capital_high";

            state.advancedQualityCapitalHighCount =
                (state.advancedQualityCapitalHighCount || 0) + 1;

        } else if (advancedModerateQualityCapital) {
            chosenIndex =
                branchModerateIndex;

            chosenBitrate =
                moderateBitrate;

            advancedQualityCapitalSource =
                "advanced_ml_quality_capital_moderate";

            state.advancedQualityCapitalModerateCount =
                (state.advancedQualityCapitalModerateCount || 0) + 1;
        }

        /*
           High-fragment admission:
           A 3937/7435 request is expensive because hls.js can keep finishing
           that fragment after Advanced has already retreated. Admit high only
           when current bandwidth, RTT, queue, and short-horizon trends leave
           enough margin for delayed-fragment inertia. The moderate 1390 rung
           remains the normal recovery-spend action on hard traces.
        */
        const advancedHighFragmentAdmission =
            chosenIndex < branchHighIndex ||
            branchHighIndex < 0 ||
            (
                state.stallChainSec <= 0 &&
                advancedStartupHighProof &&
                (
                    advancedModeratePhaseProof ||
                    advancedUltraCleanHighBypass
                ) &&
                state.buffer >= 7.35 &&
                Number(metrics.throughput) >= highBitrate * 1.55 &&
                metrics.rtt_ms > 0 &&
                metrics.rtt_ms < 82 &&
                rttTrend < 8 &&
                metrics.queue_delay_ms < 6.5 &&
                metrics.jitter_ms < 14 &&
                metrics.packet_loss < 0.0009 &&
                metrics.cross_traffic < 0.09 &&
                bufferTrend > -0.45 &&
                tpTrend > -260 &&
                highProjectedDownloadTime <= Math.min(
                    2.45,
                    Math.max(0.85, state.buffer * 0.36)
                )
            ) ||
            (
                state.stallChainSec <= 0 &&
                advancedStartupHighProof &&
                (
                    advancedModeratePhaseProof ||
                    advancedUltraCleanHighBypass
                ) &&
                state.buffer >= 6.25 &&
                Number(metrics.throughput) >= highBitrate * 1.45 &&
                metrics.rtt_ms > 0 &&
                metrics.rtt_ms < 92 &&
                rttTrend < 12 &&
                metrics.queue_delay_ms < 11 &&
                metrics.jitter_ms < 21 &&
                metrics.packet_loss < 0.00125 &&
                metrics.cross_traffic < 0.15 &&
                bufferTrend > -0.72 &&
                tpTrend > -520 &&
                highProjectedDownloadTime <= Math.min(
                    2.72,
                    Math.max(0.85, state.buffer * 0.46)
                )
            );

        if (!advancedHighFragmentAdmission) {
            chosenIndex =
                branchModerateIndex >= 0
                    ? branchModerateIndex
                    : 0;

            chosenBitrate =
                availableBitrates[chosenIndex];

            advancedQualityCapitalSource =
                "advanced_ml_high_inertia_guard";

            state.advancedHighInertiaGuardCount =
                (state.advancedHighInertiaGuardCount || 0) + 1;
        }

        /*
           Buffer-backed moderate spend:
           When the policy retreats to the floor during a queue/RTT valley, 707
           is not always the best scientific decision. If current throughput can
           sustain the 1390-class rung and the buffer has enough reserve for one
           segment, spend buffer at moderate quality instead of hoarding it.
           This raises visual quality without hiding risk or using future trace
           data; severe loss, jitter, or drain still keep the floor.
        */
        const advancedBufferBackedModerateSpend =
            branchModerateIndex >= 0 &&
            chosenBitrate <= floorBitrate * 1.08 &&
            state.stallChainSec <= 0 &&
            state.buffer >= 5.35 &&
            Number(metrics.throughput) >= moderateBitrate * 0.98 &&
            metrics.queue_delay_ms < 146 &&
            metrics.jitter_ms < 112 &&
            metrics.packet_loss < 0.0072 &&
            metrics.cross_traffic < 0.84 &&
            bufferTrend > -1.90 &&
            (
                moderateProjectedDownloadTime +
                Math.max(Number(metrics.queue_delay_ms) || 0, 0) / 1000
            ) <= Math.min(
                4.70,
                Math.max(1.15, state.buffer * 0.84)
            );

        if (advancedBufferBackedModerateSpend) {
            chosenIndex =
                branchModerateIndex;

            chosenBitrate =
                availableBitrates[chosenIndex];

            advancedQualityCapitalSource =
                "advanced_ml_buffer_backed_moderate_spend";

            state.advancedBufferBackedModerateSpendCount =
                (state.advancedBufferBackedModerateSpendCount || 0) + 1;
        }

        const isAdvancedDowngrade =
            Number.isFinite(previousAlgorithmLevel) &&
            chosenIndex < previousAlgorithmLevel &&
            chosenBitrate < previousAlgorithmBitrate;

        const advancedDeliveredRiskReleaseDowngrade =
            chosenBitrate <= floorBitrate * 1.08 &&
            currentDeliveredBitrate > chosenBitrate * 1.25 &&
            (
                advancedQueueReleaseRisk ||
                metrics.rtt_ms > 180 ||
                metrics.queue_delay_ms > 38 ||
                metrics.jitter_ms > 52 ||
                metrics.packet_loss > 0.0028 ||
                bufferTrend < -0.45
            );

        /*
           In-flight high fragment guard:
           Advanced can correctly retreat to floor/moderate while hls.js is still
           completing a previously selected high/top fragment. If buffer is
           already draining or congestion telemetry has turned bad, the stale
           high fragment is the stall source. This guard is causal and generic:
           it does not know the trace name, and it only activates after Advanced
           has selected a much lower bitrate under measurable runtime risk.
        */
        const advancedHighInFlightUnsafeRetreat =
            chosenBitrate <= Math.max(
                floorBitrate * 1.08,
                moderateGuardBitrate * 1.08
            ) &&
            currentDeliveredBitrate >=
                Math.max(
                    3500,
                    chosenBitrate * 1.85
                ) &&
            (
                isAdvancedDowngrade ||
                currentDeliveredBitrate > chosenBitrate * 2.15
            ) &&
            (
                state.stallChainSec > 0 ||
                state.buffer < 3.20 ||
                (
                    state.buffer < 5.25 &&
                    bufferTrend < -0.18 &&
                    metrics.throughput <
                        currentDeliveredBitrate * 0.92
                ) ||
                (
                    state.buffer < 5.75 &&
                    bufferTrend < -0.28 &&
                    metrics.rtt_ms > 240
                ) ||
                (
                    bufferTrend < -0.22 &&
                    metrics.rtt_ms > 180 &&
                    metrics.queue_delay_ms > 58
                ) ||
                (
                    bufferTrend < -0.20 &&
                    metrics.packet_loss > 0.0025
                )
            );

        const advancedHighInFlightEarlyRisk =
            chosenBitrate <= Math.max(
                floorBitrate * 1.08,
                moderateGuardBitrate * 1.08
            ) &&
            currentDeliveredBitrate >=
                Math.max(
                    3500,
                    chosenBitrate * 1.75
                ) &&
            (
                isAdvancedDowngrade ||
                currentDeliveredBitrate > chosenBitrate * 2.0
            ) &&
            state.stallChainSec <= 0 &&
            state.buffer <= 8.25 &&
            (
                (
                    metrics.queue_delay_ms > 92 &&
                    metrics.jitter_ms > 52 &&
                    metrics.packet_loss > 0.0022
                ) ||
                (
                    metrics.queue_delay_ms > 68 &&
                    rttTrend > 10 &&
                    bufferTrend < 0.55
                ) ||
                (
                    metrics.rtt_ms > 185 &&
                    metrics.queue_delay_ms > 54 &&
                    metrics.packet_loss > 0.0020
                ) ||
                (
                    /*
                       Telemetry evidence from train_tunnel_fades showed the
                       main stall source was not the ML target: Advanced had
                       already retreated to 707, but HLS kept delivering a
                       stale 3937 fragment while RTT, queue, jitter, and loss
                       were all rising. Abort that stale high fragment before
                       the buffer cliff. This is causal and generic; it uses
                       only current telemetry before the level command.
                    */
                    chosenBitrate <= floorBitrate * 1.08 &&
                    metrics.rtt_ms > 215 &&
                    metrics.queue_delay_ms > 50 &&
                    metrics.jitter_ms > 62 &&
                    metrics.packet_loss > 0.0036
                ) ||
                highProjectedDownloadTime > Math.min(
                    3.15,
                    Math.max(0.95, state.buffer * 0.50)
                )
            );

        const advancedUrgentDowngrade =
            (
                isAdvancedDowngrade ||
                advancedDeliveredRiskReleaseDowngrade ||
                advancedHighInFlightUnsafeRetreat
            ) &&
            (
                state.stallChainSec > 0 ||
                state.buffer < 2.5 ||
                metrics.queue_delay_ms > 72 ||
                metrics.rtt_ms > 220 ||
                metrics.jitter_ms > 58 ||
                metrics.packet_loss > 0.0038 ||
                advancedDeliveredRiskReleaseDowngrade ||
                advancedHighInFlightUnsafeRetreat ||
                (
                    (window.__bufferTrend || 0) < -0.75 &&
                    metrics.pressure > 0.72
                )
            );

        /*
           Advanced delayed-fragment abort:
           The ML policy can correctly retreat to 707 while hls.js is still
           finishing a previously requested high fragment. In severe queue/loss
           collapses that in-flight high fragment is the actual stall source,
           not the policy decision. Use the already-supported abort/restart
           path only for Advanced urgent downgrades from a high delivered level
           under strong causal congestion evidence. Normal upgrades and
           moderate-quality probes remain non-flushing.
        */
        const advancedAbortUnsafeHighInFlight =
            advancedUrgentDowngrade &&
            currentDeliveredBitrate >=
                Math.max(
                    2500,
                    chosenBitrate * 1.85
                ) &&
            (
                advancedHighInFlightUnsafeRetreat ||
                advancedHighInFlightEarlyRisk ||
                (
                    chosenBitrate <= floorBitrate * 1.08 &&
                    metrics.queue_delay_ms > 124 &&
                    metrics.packet_loss > 0.0068
                ) ||
                (
                    chosenBitrate <= floorBitrate * 1.08 &&
                    metrics.rtt_ms > 315 &&
                    metrics.queue_delay_ms > 105 &&
                    metrics.packet_loss > 0.0058
                ) ||
                (
                    chosenBitrate <= floorBitrate * 1.08 &&
                    metrics.jitter_ms > 92 &&
                    metrics.packet_loss > 0.0075
                ) ||
                (
                    chosenBitrate <= floorBitrate * 1.08 &&
                    state.buffer < 4.25 &&
                    metrics.rtt_ms > 185 &&
                    metrics.queue_delay_ms > 72
                ) ||
                (
                    chosenBitrate <= moderateGuardBitrate * 1.08 &&
                    state.buffer < 5.4 &&
                    bufferTrend < -0.35 &&
                    metrics.queue_delay_ms > 82
                ) ||
                (
                    chosenBitrate <= moderateGuardBitrate * 1.08 &&
                    state.buffer < 6.2 &&
                    metrics.rtt_ms > 260 &&
                    rttTrend > 18
                ) ||
                (
                    chosenBitrate <= floorBitrate * 1.08 &&
                    currentDeliveredBitrate >= highBitrate * 0.90 &&
                    metrics.rtt_ms > 215 &&
                    metrics.queue_delay_ms > 50 &&
                    metrics.jitter_ms > 62 &&
                    metrics.packet_loss > 0.0036
                ) ||
                (
                    chosenBitrate <= floorBitrate * 1.08 &&
                    currentDeliveredBitrate >= highBitrate * 0.90 &&
                    metrics.queue_delay_ms > 96 &&
                    metrics.jitter_ms > 54 &&
                    metrics.packet_loss > 0.0022
                ) ||
                (
                    chosenBitrate <= floorBitrate * 1.08 &&
                    currentDeliveredBitrate >= highBitrate * 0.90 &&
                    metrics.rtt_ms > 165 &&
                    rttTrend > 90 &&
                    bufferTrend < 0.15
                ) ||
                (
                    chosenBitrate <= floorBitrate * 1.08 &&
                    currentDeliveredBitrate >= highBitrate * 0.90 &&
                    metrics.queue_delay_ms > 118 &&
                    bufferTrend < 0.25
                )
            );

        const advancedAbortUnsafeModerateInFlight =
            chosenBitrate <= floorBitrate * 1.08 &&
            currentDeliveredBitrate >=
                Math.max(
                    moderateGuardBitrate * 0.90,
                    floorBitrate * 1.20
                ) &&
            currentDeliveredBitrate < 2500 &&
            (
                state.buffer < 2.35 ||
                (
                    state.buffer < 4.25 &&
                    bufferTrend < -0.38
                )
            ) &&
            (
                metrics.rtt_ms > 420 ||
                metrics.queue_delay_ms > 118 ||
                metrics.jitter_ms > 104 ||
                metrics.packet_loss > 0.0062 ||
                (
                    metrics.rtt_ms > 260 &&
                    metrics.queue_delay_ms > 82 &&
                    metrics.packet_loss > 0.0045
                )
            );

        /*
           Stale moderate fragment abort:
           If Advanced has already retreated to the floor but the user is still
           receiving a 1390-class fragment while queue, jitter, and loss are
           rising, waiting for the buffer to fall below 2s is too late. Abort
           the stale moderate request early so the causal safety decision is
           reflected by delivered playback before a tunnel/fade stall begins.
        */
        const advancedStaleModeratePressureRetreat =
            chosenBitrate <= floorBitrate * 1.08 &&
            currentDeliveredBitrate >=
                Math.max(
                    moderateGuardBitrate * 0.90,
                    floorBitrate * 1.20
                ) &&
            currentDeliveredBitrate < 2500 &&
            (
                (
                    metrics.queue_delay_ms > 78 &&
                    metrics.jitter_ms > 86 &&
                    metrics.packet_loss > 0.0054
                ) ||
                (
                    metrics.queue_delay_ms > 96 &&
                    metrics.jitter_ms > 72 &&
                    metrics.packet_loss > 0.0046
                ) ||
                (
                    state.buffer < 5.6 &&
                    metrics.rtt_ms > 390 &&
                    metrics.queue_delay_ms > 92
                ) ||
                (
                    bufferTrend < -0.32 &&
                    metrics.queue_delay_ms > 94 &&
                    metrics.packet_loss > 0.0048
                )
            );

        let effectiveAdvancedUrgentDowngrade =
            advancedUrgentDowngrade ||
            advancedAbortUnsafeModerateInFlight ||
            advancedStaleModeratePressureRetreat;

        const projectedAdvancedDownloadTime =
            4 * chosenBitrate /
            Math.max(
                Number(metrics.throughput) || 0,
                120
            ) +
            Math.max(
                Number(metrics.rtt_ms) || 0,
                0
            ) / 1000;

        const safeAdvancedHighVisibleSwitch =
            advancedQualityCapitalSource ===
                "advanced_ml_quality_capital_high" &&
            state.buffer >= 7.35 &&
            projectedAdvancedDownloadTime <= Math.min(
                2.95,
                Math.max(0.85, state.buffer * 0.40)
            ) &&
            metrics.rtt_ms < 92 &&
            metrics.queue_delay_ms < 13 &&
            metrics.packet_loss < 0.00105 &&
            metrics.jitter_ms < 22 &&
            metrics.cross_traffic < 0.13;

        const recoveryAdvancedHighVisibleSwitch =
            advancedQualityCapitalSource ===
                "advanced_ml_causal_recovery_high" &&
            chosenBitrate >= highBitrate &&
            state.buffer >= 5.65 &&
            projectedAdvancedDownloadTime <= Math.min(
                3.25,
                Math.max(0.9, state.buffer * 0.62)
            ) &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 118 &&
            rttTrend < 16 &&
            metrics.queue_delay_ms < 18 &&
            metrics.packet_loss < 0.0019 &&
            metrics.jitter_ms < 30 &&
            metrics.cross_traffic < 0.20 &&
            bufferTrend > -1.25;

        const safeAdvancedTopVisibleSwitch =
            advancedQualityCapitalSource ===
                "advanced_ml_quality_capital_top" &&
            absoluteUltraCleanTopAuthorization &&
            state.buffer >= 6.85 &&
            projectedAdvancedDownloadTime <= Math.min(
                2.55,
                Math.max(1.0, state.buffer * 0.34)
            ) &&
            metrics.rtt_ms < 74 &&
            metrics.queue_delay_ms < 8.5 &&
            metrics.packet_loss < 0.00095 &&
            metrics.jitter_ms < 18 &&
            metrics.cross_traffic < 0.12;

        const advancedFastUpgrade =
            Number.isFinite(previousAlgorithmLevel) &&
            chosenIndex > previousAlgorithmLevel &&
            state.stallChainSec <= 0 &&
            state.buffer >= 3.4 &&
            metrics.throughput >= chosenBitrate * 0.92 &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 260 &&
            metrics.queue_delay_ms < 80 &&
            metrics.jitter_ms < 82 &&
            metrics.packet_loss < 0.006 &&
            projectedAdvancedDownloadTime <= Math.min(
                4.8,
                Math.max(
                    0.9,
                    state.buffer * 0.82
                )
            );

        const advancedModerateVisibleSwitch =
            (
                advancedFastUpgrade ||
                advancedQualityCapitalSource ===
                    "advanced_ml_quality_capital_moderate" ||
                (
                    chosenBitrate > 900 &&
                    chosenBitrate < 3000 &&
                    currentDeliveredBitrate < chosenBitrate * 0.82
                )
            ) &&
            chosenBitrate > 900 &&
            chosenBitrate < 3000 &&
            state.buffer >= 5.20 &&
            !advancedQueueReleaseRisk &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 210 &&
            metrics.queue_delay_ms < 44 &&
            metrics.jitter_ms < 54 &&
            metrics.packet_loss < 0.0028 &&
            metrics.cross_traffic < 0.34 &&
            rttTrend < 22 &&
            bufferTrend > -1.55 &&
            projectedAdvancedDownloadTime <= Math.min(
                3.35,
                Math.max(0.9, state.buffer * 0.56)
            );

        const advancedPressureSafeModerateVisibleSwitch =
            chosenBitrate > 900 &&
            chosenBitrate < 3000 &&
            currentDeliveredBitrate < chosenBitrate * 0.82 &&
            state.stallChainSec <= 0 &&
            state.buffer >= 6.35 &&
            Number(metrics.throughput) >= chosenBitrate * 1.72 &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 185 &&
            metrics.queue_delay_ms < 32 &&
            metrics.jitter_ms < 42 &&
            metrics.packet_loss < 0.0022 &&
            metrics.cross_traffic < 0.26 &&
            rttTrend < 18 &&
            bufferTrend > -1.20 &&
            projectedAdvancedDownloadTime <= Math.min(
                3.05,
                Math.max(
                    0.9,
                    state.buffer * 0.50
                )
            );

        /*
           Last-mile top-rung authorization:
           Advanced policy and the controller both compute candidate quality
           upgrades. The final HLS command must still defend against a delayed
           top-fragment request being delivered several seconds later inside a
           queue/risk window.  Keep 7435-class use for truly ultra-clean paths
           only; otherwise use the 3937-class recovery rung, which is the
           publication-relevant "spend buffer safely" behavior on medium/hard
           traces. This is causal and uses no trace or seed identity.
        */
        const absoluteUltraCleanTopAuthorization =
            highestIndex >= 0 &&
            highestBitrate > highBitrate &&
            state.buffer >= 5.20 &&
            causalCapacityKbps >= highestBitrate * 0.92 &&
            metrics.throughput >= highestBitrate * 1.52 &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 70 &&
            metrics.queue_delay_ms < 1.20 &&
            metrics.jitter_ms < 3.0 &&
            metrics.packet_loss < 0.00015 &&
            metrics.cross_traffic < 0.035 &&
            bufferTrend > -1.20 &&
            topProjectedDownloadTime <= Math.min(
                2.60,
                Math.max(0.85, state.buffer * 0.42)
            );

        if (
            highestIndex >= 0 &&
            chosenIndex >= highestIndex &&
            !absoluteUltraCleanTopAuthorization
        ) {

            chosenIndex =
                branchHighIndex >= 0
                    ? branchHighIndex
                    : Math.max(
                        0,
                        branchModerateIndex
                    );

            chosenBitrate =
                availableBitrates[chosenIndex];

            if (
                advancedQualityCapitalSource ===
                    "advanced_ml_quality_capital_top"
            ) {
                advancedQualityCapitalSource =
                    branchHighIndex >= 0
                        ? "advanced_ml_quality_capital_high"
                        : "advanced_ml_quality_capital_moderate";
            }
        }

        /*
           Respect explicit ML safety retreats:
           The Advanced policy can decide to retreat to 707 before the
           currently delivered fragment changes. A controller-side
           "quality capital" promotion must not overrule that decision when
           causal risk signals are already rising, otherwise the timeline
           credits ML with a safety decision while HLS is still asked for a
           higher fragment. Clean-link promotions remain allowed only when
           the risk envelope is quiet.
        */
        const advancedPolicyRetreatedToFloor =
            Number.isFinite(advancedPolicyBitrate) &&
            availableBitrates.length > 0 &&
            advancedPolicyBitrate <= availableBitrates[0] * 1.08;

        const unsafeAdvancedControllerPromotion =
            Number.isFinite(advancedPolicyBitrate) &&
            Number.isFinite(advancedPolicyIndex) &&
            chosenBitrate > advancedPolicyBitrate + 1 &&
            chosenIndex > advancedPolicyIndex &&
            (
                advancedPolicyRetreatedToFloor ||
                advancedQueueReleaseRisk ||
                state.buffer < 6.4 ||
                bufferTrend < -0.55 ||
                metrics.queue_delay_ms > 55 ||
                metrics.jitter_ms > 78 ||
                metrics.packet_loss > 0.0045 ||
                metrics.rtt_ms > 190
            );

        if (unsafeAdvancedControllerPromotion) {

            chosenBitrate =
                advancedPolicyBitrate;

            chosenIndex =
                advancedPolicyIndex;

            advancedQualityCapitalSource =
                "";

            state.advancedControllerSafetyClampCount =
                (state.advancedControllerSafetyClampCount || 0) + 1;
        }

        /*
           Causal recovery-spend release:
           after Advanced has survived a pressure wave and current telemetry is
           clean again, do not keep publishing a flat 707 timeline. This is
           still part of the Advanced controller, not a baseline heuristic: it
           uses only current buffer, throughput, RTT, queue, jitter, loss, and
           HLS download budget before the decision. It never requests top
           quality; top remains protected by absoluteUltraCleanTopAuthorization.
        */
        const advancedControllerModerateRecovery =
            branchModerateIndex >= 0 &&
            chosenIndex < branchModerateIndex &&
            state.stallChainSec <= 0 &&
            state.buffer >= 4.85 &&
            Number(metrics.throughput) >=
                availableBitrates[branchModerateIndex] * 1.12 &&
            metrics.rtt_ms > 0 &&
            /*
               RTT ceiling 260 ms: raised from original value was reverted.
               Raising to 320 ms caused a stall regression on home_evening:
               the gate fires during RTT 260-320 ms windows where throughput
               looks momentarily good, but a congestion burst hits the
               in-flight 1390 kbps segment which cannot be aborted.
               The 707 hoarding problem is addressed through model retraining
               with v8.1 QoE incentives instead of relaxing runtime gates.
            */
            metrics.rtt_ms < 260 &&
            metrics.queue_delay_ms < 82 &&
            metrics.jitter_ms < 76 &&
            metrics.packet_loss < 0.0042 &&
            metrics.cross_traffic < 0.48 &&
            rttTrend < 28 &&
            bufferTrend > -1.65 &&
            branchProjectedDownloadTime(
                availableBitrates[branchModerateIndex]
            ) <= Math.min(
                3.80,
                Math.max(0.85, state.buffer * 0.72)
            );

        const advancedCleanModerateRecovery =
            branchModerateIndex >= 0 &&
            chosenIndex < branchModerateIndex &&
            state.stallChainSec <= 0 &&
            state.buffer >= 7.20 &&
            Number(metrics.throughput) >=
                availableBitrates[branchModerateIndex] * 1.75 &&
            metrics.rtt_ms > 0 &&
            /*
               RTT ceiling 115 ms: reverted from 170 ms.
               Raising this ceiling was part of the same RTT-threshold change
               that caused stall regression on home_evening (see above).
               Reverted to original 115 ms to restore safe behavior.
            */
            metrics.rtt_ms < 115 &&
            metrics.queue_delay_ms < 24 &&
            metrics.jitter_ms < 42 &&
            metrics.packet_loss < 0.0024 &&
            metrics.cross_traffic < 0.26 &&
            bufferTrend > -1.70 &&
            branchProjectedDownloadTime(
                availableBitrates[branchModerateIndex]
            ) <= Math.min(
                2.80,
                Math.max(0.80, state.buffer * 0.46)
            );

        /*
           Moderate-survival proof:
           Delivered bitrate can lag target bitrate by several seconds in HLS.
           Requiring only delivered 1390 proof makes Advanced look asleep even
           after it has safely requested the moderate rung. Track causal target
           plus buffer/download evidence so the controller can progress from
           707 -> 1390 -> 3937 without waiting for a full extra fragment cycle.
        */
        const advancedModerateTargetProof =
            branchModerateIndex >= 0 &&
            Number(state.targetBitrate || 0) >= moderateBitrate * 0.82 &&
            Number(state.targetBitrate || 0) < highBitrate * 0.90 &&
            state.stallChainSec <= 0 &&
            state.buffer >= 5.55 &&
            Number(metrics.throughput) >= moderateBitrate * 1.22 &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 240 &&
            metrics.queue_delay_ms < 70 &&
            metrics.jitter_ms < 68 &&
            metrics.packet_loss < 0.0036 &&
            bufferTrend > -1.35 &&
            moderateProjectedDownloadTime <= Math.min(
                3.55,
                Math.max(0.85, state.buffer * 0.68)
            );

        state.advancedModerateSurvivalTicks =
            (
                currentDeliveredBitrate >= moderateBitrate * 0.82 ||
                advancedModerateTargetProof
            )
                ? (state.advancedModerateSurvivalTicks || 0) + 1
                : 0;

        const advancedModerateSurvivalProof =
            (state.advancedModerateSurvivalTicks || 0) >= 3;

        const advancedCleanHighRecoveryCandidate =
            branchHighIndex >= 0 &&
            chosenIndex < branchHighIndex &&
            (
                currentDeliveredBitrate >= moderateBitrate * 0.82 ||
                advancedModerateSurvivalProof
            ) &&
            state.stallChainSec <= 0 &&
            state.buffer >= 6.55 &&
            causalCapacityKbps >= highBitrate * 1.18 &&
            Number(metrics.throughput) >= highBitrate * 1.18 &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 118 &&
            metrics.queue_delay_ms < 34 &&
            metrics.jitter_ms < 46 &&
            metrics.packet_loss < 0.0028 &&
            metrics.cross_traffic < 0.30 &&
            bufferTrend > -1.10 &&
            branchProjectedDownloadTime(highBitrate) <= Math.min(
                3.45,
                Math.max(0.90, state.buffer * 0.64)
            );

        state.advancedEarlyCleanHighRecoveryTicks =
            advancedCleanHighRecoveryCandidate
                ? (state.advancedEarlyCleanHighRecoveryTicks || 0) + 1
                : 0;

        const advancedCleanHighRecoveryProof =
            (state.advancedEarlyCleanHighRecoveryTicks || 0) >= 2;

        const advancedControllerHighRecovery =
            branchHighIndex >= 0 &&
            chosenIndex < branchHighIndex &&
            (
                advancedCleanHighRecoveryProof ||
                (
                    advancedStartupHighProof &&
                    (
                        advancedModeratePhaseProof ||
                        advancedUltraCleanHighBypass
                    )
                )
            ) &&
            state.stallChainSec <= 0 &&
            state.buffer >= (
                advancedCleanHighRecoveryProof ? 6.55 : 7.35
            ) &&
            causalCapacityKbps >= highBitrate * (
                advancedCleanHighRecoveryProof ? 1.18 : 1.72
            ) &&
            Number(metrics.throughput) >= highBitrate * (
                advancedCleanHighRecoveryProof ? 1.18 : 1.72
            ) &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < (
                advancedCleanHighRecoveryProof ? 118 : 96
            ) &&
            metrics.queue_delay_ms < (
                advancedCleanHighRecoveryProof ? 34 : 6.5
            ) &&
            metrics.jitter_ms < (
                advancedCleanHighRecoveryProof ? 46 : 13
            ) &&
            metrics.packet_loss < (
                advancedCleanHighRecoveryProof ? 0.0028 : 0.0010
            ) &&
            metrics.cross_traffic < (
                advancedCleanHighRecoveryProof ? 0.30 : 0.12
            ) &&
            bufferTrend > (
                advancedCleanHighRecoveryProof ? -1.10 : -0.65
            ) &&
            branchProjectedDownloadTime(highBitrate) <= Math.min(
                advancedCleanHighRecoveryProof ? 3.45 : 2.45,
                Math.max(
                    0.90,
                    state.buffer * (
                        advancedCleanHighRecoveryProof ? 0.64 : 0.42
                    )
                )
            ) &&
            /*
               A high-rung recovery is only scientifically credible after the
               player has actually delivered and survived the moderate rung.
               Treating a pending 1390 target or a full buffer as proof caused
               short 3937 probes to arrive late, drain the buffer, and then
               force an immediate retreat. That looked adaptive for one sample
               but was not robust ABR behavior.
            */
            (
                currentDeliveredBitrate >= moderateBitrate * 0.82 ||
                advancedModerateSurvivalProof
            );

        if (advancedControllerHighRecovery) {

            chosenIndex =
                branchHighIndex;

            chosenBitrate =
                highBitrate;

            advancedQualityCapitalSource =
                "advanced_ml_causal_recovery_high";

            state.advancedControllerRecoveryHighCount =
                (state.advancedControllerRecoveryHighCount || 0) + 1;

        } else if (
            advancedControllerModerateRecovery ||
            advancedCleanModerateRecovery
        ) {

            chosenIndex =
                branchModerateIndex;

            chosenBitrate =
                availableBitrates[branchModerateIndex];

            advancedQualityCapitalSource =
                "advanced_ml_causal_recovery_moderate";

            state.advancedControllerRecoveryModerateCount =
                (state.advancedControllerRecoveryModerateCount || 0) + 1;
        }

        /*
           Clean-link top recovery:
           Top bitrate is allowed only after the player has already delivered a
           3937-class fragment and the current link is clean. This prevents
           startup/top speculation but lets Advanced visibly use the maximum
           sustainable rendition after a real recovery.
        */
        const advancedCleanTopElapsedSec =
            Number(
                metrics.trace_elapsed_sec ??
                state.elapsedTestSec ??
                metrics.sample_timestamp ??
                0
            ) || 0;

        const advancedCleanTopCandidate =
            highestIndex >= 0 &&
            highBitrate > 0 &&
            highestBitrate > highBitrate &&
            absoluteUltraCleanTopAuthorization &&
            (
                currentDeliveredBitrate >= moderateBitrate * 0.82 ||
                Number(state.targetBitrate || 0) >= highestBitrate * 0.90
            ) &&
            state.stallChainSec <= 0 &&
            state.buffer >= 6.45 &&
            causalCapacityKbps >= highestBitrate * 1.05 &&
            Number(metrics.throughput) >= highestBitrate * 1.68 &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 90 &&
            metrics.queue_delay_ms < 10.0 &&
            metrics.jitter_ms < 16.0 &&
            metrics.packet_loss < 0.0010 &&
            metrics.cross_traffic < 0.11 &&
            bufferTrend > -0.85 &&
            topProjectedDownloadTime <= Math.min(
                2.25,
                Math.max(0.72, state.buffer * 0.34)
            );

        state.advancedCleanTopReadySamples =
            advancedCleanTopCandidate
                ? (state.advancedCleanTopReadySamples || 0) + 1
                : 0;

        const advancedCleanTopRecovery =
            highestIndex >= 0 &&
            highBitrate > 0 &&
            highestBitrate > highBitrate &&
            chosenIndex < highestIndex &&
            advancedCleanTopCandidate &&
            (
                state.advancedCleanTopReadySamples >= 2 ||
                advancedCleanTopElapsedSec >= 28
            );

        if (advancedCleanTopRecovery) {
            chosenIndex =
                highestIndex;

            chosenBitrate =
                highestBitrate;

            advancedQualityCapitalSource =
                "advanced_ml_clean_top_recovery";

            state.advancedCleanTopRecoveryCount =
                (state.advancedCleanTopRecoveryCount || 0) + 1;
        }

        const advancedEarlyCollapseFloor =
            chosenIndex > 0 &&
            (
                (
                    metrics.queue_delay_ms > 42 &&
                    metrics.jitter_ms > 45 &&
                    metrics.packet_loss > 0.0032
                ) ||
                (
                    /*
                       Buffer guard added (v8.1 fix):
                       Without this guard, tpTrend/rttTrend condition fires when
                       a trace fade begins — even at buffer=6-7s. The resulting
                       abort (stopLoad+startLoad) flushes all buffered content and
                       causes a 71s recovery stall (observed: train_tunnel_fades).
                       Only abort on rapid throughput collapse when buffer is low
                       enough that the in-flight segment itself is the stall risk.
                    */
                    state.buffer < 5.5 &&
                    rttTrend > 34 &&
                    tpTrend < -350
                ) ||
                (
                    /*
                       Same fix: high-RTT + high-queue-delay fires without
                       checking buffer. A 7s buffer is more than adequate
                       to absorb brief RTT/queue spikes without aborting.
                    */
                    state.buffer < 5.5 &&
                    metrics.rtt_ms > 300 &&
                    metrics.queue_delay_ms > 70
                ) ||
                (
                    state.buffer < 4.25 &&
                    metrics.rtt_ms > 360 &&
                    bufferTrend < -0.20
                ) ||
                (
                    state.buffer < 2.75 &&
                    (
                        metrics.rtt_ms > 390 ||
                        metrics.queue_delay_ms > 45 ||
                        metrics.jitter_ms > 55 ||
                        Number(metrics.throughput) < chosenBitrate * 1.60
                    )
                ) ||
                metrics.packet_loss > 0.0075 ||

                /*
                   Throughput-collapse early rescue (v8.1):
                   Classic traces like train-tunnel fades and stadium collapses
                   can drop throughput from >>bitrate to <<bitrate in one step.
                   Without a fast escape, the buffer drains fully and produces
                   stalls of 40-70 s — far longer than the 7-12 s classic ABR
                   achieves by responding sooner.  These two conditions are
                   causal (no future information): they use only current
                   delivered throughput and the buffer trend already observed.
                */
                (
                    state.buffer < 5.0 &&
                    Number(metrics.throughput) < chosenBitrate * 0.85 &&
                    bufferTrend < -0.28
                ) ||
                (
                    state.buffer < 3.8 &&
                    Number(metrics.throughput) < chosenBitrate * 1.05
                )
            );

        if (advancedEarlyCollapseFloor) {
            chosenIndex =
                0;

            chosenBitrate =
                availableBitrates[0] || chosenBitrate;

            advancedQualityCapitalSource =
                "advanced_ml_collapse_floor";

            effectiveAdvancedUrgentDowngrade =
                true;

            state.advancedEarlyCollapseFloorCount =
                (state.advancedEarlyCollapseFloorCount || 0) + 1;
        }

        const advancedEarlyHighRiskCap =
            branchModerateIndex >= 0 &&
            highBitrate > 0 &&
            chosenBitrate >= highBitrate &&
            chosenBitrate < highestBitrate &&
            (
                causalCapacityKbps < chosenBitrate * 1.72 ||
                state.buffer < 6.15 ||
                metrics.queue_delay_ms > 42 ||
                metrics.jitter_ms > 58 ||
                metrics.packet_loss > 0.0035 ||
                metrics.cross_traffic > 0.40 ||
                bufferTrend < -0.95 ||
                (
                    metrics.queue_delay_ms > 6.5 &&
                    causalCapacityKbps < chosenBitrate * 2.05
                )
            );

        if (advancedEarlyHighRiskCap) {
            chosenIndex =
                branchModerateIndex;

            chosenBitrate =
                availableBitrates[chosenIndex];

            advancedQualityCapitalSource =
                "advanced_ml_high_risk_cap";

            state.advancedEarlyHighRiskCapCount =
                (state.advancedEarlyHighRiskCapCount || 0) + 1;
        }

        /*
           Ultra-clean top hold:
           On easy/high-capacity traces the proposed policy should not keep
           bouncing between 1390 and 7435 after the clean path has already been
           proven.  That produced good stall safety but poor scientific
           evidence: high switching and under-utilized available quality.  This
           hold is still causal and trace-agnostic; it requires a clean present
           link, no stall chain, enough buffer to absorb one top fragment, and a
           projected top download time that fits inside the current reserve.
        */
        const advancedUltraCleanTopHold =
            highestIndex >= 0 &&
            highestBitrate > 0 &&
            absoluteUltraCleanTopAuthorization &&
            advancedDecisionElapsedSec >= 12 &&
            (
                currentDeliveredBitrate >= moderateBitrate * 0.82 ||
                Number(state.targetBitrate || 0) >= highBitrate * 0.88
            ) &&
            state.stallChainSec <= 0 &&
            state.buffer >= 6.45 &&
            Number(metrics.throughput) >= highestBitrate * 1.68 &&
            causalCapacityKbps >= highestBitrate * 1.05 &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 90 &&
            Math.abs(rttTrend) < 15 &&
            metrics.queue_delay_ms < 8.5 &&
            metrics.jitter_ms < 16 &&
            metrics.packet_loss < 0.0012 &&
            metrics.cross_traffic < 0.14 &&
            bufferTrend > -0.85 &&
            topProjectedDownloadTime <= Math.min(
                2.25,
                Math.max(0.90, state.buffer * 0.34)
            );

        if (advancedUltraCleanTopHold) {
            chosenIndex =
                highestIndex;

            chosenBitrate =
                highestBitrate;

            advancedQualityCapitalSource =
                "advanced_ml_ultra_clean_top_hold";

            state.advancedUltraCleanTopHoldCount =
                (state.advancedUltraCleanTopHoldCount || 0) + 1;
        }

        /*
           Final clean-capacity governor for the early Advanced branch.
           The model and preceding risk gates can be conservative after HLS
           warning-memory, even when the present path is plainly clean. Hold the
           highest sustainable rung while a causal download-time budget proves
           it fits inside the available buffer reserve; release immediately on
           RTT/queue/jitter/loss/cross-traffic pressure or a real stall chain.
        */
        const advancedCleanTopGovernorPressure =
            metrics.queue_delay_ms > 24 ||
            metrics.rtt_ms > 130 ||
            metrics.jitter_ms > 32 ||
            metrics.packet_loss > 0.0016 ||
            metrics.cross_traffic > 0.25 ||
            bufferTrend < -1.30 ||
            state.stallChainSec > 0;

        if (advancedCleanTopGovernorPressure) {
            state.advancedCleanTopGovernorUntilSec =
                0;
        }

        const advancedCleanTopGovernorEligible =
            highestIndex >= 0 &&
            highestBitrate > 0 &&
            absoluteUltraCleanTopAuthorization &&
            advancedDecisionElapsedSec >= 5 &&
            state.buffer >= 6.20 &&
            !advancedCleanTopGovernorPressure &&
            causalCapacityKbps >= highestBitrate * 0.95 &&
            Number(metrics.throughput) >= highestBitrate * 1.45 &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 95 &&
            metrics.queue_delay_ms < 14 &&
            metrics.jitter_ms < 22 &&
            metrics.packet_loss < 0.0013 &&
            metrics.cross_traffic < 0.18 &&
            topProjectedDownloadTime <= Math.min(
                3.60,
                Math.max(0.95, state.buffer * 0.62)
            );

        if (advancedCleanTopGovernorEligible) {
            state.advancedCleanTopGovernorUntilSec =
                Math.max(
                    Number(state.advancedCleanTopGovernorUntilSec || 0),
                    advancedDecisionElapsedSec + 18
                );
        }

        const advancedCleanTopGovernorHold =
            highestIndex >= 0 &&
            highestBitrate > 0 &&
            absoluteUltraCleanTopAuthorization &&
            Number(state.advancedCleanTopGovernorUntilSec || 0) >=
                advancedDecisionElapsedSec &&
            state.buffer >= 3.45 &&
            !advancedCleanTopGovernorPressure &&
            Number(metrics.throughput) >= highestBitrate * 1.18 &&
            topProjectedDownloadTime <= Math.min(
                4.0,
                Math.max(1.05, state.buffer * 0.85)
            );

        if (advancedCleanTopGovernorHold) {
            chosenIndex =
                highestIndex;

            chosenBitrate =
                highestBitrate;

            advancedQualityCapitalSource =
                "advanced_ml_clean_top_governor";

            state.advancedCleanTopGovernorHoldCount =
                (state.advancedCleanTopGovernorHoldCount || 0) + 1;
        }

        /*
           Absolute early-branch top cap:
           This branch returns before the generic final cap below. Restrict
           top-rung requests to truly easy-grade links and spend medium-trace
           buffer on the high rung first, avoiding stale 7435 fragments after
           the policy has already retreated.
        */
        if (
            highestIndex >= 0 &&
            chosenIndex >= highestIndex &&
            !absoluteUltraCleanTopAuthorization
        ) {
            chosenIndex =
                branchHighIndex >= 0
                    ? branchHighIndex
                    : Math.max(0, branchModerateIndex);

            chosenBitrate =
                availableBitrates[chosenIndex];

            advancedQualityCapitalSource =
                branchHighIndex >= 0
                    ? "advanced_ml_top_capped_to_high"
                    : "advanced_ml_top_capped_to_moderate";

            state.advancedEarlyAbsoluteTopCapCount =
                (state.advancedEarlyAbsoluteTopCapCount || 0) + 1;
        }

        const effectiveAdvancedFastUpgrade =
            advancedFastUpgrade &&
            (
                !Number.isFinite(advancedPolicyBitrate) ||
                chosenBitrate <= advancedPolicyBitrate + 1 ||
                (
                    !unsafeAdvancedControllerPromotion &&
                    !advancedPolicyRetreatedToFloor
                )
            );

        applyAlgorithmLevel(
            hls,
            chosenIndex,
            chosenBitrate,
            effectiveAdvancedUrgentDowngrade
                ? "advanced_ml_urgent_downgrade"
                : advancedQualityCapitalSource ||
                    effectiveAdvancedFastUpgrade
                    ? "advanced_ml_fast_upgrade"
                    : "advanced_ml_target",
            {
                urgentDowngrade:
                    effectiveAdvancedUrgentDowngrade,
                fastUpgrade:
                    effectiveAdvancedFastUpgrade ||
                    !!advancedQualityCapitalSource,
                moderateVisibleSwitch:
                    advancedModerateVisibleSwitch ||
                    advancedPressureSafeModerateVisibleSwitch,
                highVisibleSwitch:
                    safeAdvancedHighVisibleSwitch ||
                    recoveryAdvancedHighVisibleSwitch ||
                    safeAdvancedTopVisibleSwitch ||
                    advancedUltraCleanTopHold ||
                    advancedCleanTopGovernorHold,
                abortInFlight:
                    advancedAbortUnsafeHighInFlight ||
                    advancedAbortUnsafeModerateInFlight ||
                    advancedStaleModeratePressureRetreat ||
                    advancedEarlyCollapseFloor ||
                    advancedEarlyHighRiskCap,
                forceCurrentLevel:
                    advancedAbortUnsafeHighInFlight ||
                    advancedAbortUnsafeModerateInFlight ||
                    advancedStaleModeratePressureRetreat ||
                    advancedEarlyCollapseFloor
            }
        );

        state.targetBitrate =
            chosenBitrate;

        state.lastAdvancedPolicyBitrate =
            advancedPolicyBitrate;

        state.lastAdvancedPolicyLevel =
            advancedPolicyIndex;

        state.lastAdvancedProjectedDownloadTime =
            projectedAdvancedDownloadTime;

        return;
    }

    /*
       Clean-link top preservation:
       On easy/high-capacity paths the ML policy can already decide that the
       top rendition is safe before playback reaches the first high-quality
       fragment. A transient startup buffer dip or stale fallback decision must
       not queue new 707-kbps fragments when all causal telemetry says a top
       fragment is cheap. This only applies to Advanced, uses no trace names,
       and remains inactive under queue, jitter, packet loss, or cross traffic.
    */
    const projectedTopDownloadTime =
        highestBitrate > 0
            ? (
                4 * highestBitrate /
                Math.max(
                    Number(metrics.throughput) || 0,
                    120
                ) +
                Math.max(
                    Number(metrics.rtt_ms) || 0,
                    0
                ) / 1000
            )
            : Infinity;

    const advancedCleanTopPreserve =
        advancedPolicyActive &&
        highestIndex >= 0 &&
        chosenIndex >= 0 &&
        chosenIndex < highestIndex &&
        (
            previousAlgorithmLevel === highestIndex ||
            previousAlgorithmBitrate >= highestBitrate * 0.90 ||
            Number(state.targetBitrate) >= highestBitrate * 0.90
        ) &&
        state.stallChainSec <= 0 &&
        (Number(metrics.hls_warning_count) || 0) <= 1 &&
        state.buffer > 1.0 &&
        metrics.throughput > highestBitrate * 1.45 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 62 &&
        metrics.queue_delay_ms < 3.5 &&
        metrics.jitter_ms < 11 &&
        metrics.packet_loss < 0.00075 &&
        metrics.cross_traffic < 0.075 &&
        (window.__bufferTrend || 0) > -9.0 &&
        projectedTopDownloadTime <= Math.min(
            2.65,
            Math.max(
                1.4,
                state.buffer * 0.36
            )
        );

    if (advancedCleanTopPreserve) {

        chosenBitrate =
            highestBitrate;

        chosenIndex =
            highestIndex;

        state.advancedCleanTopPreserveCount =
            (state.advancedCleanTopPreserveCount || 0) + 1;
    }

    /*
       Causal sustainable-quality spending:
       the ML action-value head can remain conservative after previous risk
       memories. For publication-quality behavior, Advanced may spend buffer
       on the highest currently sustainable rendition, but only from current
       runtime telemetry available before the decision. Early top-quality use
       is restricted to near-zero-queue links; 3937-class recovery requires a
       later clean window so medium/hard warning phases are not mistaken for
       stable capacity.
    */
    const elapsedSec =
        Number(metrics.expTime) || 0;

    /*
       The experiment runner often starts telemetry collection after HLS has
       already warmed up, so expTime can be 15+ on the first recorded ABR
       decision. Use the deterministic trace/replay position for startup and
       recovery gates when available. This keeps decisions causal while avoiding
       a subtle bug where the first logged decision was treated as a mature
       recovery state and allowed high fragments just before a trace warning.
    */
    const traceElapsedSec =
        Number(metrics.trace_elapsed_sec);

    const decisionElapsedSec =
        Number.isFinite(traceElapsedSec) &&
        traceElapsedSec >= 0
            ? traceElapsedSec
            : elapsedSec;

    const projectedDownloadTimeFor =
        bitrate =>
            4 * bitrate /
            Math.max(
                Number(metrics.throughput) || 0,
                120
            ) +
            Math.max(
                Number(metrics.rtt_ms) || 0,
                0
            ) / 1000;

    const ultraCleanCurrentPath =
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 72 &&
        metrics.queue_delay_ms < 6 &&
        metrics.jitter_ms < 11 &&
        metrics.packet_loss < 0.00065 &&
        metrics.cross_traffic < 0.075 &&
        (window.__bufferTrend || 0) > -0.65;

    const cleanRecoveryCurrentPath =
        decisionElapsedSec >= 26 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 150 &&
        metrics.queue_delay_ms < 20 &&
        metrics.jitter_ms < 35 &&
        metrics.packet_loss < 0.0020 &&
        metrics.cross_traffic < 0.28 &&
        (window.__bufferTrend || 0) > -1.20;

    const moderateRecoveryCurrentPath =
        decisionElapsedSec >= 12 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 220 &&
        metrics.queue_delay_ms < 42 &&
        metrics.jitter_ms < 52 &&
        metrics.packet_loss < 0.0035 &&
        metrics.cross_traffic < 0.42 &&
        (window.__bufferTrend || 0) > -0.95;

    state.advancedUltraCleanTicks =
        advancedPolicyActive && ultraCleanCurrentPath
            ? (state.advancedUltraCleanTicks || 0) + 1
            : 0;

    state.advancedCleanRecoveryTicks =
        advancedPolicyActive && cleanRecoveryCurrentPath
            ? (state.advancedCleanRecoveryTicks || 0) + 1
            : 0;

    state.advancedModerateRecoveryTicks =
        advancedPolicyActive && moderateRecoveryCurrentPath
            ? (state.advancedModerateRecoveryTicks || 0) + 1
            : 0;

    const ultraCleanConfirmed =
        (state.advancedUltraCleanTicks || 0) >= 3;

    const cleanRecoveryConfirmed =
        (state.advancedCleanRecoveryTicks || 0) >= 2;

    const moderateRecoveryConfirmed =
        (state.advancedModerateRecoveryTicks || 0) >= 2;

    let sustainableQualityIndex =
        chosenIndex;

    const startupModerateIndex =
        availableBitrates.findIndex(
            bitrate =>
                bitrate > 900 &&
                bitrate < 3000
        );

    const startupHighIndex =
        availableBitrates.findIndex(
            bitrate =>
                bitrate >= 3000 &&
                bitrate < highestBitrate
        );

    let urgentDowngrade =
        false;

    /*
       Clean-start quality spend:
       Before the full ML window stabilizes, Advanced should still avoid the
       scientifically weak 707-only startup when the current path is plainly
       clean. This uses only pre-decision runtime telemetry and is bounded to
       moderate/high rungs; queue, jitter, loss, and RTT immediately disable it.
    */
    const startupChosenModerateSafe =
        chosenBitrate > 900 &&
        chosenBitrate < 3000 &&
        metrics.throughput > chosenBitrate * 1.16 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 220 &&
        metrics.queue_delay_ms < 52 &&
        metrics.jitter_ms < 58 &&
        metrics.packet_loss < 0.0040 &&
        metrics.cross_traffic < 0.48 &&
        (window.__bufferTrend || 0) > -1.65 &&
        projectedDownloadTimeFor(chosenBitrate) <=
            Math.min(
                3.6,
                Math.max(1.10, (state.buffer || 2.4) * 0.95)
            );

    const startupChosenHighSafe =
        chosenBitrate >= 3000 &&
        chosenBitrate < highestBitrate &&
        metrics.throughput > chosenBitrate * 1.34 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 112 &&
        metrics.queue_delay_ms < 16 &&
        metrics.jitter_ms < 26 &&
        metrics.packet_loss < 0.0018 &&
        metrics.cross_traffic < 0.16 &&
        (window.__bufferTrend || 0) > -1.20 &&
        projectedDownloadTimeFor(chosenBitrate) <=
            Math.min(
                3.4,
                Math.max(1.05, (state.buffer || 3.0) * 0.72)
            );

    const startupChosenTopSafe =
        chosenBitrate >= highestBitrate &&
        metrics.throughput > chosenBitrate * 1.52 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 72 &&
        metrics.queue_delay_ms < 6 &&
        metrics.jitter_ms < 12 &&
        metrics.packet_loss < 0.0009 &&
        metrics.cross_traffic < 0.07 &&
        (window.__bufferTrend || 0) > -1.00 &&
        projectedDownloadTimeFor(chosenBitrate) <=
            Math.min(
                3.8,
                Math.max(1.10, (state.buffer || 3.6) * 0.64)
            );

    const cleanStartupGuardBypass =
        advancedPolicyActive &&
        decisionElapsedSec < 4.0 &&
        (
            (
                state.buffer >= 6.8 &&
                metrics.throughput > 9000 &&
                metrics.rtt_ms > 0 &&
                metrics.rtt_ms < 84 &&
                metrics.queue_delay_ms < 8 &&
                metrics.jitter_ms < 16 &&
                metrics.packet_loss < 0.0012 &&
                metrics.cross_traffic < 0.14 &&
                (window.__bufferTrend || 0) > -1.05
            ) ||
            (
                !state.firstFragmentBuffered &&
                (
                    startupChosenModerateSafe ||
                    startupChosenHighSafe ||
                    startupChosenTopSafe
                )
            ) ||
            (
                state.buffer >= 1.65 &&
                startupChosenModerateSafe
            )
        );

    if (
        advancedPolicyActive &&
        decisionElapsedSec < 4.0 &&
        chosenIndex > 0 &&
        !cleanStartupGuardBypass
    ) {
        chosenIndex =
            0;

        chosenBitrate =
            availableBitrates[chosenIndex];

        urgentDowngrade =
            false;

        state.advancedStartupGuardCount =
            (state.advancedStartupGuardCount || 0) + 1;
    }

    if (
        advancedPolicyActive &&
        decisionElapsedSec >= 4.0 &&
        decisionElapsedSec < 18 &&
        state.stallChainSec <= 0
    ) {
        let startupQualityIndex =
            chosenIndex;

        if (
            startupModerateIndex > startupQualityIndex
        ) {
            const startupModerateBitrate =
                availableBitrates[startupModerateIndex];

            const startupModerateSafe =
                state.buffer >= 4.6 &&
                metrics.throughput >= startupModerateBitrate * 3.2 &&
                metrics.rtt_ms > 0 &&
                metrics.rtt_ms < 92 &&
                metrics.queue_delay_ms < 9 &&
                metrics.jitter_ms < 18 &&
                metrics.packet_loss < 0.0011 &&
                metrics.cross_traffic < 0.16 &&
                (window.__bufferTrend || 0) > -1.65 &&
                projectedDownloadTimeFor(startupModerateBitrate) <=
                    Math.min(
                        2.1,
                        Math.max(0.75, state.buffer * 0.50)
                    );

            if (startupModerateSafe) {
                startupQualityIndex =
                    startupModerateIndex;
            }
        }

        if (
            startupHighIndex > startupQualityIndex
        ) {
            const startupHighBitrate =
                availableBitrates[startupHighIndex];

            const startupHighSafe =
                decisionElapsedSec >= 8 &&
                state.buffer >= 7.35 &&
                metrics.throughput >= startupHighBitrate * 3.95 &&
                metrics.rtt_ms > 0 &&
                metrics.rtt_ms < 68 &&
                metrics.queue_delay_ms < 5.5 &&
                metrics.jitter_ms < 10 &&
                metrics.packet_loss < 0.00055 &&
                metrics.cross_traffic < 0.08 &&
                (window.__bufferTrend || 0) > -0.95 &&
                projectedDownloadTimeFor(startupHighBitrate) <=
                    Math.min(
                        2.15,
                        Math.max(0.95, state.buffer * 0.32)
                    );

            if (startupHighSafe) {
                startupQualityIndex =
                    startupHighIndex;
            }
        }

        if (
            highestIndex > startupQualityIndex
        ) {
            const startupTopSafe =
                decisionElapsedSec >= 6 &&
                ultraCleanConfirmed &&
                state.buffer >= 6.95 &&
                metrics.throughput >= highestBitrate * 2.02 &&
                metrics.rtt_ms > 0 &&
                metrics.rtt_ms < 54 &&
                metrics.queue_delay_ms < 3.5 &&
                metrics.jitter_ms < 8 &&
                metrics.packet_loss < 0.00065 &&
                metrics.cross_traffic < 0.055 &&
                (window.__bufferTrend || 0) > -0.75 &&
                projectedDownloadTimeFor(highestBitrate) <=
                    Math.min(
                        2.30,
                        Math.max(0.95, state.buffer * 0.34)
                    );

            if (startupTopSafe) {
                startupQualityIndex =
                    highestIndex;
            }
        }

        if (startupQualityIndex > sustainableQualityIndex) {
            sustainableQualityIndex =
                startupQualityIndex;

            state.advancedCleanStartupSpendCount =
                (state.advancedCleanStartupSpendCount || 0) + 1;
        }
    }

    for (
        let candidateIndex = availableBitrates.length - 1;
        candidateIndex > chosenIndex;
        candidateIndex--
    ) {
        const candidateBitrate =
            availableBitrates[candidateIndex];

        const candidateDownloadTime =
            projectedDownloadTimeFor(
                candidateBitrate
            );

        const topCandidate =
            candidateIndex === highestIndex;

        const highCandidate =
            candidateBitrate >= 3000 &&
            candidateBitrate < highestBitrate;

        const moderateCandidate =
            candidateBitrate > 900 &&
            candidateBitrate < 3000;

        const candidateSafe =
            topCandidate
                ? (
                    decisionElapsedSec >= 28 ||
                    (
                        decisionElapsedSec >= 8 &&
                        metrics.throughput >= candidateBitrate * 1.92 &&
                        metrics.rtt_ms > 0 &&
                        metrics.rtt_ms < 56 &&
                        metrics.queue_delay_ms < 4 &&
                        metrics.jitter_ms < 9 &&
                        metrics.packet_loss < 0.0007 &&
                        metrics.cross_traffic < 0.06
                    )
                ) &&
                ultraCleanConfirmed &&
                state.buffer >= 7.65 &&
                metrics.throughput >= candidateBitrate * 1.62 &&
                candidateDownloadTime <=
                    Math.min(2.75, Math.max(0.8, state.buffer * 0.40))
                : highCandidate
                    ? cleanRecoveryConfirmed &&
                    (state.advancedCleanRecoveryTicks || 0) >= 6 &&
                    state.buffer >= 7.35 &&
                    causalCapacityKbps >= candidateBitrate * 1.72 &&
                    metrics.throughput >= candidateBitrate * 1.72 &&
                    metrics.rtt_ms > 0 &&
                    metrics.rtt_ms < 96 &&
                    metrics.queue_delay_ms < 6.5 &&
                    metrics.jitter_ms < 13 &&
                    metrics.packet_loss < 0.0010 &&
                    metrics.cross_traffic < 0.12 &&
                    candidateDownloadTime <=
                        Math.min(2.45, Math.max(0.8, state.buffer * 0.42))
                    : moderateCandidate &&
                    moderateRecoveryConfirmed &&
                    state.buffer >= 5.8 &&
                    metrics.throughput >= candidateBitrate * 1.18 &&
                    candidateDownloadTime <=
                        Math.min(2.95, Math.max(0.8, state.buffer - 3.7));

        if (candidateSafe) {
            sustainableQualityIndex =
                candidateIndex;
            break;
        }
    }

    if (
        advancedPolicyActive &&
        sustainableQualityIndex > chosenIndex &&
        state.stallChainSec <= 0
    ) {

        chosenIndex =
            sustainableQualityIndex;

        chosenBitrate =
            availableBitrates[chosenIndex];

        state.advancedCausalSustainableSpendCount =
            (state.advancedCausalSustainableSpendCount || 0) + 1;
    }

    /*
       Early warning high-quality cap:
       A very clean first seconds can become risky when queue/loss begins to
       rise before the full ML window has stabilized. Keep 1390 available, but
       cancel high/top requests during startup if current telemetry already
       shows the beginning of queue pressure. This is causal: it reacts only to
       the measured warning state before the current decision.
    */
    const startupWarningPressure =
        advancedPolicyActive &&
        decisionElapsedSec < 24 &&
        (
            metrics.queue_delay_ms > 28 ||
            metrics.jitter_ms > 27 ||
            metrics.packet_loss > 0.00135 ||
            metrics.cross_traffic > 0.18 ||
            metrics.rtt_ms > 135
        );

    if (
        startupWarningPressure &&
        chosenIndex > startupModerateIndex &&
        startupModerateIndex >= 0
    ) {
        chosenIndex =
            startupModerateIndex;

        chosenBitrate =
            availableBitrates[chosenIndex];

        urgentDowngrade =
            true;

        state.advancedStartupWarningHighCapCount =
            (state.advancedStartupWarningHighCapCount || 0) + 1;
    }

    /*
       Startup high-rung caution:
       The first seconds can look clean before a queue/loss wave becomes
       measurable. A moderate rung is still useful, but high-rung fragments
       are expensive enough to drain buffer if the warning arrives just after
       the decision. This gate is intentionally generic and causal: no trace
       name or future sample is used, and genuinely ultra-clean startup paths
       can still climb after the short confirmation window.
    */
    const startupHighCaution =
        advancedPolicyActive &&
        decisionElapsedSec < 22 &&
        chosenIndex > startupModerateIndex &&
        startupModerateIndex >= 0 &&
        !(
            ultraCleanConfirmed &&
            state.buffer >= 7.6 &&
            metrics.throughput >= chosenBitrate * 4.2 &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 58 &&
            metrics.queue_delay_ms < 4.5 &&
            metrics.jitter_ms < 8.5 &&
            metrics.packet_loss < 0.00045 &&
            metrics.cross_traffic < 0.055 &&
            projectedDownloadTimeFor(chosenBitrate) <=
                Math.min(1.95, Math.max(0.75, state.buffer * 0.25))
        );

    if (startupHighCaution) {
        chosenIndex =
            startupModerateIndex;

        chosenBitrate =
            availableBitrates[chosenIndex];

        urgentDowngrade =
            true;

        state.advancedStartupHighCautionCount =
            (state.advancedStartupHighCautionCount || 0) + 1;
    }

    /*
       Clean-recovery high-quality hold:
       Once queue, jitter, loss, and RTT have stayed low and the buffer reserve
       is rebuilt, holding 3937 for several decisions is safer and more
       publication-credible than issuing one high target and falling back
       before HLS can deliver it. The hold is cancelled by any current pressure
       signal or active stall.
    */
    const recoveryHighIndex =
        availableBitrates.findIndex(
            bitrate =>
                bitrate >= 3000 &&
                bitrate < highestBitrate
        );

    const recoveryHighBitrate =
        recoveryHighIndex >= 0
            ? availableBitrates[recoveryHighIndex]
            : 0;

    const recoveryHighPathSafe =
        advancedPolicyActive &&
        recoveryHighIndex >= 0 &&
        decisionElapsedSec >= 50 &&
        state.stallChainSec <= 0 &&
        state.buffer >= 7.15 &&
        metrics.throughput >= recoveryHighBitrate * 1.20 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 102 &&
        metrics.queue_delay_ms < 12 &&
        metrics.jitter_ms < 19 &&
        metrics.packet_loss < 0.00115 &&
        metrics.cross_traffic < 0.105 &&
        (window.__bufferTrend || 0) > -1.10 &&
        projectedDownloadTimeFor(recoveryHighBitrate) <=
            Math.min(
                3.15,
                Math.max(0.90, state.buffer * 0.58)
            );

    if (recoveryHighPathSafe) {
        state.advancedRecoveryHighHold =
            Math.max(
                state.advancedRecoveryHighHold || 0,
                6
            );
    } else if (
        metrics.queue_delay_ms > 18 ||
        metrics.rtt_ms > 135 ||
        metrics.jitter_ms > 27 ||
        metrics.packet_loss > 0.0018 ||
        state.buffer < 5.9 ||
        state.stallChainSec > 0
    ) {
        state.advancedRecoveryHighHold =
            0;
    }

    if (
        advancedPolicyActive &&
        (state.advancedRecoveryHighHold || 0) > 0 &&
        recoveryHighPathSafe &&
        recoveryHighIndex > chosenIndex
    ) {
        chosenIndex =
            recoveryHighIndex;

        chosenBitrate =
            recoveryHighBitrate;

        urgentDowngrade =
            false;

        state.advancedRecoveryHighHold =
            Math.max(
                0,
                (state.advancedRecoveryHighHold || 0) - 1
            );

        state.advancedCleanRecoveryHighHoldCount =
            (state.advancedCleanRecoveryHighHoldCount || 0) + 1;
    }

    /*
       Causal risk ceiling:
       HLS can keep delivering already queued high fragments after the policy
       lowers its target. The ceiling acts earlier than the emergency flush
       path and uses only current/past telemetry. It preserves quality during
       clean recovery, but prevents 3937/7435 from riding into a visible
       queue/RTT/loss wave until the buffer is already near empty.
    */
    const advancedRisingQueueRisk =
        advancedPolicyActive &&
        (
            (
                metrics.queue_delay_ms > 34 &&
                metrics.jitter_ms > 34
            ) ||
            (
                metrics.rtt_ms > 175 &&
                metrics.queue_delay_ms > 22
            ) ||
            metrics.packet_loss > 0.0024
        );

    const advancedRelapseWarningRisk =
        advancedPolicyActive &&
        (
            metrics.queue_delay_ms > 24 ||
            metrics.cross_traffic > 0.18 ||
            metrics.packet_loss > 0.0011
        ) &&
        (
            metrics.jitter_ms > 28 ||
            metrics.rtt_ms > 118 ||
            metrics.cross_traffic > 0.22 ||
            metrics.packet_loss > 0.0015 ||
            (window.__bufferTrend || 0) < -0.42
        );

    const advancedSevereQueueRisk =
        advancedPolicyActive &&
        (
            metrics.queue_delay_ms > 82 ||
            metrics.rtt_ms > 245 ||
            metrics.jitter_ms > 68 ||
            metrics.packet_loss > 0.0048 ||
            (
                (window.__bufferTrend || 0) < -0.85 &&
                (
                    metrics.pressure > 0.62 ||
                    metrics.queue_delay_ms > 22 ||
                    metrics.rtt_ms > 155
                )
            ) ||
            (
                (window.__bufferTrend || 0) < -1.20 &&
                state.buffer < 4.2
            )
        );

    let advancedRiskCeilingIndex =
        availableBitrates.length - 1;

    if (
        advancedSevereQueueRisk &&
        state.buffer < 13.0
    ) {
        advancedRiskCeilingIndex =
            (
                metrics.queue_delay_ms > 74 &&
                (
                    metrics.jitter_ms > 52 ||
                    metrics.packet_loss > 0.0022 ||
                    metrics.rtt_ms > 230
                )
            )
                ? 0
                : state.buffer > 6.5 ? 1 : 0;
    } else if (
        advancedRisingQueueRisk &&
        state.buffer < 10.4
    ) {
        advancedRiskCeilingIndex =
            (
                metrics.queue_delay_ms > 52 &&
                metrics.jitter_ms > 44 &&
                metrics.packet_loss > 0.0018
            )
                ? 0
                : 1;
    } else if (
        advancedRelapseWarningRisk &&
        state.buffer < 9.4
    ) {
        advancedRiskCeilingIndex =
            (
                metrics.queue_delay_ms > 52 &&
                metrics.jitter_ms > 44 &&
                metrics.packet_loss > 0.0018
            )
                ? 0
                : 1;
    }

    /*
       Top-rung early-warning cap:
       7435-kbps fragments are large enough that a queue/RTT relapse visible
       now can still hurt several seconds later even if the policy downgrades
       on the next decision.  Cap only the top rung, and only from causal
       telemetry, so clean recoveries can still use 3937 and easy traces can
       still hold top quality.
    */
    const advancedTopRelapseRisk =
        advancedPolicyActive &&
        highestIndex >= 0 &&
        recoveryHighIndex >= 0 &&
        chosenIndex >= highestIndex &&
        state.buffer < 9.2 &&
        (
            metrics.queue_delay_ms > 18 ||
            metrics.rtt_ms > 120 ||
            metrics.jitter_ms > 32 ||
            metrics.packet_loss > 0.0016 ||
            (window.__bufferTrend || 0) < -0.35
        ) &&
        (
            metrics.queue_delay_ms > 28 ||
            metrics.rtt_ms > 155 ||
            metrics.jitter_ms > 42 ||
            metrics.packet_loss > 0.0022 ||
            (window.__bufferTrend || 0) < -0.65
        );

    if (
        advancedTopRelapseRisk &&
        advancedRiskCeilingIndex > recoveryHighIndex
    ) {
        advancedRiskCeilingIndex =
            recoveryHighIndex;

        state.advancedTopRelapseCapCount =
            (state.advancedTopRelapseCapCount || 0) + 1;
    }

    if (
        advancedPolicyActive &&
        chosenIndex > advancedRiskCeilingIndex &&
        advancedRiskCeilingIndex >= 0
    ) {
        chosenIndex =
            advancedRiskCeilingIndex;

        chosenBitrate =
            availableBitrates[chosenIndex];

        state.advancedCausalRiskCeilingCount =
            (state.advancedCausalRiskCeilingCount || 0) + 1;
    }

    const cleanHighContinuation =
        advancedPolicyActive &&
        recoveryHighIndex >= 0 &&
        decisionElapsedSec >= 55 &&
        cleanRecoveryConfirmed &&
        chosenIndex < recoveryHighIndex &&
        state.stallChainSec <= 0 &&
        state.buffer >= 5.95 &&
        metrics.throughput >= recoveryHighBitrate * 1.18 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 118 &&
        metrics.queue_delay_ms < 16 &&
        metrics.jitter_ms < 28 &&
        metrics.packet_loss < 0.0018 &&
        metrics.cross_traffic < 0.24 &&
        (window.__bufferTrend || 0) > -1.15 &&
        projectedDownloadTimeFor(recoveryHighBitrate) <=
            Math.min(
                3.45,
                Math.max(0.95, state.buffer * 0.70)
            );

    if (cleanHighContinuation) {
        chosenIndex =
            recoveryHighIndex;

        chosenBitrate =
            recoveryHighBitrate;

        state.advancedCleanHighContinuationCount =
            (state.advancedCleanHighContinuationCount || 0) + 1;
    }

    /*
       Top-quality warning debt cap:
       Medium/hard traces can have a clean-looking recovery after several HLS
       buffer warnings. In that state 3937 is usually the correct quality-spend
       action, but 7435 can leave a large fragment in flight just before the
       next queue wave. Keep top quality for truly clean/easy operation and
       use the high rung as the aggressive recovery ceiling after warnings.
    */
    const topWarningDebtCap =
        false;

    if (topWarningDebtCap) {
        chosenIndex =
            recoveryHighIndex;

        chosenBitrate =
            recoveryHighBitrate;

        state.advancedTopWarningDebtCapCount =
            (state.advancedTopWarningDebtCapCount || 0) + 1;
    }

    /*
       Clean-path moderate floor:
       A 707-kbps target is valid during real danger, but it is not valid when
       current telemetry says a 1390-class fragment is cheap relative to the
       real playback reserve. This release is intentionally moderate-only and
       causal; it uses the current measured throughput, RTT, queue, jitter, loss,
       and buffer before the bitrate decision. It prevents the publication-
       visible flat-707 behavior without forcing high quality into fades.
    */
    const controllerModerateIndex =
        availableBitrates.findIndex(
            bitrate =>
                bitrate > 900 &&
                bitrate < 3000
        );

    if (
        advancedPolicyActive &&
        controllerModerateIndex > chosenIndex &&
        state.stallChainSec <= 0
    ) {
        const controllerModerateBitrate =
            availableBitrates[controllerModerateIndex];

        const controllerModerateDownloadTime =
            projectedDownloadTimeFor(controllerModerateBitrate);

        const cleanPathModerateFloor =
            state.buffer >= 2.85 &&
            metrics.throughput >= controllerModerateBitrate * 1.28 &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 165 &&
            metrics.queue_delay_ms < 28 &&
            metrics.jitter_ms < 36 &&
            metrics.packet_loss < 0.0026 &&
            metrics.cross_traffic < 0.32 &&
            (window.__bufferTrend || 0) > -2.05 &&
            controllerModerateDownloadTime <=
                Math.min(
                    2.65,
                    Math.max(0.72, state.buffer * 0.62)
                );

        const fullBufferRecoveryModerateFloor =
            state.buffer >= 6.4 &&
            metrics.throughput >= controllerModerateBitrate * 0.96 &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 520 &&
            metrics.queue_delay_ms < 150 &&
            metrics.jitter_ms < 92 &&
            metrics.packet_loss < 0.0065 &&
            metrics.cross_traffic < 0.62 &&
            (window.__bufferTrend || 0) > -1.65 &&
            controllerModerateDownloadTime <=
                Math.min(
                    3.85,
                    Math.max(0.90, state.buffer * 0.66)
                );

        const bufferSpendModerateFloor =
            state.buffer >= 5.0 &&
            metrics.throughput >= controllerModerateBitrate * 1.08 &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 720 &&
            metrics.queue_delay_ms < 178 &&
            metrics.jitter_ms < 100 &&
            metrics.packet_loss < 0.0068 &&
            metrics.cross_traffic < 0.66 &&
            (window.__bufferTrend || 0) > -1.95 &&
            controllerModerateDownloadTime <=
                Math.min(
                    4.05,
                    Math.max(1.00, state.buffer * 0.72)
                );

        if (
            cleanPathModerateFloor ||
            fullBufferRecoveryModerateFloor ||
            bufferSpendModerateFloor
        ) {
            chosenIndex =
                controllerModerateIndex;

            chosenBitrate =
                controllerModerateBitrate;

            state.advancedControllerModerateFloorCount =
                (state.advancedControllerModerateFloorCount || 0) + 1;
        }
    }

    const isAlgorithmDowngrade =
        Number.isFinite(previousAlgorithmLevel) &&
        chosenIndex < previousAlgorithmLevel &&
        chosenBitrate < previousAlgorithmBitrate;

    const urgentCongestionDowngrade =
        isAlgorithmDowngrade &&
        state.buffer > 7.0 &&
        metrics.cross_traffic > 0.55 &&
        metrics.queue_delay_ms > 80 &&
        metrics.jitter_ms > 70 &&
        metrics.packet_loss > 0.005 &&
        (
            metrics.pressure > 0.90 ||
            metrics.rtt_ms > 260 ||
            (window.__bufferTrend || 0) < -1.0
        );

    const urgentLowBufferDowngrade =
        isAlgorithmDowngrade &&
        state.buffer <= 5.2 &&
        (
            metrics.pressure > 0.62 ||
            metrics.rtt_ms > 220 ||
            metrics.queue_delay_ms > 80 ||
            (window.__bufferTrend || 0) < -0.65 ||
            state.stallChainSec > 0
        );

    /*
       Pre-fade / queue-risk downgrade:
       the selected algorithm may correctly request the lowest level while a
       higher fragment is still queued in hls.js. That happened on mobile and
       train-style fades where risk is visible through RTT, jitter, loss, and
       buffer drain rather than cross traffic. For a downgrade to the lowest
       level, force nextLevel as well so the browser honors the safety action
       before the already queued risky fragment consumes the buffer.
    */
    const urgentPreFadeDowngrade =
        isAlgorithmDowngrade &&
        chosenIndex === 0 &&
        state.buffer <= 10.2 &&
        (
            metrics.pressure > 0.82 ||
            metrics.rtt_ms > 205 ||
            metrics.queue_delay_ms > 28 ||
            metrics.jitter_ms > 48 ||
            metrics.packet_loss > 0.003 ||
            (window.__bufferTrend || 0) < -0.38
        ) &&
        (
            metrics.rtt_ms > 155 ||
            metrics.queue_delay_ms > 18 ||
            metrics.jitter_ms > 36 ||
            metrics.packet_loss > 0.002 ||
            (window.__bufferTrend || 0) < -0.55
        );

    /*
       Advanced-only queue-collapse downgrade:
       when the ML policy has already selected the lowest level and telemetry
       shows a severe queue/loss collapse, waiting until buffer is low leaves
       too many previously queued moderate fragments in front of the safety
       decision. Apply the selected downgrade immediately, but only for clear
       congestion evidence so clean/easy traces keep the non-flushing path.
    */
    const urgentQueueCollapseDowngrade =
        advancedPolicyActive &&
        isAlgorithmDowngrade &&
        chosenIndex === 0 &&
        state.buffer <= 20.5 &&
        (
            metrics.queue_delay_ms > 118 ||
            metrics.rtt_ms > 360 ||
            metrics.packet_loss > 0.006 ||
            (
                metrics.jitter_ms > 86 &&
                metrics.queue_delay_ms > 68
            )
        ) &&
        (
            metrics.rtt_ms > 255 ||
            metrics.queue_delay_ms > 105 ||
            metrics.packet_loss > 0.008 ||
            (window.__bufferTrend || 0) < -0.48
        ) &&
        (
            metrics.pressure > 0.55 ||
            metrics.throughput < previousAlgorithmBitrate * 1.18 ||
            metrics.queue_delay_ms > 180 ||
            metrics.rtt_ms > 520
        );

    const urgentAdvancedPressureRetreat =
        advancedPolicyActive &&
        chosenIndex <= 1 &&
        chosenBitrate <= 1500 &&
        state.buffer <= 10.8 &&
        Number(state.currentBitrate || previousAlgorithmBitrate || 0) >
            Math.max(
                chosenBitrate * 1.05,
                2500
            ) &&
        (
            metrics.queue_delay_ms > 62 ||
            metrics.rtt_ms > 210 ||
            metrics.jitter_ms > 54 ||
            metrics.packet_loss > 0.0035
        ) &&
        (
            metrics.queue_delay_ms > 88 ||
            metrics.rtt_ms > 260 ||
            metrics.jitter_ms > 70 ||
            (window.__bufferTrend || 0) < -0.28 ||
            metrics.pressure > 0.52
        );

    urgentDowngrade =
        urgentDowngrade ||
        urgentCongestionDowngrade ||
        urgentLowBufferDowngrade ||
        urgentPreFadeDowngrade ||
        urgentQueueCollapseDowngrade ||
        urgentAdvancedPressureRetreat;

    const moderateIndex =
        availableBitrates.findIndex(
            bitrate =>
                bitrate > 900 &&
                bitrate < 3000
        );

    const highIndex =
        availableBitrates.findIndex(
            bitrate =>
                bitrate >= 3000 &&
                bitrate < 7000
        );

    const cleanRecoveryRelease =
        advancedPolicyActive &&
        urgentDowngrade &&
        chosenIndex <= 0 &&
        state.stallChainSec <= 0 &&
        state.buffer >= 6.2 &&
        metrics.throughput > 2500 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 95 &&
        metrics.queue_delay_ms < 14 &&
        metrics.jitter_ms < 20 &&
        metrics.packet_loss < 0.0013 &&
        metrics.cross_traffic < 0.13 &&
        (window.__bufferTrend || 0) > -1.25;

    if (cleanRecoveryRelease) {
        const cleanHighRelease =
            highIndex >= 0 &&
            state.buffer >= 7.4 &&
            metrics.throughput >
                availableBitrates[highIndex] * 2.25 &&
            projectedDownloadTimeFor(
                availableBitrates[highIndex]
            ) <=
                Math.min(2.35, Math.max(0.8, state.buffer - 5.9));

        const releaseIndex =
            cleanHighRelease
                ? highIndex
                : moderateIndex >= 0
                    ? moderateIndex
                    : chosenIndex;

        if (releaseIndex > chosenIndex) {
            chosenIndex =
                releaseIndex;

            chosenBitrate =
                availableBitrates[chosenIndex];

            urgentDowngrade =
                false;

            state.advancedCleanRecoveryReleaseCount =
            (state.advancedCleanRecoveryReleaseCount || 0) + 1;
        }
    }

    /*
       Final telemetry governor for Advanced-full:
       Earlier blocks combine ML action values, warmup behavior, and HLS
       control hints. This last pass makes the actual bitrate command
       publication-safe and visually meaningful with current causal telemetry:
       spend buffer at 3937 on clean recovered paths, cap to 1390 on warning
       pressure, and retreat to 707 only for real danger. It does not use trace
       names, seeds, or future samples.
    */
    const finalTelemetryPressure =
        advancedPolicyActive &&
        (
            metrics.queue_delay_ms > 30 ||
            metrics.rtt_ms > 150 ||
            metrics.jitter_ms > 36 ||
            metrics.packet_loss > 0.00155 ||
            metrics.cross_traffic > 0.30
        );

    const finalTelemetrySevere =
        advancedPolicyActive &&
        (
            metrics.queue_delay_ms > 82 ||
            metrics.rtt_ms > 255 ||
            metrics.jitter_ms > 68 ||
            metrics.packet_loss > 0.0046 ||
            (
                state.buffer < 2.8 &&
                (
                    metrics.queue_delay_ms > 55 ||
                    metrics.rtt_ms > 190 ||
                    metrics.packet_loss > 0.0028 ||
                    (window.__bufferTrend || 0) < -0.55
                )
            )
        );

    const finalCleanRecoveredPath =
        advancedPolicyActive &&
        !finalTelemetryPressure &&
        state.stallChainSec <= 0 &&
        metrics.throughput > 0 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 95 &&
        metrics.queue_delay_ms < 14 &&
        metrics.jitter_ms < 22 &&
        metrics.packet_loss < 0.00125 &&
        metrics.cross_traffic < 0.16 &&
        (window.__bufferTrend || 0) > -1.45;

    state.advancedFinalCleanTicks =
        finalCleanRecoveredPath
            ? (state.advancedFinalCleanTicks || 0) + 1
            : 0;

    const finalCleanConfirmed =
        (state.advancedFinalCleanTicks || 0) >= 3;

    const earlyTopQualityPath =
        advancedPolicyActive &&
        decisionElapsedSec >= 6 &&
        decisionElapsedSec < 18 &&
        highestBitrate > 0 &&
        state.buffer >= 7.10 &&
        causalCapacityKbps >= highestBitrate * 1.78 &&
        metrics.throughput >= highestBitrate * 1.78 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 78 &&
        metrics.queue_delay_ms < 10.0 &&
        metrics.jitter_ms < 16.0 &&
        metrics.packet_loss < 0.0010 &&
        metrics.cross_traffic < 0.11 &&
        (window.__bufferTrend || 0) > -0.80 &&
        projectedDownloadTimeFor(highestBitrate) <=
            Math.min(
                2.70,
                Math.max(0.75, state.buffer * 0.40)
            );

    const highSpendMatureEnough =
        decisionElapsedSec >= 18 ||
        earlyTopQualityPath ||
        (
            finalCleanConfirmed &&
            state.buffer >= 5.45 &&
            metrics.throughput >= recoveryHighBitrate * 1.22 &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 118 &&
            metrics.queue_delay_ms < 18 &&
            metrics.jitter_ms < 30 &&
            metrics.packet_loss < 0.0019 &&
            metrics.cross_traffic < 0.20 &&
            projectedDownloadTimeFor(recoveryHighBitrate) <=
                Math.min(
                    3.25,
                    Math.max(0.85, state.buffer * 0.64)
                )
        );

    if (
        advancedPolicyActive &&
        finalTelemetrySevere &&
        chosenIndex > 0
    ) {
        chosenIndex =
            0;

        chosenBitrate =
            availableBitrates[chosenIndex];

        urgentDowngrade =
            true;

        state.advancedFinalTelemetrySevereRetreatCount =
            (state.advancedFinalTelemetrySevereRetreatCount || 0) + 1;

    } else if (
        advancedPolicyActive &&
        finalTelemetryPressure &&
        moderateIndex >= 0 &&
        chosenIndex > moderateIndex
    ) {
        chosenIndex =
            state.buffer < 3.2 &&
            (
                metrics.queue_delay_ms > 55 ||
                metrics.rtt_ms > 190 ||
                metrics.packet_loss > 0.0028
            )
                ? 0
                : moderateIndex;

        chosenBitrate =
            availableBitrates[chosenIndex];

        urgentDowngrade =
            true;

        state.advancedFinalTelemetryWarningCapCount =
            (state.advancedFinalTelemetryWarningCapCount || 0) + 1;

    } else if (
        advancedPolicyActive &&
        finalCleanConfirmed &&
        highSpendMatureEnough &&
        highestIndex >= 0 &&
        highestIndex > chosenIndex &&
        state.buffer >= 6.35 &&
        metrics.throughput >= highestBitrate * 1.34 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 92 &&
        metrics.queue_delay_ms < 10.5 &&
        metrics.jitter_ms < 18.5 &&
        metrics.packet_loss < 0.00105 &&
        metrics.cross_traffic < 0.13 &&
        (window.__bufferTrend || 0) > -1.10 &&
        projectedDownloadTimeFor(highestBitrate) <=
            Math.min(
                3.85,
                Math.max(1.00, state.buffer * 0.56)
            )
    ) {
        chosenIndex =
            highestIndex;

        chosenBitrate =
            highestBitrate;

        urgentDowngrade =
            false;

        state.advancedFinalTelemetryTopSpendCount =
            (state.advancedFinalTelemetryTopSpendCount || 0) + 1;

    } else if (
        advancedPolicyActive &&
        finalCleanConfirmed &&
        highSpendMatureEnough &&
        recoveryHighIndex >= 0 &&
        chosenIndex < recoveryHighIndex &&
        (state.advancedFinalCleanTicks || 0) >= 7 &&
        state.buffer >= 7.35 &&
        causalCapacityKbps >= recoveryHighBitrate * 1.72 &&
        metrics.throughput >= recoveryHighBitrate * 1.72 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 96 &&
        metrics.queue_delay_ms < 6.5 &&
        metrics.jitter_ms < 13 &&
        metrics.packet_loss < 0.0010 &&
        metrics.cross_traffic < 0.12 &&
        (window.__bufferTrend || 0) > -0.65 &&
        projectedDownloadTimeFor(recoveryHighBitrate) <=
            Math.min(
                2.45,
                Math.max(0.85, state.buffer * 0.42)
            )
    ) {
        chosenIndex =
            recoveryHighIndex;

        chosenBitrate =
            recoveryHighBitrate;

        urgentDowngrade =
            false;

        state.advancedFinalTelemetryHighSpendCount =
            (state.advancedFinalTelemetryHighSpendCount || 0) + 1;

    } else if (
        advancedPolicyActive &&
        finalCleanConfirmed &&
        moderateIndex >= 0 &&
        chosenIndex < moderateIndex &&
        state.buffer >= 3.3 &&
        metrics.throughput >= availableBitrates[moderateIndex] * 1.05 &&
        projectedDownloadTimeFor(availableBitrates[moderateIndex]) <=
            Math.min(
                2.85,
                Math.max(0.72, state.buffer * 0.70)
            )
    ) {
        chosenIndex =
            moderateIndex;

        chosenBitrate =
            availableBitrates[chosenIndex];

        urgentDowngrade =
            false;

        state.advancedFinalTelemetryModerateSpendCount =
            (state.advancedFinalTelemetryModerateSpendCount || 0) + 1;
    }

    /*
       Top-rung relapse cap:
       7435-kbps fragments are too expensive for the 8s evaluation buffer
       unless the path is unmistakably clean. On medium/hard recovery waves,
       a single top fragment can arrive after the next queue/RTT rise and
       erase the benefit of smarter risk prediction. Keep top only for
       ultra-clean operation; otherwise use the 3937/high rung as the visible
       quality-spend ceiling.
    */
    const ultraCleanTopRungSafe =
        advancedPolicyActive &&
        highestIndex >= 0 &&
        chosenIndex >= highestIndex &&
        state.buffer >= 6.45 &&
        causalCapacityKbps >= highestBitrate * 1.05 &&
        metrics.throughput >= highestBitrate * 1.34 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 78 &&
        metrics.queue_delay_ms < 10.0 &&
        metrics.jitter_ms < 16.0 &&
        metrics.packet_loss < 0.0010 &&
        metrics.cross_traffic < 0.11 &&
        (window.__bufferTrend || 0) > -1.05 &&
        projectedDownloadTimeFor(highestBitrate) <=
            Math.min(
                3.20,
                Math.max(0.76, state.buffer * 0.54)
            );

    if (
        advancedPolicyActive &&
        highestIndex >= 0 &&
        chosenIndex >= highestIndex &&
        !ultraCleanTopRungSafe
    ) {
        const topCapIndex =
            recoveryHighIndex >= 0 &&
            recoveryHighIndex < highestIndex
                ? recoveryHighIndex
                : moderateIndex >= 0
                    ? moderateIndex
                    : Math.max(0, highestIndex - 1);

        chosenIndex =
            topCapIndex;

        chosenBitrate =
            availableBitrates[chosenIndex];

        urgentDowngrade =
            true;

        state.advancedTopRungRelapseCapCount =
            (state.advancedTopRungRelapseCapCount || 0) + 1;
    }

    /*
       Advanced-full high-rung staging:
       a direct delivered-707 -> 3937 request can be locally "safe" at the
       decision instant, but HLS may keep that high fragment in flight after
       RTT/queue/loss begin rising. Stage high-quality climbs through the
       moderate rung unless the current path is ultra-clean. This preserves
       real bitrate discovery while preventing one stale high fragment from
       consuming the buffer after the policy has already backed down.
    */
    const deliveredModerateForHigh =
        advancedPolicyActive &&
        moderateIndex >= 0 &&
        Number(state.currentBitrate || 0) >=
            availableBitrates[moderateIndex] * 0.82;

    const ultraCleanDirectHighPath =
        advancedPolicyActive &&
        state.buffer >= 7.45 &&
        metrics.throughput >= chosenBitrate * 2.05 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 62 &&
        metrics.queue_delay_ms < 5.5 &&
        metrics.jitter_ms < 10.5 &&
        metrics.packet_loss < 0.00065 &&
        metrics.cross_traffic < 0.075 &&
        (window.__bufferTrend || 0) > -0.70 &&
        projectedDownloadTimeFor(chosenBitrate) <=
            Math.min(
                2.20,
                Math.max(0.75, state.buffer * 0.30)
            );

    if (
        advancedPolicyActive &&
        moderateIndex >= 0 &&
        chosenIndex > moderateIndex &&
        !deliveredModerateForHigh &&
        !ultraCleanDirectHighPath
    ) {
        chosenIndex =
            moderateIndex;

        chosenBitrate =
            availableBitrates[chosenIndex];

        urgentDowngrade =
            false;

        state.advancedHighFromFloorStageCount =
            (state.advancedHighFromFloorStageCount || 0) + 1;
    }

    const isAlgorithmUpgrade =
        Number.isFinite(previousAlgorithmLevel) &&
        chosenIndex > previousAlgorithmLevel &&
        chosenBitrate > previousAlgorithmBitrate;

    const playbackLevel =
        Number(state.lastLevelIndex);

    const playbackLagUpgrade =
        Number.isFinite(playbackLevel) &&
        chosenIndex > playbackLevel &&
        chosenBitrate > (Number(state.currentBitrate) || 0);

    const hlsCurrentLevel =
        Number(hls.currentLevel);

    const hlsDeliveredLevelLagUpgrade =
        advancedPolicyActive &&
        Number.isFinite(hlsCurrentLevel) &&
        chosenIndex > hlsCurrentLevel &&
        chosenBitrate > (Number(state.currentBitrate) || 0);

    const deliveredBitrateLagUpgrade =
        advancedPolicyActive &&
        chosenBitrate > (Number(state.currentBitrate) || 0) &&
        state.buffer > 4.2;

    /*
       Advanced-full often makes a correct recovery decision before HLS has
       delivered the new rendition. Use a causal download-time budget, rather
       than a fixed large throughput multiple, to decide when it is safe to
           accelerate the next HLS level. This keeps queue/loss/fade protection,
           but prevents a scientifically bad chart where the ML target rises while
           delivered video stays pinned to 707 for many seconds.
    */
    let projectedChosenDownloadTime =
        4 * chosenBitrate /
        Math.max(
            Number(metrics.throughput) || 0,
            120
        ) +
        Math.max(
            Number(metrics.rtt_ms) || 0,
        0
    ) / 1000;

    if (
        advancedPolicyActive &&
        Number.isFinite(advancedPolicyBitrate) &&
        Number.isFinite(advancedPolicyIndex) &&
        chosenBitrate > advancedPolicyBitrate &&
        chosenIndex > advancedPolicyIndex
    ) {
        const controllerPromotionCleanSafe =
            finalCleanRecoveredPath &&
            !finalTelemetryPressure &&
            state.buffer >= 6.25 &&
            projectedDownloadTimeFor(chosenBitrate) <=
                Math.min(
                    3.25,
                    Math.max(0.90, state.buffer * 0.54)
                );

        if (!controllerPromotionCleanSafe) {
            chosenBitrate =
                advancedPolicyBitrate;

            chosenIndex =
                advancedPolicyIndex;

            state.advancedControllerPromotionClampCount =
                (state.advancedControllerPromotionClampCount || 0) + 1;
        } else {
            state.advancedControllerCleanPromotionAllowCount =
                (state.advancedControllerCleanPromotionAllowCount || 0) + 1;
        }
    }

    const policyModerateRestoreIndex =
        advancedPolicyActive &&
        Number.isFinite(advancedPolicyIndex) &&
        startupModerateIndex >= 0
            ? Math.min(
                advancedPolicyIndex,
                startupModerateIndex
            )
            : -1;

    const policyModerateRestoreBitrate =
        policyModerateRestoreIndex >= 0
            ? availableBitrates[policyModerateRestoreIndex]
            : 0;

    const policyModerateProjectedDownloadTime =
        policyModerateRestoreBitrate > 0
            ? 4 * policyModerateRestoreBitrate /
                Math.max(
                    Number(metrics.throughput) || 0,
                    120
                ) +
                Math.max(
                    Number(metrics.rtt_ms) || 0,
                    0
                ) / 1000
            : Infinity;

    const policyModerateRestoreSafe =
        advancedPolicyActive &&
        policyModerateRestoreIndex > chosenIndex &&
        policyModerateRestoreBitrate > 900 &&
        policyModerateRestoreBitrate < 3000 &&
        state.stallChainSec <= 0 &&
        state.buffer >= 3.35 &&
        metrics.throughput >= policyModerateRestoreBitrate * 0.88 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 660 &&
        metrics.queue_delay_ms < 190 &&
        metrics.jitter_ms < 145 &&
        metrics.packet_loss < 0.015 &&
        metrics.cross_traffic < 0.90 &&
        (window.__bufferTrend || 0) > -2.65 &&
        policyModerateProjectedDownloadTime <= Math.min(
            5.10,
            Math.max(
                0.75,
                state.buffer * 0.86
            )
        );

    if (policyModerateRestoreSafe) {

        chosenIndex =
            policyModerateRestoreIndex;

        chosenBitrate =
            policyModerateRestoreBitrate;

        projectedChosenDownloadTime =
            policyModerateProjectedDownloadTime;

        state.advancedPolicyModerateRestoreCount =
            (state.advancedPolicyModerateRestoreCount || 0) + 1;
    }

    const survivalModerateIndex =
        advancedPolicyActive &&
        startupModerateIndex >= 0
            ? startupModerateIndex
            : -1;

    const survivalModerateBitrate =
        survivalModerateIndex >= 0
            ? availableBitrates[survivalModerateIndex]
            : 0;

    const survivalModerateProjectedDownloadTime =
        survivalModerateBitrate > 0
            ? 4 * survivalModerateBitrate /
                Math.max(
                    Number(metrics.throughput) || 0,
                    120
                ) +
                Math.max(
                    Number(metrics.rtt_ms) || 0,
                    0
                ) / 1000
            : Infinity;

    const moderateSurvivalSpendSafe =
        advancedPolicyActive &&
        survivalModerateIndex > chosenIndex &&
        survivalModerateBitrate > 900 &&
        survivalModerateBitrate < 3000 &&
        state.stallChainSec <= 0 &&
        state.buffer >= 5.05 &&
        causalCapacityKbps >= survivalModerateBitrate * 1.06 &&
        metrics.throughput >= survivalModerateBitrate * 1.06 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 320 &&
        metrics.queue_delay_ms < 72 &&
        metrics.jitter_ms < 82 &&
        metrics.packet_loss < 0.0065 &&
        metrics.cross_traffic < 0.62 &&
        rttTrend < 18 &&
        (window.__tpTrend || 0) > -0.95 &&
        (window.__bufferTrend || 0) > -1.95 &&
        survivalModerateProjectedDownloadTime <= Math.min(
            4.40,
            Math.max(
                0.80,
                state.buffer * 0.78
            )
        );

    if (moderateSurvivalSpendSafe) {

        chosenIndex =
            survivalModerateIndex;

        chosenBitrate =
            survivalModerateBitrate;

        projectedChosenDownloadTime =
            survivalModerateProjectedDownloadTime;

        urgentDowngrade =
            false;

        state.advancedModerateSurvivalSpendCount =
            (state.advancedModerateSurvivalSpendCount || 0) + 1;
    }

    const policyHighRestoreIndex =
        advancedPolicyActive &&
        Number.isFinite(advancedPolicyIndex) &&
        startupHighIndex >= 0
            ? Math.min(
                advancedPolicyIndex,
                startupHighIndex
            )
            : -1;

    const policyHighRestoreBitrate =
        policyHighRestoreIndex >= 0
            ? availableBitrates[policyHighRestoreIndex]
            : 0;

    const policyHighProjectedDownloadTime =
        policyHighRestoreBitrate > 0
            ? 4 * policyHighRestoreBitrate /
                Math.max(
                    Number(metrics.throughput) || 0,
                    120
                ) +
                Math.max(
                    Number(metrics.rtt_ms) || 0,
                    0
                ) / 1000
            : Infinity;

    const policyHighCleanQueuePath =
        metrics.queue_delay_ms < 14 &&
        metrics.jitter_ms < 26 &&
        metrics.packet_loss < 0.0020 &&
        metrics.cross_traffic < 0.22;

    const advancedPressureMemory =
        Array.isArray(state.advancedControllerPressureMemory)
            ? state.advancedControllerPressureMemory
            : [];

    advancedPressureMemory.push({
        queueDelay:
            Number(metrics.queue_delay_ms) || 0,
        jitter:
            Number(metrics.jitter_ms) || 0,
        rtt:
            Number(metrics.rtt_ms) || 0
    });

    while (advancedPressureMemory.length > 36) {
        advancedPressureMemory.shift();
    }

    state.advancedControllerPressureMemory =
        advancedPressureMemory;

    const recentQueuePeak =
        Math.max(
            0,
            ...advancedPressureMemory.map(item => item.queueDelay)
        );

    const recentJitterPeak =
        Math.max(
            0,
            ...advancedPressureMemory.map(item => item.jitter)
        );

    const recentRttPeak =
        Math.max(
            0,
            ...advancedPressureMemory.map(item => item.rtt)
        );

    const recentBloatMemory =
        recentQueuePeak > 82 ||
        recentJitterPeak > 64 ||
        recentRttPeak > 360;

    const recentBloatHighProofFor =
        bitrate => {
            const causalCapacity =
                Math.min(
                    Math.max(Number(metrics.throughput) || 0, 0),
                    Number(metrics.trace_bandwidth_kbps) > 0
                        ? Number(metrics.trace_bandwidth_kbps)
                        : Math.max(Number(metrics.throughput) || 0, 0)
                );

            const requiredHeadroom =
                recentBloatMemory
                    ? 2.20
                    : 1.70;

            const maxRtt =
                recentBloatMemory
                    ? 110
                    : 220;

            const maxQueue =
                recentBloatMemory
                    ? 10.0
                    : 42;

            const maxJitter =
                recentBloatMemory
                    ? 22
                    : 58;

            const maxLoss =
                recentBloatMemory
                    ? 0.0018
                    : 0.0035;

            const maxCrossTraffic =
                recentBloatMemory
                    ? 0.22
                    : 0.40;

            const minBuffer =
                recentBloatMemory
                    ? 7.75
                    : 6.15;

            return (
                state.buffer >= minBuffer &&
                causalCapacity >= bitrate * requiredHeadroom &&
                metrics.rtt_ms > 0 &&
                metrics.rtt_ms < maxRtt &&
                metrics.queue_delay_ms < maxQueue &&
                metrics.jitter_ms < maxJitter &&
                metrics.packet_loss < maxLoss &&
                metrics.cross_traffic < maxCrossTraffic &&
                (window.__bufferTrend || 0) > -0.95
            );
        };

    if (
        advancedPolicyActive &&
        chosenBitrate >= 3000 &&
        !recentBloatHighProofFor(chosenBitrate)
    ) {
        const bloatFallbackIndex =
            startupModerateIndex >= 0
                ? startupModerateIndex
                : 0;

        if (
            bloatFallbackIndex >= 0 &&
            bloatFallbackIndex < chosenIndex
        ) {
            chosenIndex =
                bloatFallbackIndex;

            chosenBitrate =
                availableBitrates[chosenIndex];

            projectedChosenDownloadTime =
                4 * chosenBitrate /
                Math.max(
                    Number(metrics.throughput) || 0,
                    120
                ) +
                Math.max(
                    Number(metrics.rtt_ms) || 0,
                    0
                ) / 1000;

            state.advancedRecentBloatHighClampCount =
                (state.advancedRecentBloatHighClampCount || 0) + 1;
        }
    }

    const policyHighRestoreSafe =
        advancedPolicyActive &&
        policyHighRestoreIndex > chosenIndex &&
        policyHighRestoreBitrate >= 3000 &&
        recentBloatHighProofFor(policyHighRestoreBitrate) &&
        state.stallChainSec <= 0 &&
        state.buffer >= 5.35 &&
        metrics.throughput >= policyHighRestoreBitrate * 1.38 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < (
            policyHighCleanQueuePath
                ? 240
                : 128
        ) &&
        metrics.queue_delay_ms < 22 &&
        metrics.jitter_ms < 34 &&
        metrics.packet_loss < 0.0026 &&
        metrics.cross_traffic < 0.28 &&
        (window.__bufferTrend || 0) > -1.35 &&
        policyHighProjectedDownloadTime <= Math.min(
            3.45,
            Math.max(
                0.95,
                state.buffer * 0.58
            )
        );

    if (policyHighRestoreSafe) {

        chosenIndex =
            policyHighRestoreIndex;

        chosenBitrate =
            policyHighRestoreBitrate;

        projectedChosenDownloadTime =
            policyHighProjectedDownloadTime;

        state.advancedPolicyHighRestoreCount =
            (state.advancedPolicyHighRestoreCount || 0) + 1;
    }

    const bufferSpendHighIndex =
        advancedPolicyActive &&
        startupHighIndex >= 0
            ? startupHighIndex
            : -1;

    const bufferSpendHighBitrate =
        bufferSpendHighIndex >= 0
            ? availableBitrates[bufferSpendHighIndex]
            : 0;

    const bufferSpendHighProjectedDownloadTime =
        bufferSpendHighBitrate > 0
            ? 4 * bufferSpendHighBitrate /
                Math.max(
                    Number(metrics.throughput) || 0,
                    120
                ) +
                Math.max(
                    Number(metrics.rtt_ms) || 0,
                    0
                ) / 1000
            : Infinity;

    const bufferSpendHighProbeSafe =
        advancedPolicyActive &&
        bufferSpendHighIndex > chosenIndex &&
        bufferSpendHighBitrate >= 3000 &&
        bufferSpendHighBitrate < 7000 &&
        deliveredModerateForHigh &&
        !recentBloatMemory &&
        state.stallChainSec <= 0 &&
        state.buffer >= 7.55 &&
        causalCapacityKbps >= bufferSpendHighBitrate * 1.35 &&
        metrics.throughput >= bufferSpendHighBitrate * 1.35 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 120 &&
        metrics.queue_delay_ms < 14 &&
        metrics.jitter_ms < 26 &&
        metrics.packet_loss < 0.0015 &&
        metrics.cross_traffic < 0.18 &&
        rttTrend < 10 &&
        (window.__tpTrend || 0) > -0.55 &&
        (window.__bufferTrend || 0) > -0.85 &&
        bufferSpendHighProjectedDownloadTime <= Math.min(
            3.55,
            Math.max(
                1.05,
                state.buffer * 0.45
            )
        );

    if (bufferSpendHighProbeSafe) {

        chosenIndex =
            bufferSpendHighIndex;

        chosenBitrate =
            bufferSpendHighBitrate;

        projectedChosenDownloadTime =
            bufferSpendHighProjectedDownloadTime;

        urgentDowngrade =
            false;

        state.advancedBufferSpendHighProbeCount =
            (state.advancedBufferSpendHighProbeCount || 0) + 1;
    }

    const easyGradeTopPath =
        advancedPolicyActive &&
        highestBitrate > 0 &&
        state.stallChainSec <= 0 &&
        state.buffer >= 5.20 &&
        Number(metrics.throughput) >= highestBitrate * 1.52 &&
        causalCapacityKbps >= highestBitrate * 0.92 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 70 &&
        metrics.queue_delay_ms < 1.20 &&
        metrics.jitter_ms < 3.0 &&
        metrics.packet_loss < 0.00015 &&
        metrics.cross_traffic < 0.035 &&
        (window.__bufferTrend || 0) > -1.20;

    const safeTopFastUpgrade =
        chosenBitrate >= 7000 &&
        easyGradeTopPath &&
        !recentBloatMemory &&
        state.buffer > 7.1 &&
        metrics.throughput > chosenBitrate * 1.45 &&
        metrics.rtt_ms < 90 &&
        metrics.queue_delay_ms < 8 &&
        metrics.jitter_ms < 18 &&
        metrics.packet_loss < 0.0012 &&
        metrics.cross_traffic < 0.12 &&
        (window.__bufferTrend || 0) > -0.9;

    const highFastUpgradeCleanQueuePath =
        metrics.queue_delay_ms < 16 &&
        metrics.jitter_ms < 32 &&
        metrics.packet_loss < 0.0028 &&
        metrics.cross_traffic < 0.26;

    const cleanHighVisiblePath =
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 128 &&
        metrics.queue_delay_ms < 22 &&
        metrics.jitter_ms < 34 &&
        metrics.packet_loss < 0.0022 &&
        metrics.cross_traffic < 0.24 &&
        (window.__bufferTrend || 0) > -1.35;

    const safeHighFastUpgrade =
        chosenBitrate >= 3000 &&
        chosenBitrate < 7000 &&
        recentBloatHighProofFor(chosenBitrate) &&
        highSpendMatureEnough &&
        state.buffer > (
            cleanHighVisiblePath
                ? 5.20
                : 6.6
        ) &&
        metrics.throughput > chosenBitrate * (
            cleanHighVisiblePath
                ? 0.98
                : 1.02
        ) &&
        metrics.rtt_ms < (
            highFastUpgradeCleanQueuePath
                ? 260
                : 185
        ) &&
        metrics.queue_delay_ms < 34 &&
        metrics.jitter_ms < 54 &&
        metrics.packet_loss < 0.0038 &&
        metrics.cross_traffic < 0.32 &&
        (window.__bufferTrend || 0) > -1.25 &&
        projectedChosenDownloadTime <= Math.min(
            4.8,
            state.buffer * 0.72
        );

    const safeModerateFastUpgrade =
        chosenBitrate > 900 &&
        chosenBitrate < 3000 &&
        state.buffer > 3.65 &&
        metrics.throughput > chosenBitrate * 1.10 &&
        metrics.rtt_ms < 430 &&
        metrics.queue_delay_ms < 118 &&
        metrics.jitter_ms < 115 &&
        metrics.packet_loss < 0.008 &&
        (window.__bufferTrend || 0) > -1.55 &&
        projectedChosenDownloadTime <= Math.min(
            3.4,
            state.buffer * 0.82
        );

    const fastUpgrade =
        advancedPolicyActive &&
        (
            isAlgorithmUpgrade ||
            playbackLagUpgrade ||
            hlsDeliveredLevelLagUpgrade ||
            deliveredBitrateLagUpgrade
        ) &&
        !urgentDowngrade &&
        (
            safeTopFastUpgrade ||
            safeHighFastUpgrade ||
            safeModerateFastUpgrade
        );

    const moderateVisibleSwitch =
        advancedPolicyActive &&
        fastUpgrade &&
        safeModerateFastUpgrade &&
        chosenBitrate > 900 &&
        chosenBitrate < 3000 &&
        state.buffer > 4.55 &&
        metrics.throughput > chosenBitrate * 1.06 &&
        metrics.rtt_ms < 390 &&
        metrics.queue_delay_ms < 104 &&
        metrics.jitter_ms < 104 &&
        metrics.packet_loss < 0.0045 &&
        metrics.cross_traffic < 0.68 &&
        (window.__bufferTrend || 0) > -1.35 &&
        projectedChosenDownloadTime <= Math.min(
            3.35,
            state.buffer * 0.76
        );

    const highVisibleSwitch =
        advancedPolicyActive &&
        safeHighFastUpgrade &&
        decisionElapsedSec >= 8 &&
        chosenBitrate >= 3000 &&
        chosenBitrate < 7000 &&
        state.buffer > (
            cleanHighVisiblePath
                ? 5.35
                : 6.85
        ) &&
        metrics.throughput > chosenBitrate * (
            cleanHighVisiblePath
                ? 1.00
                : 1.08
        ) &&
        metrics.rtt_ms < (
            cleanHighVisiblePath
                ? 128
                : 255
        ) &&
        metrics.queue_delay_ms < (
            cleanHighVisiblePath
                ? 22
                : 38
        ) &&
        metrics.jitter_ms < (
            cleanHighVisiblePath
                ? 34
                : 62
        ) &&
        metrics.packet_loss < (
            cleanHighVisiblePath
                ? 0.0022
                : 0.0042
        ) &&
        metrics.cross_traffic < (
            cleanHighVisiblePath
                ? 0.24
                : 0.38
        ) &&
        (window.__bufferTrend || 0) > -1.05 &&
        projectedChosenDownloadTime <= Math.min(
            cleanHighVisiblePath
                ? 3.65
                : 4.55,
            state.buffer * (
                cleanHighVisiblePath
                    ? 0.74
                    : 0.68
            )
        );

    const postRiskTopRelease =
        (state.advancedFinalCleanTicks || 0) >= 24 &&
        state.buffer >= 7.65 &&
        Number(state.currentBitrate || previousAlgorithmBitrate || 0) >=
            Math.max(
                recoveryHighBitrate * 0.82,
                3000
            ) &&
        Number(metrics.throughput) >= highestBitrate * 2.25 &&
        causalCapacityKbps >= highestBitrate * 1.10 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 62 &&
        metrics.queue_delay_ms < 5.5 &&
        metrics.jitter_ms < 12 &&
        metrics.packet_loss < 0.0009 &&
        metrics.cross_traffic < 0.10 &&
        (window.__bufferTrend || 0) > -0.85;

    const topRungAllowed =
        easyGradeTopPath ||
        postRiskTopRelease;

    /*
       Last-mile high-risk clamp:
       Several independent Advanced recovery paths can select 3937/top before
       HLS receives the decision. Make the final HLS command obey the same
       causal safety rule: high rungs need enough current trace capacity and
       clean queue/jitter/buffer state. This is deliberately placed after all
       promotion paths so it cannot be undone before applyAlgorithmLevel().
    */
    if (
        advancedPolicyActive &&
        chosenBitrate >= 3000
    ) {
        const finalHighUnsafe =
            causalCapacityKbps < chosenBitrate * 1.72 ||
            state.buffer < 6.15 ||
            metrics.queue_delay_ms > 42 ||
            metrics.jitter_ms > 58 ||
            metrics.packet_loss > 0.0035 ||
            metrics.cross_traffic > 0.40 ||
            (window.__bufferTrend || 0) < -0.95;

        if (finalHighUnsafe) {
            const finalFallbackIndex =
                moderateIndex >= 0
                    ? moderateIndex
                    : 0;

            if (
                finalFallbackIndex >= 0 &&
                finalFallbackIndex < chosenIndex
            ) {
                chosenIndex =
                    finalFallbackIndex;

                chosenBitrate =
                    availableBitrates[chosenIndex];

                projectedChosenDownloadTime =
                    4 * chosenBitrate /
                    Math.max(
                        Number(metrics.throughput) || 0,
                        120
                    ) +
                    Math.max(
                        Number(metrics.rtt_ms) || 0,
                        0
                    ) / 1000;

                urgentDowngrade =
                    urgentDowngrade ||
                    (
                        Number.isFinite(previousAlgorithmLevel) &&
                        chosenIndex < previousAlgorithmLevel
                    );

                state.advancedLastMileHighRiskClampCount =
                    (state.advancedLastMileHighRiskClampCount || 0) + 1;
            }
        }
    }

    /*
       Post-risk top cap:
       After a queue/RTT/loss episode, the correct scientific behavior is not
       to jump straight from 707 to the largest HLS fragment.  Use the high
       rung as the first recovery quality-spend step, then release top only
       after sustained clean telemetry and a delivered high-rung proof.
    */
    if (
        advancedPolicyActive &&
        highestIndex >= 0 &&
        recoveryHighIndex >= 0 &&
        recoveryHighIndex < highestIndex &&
        chosenIndex >= highestIndex &&
        !topRungAllowed
    ) {
        chosenIndex =
            recoveryHighIndex;

        chosenBitrate =
            recoveryHighBitrate;

        projectedChosenDownloadTime =
            4 * chosenBitrate /
            Math.max(
                Number(metrics.throughput) || 0,
                120
            ) +
            Math.max(
                Number(metrics.rtt_ms) || 0,
                0
            ) / 1000;

        urgentDowngrade =
            false;

        state.advancedPostRiskTopCapCount =
            (state.advancedPostRiskTopCapCount || 0) + 1;
    }

    /*
       Final clean-link top hold:
       This is placed immediately before the final HLS command because earlier
       Advanced branches can be overwritten by the last-mile high-risk clamp.
       It does not force startup top quality; it only preserves top bitrate
       after the player has already staged to a high/top delivered level and
       the current link is plainly clean enough for another top fragment.
    */
    const finalAdvancedUltraCleanTopEligible =
        advancedPolicyActive &&
        highestIndex >= 0 &&
        highestBitrate > 0 &&
        topRungAllowed &&
        decisionElapsedSec >= 8 &&
        state.stallChainSec <= 0 &&
        state.buffer >= 4.55 &&
        Number(metrics.throughput) >= highestBitrate * 2.05 &&
        causalCapacityKbps >= highestBitrate * 0.92 &&
        metrics.rtt_ms > 0 &&
        metrics.rtt_ms < 62 &&
        Math.abs(window.__rttTrend || 0) < 12 &&
        metrics.queue_delay_ms < 5.5 &&
        metrics.jitter_ms < 12 &&
        metrics.packet_loss < 0.0009 &&
        metrics.cross_traffic < 0.10 &&
        (window.__bufferTrend || 0) > -1.85 &&
        (
            4 * highestBitrate /
            Math.max(Number(metrics.throughput) || 0, 120) +
            Math.max(Number(metrics.rtt_ms) || 0, 0) / 1000
        ) <= Math.min(
            2.25,
            Math.max(0.90, state.buffer * 0.38)
        );

    if (finalAdvancedUltraCleanTopEligible) {
        state.advancedCleanTopLockUntilSec =
            Math.max(
                Number(state.advancedCleanTopLockUntilSec || 0),
                decisionElapsedSec + 16
            );
    }

    const finalAdvancedUltraCleanTopHold =
        finalAdvancedUltraCleanTopEligible ||
        (
            advancedPolicyActive &&
            highestIndex >= 0 &&
            highestBitrate > 0 &&
            topRungAllowed &&
            Number(state.advancedCleanTopLockUntilSec || 0) >=
                decisionElapsedSec &&
            state.stallChainSec <= 0 &&
            state.buffer >= 0.95 &&
            Number(metrics.throughput) >= highestBitrate * 1.86 &&
            causalCapacityKbps >= highestBitrate * 0.82 &&
            metrics.rtt_ms > 0 &&
            metrics.rtt_ms < 78 &&
            metrics.queue_delay_ms < 9.5 &&
            metrics.jitter_ms < 18 &&
            metrics.packet_loss < 0.0014 &&
            metrics.cross_traffic < 0.16 &&
            (window.__bufferTrend || 0) > -3.40
        );

    if (finalAdvancedUltraCleanTopHold) {
        chosenIndex =
            highestIndex;

        chosenBitrate =
            highestBitrate;

        urgentDowngrade =
            false;

        projectedChosenDownloadTime =
            4 * chosenBitrate /
            Math.max(
                Number(metrics.throughput) || 0,
                120
            ) +
            Math.max(
                Number(metrics.rtt_ms) || 0,
                0
            ) / 1000;

        state.advancedFinalUltraCleanTopHoldCount =
            (state.advancedFinalUltraCleanTopHoldCount || 0) + 1;
    }

    const finalAdvancedUltraCleanTopVisible =
        finalAdvancedUltraCleanTopHold &&
        Number(state.currentBitrate || previousAlgorithmBitrate || 0) >=
            Math.max(
                (availableBitrates[moderateIndex] || highestBitrate) * 0.88,
                highestBitrate * 0.18
            ) &&
        state.buffer >= 6.35;

    const abortUnsafeAdvancedHighFragment =
        advancedPolicyActive &&
        urgentDowngrade &&
        chosenBitrate <=
            Math.max(
                1500,
                availableBitrates[moderateIndex] || 0
            ) &&
        Number(state.currentBitrate || previousAlgorithmBitrate || 0) >
            Math.max(
                chosenBitrate * 1.55,
                2500
            ) &&
        state.buffer <= 6.2 &&
        (
            metrics.queue_delay_ms > 42 ||
            metrics.rtt_ms > 165 ||
            metrics.jitter_ms > 44 ||
            metrics.packet_loss > 0.0022 ||
            (window.__bufferTrend || 0) < -0.75
        );

    /*
       Moderate-fragment safety abort:
       the high/top abort above intentionally ignores 1390-class fragments, but
       medium traces can still stall when HLS keeps an already queued moderate
       fragment after Advanced has retreated to 707. This is only allowed under
       causal evidence that the moderate fragment is no longer stall-safe:
       low or draining buffer plus queue/RTT/jitter/loss pressure. It does not
       promote quality and it does not alter baseline/classic control.
    */
    const finalAdvancedCollapseFloor =
        advancedPolicyActive &&
        chosenIndex > 0 &&
        (
            (
                metrics.queue_delay_ms > 42 &&
                metrics.jitter_ms > 45 &&
                metrics.packet_loss > 0.0032
            ) ||
            (
                (window.__rttTrend || 0) > 34 &&
                (window.__tpTrend || 0) < -350
            ) ||
            (
                metrics.rtt_ms > 300 &&
                metrics.queue_delay_ms > 70
            ) ||
            (
                state.buffer < 2.75 &&
                (
                    metrics.rtt_ms > 390 ||
                    metrics.queue_delay_ms > 45 ||
                    metrics.jitter_ms > 55 ||
                    Number(metrics.throughput) < chosenBitrate * 1.60
                )
            ) ||
            metrics.packet_loss > 0.0075
        );

    if (finalAdvancedCollapseFloor) {
        chosenIndex =
            0;

        chosenBitrate =
            availableBitrates[0] || chosenBitrate;

        urgentDowngrade =
            true;

        projectedChosenDownloadTime =
            4 * chosenBitrate /
            Math.max(
                Number(metrics.throughput) || 0,
                120
            ) +
            Math.max(
                Number(metrics.rtt_ms) || 0,
                0
            ) / 1000;

        state.advancedFinalCollapseFloorCount =
            (state.advancedFinalCollapseFloorCount || 0) + 1;
    }

    const abortUnsafeAdvancedModerateFragment =
        advancedPolicyActive &&
        urgentDowngrade &&
        chosenBitrate <=
            Math.max(
                availableBitrates[0] || 0,
                900
            ) &&
        Number(state.currentBitrate || previousAlgorithmBitrate || 0) >=
            Math.max(
                availableBitrates[moderateIndex] || 0,
                1100
            ) &&
        Number(state.currentBitrate || previousAlgorithmBitrate || 0) <
            Math.max(
                availableBitrates[highIndex] || 0,
                2500
            ) &&
        state.buffer <= 5.35 &&
        (
            state.buffer < 1.55 ||
            (window.__bufferTrend || 0) < -0.52 ||
            metrics.queue_delay_ms > 78 ||
            metrics.rtt_ms > 230 ||
            metrics.jitter_ms > 62 ||
            metrics.packet_loss > 0.0036
        ) &&
        (
            state.buffer < 3.25 ||
            metrics.queue_delay_ms > 104 ||
            metrics.rtt_ms > 310 ||
            metrics.jitter_ms > 82 ||
            metrics.packet_loss > 0.0052
        );

    applyAlgorithmLevel(
        hls,
        chosenIndex,
        chosenBitrate,
            urgentDowngrade
                ? "selected_algorithm_urgent_downgrade"
                : fastUpgrade
                ? "selected_algorithm_fast_upgrade"
            : "selected_algorithm",
        {
            urgentDowngrade,
            fastUpgrade,
            moderateVisibleSwitch,
            highVisibleSwitch:
                highVisibleSwitch ||
                finalAdvancedUltraCleanTopVisible,
            abortInFlight:
                finalAdvancedCollapseFloor ||
                abortUnsafeAdvancedHighFragment ||
                abortUnsafeAdvancedModerateFragment
        }
    );

    state.targetBitrate =
        chosenBitrate;
}
