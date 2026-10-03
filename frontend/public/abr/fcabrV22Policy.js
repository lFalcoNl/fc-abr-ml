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
// Smallest residual count at which a (1 - delta) split-conformal quantile exists:
// ceil((n+1)(1-delta)) <= n  <=>  n >= (1-delta)/delta. A fixed 3 was below this at
// delta = 0.2 and produced a bound with no finite-sample meaning. Mirrors
// abr_v2/src/abr/policy/conformal.py::min_calibration.
function minCalibration(delta) { return Math.ceil((1.0 - delta) / delta); }

// The level the conformal bounds are actually calibrated at. The safety lemma's
// premise spans all `horizon` segments, so spending the whole budget on one step
// leaves the H-step premise failing far more often than delta; when the checkpoint
// was selected with a horizon budget the Python side calibrates at delta / horizon
// and the player must do the same, or the two substrates run different certificates.
// Read from the contract (authoritative), with the arithmetic repeated as the
// fallback for a contract written before the field existed.
function stepDelta(safety) {
    if (typeof safety.step_delta === 'number' && safety.step_delta > 0) return safety.step_delta;
    const h = safety.horizon || 1;
    return safety.horizon_budget && h > 1 ? safety.delta / h : safety.delta;
}
// Fallback only. The deployed value comes from the serve contract, because it is
// selected on validation per checkpoint; a hardcoded constant here would silently
// override that selection.
const RESID_WINDOW_FALLBACK = 50;
// 9-dim predictor: dims 4/5/6 are the tau = 0.1/0.2/0.3 lower quantiles (legacy 7-dim -> dim 4)
const TAU_DIMS_9 = [[0.10, 4], [0.20, 5], [0.30, 6]];


// The classical conformal bound, ported line for line from abr_v2/src/abr/policy/lcb.py.
// The player has no such bound of its own, so before bound_mode "own" the browser ran the
// certificate on a flat 0.8 x last-throughput discount for the whole session while the
// simulator ran it on this, which made the two substrates different controllers.
class ConformalLcb {
    constructor(delta, tpWindow = 10, calibWindow = 50) {
        this.delta = delta;
        this.tpWindow = tpWindow;
        this.calibWindow = calibWindow;
        this.minCalib = minCalibration(delta);
        this.reset();
    }
    reset() { this.tp = []; this.resid = []; this.lastPred = null; }
    point() {
        const v = this.tp.filter((x) => x > 0);
        if (!v.length) return 0.0;
        let s = 0.0;
        for (const x of v) s += 1.0 / x;
        return v.length / s;
    }
    update(measured) {
        if (this.lastPred !== null) {
            this.resid.push(this.lastPred - measured);
            while (this.resid.length > this.calibWindow) this.resid.shift();
        }
        this.tp.push(Math.max(0.0, measured));
        while (this.tp.length > this.tpWindow) this.tp.shift();
        this.lastPred = this.point();
    }
    lcb() {
        const point = this.point();
        let margin = null;
        const n = this.resid.length;
        if (n >= this.minCalib) {
            const k1 = Math.ceil((n + 1) * (1.0 - this.delta));
            if (k1 <= n) margin = [...this.resid].sort((a, b) => a - b)[k1 - 1];
        }
        if (margin === null) {
            const fallback = n ? Math.max(...this.resid) : point * this.delta;
            return Math.max(0.0, point - Math.max(fallback, point * this.delta));
        }
        return Math.max(0.0, point - margin);
    }
}

function boundMode(safety) { return safety.bound_mode || "sim"; }
function boundDelta(safety) {
    if (typeof safety.bound_delta === "number" && safety.bound_delta > 0) return safety.bound_delta;
    return boundMode(safety) === "union" ? stepDelta(safety) / 2 : stepDelta(safety);
}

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

    /**
     * @param {{certificateOnly?: boolean}} [opts] certificateOnly withholds the graph, which
     * reproduces the paper's certificate-only ablation: abr/cli.py builds it as
     * NeuralPolicy(None, ...), and with no session this class returns the smoothness-capped
     * top certified-safe rung, which is what that ablation is.
     */
    constructor (opts = {}) {
        super();
        this.certificateOnly = Boolean(opts.certificateOnly);
        this.session = null;
        this.contract = null;
        this.window = [];
        this.rows = [];
        this.qResid = [];
        this.lastQ = null;
        this.lastRung = 0;
        this.qdim = null;
        this.lastSafe = [0];
        this.segmentsFetched = 0;
        this.own = null;
        this.nDecisions = 0;
        this.lastSegDone = null;
        this.lastWant = undefined;
    }

    reset() {
        // per-session state only; the loaded graph and contract are static
        this.window = [];
        this.rows = [];
        this.qResid = [];
        this.lastQ = null;
        this.lastRung = 0;
        this.lastSafe = [0];
        this.segmentsFetched = 0;
        if (this.own) this.own.reset();
        this.nDecisions = 0;
        this.lastSegDone = null;
        this.lastWant = undefined;
    }

    async init() {
        const res = await fetch(CONTRACT_URL);
        this.contract = await res.json();
        if (this.contract.features.n_features !== N_FEATURES) {
            throw new Error(`contract/features mismatch: ${this.contract.features.n_features} vs ${N_FEATURES}`);
        }
        this.qdim = quantileDim(this.contract.model.predictor_dims, boundDelta(this.contract.safety));
        this.own = new ConformalLcb(boundDelta(this.contract.safety),
            this.contract.safety.classical_lcb?.tp_window ?? 10,
            this.contract.safety.classical_lcb?.calib_window ?? 50);
        if (this.certificateOnly) {
            console.log("✅ FC-ABR certificate-only (ablation) ready: no graph loaded");
            return;
        }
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
        const delta = boundDelta(this.contract.safety);
        if (boundMode(this.contract.safety) !== "sim") {
            const v = this.own ? this.own.lcb() : 0.0;
            if (v > 0) return v;
            const tp0 = Number(telemetry.throughput_kbps || 0);
            return tp0 > 0 ? tp0 * (1.0 - delta) : 0.0;
        }
        const lcb = Number(telemetry.lcb_kbps || 0);
        if (lcb > 0) return lcb;
        const tp = Number(telemetry.throughput_kbps || 0);
        return tp > 0 ? tp * (1.0 - delta) : 0.0;
    }

    /** Online split-conformal correction of the learned quantile (parity with neural.py::_learned_lcb). */
    learnedLcb(qRawKbps, measuredKbps) {
        const delta = boundDelta(this.contract.safety);
        if (this.lastQ !== null && measuredKbps > 0) {
            this.qResid.push(this.lastQ - measuredKbps);
            const cap = this.contract?.safety?.resid_window ?? RESID_WINDOW_FALLBACK;
            while (this.qResid.length > cap) this.qResid.shift();
        }
        this.lastQ = qRawKbps;
        const n = this.qResid.length;
        if (n < minCalibration(delta)) return null;
        // 1-based order statistic ceil((n+1)(1-delta)); null when it does not exist.
        const k1 = Math.ceil((n + 1) * (1.0 - delta));
        if (k1 > n) return null;
        const resid = [...this.qResid].sort((a, b) => a - b);
        return Math.max(0.0, qRawKbps - resid[k1 - 1]);   // raw quantile: may raise the bound
    }

    /**
     * Mirrors abr_v2/src/abr/features/pipeline.py::FeatureExtractor exactly. Each row is
     * computed ONCE, when its tick arrives, from the trailing raw window at that moment, and
     * the last `window` rows form the sequence. The player used to rebuild every row on each
     * decision from prefixes of the CURRENT window only, so after the first `window`
     * segments every row but the newest was computed from a truncated history the model
     * never saw in training.
     */
    pushTick(t) {
        const w = this.contract ? this.contract.features.window : 10;
        this.window.push(t);
        while (this.window.length > w) this.window.shift();
        this.rows.push(normalizedFeatures(this.window, this.contract.features.clip_sigma));
        while (this.rows.length > w) this.rows.shift();
    }

    /** The (window x n_features) input: left-padded with the earliest row; zeros when empty. */
    windowTensor() {
        const w = this.contract.features.window;
        if (!this.rows.length) return new Array(w).fill(null).map(() => new Array(N_FEATURES).fill(0));
        const pad = new Array(w - this.rows.length).fill(this.rows[0]);
        return pad.concat(this.rows);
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
     * Size in kbit of the segment the player will fetch NEXT at `rung`, and how much
     * heavier it is than the nominal bitrate * duration.
     *
     * Mirrors next_segment_size in abr_v2/src/abr/eval/simulator.py, including the wrap
     * over the finite manifest, so the two substrates agree on what a segment weighs.
     * Under VBR this is not derivable from the bitrate, and these are two of the 34
     * trained inputs: without the manifest the player fed the model zeros for both.
     */
    nextSegmentSize(rung) {
        const ladder = this.contract.ladder;
        const nominal = ladder.bitrates_kbps[rung] * ladder.segment_duration_s;
        const sizes = ladder.real_sizes_kbit;
        if (!Array.isArray(sizes) || !sizes[rung] || !sizes[rung].length) {
            return [nominal, 1.0];
        }
        const row = sizes[rung];
        const size = row[this.segmentsFetched % row.length];
        return [size, nominal > 0 ? size / nominal : 1.0];
    }

    /**
     * One decision. `tick` is the raw telemetry record (the RawTick fields of the Python schema);
     * `state` carries buffer_s, rtt_ms, throughput_kbps, lcb_kbps, playing.
     * Returns the ladder INDEX to fetch next.
     */
    async decideIndex(tick, state) {
        const ladder = this.contract.ladder;
        const safety = this.contract.safety;
        const firstDecision = this.nDecisions === 0;
        // every decision after the first carries one new measured segment throughput
        if (this.own && this.nDecisions > 0 && Number(state.throughput_kbps || 0) > 0) {
            this.own.update(Number(state.throughput_kbps));
        }
        this.nDecisions += 1;
        const classicalSet = certifiedSafeSet(state.buffer_s, this.classicalLcb(state), state.rtt_ms,
                                              ladder, safety, state.playing);
        const topSafe = classicalSet[classicalSet.length - 1];
        this.lastSafe = classicalSet;
        try {
            // The first decision precedes any download, so there is nothing to ingest: the
            // simulator decides on an empty window there. Pushing a tick built from the initial
            // telemetry planted an observation that never happened and kept it for `window`
            // segments. From the second decision on, the tick is the segment just downloaded.
            if (!firstDecision) this.pushTick(tick);
            const coldOk = Boolean(this.contract.safety.cold_start_model);
            if (!this.session || (!this.rows.length && !coldOk)) {
                return this.smoothCap(topSafe, this.lastRung, classicalSet, state.playing);
            }
            const W = this.contract.features.window;
            const rows = this.windowTensor();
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
                    const useLcb = boundMode(safety) === "union" ? Math.max(this.classicalLcb(state), learned) : learned;
                    safe = certifiedSafeSet(state.buffer_s, useLcb, state.rtt_ms, ladder, safety,
                                            state.playing);
                }
            }
            this.lastSafe = safe;
            let chosen = this.argmaxInSet(logits, safe);
            chosen = this.stallVeto(chosen, stallRisk, safe);
            chosen = this.smoothCap(chosen, this.lastRung, safe, state.playing);
            this.lastRung = chosen;
            return chosen;
        } catch (err) {
            console.warn("FC-ABR v2.2 inference failed, falling back to top certified rung:", err);
            this.lastSafe = classicalSet;
            this.lastRung = topSafe;
            return topSafe;
        }
    }

    /**
     * Player-facing interface: PolicyManager calls decide(metrics, bitrates) and expects kbps.
     * Maps the browser telemetry record onto the RawTick fields of the trained feature schema
     * (abr_v2/src/abr/features/schema.py) and returns a rendition the player actually offers.
     */
    async decide(metrics, bitrates) {
        if (!this.contract || !bitrates || !bitrates.length) {
            return bitrates && bitrates.length ? bitrates[0] : 0;
        }
        const num = (v, d = 0) => (Number.isFinite(Number(v)) ? Number(v) : d);
        const snap = (want) => {
            let best = bitrates[0];
            for (const b of bitrates) if (Math.abs(b - want) < Math.abs(best - want)) best = b;
            return best;
        };
        // ONE decision per downloaded segment. The ABR loop polls every second, about four
        // times per segment, but this controller was trained on one observation per segment:
        // its feature window is ten SEGMENTS, its bounds ingest one measured goodput per
        // segment, and its size inputs index the manifest by segment. Re-running it on every
        // poll fed it a ten-second window of repeated throughputs, made each bound ingest the
        // same measurement four times and ran the size index four times too fast. Between
        // segments it now repeats its last decision and updates nothing.
        const segDone = Number(metrics.segments_buffered);
        if (Number.isFinite(segDone) && this.lastSegDone !== undefined && this.lastSegDone !== null
            && segDone === this.lastSegDone && this.lastWant !== undefined) {
            return snap(this.lastWant);
        }
        this.lastSegDone = Number.isFinite(segDone) ? segDone : null;
        if (Number.isFinite(segDone)) this.segmentsFetched = segDone;
        // the goodput of the segment just downloaded, which is what the simulator measures
        const tp = num(metrics.segment_throughput_kbps) > 0
            ? num(metrics.segment_throughput_kbps) : num(metrics.throughput);
        const buffer = num(metrics.buffer_s);
        const rtt = num(metrics.rtt_ms);
        const lastBitrate = num(metrics.target_bitrate, num(metrics.bitrate));
        const seg = this.contract.ladder.segment_duration_s;
        // the player exposes no download-time field; use the same derivation as the
        // first-generation controller so the feature keeps its trained meaning
        const downloadTime = (seg * lastBitrate) / Math.max(tp, 120.0) + rtt / 1000.0;

        // the rung just used indexes the manifest row; the counter is the index of the
        // segment about to be fetched, matching the post-step segment_index Python uses
        const lastIdx = this.contract.ladder.bitrates_kbps
            .reduce((bi, b, i) => (Math.abs(b - lastBitrate) < Math.abs(
                this.contract.ladder.bitrates_kbps[bi] - lastBitrate) ? i : bi), 0);
        const [nextSizeKbit, nextSizeRatio] = this.nextSegmentSize(lastIdx);

        const tick = {
            next_size_kbit: nextSizeKbit,
            next_size_ratio: nextSizeRatio,
            throughput_kbps: tp,
            buffer_s: buffer,
            rtt_ms: rtt,
            queue_delay_ms: num(metrics.queue_delay_ms, num(metrics.queue_delay)),
            jitter_ms: num(metrics.jitter_ms, num(metrics.jitter)),
            packet_loss: num(metrics.packet_loss),
            cross_traffic: num(metrics.cross_traffic),
            bitrate_kbps: lastBitrate,
            download_time_s: downloadTime,
            stall_events: num(metrics.total_stall_events),
            stall_duration_s: num(metrics.total_stall_duration_s),
            switch_count: num(metrics.switch_count),
            time_since_switch_s: num(metrics.time_since_last_switch_s),
            time_since_stall_s: num(metrics.time_since_last_stall_s)
        };
        const state = {
            buffer_s: buffer,
            rtt_ms: rtt,
            throughput_kbps: tp,
            // the player carries no classical conformal bound; the policy falls back to the
            // manifest-prior form (throughput * (1 - delta)) exactly as neural.py does
            lcb_kbps: 0,
            playing: Boolean(metrics.startup_completed)
        };

        const idx = await this.decideIndex(tick, state);
        if (!Number.isFinite(segDone)) this.segmentsFetched += 1;   // no counter: legacy cadence
        const ladder = this.contract.ladder.bitrates_kbps;
        const want = ladder[Math.max(0, Math.min(ladder.length - 1, idx))];
        this.lastWant = want;
        // the player's advertised ladder is authoritative: snap to the nearest offered rendition
        return snap(want);
    }
}
