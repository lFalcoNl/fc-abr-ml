import { BasePolicy } from "../basePolicy.js";

export class ThroughputPolicy extends BasePolicy {

    constructor () {

        super();

        // =================================
        // EWMA
        // =================================

        this.ewmaThroughput = null;

        this.fastEWMA = null;

        this.ALPHA_SLOW = 0.18;

        this.ALPHA_FAST = 0.50;

        // =================================
        // SAFETY
        // =================================

        this.SAFETY_FACTOR = 0.90;

        this.UPGRADE_MARGIN = 1.14;

        this.DOWNGRADE_MARGIN = 0.95;

        // =================================
        // TIMING
        // =================================

        this.lastDecisionTime = 0;

        this.MIN_INTERVAL = 900;

        this.lastSwitchTime = 0;

        this.lastDecision = 707;

        this.SWITCH_COOLDOWN = 1100;

        // =================================
        // MEMORY
        // =================================

        this.prevThroughput = null;

        this.oscillationCount = 0;

        this.lastDirection = 0;
    }

    // =====================================
    // RESET
    // =====================================

    reset() {

        this.ewmaThroughput = null;

        this.fastEWMA = null;

        this.lastDecisionTime = 0;

        this.lastSwitchTime = 0;

        this.lastDecision = 707;

        this.prevThroughput = null;

        this.oscillationCount = 0;

        this.lastDirection = 0;
    }

    // =====================================
    // CLAMP INDEX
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
        // RATE LIMIT
        // =================================

        if (

            now -
            this.lastDecisionTime <
            this.MIN_INTERVAL

        ) {

            return this.lastDecision || currentBitrate;
        }

        this.lastDecisionTime =
            now;

        // =================================
        // THROUGHPUT TRENDS
        // =================================

        const tpTrend =

            this.prevThroughput !== null

                ? throughput -
                this.prevThroughput

                : 0;

        this.prevThroughput =
            throughput;

        // =================================
        // DUAL EWMA
        // =================================

        if (
            this.ewmaThroughput === null
        ) {

            this.ewmaThroughput =
                throughput;

            this.fastEWMA =
                throughput;

        } else {

            // stable estimator

            this.ewmaThroughput =

                this.ALPHA_SLOW *
                throughput +

                (1 - this.ALPHA_SLOW) *
                this.ewmaThroughput;

            // reactive estimator

            this.fastEWMA =

                this.ALPHA_FAST *
                throughput +

                (1 - this.ALPHA_FAST) *
                this.fastEWMA;
        }

        // =================================
        // COLLAPSE DETECTION
        // =================================

        const collapseDetected = (

            throughput <
            this.ewmaThroughput * 0.72

        ) || (

                tpTrend < -1400
            );

        // =================================
        // SAFE TP
        // =================================

        let safeThroughput;

        // react fast to collapse

        if (
            collapseDetected
        ) {

            safeThroughput =

                this.fastEWMA *
                0.82;

        } else {

            safeThroughput =

                this.ewmaThroughput *
                this.SAFETY_FACTOR;
        }

        // =================================
        // TARGET
        // =================================

        let targetIndex = 0;

        for (
            let i = 0;
            i < bitrates.length;
            i++
        ) {

            if (
                bitrates[i] <=
                safeThroughput
            ) {

                targetIndex = i;

            } else {

                break;
            }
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

            const ratio =
                safeThroughput /
                nextBitrate;

            if (
                ratio <
                this.UPGRADE_MARGIN
            ) {

                targetIndex =
                    currentIndex;
            }
        }

        // =================================
        // FAST DOWNGRADE
        // =================================

        if (

            currentBitrate >

            safeThroughput *
            this.DOWNGRADE_MARGIN

        ) {

            for (
                let i = currentIndex;
                i >= 0;
                i--
            ) {

                if (
                    bitrates[i] <=
                    safeThroughput
                ) {

                    targetIndex = i;

                    break;
                }
            }
        }

        // =================================
        // STEPWISE UPGRADES
        // =================================

        if (
            targetIndex >
            currentIndex + 1
        ) {

            targetIndex =
                currentIndex + 1;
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

            this.oscillationCount *= 0.8;
        }

        this.lastDirection =
            direction;

        // unstable traces

        if (
            this.oscillationCount > 3
        ) {

            targetIndex =
                currentIndex;
        }

        // =================================
        // COOLDOWN
        // =================================

        const isDowngrade =
            targetIndex <
            currentIndex;

        // immediate downgrade

        if (

            !isDowngrade &&

            now -
            this.lastSwitchTime <
            this.SWITCH_COOLDOWN

        ) {

            return this.lastDecision || currentBitrate;
        }

        // =================================
        // APPLY
        // =================================

        targetIndex =
            this.clampIndex(
                targetIndex,
                bitrates
            );

        const decision =
            bitrates[targetIndex];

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
