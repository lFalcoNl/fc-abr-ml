// abr/learnedBaselinePolicy.js
//
// The TRAINED Pensieve and Comyco baselines, running their exported networks in the
// real player.
//
// Why this file exists. pensievePolicy.js is a weights-free re-implementation of
// Pensieve's published decision rule. It is a reasonable thing to have, but it is NOT
// the network the trace-level evaluation reports, and running it under the name
// Pensieve would put a different controller in the table. The browser campaign
// therefore had no learned baseline at all and stopped two short of the roster.
//
// Both baselines share one architecture: abr/cli.py loads pensieve.pt and comyco.pt
// through the same loader into the same PensievePolicy, so one class serves both and
// the only difference is which graph it loads.
//
// The observation builder below mirrors PensieveObs in
// abr_v2/src/abr/policy/pensieve.py field for field. Every scale is read from the
// exported contract rather than written here, so the player cannot drift from the
// Python definition. Note that these networks were trained on NOMINAL chunk sizes
// (bitrate times duration), not the real VBR manifest the certificate uses: feeding
// them real sizes would be feeding them inputs they never saw.

import { BasePolicy } from "./basePolicy.js";

const CONTRACT_URL = "/models/learned_baselines_contract.json";

export class LearnedBaselinePolicy extends BasePolicy {

    /** @param {string} slug "pensieve" or "comyco" */
    constructor (slug) {
        super();
        this.slug = slug;
        this.session = null;
        this.contract = null;
        this.tp = [];
        this.dl = [];
        this.chunk = 0;
        this.pendingRung = null;
        this.lastRungIdx = 0;
        this.lastSegDone = null;
        this.lastWant = null;
    }

    reset() {
        super.reset();
        this.tp = [];
        this.dl = [];
        this.chunk = 0;
        this.pendingRung = null;
        this.lastRungIdx = 0;
        this.lastSegDone = null;
        this.lastWant = null;
    }

    async init() {
        const r = await fetch(CONTRACT_URL);
        if (!r.ok) throw new Error(`${this.slug}: contract not served at ${CONTRACT_URL}`);
        this.contract = await r.json();
        const names = (this.contract.parity || []).map((p) => p.onnx.replace(".onnx", ""));
        if (names.length && !names.includes(this.slug)) {
            throw new Error(`${this.slug}: no exported graph for it (have ${names.join(",")})`);
        }
        // eslint-disable-next-line no-undef
        this.session = await ort.InferenceSession.create(`/models/${this.slug}_trained.onnx`, {
            executionProviders: ["wasm"], graphOptimizationLevel: "all"
        });
        console.log(`✅ ${this.slug} (trained) ready, K=${this.contract.k_hist}`);
    }

    /** Mirrors PensieveObs.update_after_download: the finished download joins the history. */
    recordDownload(rungIdx, measuredKbps) {
        const lad = this.contract.ladder;
        const sizeKbit = lad.bitrates_kbps[rungIdx] * lad.segment_duration_s;
        this.tp.push(measuredKbps);
        this.dl.push(sizeKbit / Math.max(1e-6, measuredKbps));
        const k = this.contract.k_hist;
        if (this.tp.length > k) this.tp.shift();
        if (this.dl.length > k) this.dl.shift();
        this.chunk += 1;
    }

    /** Mirrors PensieveObs.tensors: left-zero-padded histories and the three scalars. */
    buildInputs(bufferS) {
        const k = this.contract.k_hist;
        const s = this.contract.scales;
        const lad = this.contract.ladder;
        const padded = (xs, scale) => {
            const out = new Array(k - xs.length).fill(0.0).concat(xs.map((x) => x / scale));
            return Float32Array.from(out);
        };
        const sizes = Float32Array.from(lad.bitrates_kbps.map(
            (b) => (b * lad.segment_duration_s) / s.size_kbit));
        const remaining = Math.max(0.0, 1.0 - this.chunk / s.nominal_chunks);
        const scalars = Float32Array.from([
            bufferS / s.buffer_s,
            remaining,
            lad.bitrates_kbps[this.lastRungIdx] / s.tp_kbps
        ]);
        return {
            tp: padded(this.tp, s.tp_kbps),
            dl: padded(this.dl, s.download_s),
            sizes,
            scalars,
            nRungs: lad.bitrates_kbps.length
        };
    }

    async decide(metrics, bitrates) {
        if (!this.contract || !bitrates || !bitrates.length) {
            return bitrates && bitrates.length ? bitrates[0] : 0;
        }
        const num = (v, d = 0) => (Number.isFinite(Number(v)) ? Number(v) : d);
        const snapTo = (want) => {
            let best = bitrates[0];
            for (const b of bitrates) if (Math.abs(b - want) < Math.abs(best - want)) best = b;
            return best;
        };
        // ONE decision per downloaded segment, as the network was trained: its histories are
        // the last k_hist SEGMENTS and its chunk counter counts segments. The ABR loop polls
        // every second, so without this the history filled with the same throughput repeated
        // and covered seconds instead of segments. This corrects the baseline in the same way
        // and for the same reason as the proposed controller.
        const segDone = Number(metrics.segments_buffered);
        if (Number.isFinite(segDone) && this.lastSegDone !== null && segDone === this.lastSegDone
            && this.lastWant !== null) {
            return snapTo(this.lastWant);
        }
        this.lastSegDone = Number.isFinite(segDone) ? segDone : null;
        const tpNow = num(metrics.segment_throughput_kbps) > 0
            ? num(metrics.segment_throughput_kbps) : num(metrics.throughput);
        const buffer = Math.max(0, num(metrics.buffer_s));

        // fold in the outcome of the previous decision, exactly where Python does it
        if (this.pendingRung !== null && tpNow > 0) {
            this.recordDownload(this.pendingRung, tpNow);
        }

        let rung = this.lastRungIdx;
        try {
            const inp = this.buildInputs(buffer);
            // eslint-disable-next-line no-undef
            const T = (a, n) => new ort.Tensor("float32", a, [1, n]);
            const out = await this.session.run({
                tp: T(inp.tp, this.contract.k_hist),
                dl: T(inp.dl, this.contract.k_hist),
                sizes: T(inp.sizes, inp.nRungs),
                scalars: T(inp.scalars, 3)
            });
            const logits = Array.from(out.actor_logits.data);
            // argmax over the full ladder, with no safety layer, as published
            rung = logits.reduce((bi, v, i) => (v > logits[bi] ? i : bi), 0);
        } catch (e) {
            console.log(`${this.slug} inference failed, holding last rung: ${e}`);
        }

        this.pendingRung = rung;
        this.lastRungIdx = rung;
        const lad = this.contract.ladder.bitrates_kbps;
        const want = lad[this.clampIndex(rung, lad)];
        this.lastWant = want;
        // the player's advertised ladder is authoritative: snap to the nearest offered rendition
        let best = bitrates[0];
        for (const b of bitrates) {
            if (Math.abs(b - want) < Math.abs(best - want)) best = b;
        }
        return best;
    }
}
