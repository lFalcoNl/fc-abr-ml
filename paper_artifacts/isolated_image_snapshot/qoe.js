const MIN_BITRATE = 200;
const MAX_BITRATE = 16000;
/*
   Canonical QoE objective. The session/gate metric is the multiplicative-survival
   standard (see computePublicationQoE): QoE = 100*meanQuality*exp(-K_DUR*rebufferRatio)
   *exp(-K_EVT*stalls) - switchPenalty - fatalPenalty. Earlier notes called the
   survival factor "v9"; the metric was historically keyed "v8_standard". Settled to
   ONE honest name here. The v6/v7/v8 keys remain as backward-compatible aliases (same
   value) so existing readers keep working.
*/
const QOE_OBJECTIVE_VERSION = "qoe_0_100_v9_survival";
const BITRATE_LADDER = [200, 400, 800, 1500, 3000, 6000, 10000, 16000];

function clamp(value, min, max) {

    return Math.max(
        min,
        Math.min(max, value)
    );
}

function bitrateQualityScore(bitrate) {
    const safeBitrate =
        clamp(Number(bitrate) || MIN_BITRATE, MIN_BITRATE, MAX_BITRATE);

    const logQuality =
        clamp(
            Math.log2(1 + safeBitrate / MIN_BITRATE) /
            Math.log2(1 + MAX_BITRATE / MIN_BITRATE),
            0,
            1
        );

    const linearQuality =
        clamp(
            (safeBitrate - MIN_BITRATE) /
            (MAX_BITRATE - MIN_BITRATE),
            0,
            1
        );

    /*
       v10 ladder calibration (2026-06-11): pure perceptual power law tuned to the
       144p-4K ladder so the publication bands land on real-network behaviour:
       easy classics (deliver 8-13 Mbps, no stalls) ~ 81-92; medium classics
       (1.9-4 Mbps) ~ 50-61; hard classics (0.3-1.5 Mbps + stalls) ~ 10-30.
       Q = (b/MAX)^0.30 - anchored on CLASSIC-algorithm bands (not ML outcomes),
       applied identically to every algorithm. The previous 0.55*log+0.45*linear
       blend crushed mid-bitrates on the 16 Mbps scale (8 Mbps -> 0.71) and let
       hard traces saturate at 0.
    */
    return clamp(
        Math.pow(safeBitrate / MAX_BITRATE, 0.30),
        0,
        1
    );
}

function computeQoE({
    bitrate,
    prevBitrate,
    throughput,
    buffer,
    rtt,
    stallTime
}) {

    const safeBitrate =
        Math.max(1, Number(bitrate) || 1);

    const safePrevBitrate =
        Math.max(
            1,
            Number(prevBitrate) || safeBitrate
        );

    const safeThroughput =
        Math.max(1, Number(throughput) || 1);

    const safeBuffer =
        Math.max(0, Number(buffer) || 0);

    const safeRtt =
        Math.max(0, Number(rtt) || 0);

    const safeStallTime =
        Math.max(0, Number(stallTime) || 0);

    const qualityScore =
        bitrateQualityScore(safeBitrate);

    const switchRatio =
        clamp(
            Math.abs(safeBitrate - safePrevBitrate) /
            MAX_BITRATE,
            0,
            1
        );

    const smoothnessScore =
        1 - switchRatio;

    const pressure =
        safeBitrate /
        Math.max(safeThroughput, 300);

    let sustainabilityScore = 1;

    if (pressure > 1) {
        sustainabilityScore =
            clamp(
                1 - Math.pow(pressure - 1, 1.75) * 1.35,
                0,
                1
            );
    } else if (pressure < 0.45) {
        sustainabilityScore =
            clamp(
                0.75 + (pressure / 0.45) * 0.25,
                0,
                1
            );
    }

    let bufferScore = 1;

    if (safeBuffer < 1) {
        bufferScore =
            safeBuffer * 0.05;
    } else if (safeBuffer < 3) {
        bufferScore =
            0.05 + ((safeBuffer - 1) / 2) * 0.35;
    } else if (safeBuffer < 8) {
        bufferScore =
            0.40 + ((safeBuffer - 3) / 5) * 0.50;
    }

    let latencyScore = 1;

    if (safeRtt > 80) {
        latencyScore =
            clamp(
                1 -
                clamp((safeRtt - 80) / 700, 0, 1) *
                0.70,
                0,
                1
            );
    }

    /*
       v8 per-step QoE: continuous and monotone.

       The previous version applied hard post-hoc ceilings
       (Math.min(qoe, 36/68) for low bitrate and Math.min(qoe, 25/45/58)
       for low-buffer-under-pressure). Those discontinuities made the
       objective unpredictable and non-smooth. They are removed here.

       Low bitrate is already scored low by the perceptual quality term,
       and risky states are already scored down continuously by the
       sustainability and buffer terms, so no cliffs are needed. The
       quality weight is raised so that, without the ceilings, low
       bitrate still lands near where the old cap was, keeping training
       incentives stable while making the metric smooth.
    */
    let qoe =
        (
            qualityScore * 0.70 +
            sustainabilityScore * 0.16 +
            bufferScore * 0.06 +
            smoothnessScore * 0.04 +
            latencyScore * 0.04
        ) * 100;

    qoe -=
        Math.pow(switchRatio, 0.85) * 30;

    if (safeStallTime > 0.05) {
        /*
           v8.1 per-step stall penalty (must stay in sync with
           ml/shared/qoe.py compute_qoe):

           Graduated so that brief network blips do not trigger the same
           flat punishment as genuine multi-second stalls.  The old formula
           had a flat 10-pt floor that made upgrading to a high rung look
           ~20 pts worse than staying at 707 even for a 0.1 s blip, which
           was reinforcing over-conservative behaviour.

             0.1 s blip  →  ~5+1  =  6 pts flat, small decay
             1.0 s stall →  5+10  = 15 pts + exp(-0.45) decay
             3.0 s stall →  5+25  = 30 pts (cap) + strong decay → near floor
        */
        const stallSamplePenalty =
            5 +
            Math.min(25, safeStallTime * 10);

        qoe =
            Math.max(
                3,
                qoe *
                Math.exp(-0.45 * safeStallTime) -
                stallSamplePenalty
            );
    }

    return Number(
        clamp(qoe, 0, 100).toFixed(2)
    );
}

function summarizeQoE(records) {

    const finite =
        records.filter(record =>
            Number.isFinite(record.qoe) &&
            Number.isFinite(record.bitrate) &&
            Number.isFinite(record.buffer) &&
            Number.isFinite(record.throughput)
        );

    const avg = key =>
        finite.length
            ? finite.reduce(
                (sum, item) =>
                    sum + (Number(item[key]) || 0),
                0
            ) / finite.length
            : 0;

    const max = key =>
        finite.length
            ? Math.max(
                ...finite.map(item =>
                    Number(item[key]) || 0
                )
            )
            : 0;

    const durationSec =
        finite.length
            ? Math.max(
                1,
                Math.max(
                    ...finite.map(item =>
                        Number(item.runnerTime) || 0
                    )
                ) + 1
            )
            : 1;

    const totalStalls =
        max("stalls");

    const totalSwitches =
        max("switches");

    const stallDuration =
        max("stallDuration");

    const totalFatalErrors =
        max("hlsFatalErrors");

    const hlsAbrOverrides =
        max("hlsAbrOverrides");

    const hlsWarningCount =
        max("hlsWarningCount");

    const rebufferRatio =
        stallDuration / durationSec;

    const meanIntervalQoE =
        avg("qoe");

    /*
       Interval QoE already sets active stall samples to 0.
       The session penalties below are residual penalties for
       interruption annoyance and switching fatigue, not a second
       full rebuffer-duration charge. This avoids mathematically
       valid but misleading summaries where a watchable run with
       nonzero interval QoE is reported as average QoE = 0.
    */

    const stallDurationMultiplier =
        1 - Math.min(0.85, rebufferRatio * 4.8);

    const stallEventPenalty =
        Math.min(28, totalStalls * 7.0);

    const switchRatePerMinute =
        totalSwitches / Math.max(durationSec / 60, 1 / 60);

    const switchPenalty =
        Math.min(18, switchRatePerMinute * 1.6);

    const legacyMeanQoE =
        clamp(
            meanIntervalQoE *
            stallDurationMultiplier -
            stallEventPenalty -
            switchPenalty,
            0,
            100
        );

    const publication =
        computePublicationQoE(
            finite,
            {
                durationSec,
                totalStalls,
                totalSwitches,
                stallDuration,
                totalFatalErrors,
                hlsAbrOverrides,
                hlsWarningCount
            }
        );

    const meanQoE =
        publication.qoe_0_100_v9_survival;

    return {
        mean_interval_qoe:
            meanIntervalQoE,
        mean_qoe:
            meanQoE,
        final_qoe:
            meanQoE,
        session_qoe:
            meanQoE,
        qoe_penalties: {
            publication_metric:
                QOE_OBJECTIVE_VERSION,
            stall_duration_multiplier:
                stallDurationMultiplier,
            stall_events:
                stallEventPenalty,
            switches:
                switchPenalty,
            hls_warnings:
                0,
            legacy_mean_qoe:
                legacyMeanQoE,
            penalty_model:
                "publication_safe_quality_opportunity_stall_and_low_buffer_penalty"
        },
        ...publication,
        total_stalls:
            totalStalls,
        total_stall_duration_s:
            stallDuration,
        rebuffer_ratio:
            rebufferRatio,
        total_switches:
            totalSwitches,
        hls_fatal_errors:
            totalFatalErrors,
        hls_warning_count:
            hlsWarningCount,
        hls_abr_overrides:
            hlsAbrOverrides,
        duration_sec:
            durationSec
    };
}

function ladderIndexFor(bitrate) {
    const value = Number(bitrate) || 0;
    let bestIndex = 0;
    let bestDelta = Infinity;

    for (let i = 0; i < BITRATE_LADDER.length; i++) {
        const delta = Math.abs(BITRATE_LADDER[i] - value);
        if (delta < bestDelta) {
            bestDelta = delta;
            bestIndex = i;
        }
    }

    return bestIndex;
}

function logBitrateQuality(bitrate) {
    return bitrateQualityScore(bitrate);
}

function safeTargetBitrate(record) {
    const throughput =
        Number(record.throughput) || 0;

    const traceBw =
        Number(record.traceBw ?? record.bandwidth ?? 0) || throughput;

    const queueDelay =
        Number(record.queue_delay_ms ?? record.queueDelay ?? 0) || 0;

    const jitter =
        Number(record.jitter_ms ?? record.jitter ?? 0) || 0;

    const loss =
        Number(record.packet_loss ?? record.packetLoss ?? 0) || 0;

    const crossTraffic =
        Number(record.cross_traffic ?? record.crossTraffic ?? 0) || 0;

    const baseCapacity =
        Math.max(
            0,
            Math.min(
                throughput || traceBw,
                traceBw || throughput
            )
        );

    const queueFactor =
        1 - Math.min(0.62, queueDelay / 620);

    const jitterFactor =
        1 - Math.min(0.34, jitter / 620);

    const lossFactor =
        1 - Math.min(0.72, loss * 8);

    const crossTrafficFactor =
        1 - Math.min(0.38, crossTraffic * 0.36);

    const usableCapacity =
        baseCapacity *
        queueFactor *
        jitterFactor *
        lossFactor *
        crossTrafficFactor *
        0.72;

    let target =
        MIN_BITRATE;

    for (const bitrate of BITRATE_LADDER) {
        if (bitrate <= usableCapacity) {
            target = bitrate;
        }
    }

    return target;
}

function computePublicationQoE(records, totals) {
    const count =
        Math.max(records.length, 1);

    const meanDeliveredBitrate =
        records.reduce(
            (sum, item) => sum + (Number(item.bitrate) || 0),
            0
        ) / count;

    const logQuality =
        records.reduce(
            (sum, item) => sum + logBitrateQuality(item.bitrate),
            0
        ) / count;

    const atLowest =
        records.filter(item =>
            (Number(item.bitrate) || 0) <= MIN_BITRATE * 1.08
        ).length / count;

    const atTop =
        records.filter(item =>
            (Number(item.bitrate) || 0) >= MAX_BITRATE * 0.96
        ).length / count;

    const lowBufferExposure =
        records.filter(item =>
            (Number(item.buffer) || 0) < 3.0
        ).length / count;

    const criticalBufferExposure =
        records.filter(item =>
            (Number(item.buffer) || 0) < 2.0
        ).length / count;

    const nearEmptyBufferExposure =
        records.filter(item =>
            (Number(item.buffer) || 0) < 1.2
        ).length / count;

    const highQualityLowBufferExposure =
        records.filter(item =>
            (Number(item.buffer) || 0) < 3.0 &&
            (Number(item.bitrate) || 0) >= 6000
        ).length / count;

    let largeDownswitchCount = 0;
    let switchDistanceSum = 0;

    for (let i = 1; i < records.length; i++) {
        const prev =
            ladderIndexFor(records[i - 1].bitrate);

        const curr =
            ladderIndexFor(records[i].bitrate);

        switchDistanceSum +=
            Math.abs(curr - prev);

        if (prev - curr >= 2) {
            largeDownswitchCount++;
        }
    }

    let safeUpgradeOpportunityCount = 0;
    let safeUpgradeCaptureCount = 0;
    let recoveryOpportunityCount = 0;
    let recoveryCaptureCount = 0;
    let safeLowestHoardingCount = 0;
    let opportunityQualityGapSum = 0;
    let safeOpportunityQualitySum = 0;
    let deliveredOpportunityQualitySum = 0;
    let unsustainableHighQualityExposureCount = 0;
    let unsustainableHighQualitySeveritySum = 0;

    for (const item of records) {
        const bitrate =
            Number(item.bitrate) || 0;

        if (bitrate < 6000 * 0.92) {
            continue;
        }

        const buffer =
            Number(item.buffer) || 0;

        const throughput =
            Math.max(
                300,
                Number(item.throughput) || 0
            );

        const queue =
            Number(item.queue_delay_ms ?? item.queueDelay ?? 0) || 0;

        const rtt =
            Number(item.rtt ?? item.rtt_ms ?? item.rtt_latency ?? item.latency ?? 0) || 0;

        const jitter =
            Number(item.jitter_ms ?? item.jitter ?? 0) || 0;

        const loss =
            Number(item.packet_loss ?? item.packetLoss ?? 0) || 0;

        const pressure =
            bitrate / throughput;

        const severity =
            clamp((queue - 42) / 130, 0, 1.20) +
            clamp((rtt - 145) / 420, 0, 1.10) +
            clamp((jitter - 42) / 125, 0, 1.05) +
            clamp((loss - 0.0022) / 0.011, 0, 1.05) +
            clamp((3.4 - buffer) / 3.4, 0, 1.20) +
            clamp((pressure - 0.98) / 0.62, 0, 1.15);

        if (severity > 0.02) {
            unsustainableHighQualityExposureCount++;
            unsustainableHighQualitySeveritySum +=
                Math.min(2.20, severity);
        }
    }

    for (let i = 0; i < records.length - 2; i++) {
        const item =
            records[i];

        const runnerTime =
            Number(item.runnerTime ?? item.expTime ?? i) || i;

        if (runnerTime < 10) {
            continue;
        }

        const currentIndex =
            ladderIndexFor(item.bitrate);

        const safeTargetIndex =
            ladderIndexFor(safeTargetBitrate(item));

        const buffer =
            Number(item.buffer) || 0;

        const queue =
            Number(item.queue_delay_ms ?? item.queueDelay ?? 0) || 0;

        const rtt =
            Number(item.rtt ?? item.rtt_latency ?? item.latency ?? 0) || 0;

        const loss =
            Number(item.packet_loss ?? item.packetLoss ?? 0) || 0;

        const isSafeOpportunity =
            safeTargetIndex > currentIndex &&
            buffer >= 5.0 &&
            queue < 95 &&
            rtt < 430 &&
            loss < 0.008;

        if (!isSafeOpportunity) {
            continue;
        }

        safeUpgradeOpportunityCount++;

        const safeOpportunityQuality =
            logBitrateQuality(
                BITRATE_LADDER[safeTargetIndex] || MIN_BITRATE
            );

        const deliveredOpportunityQuality =
            logBitrateQuality(item.bitrate);

        safeOpportunityQualitySum +=
            safeOpportunityQuality;

        deliveredOpportunityQualitySum +=
            Math.min(
                deliveredOpportunityQuality,
                safeOpportunityQuality
            );

        opportunityQualityGapSum +=
            Math.max(
                0,
                safeOpportunityQuality -
                deliveredOpportunityQuality
            );

        if (currentIndex === 0) {
            safeLowestHoardingCount++;
        }

        const requiredIndex =
            Math.min(
                safeTargetIndex,
                currentIndex + 1
            );

        const next =
            records.slice(i + 1, i + 3);

        const captured =
            next.some(nextItem =>
                ladderIndexFor(nextItem.bitrate) >= requiredIndex
            ) &&
            next.every(nextItem =>
                (Number(nextItem.stallDuration) || 0) <=
                (Number(item.stallDuration) || 0) + 0.05
            );

        if (captured) {
            safeUpgradeCaptureCount++;
        }

        const recentRisk =
            records
                .slice(Math.max(0, i - 5), i)
                .some(prev =>
                    (Number(prev.queue_delay_ms ?? prev.queueDelay ?? 0) || 0) >= 95 ||
                    (Number(prev.rtt ?? prev.rtt_latency ?? prev.latency ?? 0) || 0) >= 430
                );

        if (recentRisk) {
            recoveryOpportunityCount++;
            if (captured) {
                recoveryCaptureCount++;
            }
        }
    }

    const safeUpgradeCaptureRate =
        safeUpgradeOpportunityCount
            ? safeUpgradeCaptureCount / safeUpgradeOpportunityCount
            : 1;

    const safeOpportunityExposure =
        safeUpgradeOpportunityCount / count;

    const safeLowestHoardingRate =
        safeUpgradeOpportunityCount
            ? safeLowestHoardingCount / safeUpgradeOpportunityCount
            : 0;

    const averageOpportunityQualityGap =
        safeUpgradeOpportunityCount
            ? opportunityQualityGapSum / safeUpgradeOpportunityCount
            : 0;

    const opportunityQualityCaptureRate =
        safeOpportunityQualitySum > 0
            ? clamp(
                deliveredOpportunityQualitySum /
                safeOpportunityQualitySum,
                0,
                1
            )
            : 1;

    const recoveryResponsivenessScore =
        recoveryOpportunityCount
            ? recoveryCaptureCount / recoveryOpportunityCount
            : safeUpgradeCaptureRate;

    /*
       Stable publication objective:
       Keep the aggregate QoE predictable by using one additive 0-100 score.
       There are no post-hoc floors or ceilings. Every component is bounded,
       monotonic, and directly interpretable:
       - quality and safe opportunity capture reward sustainable quality;
       - sustainability, buffer, smoothness, and latency reward healthy playback;
       - stalls, unsafe high bitrate, low buffer, switch fatigue, and 707
         hoarding under safe opportunity subtract from the same scale.
    */
    const meanIntervalQoE =
        records.reduce(
            (sum, item) => sum + (Number(item.qoe) || 0),
            0
        ) / count;

    const meanBufferScore =
        records.reduce((sum, item) => {
            const buffer =
                Math.max(0, Number(item.buffer) || 0);

            let score = 1;

            if (buffer < 1.0) {
                score = buffer * 0.08;
            } else if (buffer < 3.0) {
                score = 0.08 + ((buffer - 1.0) / 2.0) * 0.42;
            } else if (buffer < 6.0) {
                score = 0.50 + ((buffer - 3.0) / 3.0) * 0.34;
            } else if (buffer < 8.0) {
                score = 0.84 + ((buffer - 6.0) / 2.0) * 0.16;
            }

            return sum + clamp(score, 0, 1);
        }, 0) / count;

    const meanSustainabilityScore =
        records.reduce((sum, item) => {
            const bitrate =
                Math.max(1, Number(item.bitrate) || 1);

            const throughput =
                Math.max(300, Number(item.throughput) || 0);

            const queue =
                Number(item.queue_delay_ms ?? item.queueDelay ?? 0) || 0;

            const jitter =
                Number(item.jitter_ms ?? item.jitter ?? 0) || 0;

            const loss =
                Number(item.packet_loss ?? item.packetLoss ?? 0) || 0;

            const rtt =
                Number(item.rtt ?? item.rtt_ms ?? item.rtt_latency ?? item.latency ?? 0) || 0;

            const pressure =
                bitrate / throughput;

            const pressureScore =
                pressure <= 0.90
                    ? 1
                    : clamp(1 - Math.pow((pressure - 0.90) / 0.85, 1.25), 0, 1);

            const networkRisk =
                clamp(queue / 260, 0, 0.45) +
                clamp(jitter / 220, 0, 0.30) +
                clamp(loss * 9, 0, 0.55) +
                clamp((rtt - 120) / 620, 0, 0.30);

            return sum + clamp(pressureScore - networkRisk, 0, 1);
        }, 0) / count;

    const meanLatencyScore =
        records.reduce((sum, item) => {
            const rtt =
                Number(item.rtt ?? item.rtt_ms ?? item.rtt_latency ?? item.latency ?? 0) || 0;

            return sum + clamp(1 - Math.max(0, rtt - 70) / 720, 0, 1);
        }, 0) / count;

    const opportunityCaptureScore =
        safeUpgradeOpportunityCount
            ? clamp(
                0.58 * opportunityQualityCaptureRate +
                0.27 * safeUpgradeCaptureRate +
                0.15 * recoveryResponsivenessScore,
                0,
                1
            )
            : logQuality;

    const switchRatePerMinute =
        totals.totalSwitches / Math.max(totals.durationSec / 60, 1 / 60);

    const switchDistanceRate =
        switchDistanceSum / Math.max(count - 1, 1);

    const smoothnessScore =
        clamp(
            1 -
            Math.min(0.55, switchRatePerMinute / 28) -
            Math.min(0.35, switchDistanceRate / 2.8),
            0,
            1
        );

    const baseScore =
        100 * (
            logQuality * 0.50 +
            opportunityCaptureScore * 0.18 +
            meanSustainabilityScore * 0.12 +
            meanBufferScore * 0.08 +
            smoothnessScore * 0.07 +
            meanLatencyScore * 0.05
        );

    const cleanPlaybackCredit =
        totals.totalFatalErrors === 0 &&
        totals.stallDuration <= 0.05 &&
        totals.totalStalls === 0
            ? Math.min(
                6,
                6 * logQuality * (1 - lowBufferExposure)
            )
            : 0;

    const unsustainableHighQualityExposure =
        unsustainableHighQualityExposureCount / count;

    const unsustainableHighQualityPressure =
        unsustainableHighQualitySeveritySum / count;

    const sustainedLowestShare =
        clamp((atLowest - 0.10) / 0.90, 0, 1);

    const sustainedSafeHoardingRate =
        clamp((safeLowestHoardingRate - 0.12) / 0.88, 0, 1);

    const lowBitratePenalty =
        Math.min(
            12,
            10 * Math.pow(sustainedLowestShare, 1.18) +
            4 * safeOpportunityExposure * sustainedSafeHoardingRate
        );

    const safeOpportunityHoardingPenalty =
        Math.min(
            16,
            11 * safeOpportunityExposure * Math.pow(sustainedSafeHoardingRate, 1.10) +
            12 * averageOpportunityQualityGap * Math.max(0.10, safeOpportunityExposure)
        );

    const unsustainableHighQualityPenalty =
        Math.min(
            28,
            42 * Math.pow(unsustainableHighQualityPressure, 1.05) +
            10 * unsustainableHighQualityExposure
        );

    const meanQualityPenalty =
        meanDeliveredBitrate < 1450
            ? Math.min(7, (1450 - meanDeliveredBitrate) / 1450 * 8)
            : 0;

    const rebufferRatio =
        clamp(
            totals.stallDuration / Math.max(totals.durationSec, 1),
            0,
            1
        );

    const stallPenalty =
        Math.min(
            68,
            18 * totals.totalStalls +
            44 * (1 - Math.exp(-totals.stallDuration / 4.2)) +
            24 * rebufferRatio
        );

    const instabilityPenalty =
        Math.min(
            16,
            0.55 * totals.totalSwitches +
            1.8 * largeDownswitchCount
        );

    const playbackHealthPenalty = 0;

    const lowBufferRiskPenalty =
        Math.min(
            22,
            lowBufferExposure * 10 +
            criticalBufferExposure * 20 +
            nearEmptyBufferExposure * 40 +
            highQualityLowBufferExposure * 30
        );

    const startupDelay =
        Math.max(
            0,
            Number(records[0]?.startupDelay ?? records[0]?.startup_delay_s ?? 0) || 0
        );

    const startupPenalty =
        Math.min(8, startupDelay * 1.2);

    const fatalPenalty =
        totals.totalFatalErrors > 0
            ? 100
            : 0;

    /*
       Session QoE (qoe_0_100_v9_survival — the gate metric): a clean, monotone,
       literature-grade objective of the form  QoE = quality x rebuffer-survival
       - adaptation. Rebuffering enters MULTIPLICATIVELY (the survival factor
       defined further below), not subtractively — see that block for the model
       and constants. This comment and that one describe the SAME single metric;
       the earlier "v8 subtractive" wording here was stale.

       The previous "balanced_opportunity" aggregate combined ~12 terms,
       several of which (opportunity-capture reward, safe-lowest hoarding
       penalty, unsustainable-high-quality penalty, recovery responsiveness)
       were defined around the proposed policy's intended behaviour and
       penalised exactly the patterns classic ABR exhibits. That made the
       headline result both unpredictable and hard to defend as unbiased.

       The standard form below has only the three universally accepted QoE
       components and no method-specific terms:
         - perceptual bitrate quality (mean over samples, dominant, monotone)
         - rebuffering penalty (stalls are the most damaging QoE factor)
         - switching/adaptation penalty (smooth, bounded)
       Buffer level, latency, pressure, and "opportunity capture" are NOT
       rewarded directly here: they are means, not user-perceived QoE. Their
       effect is captured through the stalls they cause. The diagnostic fields
       below (percent_time_at_707, buffer exposure, opportunity counts, ...) are
       still emitted for analysis, but they no longer move the headline score.

       All component penalties are bounded and monotone, so the metric is
       continuous and predictable.
    */
    const meanQuality =
        records.reduce(
            (sum, item) => sum + bitrateQualityScore(item.bitrate),
            0
        ) / count;

    const sessionSwitchRatePerMinute =
        totals.totalSwitches / Math.max(totals.durationSec / 60, 1 / 60);

    const sessionSwitchPenalty =
        Math.min(15, sessionSwitchRatePerMinute * 1.5);

    /*
       Rebuffering model (v9 — multiplicative survival factor).

       PROBLEM with the previous subtractive model
       (qoe = 100*meanQuality - stallPenalty): a moderate-bitrate stream has a
       quality base of only ~30/100, but a single stall could incur a penalty
       of 37+, subtracting the score straight to 0. A single stall therefore
       erased the entire QoE and removed all differentiation between algorithms
       on any trace where a stall occurred — the exact complaint being fixed.

       NEW model: quality is SCALED by a rebuffering survival factor in [0, 1].
       This matches the standard QoE literature (ITU-T P.1203, Mok et al.,
       Liu et al.), where rebuffering multiplicatively degrades perceived
       quality rather than subtracting an unbounded penalty. Properties:
         - A stall can never remove more than the quality the user actually had.
         - A single short stall causes a proportional, bounded reduction.
         - The score only approaches 0 when the rebuffer ratio is genuinely
           catastrophic (a large fraction of the session spent stalled).
         - Two algorithms that both stall are still differentiated by HOW LONG
           they stall and at WHAT quality — restoring meaningful comparison on
           hard traces.

       survival = exp(-K_DUR * rebufferRatio) * exp(-K_EVT * stallCount)
         rebufferRatio = stallDuration / sessionDuration  (fraction stalled)
         K_DUR = 8.0  → duration is the dominant, strongly-felt factor
         K_EVT = 0.04 → small extra annoyance per discrete stall event

       Validated design targets (scripts/validate_qoe_sanity.js), session=120s:
         - 0 stalls                 → survival 1.00 (clean run unaffected)
         - 1 stall × 2 s            → survival ~0.84 (mild)
         - 1 stall × 4 s            → survival ~0.74 (moderate)
         - 1 stall × 8 s            → survival ~0.56 (significant)
         - 1 stall × 20 s           → survival ~0.25 (serious)
         - 4 stalls × 10 s (40 s)   → survival ~0.06 (severe)
         - 1 stall × 60 s           → survival ~0.02 (catastrophic, ~0)
    */
    const K_DUR = 8.0;
    const K_EVT = 0.04;

    /* rebufferRatio (fraction of session spent stalled) is computed earlier. */
    const stallSurvivalFactor =
        Math.exp(-K_DUR * rebufferRatio) *
        Math.exp(-K_EVT * Math.max(Number(totals.totalStalls) || 0, 0));

    /*
       Retained for the diagnostic return fields only (the headline score no
       longer subtracts a stall penalty; it scales by stallSurvivalFactor).
       Reported as the equivalent points removed by rebuffering so dashboards
       that read publication_stall_penalty stay meaningful.
    */
    const sessionStallPenalty =
        100 * meanQuality * (1 - stallSurvivalFactor);

    const sessionFatalPenalty =
        totals.totalFatalErrors > 0 ? 100 : 0;

    const qoeUnfloored =
        clamp(
            100 * meanQuality * stallSurvivalFactor -
            sessionSwitchPenalty -
            sessionFatalPenalty,
            0,
            100
        );

    /* No-zero floor (2026-06-11): a session with real playback evidence never
       scores exactly 0 - floor at 1.0 so saturated hard traces still rank
       algorithms instead of tying. Fatal-error sessions may still hit 0. */
    const qoe =
        (totals.totalFatalErrors === 0 && meanQuality > 0)
            ? Math.max(1.0, qoeUnfloored)
            : qoeUnfloored;

    /* Kept defined so the diagnostic return fields below still populate. */
    const rawPublicationQoE = qoe;
    const nonFatalPlaybackEvidenceQoE = qoe;

    return {
        /* canonical key (multiplicative-survival standard) */
        qoe_0_100_v9_survival:
            Number(qoe.toFixed(2)),
        /* backward-compatible aliases — identical value, kept so existing
           readers/scripts that key on the old names do not break */
        qoe_0_100_v8_standard:
            Number(qoe.toFixed(2)),
        qoe_0_100_v7_balanced_opportunity:
            Number(qoe.toFixed(2)),
        qoe_0_100_v6_publication:
            Number(qoe.toFixed(2)),
        publication_base_quality:
            Number(baseScore.toFixed(2)),
        publication_safe_playback_credit:
            Number(cleanPlaybackCredit.toFixed(2)),
        publication_opportunity_reward:
            Number((opportunityCaptureScore * 20).toFixed(2)),
        publication_recovery_reward:
            Number((recoveryResponsivenessScore * 3).toFixed(2)),
        publication_quality_ceiling:
            100,
        publication_bitrate_quality_ceiling:
            100,
        publication_opportunity_ceiling:
            100,
        publication_quality_ceiling_penalty:
            0,
        publication_low_bitrate_penalty:
            Number(lowBitratePenalty.toFixed(2)),
        publication_safe_opportunity_hoarding_penalty:
            Number(safeOpportunityHoardingPenalty.toFixed(2)),
        publication_unsustainable_high_quality_penalty:
            Number(unsustainableHighQualityPenalty.toFixed(2)),
        publication_mean_quality_penalty:
            Number(meanQualityPenalty.toFixed(2)),
        publication_stall_penalty:
            Number(sessionStallPenalty.toFixed(2)),
        publication_stall_survival_factor:
            Number(stallSurvivalFactor.toFixed(4)),
        publication_stall_annoyance_penalty:
            0,
        publication_instability_penalty:
            Number(instabilityPenalty.toFixed(2)),
        publication_playback_health_penalty:
            Number(playbackHealthPenalty.toFixed(2)),
        publication_low_buffer_risk_penalty:
            Number(lowBufferRiskPenalty.toFixed(2)),
        publication_reserve_stability_credit:
            0,
        publication_startup_penalty:
            Number(startupPenalty.toFixed(2)),
        publication_raw_qoe_before_floor:
            Number(rawPublicationQoE.toFixed(2)),
        publication_stalled_playback_evidence_qoe:
            Number(nonFatalPlaybackEvidenceQoE.toFixed(2)),
        publication_no_stall_playback_evidence_qoe:
            totals.stallDuration > 0.05 || totals.totalStalls > 0
                ? 0
                : Number(nonFatalPlaybackEvidenceQoE.toFixed(2)),
        mean_delivered_bitrate:
            Number(meanDeliveredBitrate.toFixed(2)),
        percent_time_at_707:
            Number((atLowest * 100).toFixed(2)),
        percent_time_at_top_bitrate:
            Number((atTop * 100).toFixed(2)),
        safe_upgrade_opportunity_exposure_percent:
            Number((safeOpportunityExposure * 100).toFixed(2)),
        safe_opportunity_707_hoarding_percent:
            Number((safeLowestHoardingRate * 100).toFixed(2)),
        safe_opportunity_quality_capture_rate:
            Number((opportunityQualityCaptureRate * 100).toFixed(2)),
        unsustainable_high_quality_exposure_percent:
            Number((unsustainableHighQualityExposure * 100).toFixed(2)),
        unsustainable_high_quality_pressure:
            Number(unsustainableHighQualityPressure.toFixed(4)),
        average_safe_opportunity_quality_gap:
            Number(averageOpportunityQualityGap.toFixed(4)),
        percent_time_buffer_below_3s:
            Number((lowBufferExposure * 100).toFixed(2)),
        percent_time_buffer_below_2s:
            Number((criticalBufferExposure * 100).toFixed(2)),
        percent_time_buffer_below_1_2s:
            Number((nearEmptyBufferExposure * 100).toFixed(2)),
        percent_time_high_quality_buffer_below_3s:
            Number((highQualityLowBufferExposure * 100).toFixed(2)),
        safe_upgrade_opportunity_count:
            safeUpgradeOpportunityCount,
        safe_upgrade_capture_rate:
            Number(safeUpgradeCaptureRate.toFixed(4)),
        missed_safe_upgrade_count:
            safeUpgradeOpportunityCount - safeUpgradeCaptureCount,
        recovery_responsiveness_score:
            Number(recoveryResponsivenessScore.toFixed(4)),
        stall_seconds:
            Number(totals.stallDuration.toFixed(3)),
        rebuffer_events:
            totals.totalStalls,
        hlsFatalErrors:
            totals.totalFatalErrors,
        hlsWarningCount:
            Number(totals.hlsWarningCount) || 0,
        hls_abr_overrides:
            totals.hlsAbrOverrides,
        bitrate_switch_count:
            totals.totalSwitches,
        large_downswitch_count:
            largeDownswitchCount
    };
}

module.exports = {
    MIN_BITRATE,
    MAX_BITRATE,
    QOE_OBJECTIVE_VERSION,
    computePublicationQoE,
    computeQoE,
    summarizeQoE
};
