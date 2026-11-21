// abr/basePolicy.js

export class BasePolicy {

    constructor () {

        this.lastDecision = null;

        this.lastSwitchTime = 0;

        this.SWITCH_COOLDOWN = 2000;

    }

    reset() {

        this.lastDecision = null;

        this.lastSwitchTime = 0;

    }

    async init() { }

    /* helper: clamp bitrate index safely */

    clampIndex(index, bitrates) {

        if (!bitrates || bitrates.length === 0)
            return 0;

        if (index < 0)
            return 0;

        if (index >= bitrates.length)
            return bitrates.length - 1;

        return index;

    }

    /* helper: find closest bitrate value */

    closestBitrate(value, bitrates) {

        if (!bitrates || bitrates.length === 0)
            return 0;

        let closest = bitrates[0];
        let minDiff = Math.abs(value - closest);

        for (const b of bitrates) {

            const diff = Math.abs(value - b);

            if (diff < minDiff) {

                minDiff = diff;
                closest = b;

            }

        }

        return closest;

    }

    /* helper: apply switch cooldown */

    applyCooldown(decision) {

        const now = Date.now();

        if (
            this.lastDecision !== null &&
            decision !== this.lastDecision &&
            now - this.lastSwitchTime < this.SWITCH_COOLDOWN
        ) {

            return this.lastDecision;

        }

        if (decision !== this.lastDecision)
            this.lastSwitchTime = now;

        this.lastDecision = decision;

        return decision;

    }

    async decide(metrics, availableBitrates) {

        throw new Error("decide() not implemented");

    }

}