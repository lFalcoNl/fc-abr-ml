import { BasePolicy } from "./basePolicy.js";

export class BufferBasicPolicy extends BasePolicy {

    constructor() {
        super();
        this.reservoir = 2.5;
        this.cushion = 9.0;
        this.lastSwitchTime = 0;
        this.cooldownMs = 1500;
    }

    reset() {
        this.lastSwitchTime = 0;
    }

    async decide(metrics, bitrates) {
        if (!bitrates || bitrates.length === 0) {
            return 707;
        }

        const buffer = Math.max(
            0,
            Number(metrics.buffer_s) || 0
        );

        const currentBitrate =
            Number(metrics.target_bitrate) ||
            Number(metrics.bitrate) ||
            bitrates[0];

        let targetIndex = 0;

        if (buffer > this.reservoir) {
            const ratio = Math.max(
                0,
                Math.min(
                    1,
                    (buffer - this.reservoir) / this.cushion
                )
            );

            targetIndex = Math.floor(
                ratio * (bitrates.length - 1)
            );
        }

        targetIndex = Math.max(
            0,
            Math.min(
                bitrates.length - 1,
                targetIndex
            )
        );

        const decision = bitrates[targetIndex];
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
