
import { readFileSync, writeFileSync } from 'node:fs';
import { certifiedStallS, certifiedSafeSet, FcabrV22Policy } from
  '../../../frontend/public/abr/fcabrV22Policy.js';

const cases = JSON.parse(readFileSync(process.argv[2], 'utf-8'));
const ladder = cases.ladder, safety = cases.safety;

// JSON.stringify turns Infinity into null, which would forge a mismatch; encode it explicitly.
const enc = (v) => (Number.isFinite(v) ? v : 'inf');

const stalls = cases.states.map((s) =>
  ladder.bitrates_kbps.map((_, r) =>
    enc(certifiedStallS(s.buffer_s, r, s.lcb_kbps, s.rtt_ms, ladder, safety.horizon, s.playing))));

const sets = cases.states.map((s) =>
  certifiedSafeSet(s.buffer_s, s.lcb_kbps, s.rtt_ms, ladder, safety, s.playing));

const conformal = cases.conformal.map((seq) => {
  const p = new FcabrV22Policy();
  p.contract = { safety, ladder, features: { window: 10, clip_sigma: 3.0, n_features: 32 } };
  return seq.map((step) => p.learnedLcb(step.q_raw, step.measured));
});

const rules = cases.rules.map((c) => {
  const p = new FcabrV22Policy();
  p.contract = { safety, ladder, features: { window: 10, clip_sigma: 3.0, n_features: 32 } };
  const vetoed = p.stallVeto(c.chosen, c.stall_risk, c.safe);
  const capped = p.smoothCap(vetoed, c.last_rung, c.safe, c.playing);
  return { vetoed, capped };
});

writeFileSync(process.argv[3], JSON.stringify({ stalls, sets, conformal, rules }));
