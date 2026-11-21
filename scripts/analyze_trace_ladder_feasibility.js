#!/usr/bin/env node
/* Analyze generated traces against the ABR bitrate ladder.
 *
 * This is a trace-design sanity check, not a benchmark metric. It verifies
 * whether each scenario contains enough capacity windows for visible bitrate
 * adaptation while still retaining RTT, queue, jitter, and loss stressors.
 */

const fs = require('fs');
const path = require('path');

const DEFAULT_ROOT = path.join('backend', 'experiments', 'traces', 'generated');
const DEFAULT_LADDER = [707, 1390, 3937, 7435];

function parseList(value, fallback) {
  if (!value) return fallback;
  return value.split(',').map((item) => item.trim()).filter(Boolean);
}

function readManifest(root) {
  const manifestPath = path.join(root, 'traces_manifest.json');
  if (!fs.existsSync(manifestPath)) return null;
  return JSON.parse(fs.readFileSync(manifestPath, 'utf8'));
}

function percentile(values, p) {
  if (!values.length) return 0;
  const sorted = [...values].sort((a, b) => a - b);
  const idx = Math.min(sorted.length - 1, Math.max(0, Math.round((sorted.length - 1) * p)));
  return sorted[idx];
}

function fmt(value, digits = 1) {
  return Number(value).toFixed(digits);
}

function summarizeTrace(root, trace, seeds, ladder) {
  const samples = [];
  const phases = new Map();

  for (const seed of seeds) {
    const file = path.join(root, trace, `${trace}_seed${seed}.json`);
    if (!fs.existsSync(file)) {
      throw new Error(`Missing trace file: ${file}`);
    }
    const payload = JSON.parse(fs.readFileSync(file, 'utf8'));
    for (const sample of payload.data || []) {
      samples.push(sample);
      phases.set(sample.phase, (phases.get(sample.phase) || 0) + 1);
    }
  }

  const n = samples.length || 1;
  const pct = (predicate) => (100 * samples.filter(predicate).length) / n;
  const avg = (field) => samples.reduce((acc, sample) => acc + Number(sample[field] || 0), 0) / n;
  const max = (field) => Math.max(...samples.map((sample) => Number(sample[field] || 0)));
  const values = (field) => samples.map((sample) => Number(sample[field] || 0));

  const topPhases = [...phases.entries()]
    .sort((a, b) => b[1] - a[1])
    .slice(0, 4)
    .map(([name, count]) => `${name}:${count}`)
    .join(', ');

  const [l0, l1, l2, l3] = ladder;
  return {
    trace,
    samples: n,
    [`<${l0}%`]: fmt(pct((sample) => sample.bw < l0)),
    [`<${l1}%`]: fmt(pct((sample) => sample.bw < l1)),
    [`${l1}-${l2}%`]: fmt(pct((sample) => sample.bw >= l1 && sample.bw < l2)),
    [`>=${l2}%`]: fmt(pct((sample) => sample.bw >= l2)),
    [`>=${l3}%`]: fmt(pct((sample) => sample.bw >= l3)),
    avg_bw_kbps: Math.round(avg('bw')),
    p10_bw_kbps: Math.round(percentile(values('bw'), 0.10)),
    p50_bw_kbps: Math.round(percentile(values('bw'), 0.50)),
    p90_bw_kbps: Math.round(percentile(values('bw'), 0.90)),
    max_rtt_ms: Math.round(max('rtt')),
    max_queue_ms: Math.round(max('queue_delay')),
    max_jitter_ms: Math.round(max('jitter')),
    max_loss: fmt(max('packet_loss'), 3),
    phases: topPhases,
  };
}

function main() {
  const root = process.env.TRACES_ROOT || process.argv[2] || DEFAULT_ROOT;
  const manifest = readManifest(root);
  const manifestScenarios = manifest?.scenarios?.map((item) => item.name) || null;
  const scenarios = [...new Set(parseList(
    process.env.NETWORK_PROFILES,
    manifestScenarios || fs.readdirSync(root).filter((entry) => fs.statSync(path.join(root, entry)).isDirectory())
  ))];
  const seeds = parseList(process.env.TRACE_SEEDS, ['7', '42', '123', '999']);
  const ladder = parseList(process.env.BITRATE_LADDER_KBPS, DEFAULT_LADDER.map(String)).map(Number);

  if (ladder.length < 4 || ladder.some((value) => !Number.isFinite(value))) {
    throw new Error('BITRATE_LADDER_KBPS must contain at least four numeric levels');
  }

  const rows = scenarios.map((trace) => summarizeTrace(root, trace, seeds, ladder));
  console.table(rows);

  if (process.env.OUTPUT_JSON) {
    fs.mkdirSync(path.dirname(process.env.OUTPUT_JSON), { recursive: true });
    fs.writeFileSync(process.env.OUTPUT_JSON, `${JSON.stringify({
      root,
      seeds,
      ladder,
      rows,
      generated_at: new Date().toISOString(),
    }, null, 2)}\n`);
    console.log(`Saved ${process.env.OUTPUT_JSON}`);
  }
}

main();
