#!/usr/bin/env node

const fs = require("fs");
const path = require("path");

const projectRoot = path.resolve(__dirname, "..");
const resultsDir = path.resolve(
  projectRoot,
  process.argv[2] || "backend/final_results"
);

const algorithms = [
  "buffer_basic",
  "throughput_basic",
  "ewma_throughput",
  "hybrid_buffer_throughput",
  "advanced_full"
];

function mean(values) {
  const clean = values.filter(Number.isFinite);
  if (!clean.length) return 0;
  return clean.reduce((sum, value) => sum + value, 0) / clean.length;
}

function readJson(file) {
  return JSON.parse(fs.readFileSync(file, "utf8"));
}

function number(value, fallback = 0) {
  const n = Number(value);
  return Number.isFinite(n) ? n : fallback;
}

function bitrateDistribution(samples, field) {
  const counts = new Map();
  let total = 0;
  for (const sample of samples) {
    const value = Math.round(number(sample[field]));
    if (!value) continue;
    total += 1;
    counts.set(value, (counts.get(value) || 0) + 1);
  }
  const entries = [...counts.entries()]
    .sort((a, b) => a[0] - b[0])
    .map(([bitrate, count]) => [
      `${bitrate}`,
      `${((count / Math.max(total, 1)) * 100).toFixed(1)}%`
    ]);
  return Object.fromEntries(entries);
}

function summarize(file) {
  const payload = readJson(file);
  const metadata = payload.metadata || {};
  const summary = payload.summary || {};
  const samples = payload.results || payload.samples || [];
  const lastSample = samples[samples.length - 1] || {};
  const delivered = samples.map(sample => number(sample.bitrate)).filter(Boolean);
  const target = samples.map(sample => number(sample.targetBitrate)).filter(Boolean);
  return {
    file: path.basename(file),
    trace:
      metadata.profile ||
      metadata.trace_name ||
      summary.profile ||
      "unknown",
    algorithm:
      metadata.algorithm ||
      summary.algorithm ||
      algorithms.find(algorithm => path.basename(file).includes(algorithm)) ||
      "unknown",
    seed: metadata.seed ?? summary.seed ?? "",
    qoe: number(summary.mean_qoe ?? summary.avgQoe ?? summary.average_qoe),
    avg_bitrate:
      number(summary.avgBitrate ?? summary.mean_bitrate ?? mean(delivered)),
    avg_target_bitrate: mean(target),
    stalls: number(summary.stalls ?? summary.total_stalls),
    stall_s: number(
      summary.stallDuration ??
      summary.total_stall_duration_s ??
      summary.stall_s
    ),
    switches: number(summary.switches ?? summary.total_switches),
    hls_fatal: number(
      summary.hlsFatalCount ??
      summary.hls_fatal_count ??
      lastSample.hlsFatalCount ??
      lastSample.hls_fatal_count
    ),
    hls_warnings: number(
      summary.hlsWarningCount ??
      summary.hls_warning_count ??
      lastSample.hlsWarningCount ??
      lastSample.hls_warning_count
    ),
    delivered_distribution: bitrateDistribution(samples, "bitrate"),
    target_distribution: bitrateDistribution(samples, "targetBitrate")
  };
}

if (!fs.existsSync(resultsDir)) {
  console.error(`Missing results directory: ${resultsDir}`);
  process.exit(1);
}

const files = fs.readdirSync(resultsDir)
  .filter(file => file.endsWith(".json"))
  .map(file => path.join(resultsDir, file));

const summaries = files.map(summarize)
  .sort((a, b) =>
    a.trace.localeCompare(b.trace) ||
    algorithms.indexOf(a.algorithm) - algorithms.indexOf(b.algorithm)
  );

console.table(
  summaries.map(item => ({
    trace: item.trace,
    algorithm: item.algorithm,
    seed: item.seed,
    qoe: item.qoe.toFixed(2),
    avg_br: item.avg_bitrate.toFixed(0),
    avg_target: item.avg_target_bitrate.toFixed(0),
    stalls: item.stalls,
    stall_s: item.stall_s.toFixed(2),
    switches: item.switches,
    hls_fatal: item.hls_fatal,
    hls_warn: item.hls_warnings
  }))
);

for (const item of summaries.filter(row => row.algorithm === "advanced_full")) {
  console.log(`\nAdvanced utilization: ${item.trace} seed=${item.seed}`);
  console.log("delivered:", item.delivered_distribution);
  console.log("target:   ", item.target_distribution);
}
