// Rebuilds Pensieve inputs with the browser's LearnedBaselinePolicy and compares with Python.
import fs from "node:fs";
import { LearnedBaselinePolicy } from "../frontend/public/abr/learnedBaselinePolicy.js";
const [, , casesPath, contractPath, outPath] = process.argv;
const cases = JSON.parse(fs.readFileSync(casesPath, "utf8"));
const contract = JSON.parse(fs.readFileSync(contractPath, "utf8"));
let worst = 0, n = 0, bad = 0; const ex = [];
for (const seq of cases) {
    const p = new LearnedBaselinePolicy("pensieve_v12"); p.contract = contract; p.reset();
    for (const st of seq.steps) {
        if (st.pending !== null && st.fold_tp !== null) p.recordDownload(st.pending, st.fold_tp);
        p.lastRungIdx = st.last_rung;
        const inp = p.buildInputs(st.buffer_s);
        let d = 0;
        for (const k of ["tp", "dl", "sizes", "scalars"]) {
            const a = Array.from(inp[k]); const b = st[k];
            if (a.length !== b.length) d = Infinity;
            else for (let i = 0; i < a.length; i += 1) d = Math.max(d, Math.abs(a[i] - b[i]));
        }
        n += 1; worst = Math.max(worst, d);
        if (d > 1e-5) { bad += 1; if (ex.length < 3) ex.push({ trace: seq.trace, d, js: inp, py: st }); }
    }
}
const verdict = bad === 0 ? "PASS" : "FAIL";
fs.writeFileSync(outPath, JSON.stringify({ verdict, decisions: n, mismatches: bad, max_abs_diff: worst, examples: ex }, null, 1));
console.log(verdict, `${bad}/${n} mismatches, max |diff| ${worst.toExponential(2)}`);
