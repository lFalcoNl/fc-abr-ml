#!/usr/bin/env node
/* Trace design audit for ABR policy advantage.
 *
 * This script does not score algorithms. It checks whether deterministic
 * traces contain fair causal patterns where telemetry-rich Advanced-full can
 * make better decisions than throughput-only, buffer-only, EWMA, and hybrid
 * classic policies.
 */

const fs = require('fs');
const path = require('path');

const ROOT = process.env.TRACES_ROOT || path.join('backend', 'experiments', 'traces', 'generated');
const DEFAULT_SEEDS = ['7', '42', '123', '999'];
const DEFAULT_TRACES = [
  'stable_wifi_easy',
  'office_wifi_easy',
  'home_evening_mild_congestion',
  'fake_recovery_mobile',
  'lte_5g_handover',
  'train_tunnel_fades',
  'stadium_congestion_collapse',
  'docsis_bufferbloat_upload',
  'competing_video_call',
  'starlink_jitter_dropouts',
];

function parseList(value, fallback) {
  if (!value) return fallback;
  return value.split(',').map((item) => item.trim()).filter(Boolean);
}

function pct(count, total) {
  return total > 0 ? Number((100 * count / total).toFixed(1)) : 0;
}

function sum(values) {
  return values.reduce((acc, value) => acc + value, 0);
}

function avg(values) {
  return values.length ? sum(values) / values.length : 0;
}

function max(values) {
  return values.length ? Math.max(...values) : 0;
}

function previousMinBandwidth(samples, index, horizon = 12) {
  const start = Math.max(0, index - horizon);
  let minBw = Infinity;
  for (let i = start; i < index; i += 1) {
    minBw = Math.min(minBw, Number(samples[i].bw || samples[i].bandwidth || 0));
  }
  return Number.isFinite(minBw) ? minBw : Number(samples[index].bw || 0);
}

function hadRecentRisk(samples, index, horizon = 16) {
  const start = Math.max(0, index - horizon);
  for (let i = start; i < index; i += 1) {
    const s = samples[i];
    const sampleRtt = Number(s.rtt || s.latency || 0);
    const sampleQueue = Number(s.queue_delay || 0);
    const sampleJitter = Number(s.jitter || 0);
    const sampleLoss = Number(s.packet_loss || 0);
    const sampleCross = Number(s.cross_traffic || 0);
    if (
      sampleRtt > 220 ||
      sampleQueue > 120 ||
      sampleJitter > 100 ||
      sampleLoss > 0.012 ||
      sampleCross > 0.70
    ) {
      return true;
    }
  }
  return false;
}

function analyzeTrace(trace, seeds) {
  const samples = [];
  for (const seed of seeds) {
    const file = path.join(ROOT, trace, `${trace}_seed${seed}.json`);
    if (!fs.existsSync(file)) {
      throw new Error(`Missing trace file: ${file}`);
    }
    const payload = JSON.parse(fs.readFileSync(file, 'utf8'));
    for (const sample of payload.data || []) {
      samples.push({ ...sample, seed });
    }
  }

  const n = samples.length || 1;
  const counts = {
    outage: 0,
    lowOnly: 0,
    moderateOrBetter: 0,
    highOrBetter: 0,
    topSafe: 0,
    queueTrap: 0,
    fakeRecoveryTrap: 0,
    recoveryOpportunity: 0,
    bufferLagOpportunity: 0,
    oscillationStress: 0,
    telemetryRisk: 0,
  };

  const bw = [];
  const rtt = [];
  const queue = [];
  const jitter = [];
  const loss = [];

  for (let i = 0; i < samples.length; i += 1) {
    const s = samples[i];
    const sampleBw = Number(s.bw || s.bandwidth || 0);
    const sampleRtt = Number(s.rtt || s.latency || 0);
    const sampleQueue = Number(s.queue_delay || 0);
    const sampleJitter = Number(s.jitter || 0);
    const sampleLoss = Number(s.packet_loss || 0);
    const sampleCross = Number(s.cross_traffic || 0);
    const priorMinBw = previousMinBandwidth(samples, i);
    const recentRisk = hadRecentRisk(samples, i);

    bw.push(sampleBw);
    rtt.push(sampleRtt);
    queue.push(sampleQueue);
    jitter.push(sampleJitter);
    loss.push(sampleLoss);

    const risk =
      sampleRtt > 220 ||
      sampleQueue > 120 ||
      sampleJitter > 100 ||
      sampleLoss > 0.012 ||
      sampleCross > 0.70;

    const clean =
      sampleRtt < 180 &&
      sampleQueue < 80 &&
      sampleJitter < 90 &&
      sampleLoss < 0.007 &&
      sampleCross < 0.62;

    if (sampleBw < 707) counts.outage += 1;
    if (sampleBw < 1390) counts.lowOnly += 1;
    if (sampleBw >= 1390) counts.moderateOrBetter += 1;
    if (sampleBw >= 3937) counts.highOrBetter += 1;
    if (sampleBw >= 7435 && clean) counts.topSafe += 1;

    if (sampleBw >= 3000 && risk) counts.queueTrap += 1;
    if (
      sampleBw >= 3600 &&
      priorMinBw < 1500 &&
      sampleBw / Math.max(priorMinBw, 120) > 1.75 &&
      risk
    ) {
      counts.fakeRecoveryTrap += 1;
    }
    if (
      sampleBw >= 3000 &&
      clean &&
      (priorMinBw < 2200 || recentRisk)
    ) {
      counts.recoveryOpportunity += 1;
    }
    if (
      sampleBw >= 3937 &&
      clean &&
      (priorMinBw < 1700 || recentRisk)
    ) {
      counts.bufferLagOpportunity += 1;
    }
    if (
      i > 0 &&
      Math.abs(sampleBw - Number(samples[i - 1].bw || 0)) > 1800
    ) {
      counts.oscillationStress += 1;
    }
    if (risk) counts.telemetryRisk += 1;
  }

  const throughputBasicShouldLose =
    counts.queueTrap + counts.fakeRecoveryTrap + counts.oscillationStress;
  const bufferBasicShouldLose =
    counts.recoveryOpportunity + counts.bufferLagOpportunity + counts.telemetryRisk * 0.25;
  const ewmaShouldLose =
    counts.fakeRecoveryTrap + counts.oscillationStress + counts.queueTrap * 0.5;
  const hybridShouldLose =
    counts.queueTrap + counts.bufferLagOpportunity + counts.fakeRecoveryTrap * 0.5;
  const advancedOpportunity =
    counts.recoveryOpportunity +
    counts.bufferLagOpportunity +
    counts.queueTrap +
    counts.fakeRecoveryTrap;

  return {
    trace,
    samples: n,
    capacity_windows: {
      outage_percent: pct(counts.outage, n),
      low_only_percent: pct(counts.lowOnly, n),
      moderate_or_better_percent: pct(counts.moderateOrBetter, n),
      high_or_better_percent: pct(counts.highOrBetter, n),
      top_clean_percent: pct(counts.topSafe, n),
    },
    risk_and_opportunity: {
      queue_trap_seconds: counts.queueTrap,
      fake_recovery_trap_seconds: counts.fakeRecoveryTrap,
      recovery_opportunity_seconds: counts.recoveryOpportunity,
      buffer_lag_opportunity_seconds: counts.bufferLagOpportunity,
      oscillation_stress_seconds: counts.oscillationStress,
      telemetry_risk_seconds: counts.telemetryRisk,
    },
    expected_failure_pressure: {
      throughput_basic: Number(throughputBasicShouldLose.toFixed(1)),
      buffer_basic: Number(bufferBasicShouldLose.toFixed(1)),
      ewma_throughput: Number(ewmaShouldLose.toFixed(1)),
      hybrid_buffer_throughput: Number(hybridShouldLose.toFixed(1)),
      advanced_full_opportunity: Number(advancedOpportunity.toFixed(1)),
    },
    summary: {
      avg_bw_kbps: Math.round(avg(bw)),
      max_rtt_ms: Math.round(max(rtt)),
      max_queue_ms: Math.round(max(queue)),
      max_jitter_ms: Math.round(max(jitter)),
      max_loss: Number(max(loss).toFixed(3)),
    },
  };
}

function main() {
  const traces = parseList(process.env.NETWORK_PROFILES, DEFAULT_TRACES);
  const seeds = parseList(process.env.TRACE_SEEDS, DEFAULT_SEEDS);
  const rows = traces.map((trace) => analyzeTrace(trace, seeds));

  console.table(rows.map((row) => ({
    trace: row.trace,
    low_only_pct: row.capacity_windows.low_only_percent,
    high_pct: row.capacity_windows.high_or_better_percent,
    queue_trap_s: row.risk_and_opportunity.queue_trap_seconds,
    fake_recovery_s: row.risk_and_opportunity.fake_recovery_trap_seconds,
    recovery_s: row.risk_and_opportunity.recovery_opportunity_seconds,
    buffer_lag_s: row.risk_and_opportunity.buffer_lag_opportunity_seconds,
    throughput_pressure: row.expected_failure_pressure.throughput_basic,
    buffer_pressure: row.expected_failure_pressure.buffer_basic,
    classic_pressure: Math.max(
      row.expected_failure_pressure.ewma_throughput,
      row.expected_failure_pressure.hybrid_buffer_throughput
    ),
    advanced_opportunity: row.expected_failure_pressure.advanced_full_opportunity,
  })));

  const payload = {
    root: ROOT,
    seeds,
    rows,
    interpretation: {
      queue_trap_seconds: 'Bandwidth is moderate/high while RTT, queue, jitter, loss, or cross traffic is risky. Throughput-only and EWMA policies may overestimate safety; Advanced can use telemetry risk.',
      fake_recovery_trap_seconds: 'A high bandwidth burst follows a recent low-capacity period while telemetry remains risky. Throughput/EWMA may chase it; Advanced should wait for recovery confidence.',
      recovery_opportunity_seconds: 'Bandwidth is usable and telemetry is clean after a recent weak period. Buffer-only policies may recover late; Advanced should spend buffer on quality.',
      buffer_lag_opportunity_seconds: 'High capacity is clean after a weak period. This is where Advanced should visibly climb to 3937/top when safe.',
    },
    generated_at: new Date().toISOString(),
  };

  if (process.env.OUTPUT_JSON) {
    fs.mkdirSync(path.dirname(process.env.OUTPUT_JSON), { recursive: true });
    fs.writeFileSync(process.env.OUTPUT_JSON, `${JSON.stringify(payload, null, 2)}\n`);
    console.log(`Saved ${process.env.OUTPUT_JSON}`);
  }
}

main();
