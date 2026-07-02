import { BasePolicy } from "./basePolicy.js";

export class MpcPolicy extends BasePolicy {

    constructor() {
        super();
        this.segmentDurationSec = 4.0;
        this.horizon = 4;
        this.throughputHistory = [];
        this.rttHistory = [];
        this.bufferHistory = [];
        this.lastSwitchTime = 0;
        this.lastDecision = null;
        this.historyLimit = 10;
        this.cooldownMs = 1400;
    }

    reset() {
        this.throughputHistory = [];
        this.rttHistory = [];
        this.bufferHistory = [];
        this.lastSwitchTime = 0;
        this.lastDecision = null;
    }

    push(history, value) {
        if (Number.isFinite(value) && value >= 0) {
            history.push(value);
            if (history.length > this.historyLimit) {
                history.shift();
            }
        }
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

    quantile(values, q) {
        const finite = values
            .filter(value => Number.isFinite(value))
            .sort((a, b) => a - b);
        if (!finite.length) {
            return 0;
        }
        const index =
            Math.max(
                0,
                Math.min(
                    finite.length - 1,
                    Math.floor(q * (finite.length - 1))
                )
            );
        return finite[index];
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

    risk(metrics) {
        // Canonical RobustMPC robustness signal — TELEMETRY-BLIND: derived only from
        // the OBSERVABLE buffer trend, never from network-layer congestion fields
        // (queue_delay/jitter/packet_loss/cross_traffic). This keeps RobustMPC in the
        // SAME information tier as EWMA/BOLA, so the telemetry-aware policies' advantage
        // is attributable to the telemetry, not to MPC being denied it. The robust
        // throughput discount (harmonic*0.92 etc. in safeThroughput) is the canonical
        // Yin'15 prediction-conservatism; no privileged simulator fields are read.
        const recentBuffers =
            this.bufferHistory.slice(-4);
        const bufferSlope =
            recentBuffers.length >= 2
                ? recentBuffers[recentBuffers.length - 1] -
                recentBuffers[0]
                : 0;

        return Math.min(
            1,
            Math.max(0, -bufferSlope) * 0.08
        );
    }

    safeThroughput(currentThroughput, metrics) {
        const harmonic =
            this.harmonic(this.throughputHistory) ||
            currentThroughput;
        const lowerQuartile =
            this.quantile(
                this.throughputHistory,
                0.25
            ) ||
            currentThroughput;
        const recent =
            currentThroughput;
        const base =
            Math.min(
                harmonic * 0.92,
                lowerQuartile * 1.05,
                recent * 0.9
            );
        const risk =
            this.risk(metrics);

        return Math.max(
            120,
            base * (1 - 0.48 * risk)
        );
    }

    evaluateSequence(sequence, context) {
        let buffer =
            context.buffer;
        let previous =
            context.current;
        let score = 0;
        let lastDirection = 0;

        for (const bitrate of sequence) {
            const normalizedQuality =
                this.utility(
                    bitrate,
                    context.minBitrate,
                    context.maxBitrate
                );
            const downloadTime =
                this.segmentDurationSec *
                bitrate /
                Math.max(context.safeThroughput, 1) +
                context.latencySec;
            const stall =
                Math.max(0, downloadTime - buffer);
            buffer =
                Math.max(0, buffer - downloadTime) +
                this.segmentDurationSec;
            const switchMagnitude =
                Math.abs(
                    Math.log(bitrate / Math.max(previous, 1))
                ) /
                Math.log(
                    context.maxBitrate /
                    context.minBitrate
                );
            const direction =
                bitrate > previous
                    ? 1
                    : bitrate < previous
                        ? -1
                        : 0;
            const oscillationPenalty =
                direction &&
                lastDirection &&
                direction !== lastDirection
                    ? 1.8
                    : 0;
            const lowBufferPenalty =
                Math.max(0, 5.0 - buffer) * 0.75;
            const riskyQualityPenalty =
                bitrate > context.safeThroughput
                    ? (
                        bitrate /
                        Math.max(context.safeThroughput, 1) -
                        1
                    ) * 9
                    : 0;

            score +=
                normalizedQuality * 24 -
                stall * 52 -
                switchMagnitude * 5.5 -
                oscillationPenalty -
                lowBufferPenalty -
                riskyQualityPenalty -
                context.risk * normalizedQuality * 4.0;

            previous =
                bitrate;

            if (direction) {
                lastDirection =
                    direction;
            }
        }

        score +=
            Math.min(buffer, 12) * 0.65;

        return score;
    }

    enumerate(levels, horizon, prefix, out) {
        if (prefix.length === horizon) {
            out.push(prefix);
            return;
        }

        for (const level of levels) {
            this.enumerate(
                levels,
                horizon,
                [...prefix, level],
                out
            );
        }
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
        const rtt =
            Math.max(0, Number(metrics.rtt_ms) || 0);
        const now =
            (Number(metrics.expTime) || 0) * 1000;

        this.push(this.throughputHistory, throughput);
        this.push(this.rttHistory, rtt);
        this.push(this.bufferHistory, buffer);

        const risk =
            this.risk(metrics);
        const safeThroughput =
            this.safeThroughput(
                throughput,
                metrics
            );

        if (buffer < 1.2) {
            return minBitrate;
        }

        const sequences = [];
        this.enumerate(
            levels,
            this.horizon,
            [],
            sequences
        );

        const context = {
            buffer,
            current,
            minBitrate,
            maxBitrate,
            safeThroughput,
            risk,
            latencySec:
                rtt / 1000
        };

        let bestScore =
            -Infinity;
        let decision =
            minBitrate;

        for (const sequence of sequences) {
            const score =
                this.evaluateSequence(
                    sequence,
                    context
                );

            if (score > bestScore) {
                bestScore = score;
                decision = sequence[0];
            }
        }

        const selectedIndex =
            this.indexOf(decision, levels);
        const safeIndex =
            levels.reduce(
                (idx, bitrate, index) =>
                    bitrate <= safeThroughput * 1.1
                        ? index
                        : idx,
                0
            );
        let finalIndex =
            Math.min(selectedIndex, safeIndex);

        const verySafe =
            buffer > 9 &&
            risk < 0.16 &&
            safeThroughput >
            levels[Math.min(levels.length - 1, currentIndex + 2)] *
            1.45;

        if (
            finalIndex > currentIndex + 1 &&
            !verySafe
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
