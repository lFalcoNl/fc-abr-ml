import { BasePolicy } from "./basePolicy.js";

/**
 * Pensieve-style ABR baseline — Mao, Netravali & Alizadeh,
 * "Neural Adaptive Video Streaming with Pensieve", ACM SIGCOMM 2017.
 *
 * ============================ HONEST SCOPE (read before citing) ============================
 * This is NOT the released, pre-trained Pensieve A3C neural network. The Pensieve policy is a
 * neural net (1-D conv over the past-k throughput/download-time window + FC layers) trained
 * with A3C reinforcement learning; reproducing its *learned* behaviour requires the trained
 * weights (or retraining the agent), and NO Pensieve weights ship in this repository (there is
 * no `*.pt`/`*.ckpt`/`pensieve*` checkpoint, and ONNX Runtime Web is only wired for the project's
 * own LSTM). The user directive for this work was explicitly to NOT train or alter any ML model.
 *
 * What this class IS: a faithful, weights-free re-implementation of Pensieve's PUBLISHED DECISION
 * PROBLEM — the exact same state representation and the exact same linear QoE reward Pensieve was
 * trained to maximize — solved by a short receding-horizon search instead of a learned policy net.
 * Concretely it implements:
 *
 *   STATE (Pensieve §4.2), all causal / observable:
 *     - last chunk bitrate            (metrics.target_bitrate / bitrate)
 *     - current buffer level          (metrics.buffer_s)
 *     - past-k chunk throughputs      (k = PAST_K, harmonic-mean predictor, Pensieve uses k=8)
 *     - past-k chunk download times   (derived: segDur * bitrate / throughput)
 *     - next-chunk sizes per rung     (segDur * each ladder bitrate — CBR-per-rung approximation)
 *     - chunks remaining              (bounded by the lookahead horizon)
 *
 *   REWARD (Pensieve §4.1, the linear QoE used in the paper and the one cited for this study):
 *       reward_n = q(R_n) - MU_REBUF * rebuf_n - |q(R_n) - q(R_{n-1})|
 *   with q(R) = R in Mbps and MU_REBUF = 4.3 (Pensieve's "balanced" QoE coefficient, == the
 *   Yin'15 / Pensieve linear QoE this project scores its headline numbers with).
 *
 *   PREDICTOR: Pensieve learns to be robust to throughput error; the model-based stand-in uses the
 *   harmonic mean of the past-k samples (the robust predictor Pensieve's own RobustMPC comparison
 *   uses) so the lookahead does not over-trust an optimistic burst.
 *
 * HOW TO REPORT THIS IN THE PAPER (verbatim-safe):
 *   "Pensieve-style learned-objective lookahead: a re-implementation of Pensieve's published state
 *    representation and linear-QoE reward (Mao et al., SIGCOMM 2017), evaluated as a model-based
 *    receding-horizon optimizer of that reward. It is NOT the released pre-trained A3C network; the
 *    A3C weights were unavailable and retraining was out of scope, so this baseline lower-bounds a
 *    learned Pensieve agent that optimizes the same objective."
 *
 *   To run the ACTUAL trained Pensieve instead, see the checklist at the bottom of this file.
 *
 * Information tier: like Pensieve's own published agent, this baseline uses ONLY buffer + observed
 * throughput history + the bitrate ladder. It does NOT read the rtt/queue/jitter/loss congestion
 * telemetry that the project LSTM and the *_enhanced/+telemetry baselines consume.
 * ==========================================================================================
 */
export class PensievePolicy extends BasePolicy {

    constructor() {
        super();
        this.segmentDurationSec = 4.0;   // ~mean EXTINF of the HLS media (matches the ladder encode)
        this.PAST_K = 8;                 // Pensieve's past-window length (S_INFO history depth)
        this.HORIZON = 3;                // receding-horizon depth for the model-based stand-in
        this.MU_REBUF = 4.3;             // Pensieve "balanced" linear-QoE rebuffer penalty (Mbps-equiv)
        this.throughputHistory = [];     // past-k observed throughputs (kbps)
        this.lastDecision = null;
        this.lastSwitchTime = 0;
        this.cooldownMs = 1200;          // mild anti-flap; Pensieve learns smoothness via the |ΔR| term
    }

    reset() {
        this.throughputHistory = [];
        this.lastDecision = null;
        this.lastSwitchTime = 0;
    }

    pushTp(v) {
        if (Number.isFinite(v) && v > 0) {
            this.throughputHistory.push(v);
            if (this.throughputHistory.length > this.PAST_K) {
                this.throughputHistory.shift();
            }
        }
    }

    // Robust throughput predictor over the past-k window (harmonic mean).
    harmonic(values) {
        const f = values.filter(v => Number.isFinite(v) && v > 0);
        if (!f.length) return 0;
        return f.length / f.reduce((s, v) => s + 1 / v, 0);
    }

    indexOf(bitrate, levels) {
        const i = levels.findIndex(b => Math.abs(b - bitrate) < 50);
        return i >= 0 ? i : 0;
    }

    // Pensieve linear quality term q(R) = R in Mbps.
    quality(bitrateKbps) {
        return bitrateKbps / 1000;
    }

    /**
     * Receding-horizon evaluation of Pensieve's reward for a candidate first action.
     * Greedy beyond the first step (each subsequent step takes the reward-maximizing rung under
     * the same predicted throughput); this approximates the value Pensieve's policy net would
     * assign to the action without any learned weights. Returns the cumulative discounted reward.
     */
    evaluateAction(firstIndex, ctx) {
        const { levels, predTp } = ctx;
        let buffer = ctx.buffer;
        let prevBitrate = ctx.current;
        let total = 0;

        for (let step = 0; step < this.HORIZON; step++) {
            const index =
                step === 0
                    ? firstIndex
                    : this.bestMyopicIndex(levels, predTp, buffer, prevBitrate);
            const bitrate = levels[index];

            // download time of this chunk under the robust predictor
            const downloadTime =
                this.segmentDurationSec * bitrate / Math.max(predTp, 1);

            // rebuffering = download time not covered by buffer (Pensieve's rebuf_n)
            const rebuf = Math.max(0, downloadTime - buffer);

            // buffer update: drain by download time, add one played-out segment
            buffer = Math.max(0, buffer - downloadTime) + this.segmentDurationSec;

            // Pensieve linear reward for this chunk
            const reward =
                this.quality(bitrate) -
                this.MU_REBUF * rebuf -
                Math.abs(this.quality(bitrate) - this.quality(prevBitrate));

            // light discounting of further-out steps (lookahead confidence decays)
            total += reward * Math.pow(0.9, step);

            prevBitrate = bitrate;
        }

        return total;
    }

    // One-step (myopic) reward-maximizing rung — used for horizon steps > 0.
    bestMyopicIndex(levels, predTp, buffer, prevBitrate) {
        let best = 0;
        let bestR = -Infinity;
        for (let q = 0; q < levels.length; q++) {
            const bitrate = levels[q];
            const downloadTime =
                this.segmentDurationSec * bitrate / Math.max(predTp, 1);
            const rebuf = Math.max(0, downloadTime - buffer);
            const reward =
                this.quality(bitrate) -
                this.MU_REBUF * rebuf -
                Math.abs(this.quality(bitrate) - this.quality(prevBitrate));
            if (reward > bestR) {
                bestR = reward;
                best = q;
            }
        }
        return best;
    }

    async decide(metrics, bitrates) {
        if (!bitrates || !bitrates.length) {
            return 707;
        }

        const levels = [...bitrates].sort((a, b) => a - b);
        const minBitrate = levels[0];
        const buffer = Math.max(0, Number(metrics.buffer_s) || 0);
        const throughput = Math.max(1, Number(metrics.throughput) || 0);
        const current =
            Number(metrics.target_bitrate) ||
            Number(metrics.bitrate) ||
            minBitrate;
        const currentIndex = this.indexOf(current, levels);
        const now = (Number(metrics.expTime) || 0) * 1000;

        this.pushTp(throughput);

        // Robust past-k predictor (Pensieve uses the past window; harmonic mean is its
        // RobustMPC-equivalent conservative estimate).
        const predTp = this.harmonic(this.throughputHistory) || throughput;

        // Startup safeguard, same spirit as Pensieve's masking of infeasible high rungs at
        // empty buffer: until a fraction of a segment is buffered, stay at the lowest rung.
        if (buffer < 0.5) {
            this.lastDecision = minBitrate;
            return minBitrate;
        }

        const ctx = {
            levels,
            predTp,
            buffer,
            current
        };

        // Evaluate Pensieve's reward for every candidate first action; pick the argmax.
        let bestIndex = 0;
        let bestReward = -Infinity;
        for (let q = 0; q < levels.length; q++) {
            const r = this.evaluateAction(q, ctx);
            if (r > bestReward) {
                bestReward = r;
                bestIndex = q;
            }
        }

        let finalIndex = bestIndex;

        // Anti-flap cooldown on UPSWITCHES only (downswitches are always allowed for safety);
        // Pensieve achieves smoothness through the |ΔR| reward term, this is a light guard so the
        // model-based stand-in does not oscillate on the discrete ladder.
        if (
            levels[finalIndex] > current &&
            now - this.lastSwitchTime < this.cooldownMs
        ) {
            finalIndex = currentIndex;
        }

        if (levels[finalIndex] !== current) {
            this.lastSwitchTime = now;
        }

        this.lastDecision = levels[finalIndex];
        return this.lastDecision;
    }
}

/*
 * =====================================================================================
 * TO RUN THE ACTUAL PRE-TRAINED PENSIEVE (replace this stand-in with the real A3C net):
 *   1. Obtain Pensieve's released A3C actor weights (github.com/hongzimao/pensieve,
 *      `sim/` pretrained model, or retrain with their `multi_agent.py`). State dim S_INFO=6,
 *      S_LEN=8, action dim = number of ladder rungs (8 here — Pensieve ships 6, so the actor's
 *      final layer must be re-sized to 8 and the agent retrained, OR the ladder reduced to 6).
 *   2. Export the actor to ONNX (input: the §4.2 state tensor as built above; output: per-rung
 *      action probabilities) and place it under frontend/public/models/.
 *   3. Load it through mlRuntime.js's ONNX Runtime Web session (same path AdvancedPolicy uses),
 *      build the S_INFO x S_LEN state from `metrics` here, run inference, and take argmax of the
 *      action probabilities.
 *   4. Re-validate the normalization constants (Pensieve normalizes throughput by ~8 Mbps, buffer
 *      by the buffer cap, sizes by max chunk size); mismatched normalization silently degrades it.
 * Until those weights exist locally, the faithful learned-objective lookahead above is the most
 * honest baseline and is labeled as such everywhere it appears.
 * =====================================================================================
 */
