// Cross-check the JS FC-ABR numeric core against the frozen Python sim vectors.
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";
const __dirname = dirname(fileURLToPath(import.meta.url));

const { __fcabrTest } = await import(
    join(__dirname, "stack/frontend/public/abr/fcabrPolicy.js")
);
const { buildFeatures, predictMbps, PrecursorLCB, certifiedSafeSetRtt, BUNDLE } = __fcabrTest;

const data = JSON.parse(readFileSync(join(__dirname, "xcheck_cases.json"), "utf8"));

// sanity: the JS default-delta CQR offset must equal the Python one
const jsQ = BUNDLE.cqr_offsets_mbps["0.20"];
console.log(`JS delta=0.20 offset ${jsQ.toFixed(6)}  vs Python ${data.cqr_offset.toFixed(6)}  d=${Math.abs(jsQ - data.cqr_offset).toExponential(2)}`);

let maxBwRel = 0, maxRttAbs = 0, safeMismatch = 0, topMismatch = 0, n = 0;
for (const c of data.cases) {
    // rebuild the online LCB from the history (JS)
    const lcb = new PrecursorLCB(jsQ);
    for (const t of c.hist) lcb.observe(t);
    const bw = lcb.lcb();          // bits/s | null
    const rttUb = lcb.rttUbS();

    // bw compare
    if (c.bw_lcb_bps === null) {
        if (bw !== null) { console.log("COLD-START MISMATCH: py null, js", bw); safeMismatch++; }
    } else {
        const rel = Math.abs(bw - c.bw_lcb_bps) / Math.max(1, Math.abs(c.bw_lcb_bps));
        maxBwRel = Math.max(maxBwRel, rel);
    }
    maxRttAbs = Math.max(maxRttAbs, Math.abs(rttUb - c.rtt_ub_s));

    // certificate compare (rebuild horizon sizes exactly like the policy does)
    const H = c.H;
    const sizesH = [];
    for (let r = 0; r < BUNDLE.size_bits.length; r++) {
        const row = [];
        for (let nn = 0; nn < H; nn++) row.push(BUNDLE.size_bits[r][(c.start_idx + nn) % BUNDLE.n_chunks]);
        sizesH.push(row);
    }
    const safe = certifiedSafeSetRtt(c.b0, bw, rttUb, sizesH, H);
    for (let r = 0; r < safe.length; r++) if (!!safe[r] !== !!c.safe[r]) safeMismatch++;
    let top = 0; for (let r = safe.length - 1; r >= 0; r--) if (safe[r]) { top = r; break; }
    if (top !== c.top) topMismatch++;
    n++;
}
console.log(`cases=${n}  max bw rel-err=${maxBwRel.toExponential(2)}  max rtt_ub abs-err=${maxRttAbs.toExponential(2)}s`);
console.log(`safe-set element mismatches=${safeMismatch}  top-rung mismatches=${topMismatch}`);
const ok = maxBwRel < 1e-5 && maxRttAbs < 1e-9 && safeMismatch === 0 && topMismatch === 0;
console.log(ok ? "XCHECK PASS: JS core == frozen Python sim" : "XCHECK FAIL");
process.exit(ok ? 0 : 1);
