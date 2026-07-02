import { BasePolicy } from "./basePolicy.js";

export class BolaPolicy extends BasePolicy {

    constructor() {
        super();
        this.bufferReservoir = 3.0;
        /*
           FIX-6 fairness co-change (2026-06-11): equivalent constant to
           canonical bolaPolicy.js bufferTargetSec. bufferRatio saturates at
           reservoir + cushion; under the old 8s player ceiling that was
           3 + 9 = 12s (never reachable). Re-anchored so saturation lands at
           the same 24s anchor the canonical BOLA now uses (3 + 21 = 24s),
           keeping BOLA+telemetry fair under the new 60s buffer ceiling.
           The 3.0s reservoir is a reserve threshold and stays unchanged.
        */
        this.bufferCushion = 9.0;
        this.segmentDurationSec = 4.0;
        this.throughputHistory = [];
        this.rttHistory = [];
        this.lastSwitchTime = 0;
        this.lastDecision = null;
        this.cooldownMs = 1800;
        this.historyLimit = 12;
    }

    reset() {
        this.throughputHistory = [];
        this.rttHistory = [];
        this.lastSwitchTime = 0;
        this.lastDecision = null;
    }

    push(history, value) {
        if (Number.isFinite(value) && value > 0) {
            history.push(value);
            if (history.length > this.historyLimit) {
                history.shift();
            }
        }
    }

    median(values) {
        if (!values.length) {
            return 0;
        }
        const sorted = [...values].sort((a, b) => a - b);
        return sorted[Math.floor(sorted.length / 2)];
    }

    harmonic(values) {
        const finite = values.filter(value =>
            Number.isFinite(value) && value > 0
        );
        if (!finite.length) {
            return 0;
        }
        return finite.length / finite.reduce(
            (sum, value) => sum + 1 / value,
            0
        );
    }

    indexOf(bitrate, bitrates) {
        const index = bitrates.findIndex(
            item => Math.abs(item - bitrate) < 50
        );
        return index >= 0 ? index : 0;
    }

    utility(bitrate, minBitrate, maxBitrate) {
        if (maxBitrate <= minBitrate) {
            return 0;
        }
        return Math.log(bitrate / minBitrate) /
            Math.log(maxBitrate / minBitrate);
    }

    queueRisk(metrics) {
        const rtt =
            Math.max(0, Number(metrics.rtt_ms) || 0);
        const queueDelay =
            Math.max(0, Number(metrics.queue_delay_ms) || 0);
        const jitter =
            Math.max(0, Number(metrics.jitter_ms) || 0);
        const loss =
            Math.max(0, Number(metrics.packet_loss) || 0);
        const crossTraffic =
            Math.max(0, Number(metrics.cross_traffic) || 0);

        return Math.min(
            1,
            rtt / 650 +
            queueDelay / 320 +
            jitter / 220 +
            loss * 7 +
            crossTraffic * 0.32
        );
    }

    safeCapacity(currentThroughput, metrics) {
        const harmonic =
            this.harmonic(this.throughputHistory) ||
            currentThroughput;
        const median =
            this.median(this.throughputHistory) ||
            currentThroughput;
        const conservative =
            Math.min(
                currentThroughput * 0.92,
                harmonic * 0.96,
                median * 0.95
            );

        const risk =
            this.queueRisk(metrics);

        return Math.max(
            120,
            conservative * (1 - 0.42 * risk)
        );
    }

    async decide(metrics, bitrates) {
        if (!bitrates || !bitrates.length) {
            return 707;
        }

        const levels =
            [...bitrates].sort((a, b) => a - b);
        const minBitrate =
            levels[0];
        const maxBitrate =
            levels[levels.length - 1];
        const throughput =
            Math.max(120, Number(metrics.throughput) || 0);
        const buffer =
            Math.max(0, Number(metrics.buffer_s) || 0);
        const current =
            Number(metrics.target_bitrate) ||
            Number(metrics.bitrate) ||
            minBitrate;
        const currentIndex =
            this.indexOf(current, levels);
        const now =
            (Number(metrics.expTime) || 0) * 1000;
        const rtt =
            Math.max(0, Number(metrics.rtt_ms) || 0);
        const queueDelay =
            Math.max(0, Number(metrics.queue_delay_ms) || 0);
        const jitter =
            Math.max(0, Number(metrics.jitter_ms) || 0);

        this.push(this.throughputHistory, throughput);
        this.push(this.rttHistory, rtt);

        const capacity =
            this.safeCapacity(throughput, metrics);
        const risk =
            this.queueRisk(metrics);

        let bestScore =
            -Infinity;
        let decision =
            minBitrate;

        for (const bitrate of levels) {
            const util =
                this.utility(
                    bitrate,
                    minBitrate,
                    maxBitrate
                );
            const bufferRatio =
                Math.max(
                    0,
                    Math.min(
                        1,
                        (buffer - this.bufferReservoir) /
                        this.bufferCushion
                    )
                );
            const downloadTime =
                this.segmentDurationSec *
                bitrate /
                Math.max(capacity, 1) +
                rtt / 1000 +
                queueDelay / 1800 +
                jitter / 4000;
            const stallRisk =
                Math.max(
                    0,
                    downloadTime -
                    Math.max(0, buffer - 0.6)
                ) / this.segmentDurationSec;
            const sizeCost =
                bitrate / maxBitrate;
            const switchCost =
                Math.abs(
                    Math.log(bitrate / Math.max(current, 1))
                ) / Math.log(maxBitrate / minBitrate);
            const capacityPenalty =
                bitrate > capacity * 1.08
                    ? 5.0
                    : 0;

            const score =
                util * 3.2 +
                bufferRatio * 1.35 -
                sizeCost * 0.38 -
                stallRisk * 10.0 -
                risk * sizeCost * 2.2 -
                switchCost * 0.5 -
                capacityPenalty;

            if (score > bestScore) {
                bestScore = score;
                decision = bitrate;
            }
        }

        if (buffer <= this.bufferReservoir) {
            decision = minBitrate;
        }

        const selectedIndex =
            this.indexOf(decision, levels);
        const safeIndex =
            levels.reduce(
                (idx, bitrate, index) =>
                    bitrate <= capacity * 1.05 ? index : idx,
                0
            );
        let finalIndex =
            Math.min(selectedIndex, safeIndex);

        if (
            finalIndex > currentIndex + 1 &&
            !(
                buffer > 9.5 &&
                capacity > levels[Math.min(
                    levels.length - 1,
                    currentIndex + 2
                )] * 1.45 &&
                risk < 0.18
            )
        ) {
            finalIndex = currentIndex + 1;
        }

        if (
            levels[finalIndex] > current &&
            now - this.lastSwitchTime < this.cooldownMs
        ) {
            finalIndex = currentIndex;
        }

        if (levels[finalIndex] !== current) {
            this.lastSwitchTime = now;
        }

        this.lastDecision =
            levels[finalIndex];

        return this.lastDecision;
    }
}
