// Replays recorded Python decisions through the JavaScript ports and counts mismatches.
// Usage: node browser_parity.mjs <cases.json> <report.json>
import fs from "node:fs";
import { EwmaCore, BolaCore, RobustMpcCore } from "../frontend/public/abr/simPortPolicies.js";
const [, , casesPath, outPath] = process.argv;
const cases = JSON.parse(fs.readFileSync(casesPath, "utf8"));
const mk = { ewma: () => new EwmaCore(), bola: () => new BolaCore(), robust_mpc: () => new RobustMpcCore() };
const rep = {};
for (const seq of cases.seq) {
    const core = mk[seq.kind]();
    const r = (rep[seq.kind] ||= { decisions: 0, mismatches: 0, examples: [] });
    for (const st of seq.steps) {
        const got = core.decide(st.s);
        r.decisions += 1;
        if (got !== st.rung) {
            r.mismatches += 1;
            if (r.examples.length < 5) r.examples.push({ trace: seq.trace, s: st.s, python: st.rung, js: got });
        }
    }
}
const verdict = Object.values(rep).every((r) => r.mismatches === 0) ? "PASS" : "FAIL";
fs.writeFileSync(outPath, JSON.stringify({ verdict, per_controller: rep }, null, 1));
console.log(verdict, JSON.stringify(Object.fromEntries(Object.entries(rep).map(([k, v]) => [k, `${v.mismatches}/${v.decisions}`]))));
