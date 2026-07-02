import { BasePolicy } from "../basePolicy.js";

export class BufferPolicy extends BasePolicy {

    constructor () {

        super();

        // =================================
        // BBA FOR 15s BUFFER
        // =================================

        this.RESERVOIR = 2.5;

        this.CUSHION = 9.0;

        this.UPPER =
            this.RESERVOIR +
            this.CUSHION;

        // =================================
        // THROUGHPUT SAFETY
        // =================================

        this.THROUGHPUT_SAFETY = 0.90;

        // =================================
        // TIMING
        // =================================

        this.lastSwitchTime = 0;

        this.lastDecision = 707;

        this.SWITCH_COOLDOWN = 1500;

        // =================================
        // MEMORY
        // =================================

        this.prevBuffer = null;

        this.prevThroughput = null;

        this.oscillationCount = 0;

        this.lastDirection = 0;
    }

    // =====================================
    // RESET
    // =====================================

    reset() {

        this.lastSwitchTime = 0;

        this.lastDecision = 707;

        this.prevBuffer = null;

        this.prevThroughput = null;

        this.oscillationCount = 0;

        this.lastDirection = 0;
    }

    // =====================================
    // CLAMP
    // =====================================

    clampIndex(
        index,
        bitrates
    ) {

        return Math.max(
            0,
            Math.min(
                index,
                bitrates.length - 1
            )
        );
    }

    // =====================================
    // MAIN DECISION
    // =====================================

    async decide(
        metrics,
        bitrates
    ) {

        // =================================
        // SAFETY
        // =================================

        if (
            !bitrates ||
            bitrates.length === 0
        ) {

            return 707;
        }

        const now =
            (metrics.expTime || 0) * 1000;

        // =================================
        // METRICS
        // =================================

        const buffer =
            Math.max(
                0,
                Number(metrics.buffer_s) || 0
            );

        const throughput =
            Math.max(
                120,
                Number(metrics.throughput) || 0
            );

        const currentBitrate =
            Math.max(
                1,
                Number(metrics.bitrate) ||
                bitrates[0]
            );

        // =================================
        // CURRENT INDEX
        // =================================

        let currentIndex =
            bitrates.findIndex(
                b =>
                    Math.abs(
                        b - currentBitrate
                    ) < 300
            );

        if (
            currentIndex === -1
        ) {

            currentIndex = 0;
        }

        // =================================
        // BUFFER TREND
        // =================================

        const bufferTrend =

            this.prevBuffer !== null

                ? buffer -
                this.prevBuffer

                : 0;

        const tpTrend =

            this.prevThroughput !== null

                ? throughput -
                this.prevThroughput

                : 0;

        this.prevBuffer =
            buffer;

        this.prevThroughput =
            throughput;

        // =================================
        // SAFE THROUGHPUT
        // =================================

        let safeThroughput =

            throughput *
            this.THROUGHPUT_SAFETY;

        // =================================
        // SWITCH COOLDOWN
        // =================================

        if (

            now -
            this.lastSwitchTime <
            this.SWITCH_COOLDOWN &&
            buffer > this.RESERVOIR

        ) {

            return this.lastDecision || currentBitrate;
        }

        // =================================
        // PANIC ZONE
        // =================================

        if (
            buffer <= 1.2
        ) {

            this.lastSwitchTime =
                now;

            this.lastDecision =
                bitrates[0];

            return bitrates[0];
        }

        // =================================
        // LOW BUFFER ZONE
        // =================================

        if (
            buffer <= this.RESERVOIR
        ) {

            const defensiveTp =
                safeThroughput * 0.72;

            for (
                let i = bitrates.length - 1;
                i >= 0;
                i--
            ) {

                if (
                    bitrates[i] <=
                    defensiveTp
                ) {

                    this.lastSwitchTime =
                        now;

                    this.lastDecision =
                        bitrates[i];

                    return bitrates[i];
                }
            }

            this.lastDecision =
                bitrates[0];

            return bitrates[0];
        }

        // =================================
        // ADAPTIVE INTERPOLATION
        // =================================

        let ratio;

        // unstable draining buffer

        if (

            bufferTrend < -0.6 &&

            tpTrend < -500

        ) {

            ratio =

                (buffer -
                    this.RESERVOIR) /

                (this.CUSHION * 1.35);

        }

        // stable growth

        else if (

            bufferTrend > 0.35 &&

            tpTrend > 300

        ) {

            ratio =

                (buffer -
                    this.RESERVOIR) /

                (this.CUSHION * 0.82);

        }

        // normal mapping

        else {

            ratio =

                (buffer -
                    this.RESERVOIR) /

                this.CUSHION;
        }

        ratio = Math.max(
            0,
            Math.min(
                1,
                ratio
            )
        );

        // =================================
        // SMOOTH CURVE
        // =================================

        ratio =
            Math.pow(
                ratio,
                0.82
            );

        // =================================
        // TARGET INDEX
        // =================================

        let targetIndex =
            Math.floor(

                ratio *

                (bitrates.length - 1)
            );

        targetIndex =
            this.clampIndex(
                targetIndex,
                bitrates
            );

        // =================================
        // THROUGHPUT SANITY
        // =================================

        while (

            targetIndex > 0 &&

            bitrates[targetIndex] >
            safeThroughput

        ) {

            targetIndex--;
        }

        // =================================
        // HYSTERESIS
        // =================================

        if (
            targetIndex >
            currentIndex
        ) {

            const nextBitrate =
                bitrates[targetIndex];

            const confidence =
                safeThroughput /
                nextBitrate;

            // unstable conditions

            let required =
                1.10;

            if (
                bufferTrend < 0
            ) {

                required = 1.18;
            }

            if (
                confidence < required
            ) {

                targetIndex =
                    currentIndex;
            }
        }

        // =================================
        // PRESSURE DEFENSE
        // =================================

        const pressure =
            currentBitrate /
            Math.max(
                throughput,
                1
            );

        if (

            pressure > 1.18 &&

            buffer < 4

        ) {

            targetIndex =
                Math.max(
                    0,
                    currentIndex - 1
                );
        }

        // =================================
        // STEPWISE ADAPTATION
        // =================================

        if (
            targetIndex >
            currentIndex + 1
        ) {

            targetIndex =
                currentIndex + 1;
        }

        if (
            targetIndex <
            currentIndex - 1
        ) {

            targetIndex =
                currentIndex - 1;
        }

        // =================================
        // OSCILLATION CONTROL
        // =================================

        const direction =

            targetIndex > currentIndex

                ? 1

                : targetIndex < currentIndex

                    ? -1

                    : 0;

        if (

            direction !== 0 &&

            direction !== this.lastDirection

        ) {

            this.oscillationCount++;

        } else {

            this.oscillationCount *= 0.82;
        }

        this.lastDirection =
            direction;

        // unstable oscillation

        if (
            this.oscillationCount > 3
        ) {

            targetIndex =
                currentIndex;
        }

        // =================================
        // FINAL DECISION
        // =================================

        targetIndex =
            this.clampIndex(
                targetIndex,
                bitrates
            );

        const decision =
            bitrates[targetIndex];

        // =================================
        // SAVE SWITCH
        // =================================

        if (
            decision !==
            currentBitrate
        ) {

            this.lastSwitchTime =
                now;
        }

        this.lastDecision =
            decision;

        return decision;
    }
}
