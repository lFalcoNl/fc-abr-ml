import { ThroughputPolicy } from "./throughputPolicy.js";
import { BufferPolicy } from "./bufferPolicy.js";
import { AdvancedPolicy } from "./advancedPolicy.js";

export class PolicyController {

    constructor () {

        this.throughput =
            new ThroughputPolicy();

        this.buffer =
            new BufferPolicy();

        this.advanced =
            new AdvancedPolicy();

        this.initialized = false;

        this.lastDecision = 1390;

        this.lastSwitchTime = 0;

        this.MIN_SWITCH_INTERVAL = 900;
    }

    // =====================================
    // INIT
    // =====================================

    async init() {

        try {

            const ok =
                await this.advanced.init();

            this.initialized = ok;

            console.log(
                "✅ Policy ready: advanced"
            );

            return ok;

        } catch (e) {

            console.error(
                "❌ Policy init failed:",
                e
            );

            this.initialized = false;

            return false;
        }
    }

    // =====================================
    // RESET
    // =====================================

    reset() {

        this.advanced.reset();

        this.lastDecision = 1390;

        this.lastSwitchTime = 0;
    }

    // =====================================
    // SAFE BITRATE
    // =====================================

    safeBitrate(
        throughput,
        bitrates
    ) {

        let safe =
            bitrates[0];

        for (const b of bitrates) {

            if (
                b <= throughput * 0.72
            ) {

                safe = b;
            }
        }

        return safe;
    }

    // =====================================
    // COOLDOWN
    // =====================================

    applyCooldown(
        decision,
        current,
        expTime
    ) {

        const now =
            (expTime || 0) * 1000;

        // always allow downgrade

        if (
            decision < current
        ) {

            this.lastSwitchTime =
                now;

            return decision;
        }

        // block rapid upgrades

        if (

            decision > current &&

            now -
            this.lastSwitchTime <
            this.MIN_SWITCH_INTERVAL

        ) {

            return current;
        }

        this.lastSwitchTime =
            now;

        return decision;
    }

    // =====================================
    // MAIN
    // =====================================

    async decide(
        metrics,
        bitrates
    ) {

        try {

            if (
                !bitrates ||
                bitrates.length === 0
            ) {

                return 707;
            }

            const throughput = Math.max(
                120,
                Number(metrics.throughput) || 0
            );

            const buffer = Math.max(
                0,
                Number(metrics.buffer_s) || 0
            );

            const currentBitrate =

                Number(metrics.bitrate) ||

                bitrates[0];

            const pressure =

                currentBitrate /

                Math.max(
                    throughput,
                    1
                );

            // =================================
            // EMERGENCY SAFETY
            // =================================

            if (

                buffer < 1.2 ||

                pressure > 1.5

            ) {

                return this.safeBitrate(
                    throughput,
                    bitrates
                );
            }

            // =================================
            // STARTUP
            // =================================

            if (buffer < 2.5) {

                return throughput > 2500

                    ? 1390

                    : 707;
            }

            // =================================
            // DEFENSIVE BUFFER POLICY
            // =================================

            if (

                buffer < 4 ||

                pressure > 1.25

            ) {

                const defensive =
                    this.buffer.decide(
                        metrics,
                        bitrates
                    );

                return this.applyCooldown(
                    defensive,
                    currentBitrate,
                    metrics.expTime
                );
            }

            // =================================
            // FALLBACK
            // =================================

            if (!this.initialized) {

                return this.throughput.decide(
                    metrics,
                    bitrates
                );
            }

            // =================================
            // ADVANCED POLICY
            // =================================

            let decision =
                await this.advanced.decide(
                    metrics,
                    bitrates
                );

            // invalid inference fallback

            if (

                !decision ||

                !isFinite(decision)

            ) {

                decision =
                    this.throughput.decide(
                        metrics,
                        bitrates
                    );
            }

            // =================================
            // HARD SAFETY
            // =================================

            if (

                decision >

                throughput * 1.15

            ) {

                decision =
                    this.safeBitrate(
                        throughput,
                        bitrates
                    );
            }

            // =================================
            // FINAL
            // =================================

            const finalDecision =
                this.applyCooldown(
                    decision,
                    currentBitrate,
                    metrics.expTime
                );

            this.lastDecision =
                finalDecision;

            return finalDecision;

        } catch (e) {

            console.error(
                "❌ PolicyController error:",
                e
            );

            return this.lastDecision || 707;
        }
    }
}