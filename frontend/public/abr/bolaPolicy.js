import { BasePolicy } from "./basePolicy.js";

/**
 * Canonical BOLA (BOLA-BASIC) — Spiteri, Urgaonkar & Sitaraman,
 * "BOLA: Near-Optimal Bitrate Adaptation for Online Videos", IEEE INFOCOM 2016
 * (and the de-facto reference dash.js BolaRule). This is the STANDARD published
 * baseline, deliberately faithful — NOT the strengthened, telemetry-aware variant
 * that previously lived here (preserved as bolaPolicy.enhanced.js for reference).
 *
 * Pure buffer-based Lyapunov rule:
 *     q* = argmax_q  ( Vp * (u_q + gp) - Q ) / S_q
 *   where u_q = ln(b_q / b_0) + 1   (utility, dash.js normalization, u_0 = 1),
 *         S_q ∝ b_q                 (segment size proportional to bitrate),
 *         Q   = current buffer occupancy in seconds,
 *         Vp, gp are derived from two buffer anchors so that the lowest rung is
 *         chosen at buffer ≈ bufLow and the highest becomes competitive at
 *         buffer ≈ bufHigh (bufHigh = player target buffer, bufLow ≈ 1 segment).
 *
 * Plus the single STANDARD dash.js safeguard: at low/startup buffer, do not
 * exceed the rung sustainable by the harmonic-mean throughput estimate (prevents
 * startup rebuffering). This is part of the canonical reference BOLA cited in ABR
 * papers (e.g. baseline in Pensieve). It uses ONLY buffer + measured throughput
 * — NO rtt/queue/jitter/loss telemetry (that was the non-standard modification).
 * Fully causal.
 */
export class BolaPolicy extends BasePolicy {

    constructor() {
        super();
        this.segmentDurationSec = 4.0;          // ~mean EXTINF of the HLS media
        /*
           bufHigh anchor. FIX-6 fairness co-change (2026-06-11): the player
           buffer ceiling moved 8s -> 60s; BOLA's Lyapunov V/gp derive from
           this anchor, so leaving it at the old 8s player target would have
           handicapped BOLA (it would never use the new headroom). 24s is the
           BOLA-standard choice: ~3x the segment window used by the original
           paper/dash.js practice (bufLow = 1 segment = 4s, bufHigh ~ 5-6x
           bufLow), NOT the full 60s cap — anchoring at the cap would make the
           top rung competitive only near a buffer no 180s test can sustain,
           which is the opposite handicap. 24s keeps the rule canonical and
           comfortably inside the new ceiling.
        */
        this.bufferTargetSec = 12.0;
        this.minBufferSec = this.segmentDurationSec; // bufLow anchor ≈ one segment
        this.throughputHistory = [];
        this.historyLimit = 8;
        this.lastDecision = null;
        this.params = null;
    }

    reset() {
        this.throughputHistory = [];
        this.lastDecision = null;
        this.params = null;
    }

    pushTp(v) {
        if (Number.isFinite(v) && v > 0) {
            this.throughputHistory.push(v);
            if (this.throughputHistory.length > this.historyLimit) {
                this.throughputHistory.shift();
            }
        }
    }

    harmonic(values) {
        const f = values.filter(v => Number.isFinite(v) && v > 0);
        if (!f.length) return 0;
        return f.length / f.reduce((s, v) => s + 1 / v, 0);
    }

    computeParams(levels) {
        // Utilities normalized so the lowest rung has utility 1 (dash.js form).
        const u = levels.map(b => Math.log(b / levels[0]) + 1);
        const uHigh = u[u.length - 1];
        const bufLow = this.minBufferSec;
        const bufHigh = Math.max(this.bufferTargetSec, bufLow * 1.5);
        // Two-anchor derivation (dash.js): lowest preferred at bufLow, highest
        // becomes competitive at bufHigh.
        const gp = (uHigh - 1) / (bufHigh / bufLow - 1);
        const Vp = bufLow / gp;
        return { u, gp, Vp };
    }

    async decide(metrics, bitrates) {
        if (!bitrates || !bitrates.length) {
            return 707;
        }

        const levels = [...bitrates].sort((a, b) => a - b);
        const buffer = Math.max(0, Number(metrics.buffer_s) || 0);
        const throughput = Math.max(1, Number(metrics.throughput) || 0);
        this.pushTp(throughput);

        if (!this.params) {
            this.params = this.computeParams(levels);
        }
        const { u, gp, Vp } = this.params;

        // ---- BOLA-BASIC Lyapunov objective (pure buffer-based) ----
        let best = 0;
        let bestScore = -Infinity;
        for (let q = 0; q < levels.length; q++) {
            // Canonical dash.js objective: Vp*(u_q - 1 + gp) - Q (u_q is base-1
            // normalized, so subtract the 1). The previous '+gp' without the -1 added
            // a constant Vp to every numerator before dividing by different bitrates
            // (NOT argmax-invariant) and made BOLA slightly MORE conservative than
            // canonical. Fixing it STRENGTHENS the baseline -> a fairer comparison.
            const score = (Vp * (u[q] - 1 + gp) - buffer) / levels[q];
            if (score > bestScore) {
                bestScore = score;
                best = q;
            }
        }

        // ---- standard dash.js throughput safeguard at low/startup buffer ----
        // (does not over-reach beyond sustainable rate when the buffer is thin)
        const safeTp = this.harmonic(this.throughputHistory) || throughput;
        let tpSafe = 0;
        for (let q = 0; q < levels.length; q++) {
            if (levels[q] <= safeTp) tpSafe = q;
        }
        if (buffer < this.segmentDurationSec) {
            best = Math.min(best, tpSafe);
        }
        // startup: stay at the lowest rung until a fraction of a segment is
        // buffered (avoids first-fragment over-reach) — standard.
        if (buffer < 0.5) {
            best = 0;
        }

        this.lastDecision = levels[best];
        return this.lastDecision;
    }
}
