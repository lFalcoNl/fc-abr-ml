import { BasePolicy } from "./basePolicy.js";

/**
 * Pensieve — the ACTUAL trained A3C-family agent.
 *
 * ============================== WHAT THIS IS ==============================
 * This class runs a genuine learned Pensieve policy network: the published
 * architecture of Mao, Netravali & Alizadeh, "Neural Adaptive Video Streaming
 * with Pensieve" (ACM SIGCOMM 2017), trained from scratch with advantage
 * actor-critic reinforcement learning on this project's own TRAINING-seed
 * network traces, and exported to ONNX.
 *
 * It supersedes `pensievePolicy.js`, which is honest about being a weights-free
 * receding-horizon optimiser of Pensieve's reward rather than a learned agent.
 * Keep both: `pensieve` (search) and `pensieve_trained` (this) answer different
 * reviewer questions.
 *
 * Provenance for the exported network lives in `pensieve_model_card.json`
 * (architecture, training seeds, episode count, reward, convergence-gate numbers,
 * ONNX sha256 and torch/ONNX parity).
 *
 * ============================ NO SAFETY GATES =============================
 * This policy is the raw argmax of the actor head. There is deliberately NO
 * startup floor, NO switch cooldown, NO buffer panic rule and NO throughput
 * safeguard layered on top. A baseline that has been hand-propped is not a
 * baseline, and a baseline that has been hand-crippled is a straw man; both
 * would invalidate the comparison this class exists to support. What you see
 * is what the agent learned.
 *
 * ========================== INFORMATION TIER ==============================
 * Identical to Pensieve's published agent, and strictly narrower than the
 * project's own controller:
 *   USES     buffer level, observed throughput history, chunk download times,
 *            the bitrate ladder, per-rung chunk sizes, chunks remaining
 *   NEVER    rtt, queue delay, jitter, packet loss, cross traffic, cpu/ram,
 *            trace identity, or anything about the future
 * That tier separation is what makes "our telemetry-fed controller vs Pensieve"
 * a meaningful comparison rather than an unfair one.
 *
 * ===================== SIMULATOR-TO-BROWSER GAP (read) ====================
 * The agent was trained in a chunk-level simulator that observes a genuine
 * per-chunk download event. The browser ABR loop instead ticks on a ~1 s timer
 * and exposes aggregate metrics, so this class RECONSTRUCTS the chunk cadence:
 * a chunk is treated as complete on a rising edge of the buffer level (a
 * segment landing adds ~segmentDuration seconds of media), with a wall-clock
 * fallback so the past-8 window cannot go stale through a long stall. Chunk
 * download time is derived as segmentDuration * bitrate / throughput, the same
 * derivation the other model-based baselines in this directory use.
 * This reconstruction is an approximation and is the main place where in-browser
 * behaviour can drift from the in-simulator gate numbers. It is measured, not
 * assumed: see REPORT.md.
 * ==========================================================================
 */

const S_INFO = 6;
const S_LEN = 8;

export class PensieveTrainedPolicy extends BasePolicy {

    constructor(
        modelPath = "/models/pensieve/pensieve_actor.onnx",
        sizesPath = "/models/pensieve/pensieve_chunk_sizes.json"
    ) {
        super();

        this.modelPath = modelPath;
        this.sizesPath = sizesPath;

        // Environment constants; these MUST match sim.py or the state the net
        // sees in the browser is not the state it was trained on.
        this.segmentDurationSec = 4.004;   // backend/hls EXTINF
        this.bufferNormFactor = 10.0;      // Pensieve BUFFER_NORM_FACTOR
        this.totalChunks = 30;             // chunks per evaluated session
        this.modelBitratesKbps = [200, 400, 800, 1500, 3000, 6000, 10000, 16000];
        this.maxBitrateKbps = 16000;

        this.session = null;
        this.chunkSizesBytes = null;       // [8][n] real encoded segment sizes
        this.ready = false;

        this.state = new Float32Array(S_INFO * S_LEN);
        this.chunkIndex = 0;
        this.lastQualityIndex = 0;
        this.prevBufferS = 0;
        this.lastChunkPushTimeS = 0;
        this.sawFirstTick = false;
    }

    reset() {
        this.state = new Float32Array(S_INFO * S_LEN);
        this.chunkIndex = 0;
        this.lastQualityIndex = 0;
        this.prevBufferS = 0;
        this.lastChunkPushTimeS = 0;
        this.sawFirstTick = false;
        this.lastDecision = null;
    }

    async init() {
        const ort = window.ort;
        if (!ort) {
            console.error("[pensieve_trained] ONNX Runtime missing");
            return false;
        }

        ort.env.wasm.simd = true;
        ort.env.wasm.numThreads = 1;
        ort.env.wasm.proxy = false;
        ort.env.wasm.wasmPaths =
            "https://cdn.jsdelivr.net/npm/onnxruntime-web@1.17.1/dist/";

        try {
            const sizesResponse = await fetch(this.sizesPath, { cache: "no-store" });
            const sizes = await sizesResponse.json();
            this.chunkSizesBytes = [];
            for (let q = 0; q < this.modelBitratesKbps.length; q++) {
                this.chunkSizesBytes.push(sizes[String(q)] || sizes[q]);
            }
            if (!this.chunkSizesBytes[0] || !this.chunkSizesBytes[0].length) {
                throw new Error("chunk size table empty");
            }

            this.session = await ort.InferenceSession.create(this.modelPath, {
                executionProviders: ["wasm"],
                graphOptimizationLevel: "all",
                executionMode: "sequential"
            });

            const probeDims = this.session.inputMetadata?.[0]?.dimensions;
            if (probeDims && (probeDims[1] !== S_INFO || probeDims[2] !== S_LEN)) {
                throw new Error(
                    `WRONG MODEL: expected [*, ${S_INFO}, ${S_LEN}], got ${probeDims}`
                );
            }

            // Warm up so the first real decision is not paying WASM compile cost
            // inside the ABR controller's inference deadline.
            await this.runNetwork(new Float32Array(S_INFO * S_LEN));

            this.ready = true;
            console.log(`[pensieve_trained] loaded ${this.modelPath}`);
            return true;
        } catch (err) {
            console.error("[pensieve_trained] init failed:", err);
            this.ready = false;
            return false;
        }
    }

    async runNetwork(stateFlat) {
        const ort = window.ort;
        const tensor = new ort.Tensor("float32", stateFlat, [1, S_INFO, S_LEN]);
        const feeds = {};
        feeds[this.session.inputNames[0]] = tensor;
        const out = await this.session.run(feeds);
        const key = this.session.outputNames[0];
        return out[key].data;
    }

    at(row, col) {
        return this.state[row * S_LEN + col];
    }

    set(row, col, value) {
        this.state[row * S_LEN + col] = Number.isFinite(value) ? value : 0;
    }

    /**
     * Shift every row left by one, i.e. numpy's np.roll(state, -1, axis=1).
     *
     * Rolling ALL rows, not just the past-8 history rows 2 and 3, is deliberate.
     * The trunk only reads the last slot of rows 0, 1 and 5, so the earlier slots
     * of those rows are inert today and rolling only rows 2/3 would produce
     * identical network output. But it would NOT produce an identical state
     * tensor, and the JS-vs-Python state parity check is the only thing standing
     * between this port and a silent behavioural drift. Keeping the tensors
     * bit-identical keeps that check meaningful, and keeps the port correct if
     * the architecture ever starts reading those slots.
     */
    rollHistory() {
        for (let row = 0; row < S_INFO; row++) {
            for (let c = 0; c < S_LEN - 1; c++) {
                this.state[row * S_LEN + c] = this.state[row * S_LEN + c + 1];
            }
        }
    }

    indexOfBitrate(bitrateKbps) {
        let best = 0;
        let bestDiff = Infinity;
        for (let i = 0; i < this.modelBitratesKbps.length; i++) {
            const d = Math.abs(this.modelBitratesKbps[i] - bitrateKbps);
            if (d < bestDiff) {
                bestDiff = d;
                best = i;
            }
        }
        return best;
    }

    /**
     * Rebuild the Pensieve state tensor from one completed chunk.
     * Mirrors StateBuilder.update() in sim.py exactly.
     */
    pushChunk(qualityIndex, bufferS, downloadTimeS, chunkBytes, chunksRemaining) {
        this.rollHistory();

        this.set(0, S_LEN - 1,
            this.modelBitratesKbps[qualityIndex] / this.maxBitrateKbps);

        this.set(1, S_LEN - 1, bufferS / this.bufferNormFactor);

        // kilobyte per millisecond == megabyte per second
        const denomMs = Math.max(downloadTimeS * 1000, 1e-6);
        this.set(2, S_LEN - 1, (chunkBytes / 1000) / denomMs);

        this.set(3, S_LEN - 1, downloadTimeS / this.bufferNormFactor);

        const table = this.chunkSizesBytes;
        const n = table[0].length;
        const nextIdx = this.chunkIndex % n;
        for (let q = 0; q < this.modelBitratesKbps.length && q < S_LEN; q++) {
            this.set(4, q, table[q][nextIdx] / 1000 / 1000);
        }

        this.set(5, S_LEN - 1,
            Math.min(chunksRemaining, this.totalChunks) / this.totalChunks);
    }

    async decide(metrics, bitrates) {
        if (!bitrates || !bitrates.length) {
            return 0;
        }
        const levels = [...bitrates].sort((a, b) => a - b);

        if (!this.ready) {
            // Model unavailable: report the failure rather than silently
            // substituting a heuristic, which would corrupt the baseline.
            return this.lastDecision || levels[0];
        }

        const bufferS = Math.max(0, Number(metrics.buffer_s) || 0);
        const throughputKbps = Math.max(1, Number(metrics.throughput) || 0);
        const nowS = Number(metrics.expTime) || 0;
        const currentKbps =
            Number(metrics.target_bitrate) || Number(metrics.bitrate) || levels[0];

        // ---- chunk-completion detection ----------------------------------
        // A landed segment adds ~segmentDuration seconds of media, so a rising
        // buffer edge marks a chunk boundary. The wall-clock fallback keeps the
        // past-8 window fresh when the buffer is pinned (stall or cap).
        const rising = bufferS > this.prevBufferS + 1.0;
        const stale = nowS - this.lastChunkPushTimeS >= 2 * this.segmentDurationSec;
        const firstEver = !this.sawFirstTick;

        let pushedThisTick = false;   // Ф2 cadence instrumentation
        if (!firstEver && (rising || stale)) {
            const qIndex = this.indexOfBitrate(currentKbps);
            const table = this.chunkSizesBytes;
            const chunkBytes = table[qIndex][this.chunkIndex % table[qIndex].length];
            // download time from the observed link rate, same derivation the
            // other model-based baselines use
            const downloadTimeS =
                (chunkBytes * 8) / (throughputKbps * 1000);
            this.chunkIndex += 1;
            const chunksRemaining = Math.max(
                0,
                this.totalChunks - Math.floor(nowS / this.segmentDurationSec)
            );
            this.pushChunk(qIndex, bufferS, downloadTimeS, chunkBytes, chunksRemaining);
            this.lastChunkPushTimeS = nowS;
            pushedThisTick = true;
        }

        if (firstEver) {
            this.sawFirstTick = true;
            this.lastChunkPushTimeS = nowS;
        }
        this.prevBufferS = bufferS;

        // ---- pure argmax of the learned actor -----------------------------
        let probs;
        const _clk = (typeof performance !== "undefined" && performance.now)
            ? () => performance.now() : () => Date.now();
        const _t0 = _clk();
        try {
            probs = await this.runNetwork(this.state.slice());
        } catch (err) {
            console.error("[pensieve_trained] inference failed:", err);
            return this.lastDecision || levels[0];
        }
        const _inferMs = _clk() - _t0;

        let best = 0;
        for (let i = 1; i < probs.length && i < this.modelBitratesKbps.length; i++) {
            if (probs[i] > probs[best]) {
                best = i;
            }
        }
        this.lastQualityIndex = best;

        /* Fairness/cadence instrumentation (Scopus Ф2). One concise line per ABR
           tick lets the smoke log PROVE, without trusting assumptions:
             (a) CADENCE is live — chunkIdx advances on rising/stale edges and the
                 chosen rung VARIES with buffer/throughput (not stuck at one rung,
                 not floor-locked by a broken cadence);
             (b) the DEADLINE never trips — pure ONNX inference is a few ms, far
                 under the 420 ms decide() budget this policy now gets, so it is
                 judged on its decisions, never on a bitrates[0] timeout fallback. */
        this._tickNo = (this._tickNo || 0) + 1;
        console.log(
            "[pensieve_trained] t=" + this._tickNo +
            " chunkIdx=" + this.chunkIndex +
            " pushed=" + (pushedThisTick ? 1 : 0) +
            " buf=" + bufferS.toFixed(2) + "s" +
            " tp=" + throughputKbps.toFixed(0) + "kbps" +
            " rung=" + best + "(" + this.modelBitratesKbps[best] + "kbps)" +
            " infer=" + _inferMs.toFixed(2) + "ms"
        );

        // Snap the model rung to the player's actual ladder. The ladders are
        // identical by construction (both are the 8-rung HLS ladder), so this is
        // a safety net, not a remapping.
        this.lastDecision = this.closestBitrate(this.modelBitratesKbps[best], levels);
        return this.lastDecision;
    }
}

/*
 * =====================================================================================
 * WIRING CHECKLIST FOR Ф2 (do not do this here; this file is staged, not installed)
 *   1. Copy this file to frontend/public/abr/pensieveTrainedPolicy.js
 *   2. Copy pensieve_actor.onnx + pensieve_chunk_sizes.json to
 *      frontend/public/models/pensieve/
 *   3. ml.js: import the class and add a `case "pensieve_trained":` arm.
 *   4. ml.js: the decide() timeout is 150 ms for names outside the `advancedRuntime`
 *      list and 420 ms inside it. This network is ~300k params and warmed up in
 *      init(), so 150 ms should hold, but MEASURE it before trusting it: a silent
 *      timeout falls back to bitrates[0] and would fabricate a terrible baseline.
 *   5. index.html already has a `pensieve` option; add `pensieve_trained`.
 *   6. Do NOT name it `advanced_*`: abrController.js grants names with that prefix a
 *      special no-upward-promotion path, which would change the baseline's semantics.
 *   7. Re-verify the in-browser reward against the in-simulator gate. A large gap
 *      points at the chunk-cadence reconstruction above, not at the weights.
 * =====================================================================================
 */
