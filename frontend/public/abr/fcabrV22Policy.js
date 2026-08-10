// FC-ABR v2.2 browser runtime: the deployed learned certificate, ported faithfully.
//
// This is the browser counterpart of abr_v2/src/abr/policy/neural.py + policy/safety.py. Every
// constant it needs (feature order, scales, clip, ladder, horizon, delta, max_up, veto) is read from
// the serve contract emitted next to the ONNX graph, and the feature vector is built by
// featuresGenerated.js, which is CODE-GENERATED from the Python feature schema and differential-tested
// against it (abr_v2/tests/unit/test_codegen_js.py). Nothing here is a hand-kept duplicate constant.
//
// Decision (Algorithm 1 of the paper):
//   1. build the 10 x 32 causal telemetry window and normalize it;
//   2. run the LSTM -> actor logits, stall risk, predictor (multi-quantile throughput head);
//   3. LCB: the head's quantile corrected online by the standard split-conformal residual quantile,
//      falling back to the classical bound until enough residuals accumulate;
//   4. certified-safe set by the phase-aware buffer-reachability recursion;
//   5. argmax of the actor logits inside that set, stall veto, smoothness up-cap (exempt at startup);
//   6. any error -> the top certified-safe rung (always a legal, certified move).

import { BasePolicy } from "./basePolicy.js";
import { normalizedFeatures, N_FEATURES } from "./featuresGenerated.js";

const MODEL_URL = "/models/fcabr_v22.onnx";
const CONTRACT_URL = "/models/fcabr_v22_contract.json";

const QLCB_SCALE = 10000.0;   // matches _QLCB_SCALE in neural.py
const MIN_CALIB = 3;          // residuals required before the learned bound is trusted
const RESID_WINDOW = 50;
// 9-dim predictor: dims 4/5/6 are the tau = 0.1/0.2/0.3 lower quantiles (legacy 7-dim -> dim 4)
const TAU_DIMS_9 = [[0.10, 4], [0.20, 5], [0.30, 6]];

function quantileDim(predictorDims, delta) {
    if (predictorDims >= 9) {
        let best = TAU_DIMS_9[0];
        for (const td of TAU_DIMS_9) {
            if (Math.abs(td[0] - delta) < Math.abs(best[0] - delta)) best = td;
        }
        return best[1];
    }
    if (predictorDims === 7) return 4;
    return null;
}

/** Certified worst-case accumulated stall (s) of holding `rung` over the horizon. */
export function certifiedStallS(bufferS, rung, lcbKbps, rttMs, ladder, horizon, playing) {
    const EPS = 1e-9;
    if (lcbKbps <= EPS) return rung === 0 ? 0.0 : Infinity;
    const seg = ladder.segment_duration_s;
    const size = ladder.bitrates_kbps[rung] * seg;      // kbit (CBR upper bound for VBR)
    const dl = size / lcbKbps + rttMs / 1000.0;
    let b = Number(bufferS);
    let nowPlaying = Boolean(playing);
    let stall = 0.0;
    for (let i = 0; i < horizon; i += 1) {
        if (!nowPlaying) {
            b = Math.min(ladder.buffer_cap_s, b + seg);   // startup fill: no drain, no stall
            if (b >= ladder.startup_buffer_s) nowPlaying = true;
            continue;
        }
        if (dl > b) { stall += dl - b; b = 0.0; } else { b -= dl; }
        b = Math.min(ladder.buffer_cap_s, b + seg);
    }
    return stall;
}

/** Sorted rung indices whose certified worst-case stall is within tau. Rung 0 is always legal. */
export function certifiedSafeSet(bufferS, lcbKbps, rttMs, ladder, safety, playing) {
    const EPS = 1e-9;
    const safe = [0];
    for (let r = 1; r < ladder.bitrates_kbps.length; r += 1) {
        const stall = certifiedStallS(bufferS, r, lcbKbps, rttMs, ladder, safety.horizon, playing);
        if (stall <= safety.tau_s + EPS) safe.push(r);
    }
    return safe;
}

export class FcabrV22Policy extends BasePolicy {

    constructor () {
        super();
        this.session = null;
        this.contract = null;
        this.window = [];
        this.qResid = [];
        this.lastQ = null;
        this.lastRung = 0;
        this.qdim = null;
        this.lastSafe = [0];
    }

    reset() {
        // per-session state only; the loaded graph and contract are static
        this.window = [];
        this.qResid = [];
        this.lastQ = null;
        this.lastRung = 0;
        this.lastSafe = [0];
    }

    async init() {
        const res = await fetch(CONTRACT_URL);
        this.contract = await res.json();
        if (this.contract.features.n_features !== N_FEATURES) {
            throw new Error(`contract/features mismatch: ${this.contract.features.n_features} vs ${N_FEATURES}`);
        }
        this.qdim = quantileDim(this.contract.model.predictor_dims, this.contract.safety.delta);
        // eslint-disable-next-line no-undef
        this.session = await ort.InferenceSession.create(MODEL_URL, {
            executionProviders: ["wasm"],
            graphOptimizationLevel: "all"
        });
        console.log(`✅ FC-ABR v2.2 ready (delta=${this.contract.safety.delta}, ` +
                    `H=${this.contract.safety.horizon}, max_up=${this.contract.safety.max_up}, ` +
                    `veto=${this.contract.safety.stall_veto_threshold}, qdim=${this.qdim})`);
        return true;
    }

    /** Classical bound with the manifest-prior fallback (parity with neural.py::_classical_lcb). */
    classicalLcb(telemetry) {
        const delta = this.contract.safety.delta;
        const lcb = Number(telemetry.lcb_kbps || 0);
        if (lcb > 0) return lcb;
        const tp = Number(telemetry.throughput_kbps || 0);
        return tp > 0 ? tp * (1.0 - delta) : 0.0;
    }

    /** Online split-conformal correction of the learned quantile (parity with neural.py::_learned_lcb). */
    learnedLcb(qRawKbps, measuredKbps) {
        const delta = this.contract.safety.delta;
        if (this.lastQ !== null && measuredKbps > 0) {
            this.qResid.push(this.lastQ - measuredKbps);
            if (this.qResid.length > RESID_WINDOW) this.qResid.shift();
        }
        this.lastQ = qRawKbps;
        if (this.qResid.length < MIN_CALIB) return null;
        const resid = [...this.qResid].sort((a, b) => a - b);
        const k = Math.min(resid.length - 1,
                           Math.ceil((1.0 - delta) * resid.length) - 1);
        return Math.max(0.0, qRawKbps - resid[k]);   // raw quantile: may raise the bound
    }

    pushTick(t) {
        this.window.push(t);
        const w = this.contract ? this.contract.features.window : 10;
        while (this.window.length > w) this.window.shift();
    }

    argmaxInSet(logits, safe) {
        let best = safe[0];
        let bestVal = -Infinity;
        for (const r of safe) {
            if (logits[r] > bestVal) { bestVal = logits[r]; best = r; }
        }
        return best;
    }

    stallVeto(chosen, stallRisk, safe) {
        const thr = this.contract.safety.stall_veto_threshold;
        let r = chosen;
        while (r > safe[0] && stallRisk[r] > thr) {
            const lower = safe.filter((s) => s < r);
            if (!lower.length) break;
            r = lower[lower.length - 1];
        }
        return r;
    }

    smoothCap(chosen, lastRung, safe, playing) {
        if (!playing) return chosen;            // exempt during the startup fill (telescoping argument)
        const maxUp = this.contract.safety.max_up;
        if (chosen > lastRung + maxUp) {
            const capped = lastRung + maxUp;
            const allowed = safe.filter((s) => s <= capped);
            return allowed.length ? allowed[allowed.length - 1] : safe[0];
        }
        return chosen;
    }

    /**
     * One decision. `tick` is the raw telemetry record (the RawTick fields of the Python schema);
     * `state` carries buffer_s, rtt_ms, throughput_kbps, lcb_kbps, playing.
     * Returns the ladder INDEX to fetch next.
     */
    async decideIndex(tick, state) {
        const ladder = this.contract.ladder;
        const safety = this.contract.safety;
        const classicalSet = certifiedSafeSet(state.buffer_s, this.classicalLcb(state), state.rtt_ms,
                                              ladder, safety, state.playing);
        const topSafe = classicalSet[classicalSet.length - 1];
        this.lastSafe = classicalSet;
        try {
            this.pushTick(tick);
            if (!this.session || this.window.length < this.contract.features.window) {
                return this.smoothCap(topSafe, this.lastRung, classicalSet, state.playing);
            }
            const feats = normalizedFeatures(this.window, this.contract.features.clip_sigma);
            const W = this.contract.features.window;
            // the model consumes the WINDOW of feature vectors: rebuild per-step rows causally
            const rows = [];
            for (let i = 0; i < W; i += 1) {
                rows.push(normalizedFeatures(this.window.slice(0, i + 1), this.contract.features.clip_sigma));
            }
            const flat = Float32Array.from(rows.flat());
            // eslint-disable-next-line no-undef
            const input = new ort.Tensor("float32", flat, [1, W, N_FEATURES]);
            const out = await this.session.run({ features: input });
            const logits = Array.from(out.actor_logits.data);
            const stallRisk = Array.from(out.stall_risk.data);
            const predictor = Array.from(out.predictor.data);

            let safe = classicalSet;
            if (this.qdim !== null) {
                const qRaw = predictor[this.qdim] * QLCB_SCALE;
                const learned = this.learnedLcb(qRaw, Number(state.throughput_kbps || 0));
                if (learned !== null) {
                    safe = certifiedSafeSet(state.buffer_s, learned, state.rtt_ms, ladder, safety,
                                            state.playing);
                }
            }
            this.lastSafe = safe;
            let chosen = this.argmaxInSet(logits, safe);
            chosen = this.stallVeto(chosen, stallRisk, safe);
            chosen = this.smoothCap(chosen, this.lastRung, safe, state.playing);
            this.lastRung = chosen;
            void feats;
            return chosen;
        } catch (err) {
            console.warn("FC-ABR v2.2 inference failed, falling back to top certified rung:", err);
            this.lastSafe = classicalSet;
            this.lastRung = topSafe;
            return topSafe;
        }
    }
}
