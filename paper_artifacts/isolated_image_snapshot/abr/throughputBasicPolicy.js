import { BasePolicy } from "./basePolicy.js";

export class ThroughputBasicPolicy extends BasePolicy {

    constructor() {
        super();
        this.estimate = null;
        this.alpha = 0.25;
        this.safety = 0.85;
        this.lastSwitchTime = 0;
        this.cooldownMs = 2500;
    }

    reset() {
        this.estimate = null;
        this.lastSwitchTime = 0;
    }

    async decide(metrics, bitrates) {
        if (!bitrates || bitrates.length === 0) {
            return 707;
        }

        const measuredThroughput =
            Number(metrics.throughput);

        const currentBitrate =
            Number(metrics.target_bitrate) ||
            Number(metrics.bitrate) ||
            bitrates[0];

        /*
           Throughput ABR estimates should update on real fragment
           measurements. A missing/zero sample means no usable
           measurement yet, not a 120 kbps network collapse.
        */
        if (
            Number.isFinite(measuredThroughput) &&
            measuredThroughput >= 250
        ) {
            this.estimate = this.estimate === null
                ? measuredThroughput
                : this.alpha * measuredThroughput +
                    (1 - this.alpha) * this.estimate;
        } else if (this.estimate === null) {
            this.estimate =
                Math.max(currentBitrate, bitrates[0]);
        }

        const targetBudget = this.estimate * this.safety;
        let decision = bitrates[0];

        for (const bitrate of bitrates) {
            if (bitrate <= targetBudget) {
                decision = bitrate;
            }
        }

        const currentIndex = Math.max(
            0,
            bitrates.findIndex(
                bitrate =>
                    Math.abs(bitrate - currentBitrate) < 50
            )
        );

        const decisionIndex = Math.max(
            0,
            bitrates.findIndex(
                bitrate =>
                    Math.abs(bitrate - decision) < 50
            )
        );

        /*
           Classic throughput ABR should still switch safely in an
           HLS player. Limit upgrades to one rendition step so startup
           does not jump from the lowest level straight to 1080p while
           low-level fragments are still buffered.
        */
        if (decisionIndex > currentIndex + 1) {
            decision = bitrates[currentIndex + 1];
        }

        const now = performance.now();
        if (
            decision > currentBitrate &&
            now - this.lastSwitchTime < this.cooldownMs
        ) {
            return currentBitrate;
        }

        if (decision !== currentBitrate) {
            this.lastSwitchTime = now;
        }

        return decision;
    }
}
