#!/usr/bin/env node

const fs = require("fs");
const path = require("path");

const { DIFFICULTY_GROUPS } = require("../backend/experiments/benchmarkTargets.js");

const projectRoot = path.resolve(__dirname, "..");
const advancedDir = path.resolve(process.env.ADVANCED_SOURCE_DIR || path.join(projectRoot, "backend/final_results"));
const defaultComparatorDir = path.resolve(process.env.SCOPE_COMPARATOR_DIR || path.join(projectRoot, "scopus_json"));
const homeComparatorDir = path.join(
  projectRoot,
  "backend/final_results_archive/20260602_210108_home_evening_mild_congestion_seeds_7"
);
const resultsDir = path.join(projectRoot, "results");
const requiredQoeVersion = process.env.REQUIRED_QOE_VERSION || "qoe_0_100_v5";

const traces = [
  ...DIFFICULTY_GROUPS.easy,
  ...DIFFICULTY_GROUPS.medium,
  ...DIFFICULTY_GROUPS.hard
];

const comparatorAlgorithms = (process.env.COMPARATOR_ALGORITHMS
  ? process.env.COMPARATOR_ALGORITHMS.split(",").map(v => v.trim()).filter(Boolean)
  : ["buffer_basic", "throughput_basic", "ewma_throughput", "hybrid_buffer_throughput"]
);
const basicAlgorithms = comparatorAlgorithms.filter(algo =>
  ["buffer_basic", "throughput_basic"].includes(algo)
);
const classicAlgorithms = comparatorAlgorithms.filter(algo =>
  ["ewma_throughput", "hybrid_buffer_throughput"].includes(algo)
);
const hasBasicComparators = basicAlgorithms.length > 0;
const hasClassicComparators = classicAlgorithms.length > 0;

function readJson(filePath) {
  return JSON.parse(fs.readFileSync(filePath, "utf8"));
}

function number(value, fallback = 0) {
  const parsed = Number(value);
  return Number.isFinite(parsed) ? parsed : fallback;
}

function mean(values) {
  const clean = values.filter(Number.isFinite);
  if (!clean.length) return 0;
  return clean.reduce((sum, value) => sum + value, 0) / clean.length;
}

function field(result, keys, fallback = 0) {
  for (const key of keys) {
    const value = result.summary?.[key] ?? result.metrics?.[key] ?? result[key];
    if (Number.isFinite(Number(value))) return Number(value);
  }
  return fallback;
}

function qoe(result) {
  return field(result, ["mean_qoe", "final_qoe", "avgQoe", "qoe"]);
}

function samples(result) {
  return result.results || result.samples || [];
}

function profileOf(result, fallback) {
  return result.metadata?.profile || result.metadata?.trace_name || result.profile || fallback;
}

function algorithmOf(result, fallback) {
  return result.metadata?.algorithm || result.algorithm || fallback;
}

function difficultyOf(trace) {
  for (const [difficulty, group] of Object.entries(DIFFICULTY_GROUPS)) {
    if (group.includes(trace)) return difficulty;
  }
  return "unknown";
}

function distribution(rows, fieldName) {
  const counts = new Map();
  let total = 0;
  for (const row of rows) {
    const value = Math.round(number(row[fieldName]));
    if (!value) continue;
    counts.set(value, (counts.get(value) || 0) + 1);
    total += 1;
  }
  const out = {};
  for (const [bitrate, count] of [...counts.entries()].sort((a, b) => a[0] - b[0])) {
    out[String(bitrate)] = Number(((count / Math.max(total, 1)) * 100).toFixed(2));
  }
  return out;
}

function share(dist, bitrate) {
  return dist[String(bitrate)] || 0;
}

function summarizeResult(result, fallbackTrace, fallbackAlgorithm) {
  const rows = samples(result);
  const delivered = rows.map(row => number(row.bitrate)).filter(Boolean);
  const target = rows.map(row => number(row.targetBitrate)).filter(Boolean);
  const last = rows[rows.length - 1] || {};
  const deliveredDistribution = distribution(rows, "bitrate");
  const targetDistribution = distribution(rows, "targetBitrate");

  return {
    qoe_objective_version:
      result.metadata?.qoe_objective_version || result.summary?.qoe_objective_version || "unknown",
    trace: profileOf(result, fallbackTrace),
    algorithm: algorithmOf(result, fallbackAlgorithm),
    seed: String(result.metadata?.seed ?? result.seed ?? 7),
    qoe: qoe(result),
    avg_bitrate: field(result, ["mean_bitrate", "avgBitrate"], mean(delivered)),
    avg_target_bitrate: mean(target),
    avg_buffer: field(result, ["mean_buffer", "avgBuffer"]),
    stalls: field(result, ["total_stalls", "stalls"]),
    stall_s: field(result, ["total_stall_duration_s", "stallDuration"]),
    rebuffer_ratio: field(result, ["rebuffer_ratio"]),
    switches: field(result, ["total_switches", "switches"]),
    hls_fatal:
      field(result, ["hls_fatal_errors", "hlsFatalErrors", "hlsFatalCount"], number(last.hlsFatalCount)),
    hls_warnings:
      field(result, ["hls_warnings", "hlsWarnings", "hlsWarningCount"], number(last.hlsWarningCount)),
    hls_abr_overrides:
      field(
        result,
        ["hls_abr_overrides", "hlsDefaultAbrOverrideCount"],
        number(last.hlsDefaultAbrOverrideCount)
      ),
    delivered_distribution: deliveredDistribution,
    target_distribution: targetDistribution,
    delivered_707_share: share(deliveredDistribution, 707),
    delivered_higher_share:
      100 - share(deliveredDistribution, 707),
    target_707_share: share(targetDistribution, 707),
    target_higher_share:
      100 - share(targetDistribution, 707)
  };
}

function resultPath(dir, algorithm, trace, seed = "7") {
  return path.join(dir, `R1_${algorithm}_${trace}_seed${seed}.json`);
}

function comparatorDirFor(trace) {
  return defaultComparatorDir;
}

function loadSummary(dir, algorithm, trace, seed = "7") {
  const file = resultPath(dir, algorithm, trace, seed);
  if (!fs.existsSync(file)) {
    return null;
  }
  const payload = readJson(file);
  const version = payload?.metadata?.qoe_objective_version || payload?.summary?.qoe_objective_version || "unknown";
  if (version !== requiredQoeVersion) {
    return null;
  }
  return summarizeResult(payload, trace, algorithm);
}

function improvement(advanced, baseline) {
  return ((advanced - baseline) / Math.max(Math.abs(baseline), 1e-6)) * 100;
}

const seed = String(process.env.SEED || "7");

const rows = [];
const missing = [];

for (const trace of traces) {
  const advanced = loadSummary(advancedDir, "advanced_full", trace, seed);
  if (!advanced) {
    missing.push(resultPath(advancedDir, "advanced_full", trace, seed));
    continue;
  }

  const comparatorDir = comparatorDirFor(trace);
  const comparators = {};
  for (const algorithm of comparatorAlgorithms) {
    const summary = loadSummary(comparatorDir, algorithm, trace, seed);
    if (!summary) {
      missing.push(resultPath(comparatorDir, algorithm, trace, seed));
      continue;
    }
    comparators[algorithm] = summary;
  }

  const bestBasic = basicAlgorithms
    .map(algorithm => comparators[algorithm])
    .filter(Boolean)
    .sort((a, b) => b.qoe - a.qoe)[0];
  const bestClassic = classicAlgorithms
    .map(algorithm => comparators[algorithm])
    .filter(Boolean)
    .sort((a, b) => b.qoe - a.qoe)[0];
  const basicPct = bestBasic ? improvement(advanced.qoe, bestBasic.qoe) : null;
  const classicPct = bestClassic ? improvement(advanced.qoe, bestClassic.qoe) : null;
  const difficulty = difficultyOf(trace);
  const stuckThreshold = difficulty === "easy" ? 15 : 72;
  const notStuck = advanced.delivered_707_share <= stuckThreshold || advanced.delivered_higher_share >= 28;

  rows.push({
    trace,
    difficulty,
    advanced,
    comparators,
    best_basic_algorithm: bestBasic?.algorithm || "",
    best_basic_qoe: bestBasic?.qoe ?? null,
    best_classic_algorithm: bestClassic?.algorithm || "",
    best_classic_qoe: bestClassic?.qoe ?? null,
    advanced_vs_best_basic_percent: basicPct,
    advanced_vs_best_classic_percent: classicPct,
    pass_basic_gate:
      !hasBasicComparators || difficulty === "easy" || (Number.isFinite(basicPct) && basicPct >= 30),
    pass_classic_gate:
      !hasClassicComparators || difficulty === "easy" || (Number.isFinite(classicPct) && classicPct >= 20),
    pass_hls_gate:
      advanced.hls_fatal === 0 && advanced.hls_abr_overrides === 0,
    pass_bitrate_behavior_gate: notStuck,
    comparator_source:
      comparatorDir === homeComparatorDir
        ? path.relative(projectRoot, homeComparatorDir)
        : path.relative(projectRoot, defaultComparatorDir)
  });
}

if (missing.length) {
  console.error("Missing result files:");
  for (const item of missing) console.error(`- ${path.relative(projectRoot, item)}`);
  process.exitCode = 1;
}

const aggregate = {};
for (const difficulty of ["easy", "medium", "hard"]) {
  const group = rows.filter(row => row.difficulty === difficulty);
  aggregate[difficulty] = {
    traces: group.length,
    advanced_avg_qoe: mean(group.map(row => row.advanced.qoe)),
    advanced_avg_bitrate: mean(group.map(row => row.advanced.avg_bitrate)),
    best_basic_avg_qoe: hasBasicComparators ? mean(group.map(row => row.best_basic_qoe).filter(Number.isFinite)) : null,
    best_classic_avg_qoe: hasClassicComparators ? mean(group.map(row => row.best_classic_qoe).filter(Number.isFinite)) : null,
    avg_707_share: mean(group.map(row => row.advanced.delivered_707_share)),
    avg_higher_share: mean(group.map(row => row.advanced.delivered_higher_share)),
    basic_passes: hasBasicComparators ? group.filter(row => row.pass_basic_gate).length : group.length,
    classic_passes: hasClassicComparators ? group.filter(row => row.pass_classic_gate).length : group.length,
    bitrate_behavior_passes: group.filter(row => row.pass_bitrate_behavior_gate).length
  };
  aggregate[difficulty].advanced_vs_best_basic_percent = hasBasicComparators
    ? improvement(aggregate[difficulty].advanced_avg_qoe, aggregate[difficulty].best_basic_avg_qoe)
    : null;
  aggregate[difficulty].advanced_vs_best_classic_percent = hasClassicComparators
    ? improvement(aggregate[difficulty].advanced_avg_qoe, aggregate[difficulty].best_classic_avg_qoe)
    : null;
}

  const table = rows.map(row => ({
  trace: row.trace,
  diff: row.difficulty,
  adv_qoe: row.advanced.qoe.toFixed(2),
  adv_br: row.advanced.avg_bitrate.toFixed(0),
  target_br: row.advanced.avg_target_bitrate.toFixed(0),
  buffer_basic_qoe: row.comparators.buffer_basic ? row.comparators.buffer_basic.qoe.toFixed(2) : "-",
  throughput_basic_qoe: row.comparators.throughput_basic ? row.comparators.throughput_basic.qoe.toFixed(2) : "-",
  ewma_qoe: row.comparators.ewma_throughput ? row.comparators.ewma_throughput.qoe.toFixed(2) : "-",
  hybrid_qoe: row.comparators.hybrid_buffer_throughput
    ? row.comparators.hybrid_buffer_throughput.qoe.toFixed(2)
    : "-",
  "707%": row.advanced.delivered_707_share.toFixed(1),
  "higher%": row.advanced.delivered_higher_share.toFixed(1),
  stalls: row.advanced.stalls,
  stall_s: row.advanced.stall_s.toFixed(2),
  sw: row.advanced.switches,
  best_basic: hasBasicComparators ? `${row.best_basic_algorithm}:${row.best_basic_qoe?.toFixed(2)}` : "-",
  best_classic: hasClassicComparators ? `${row.best_classic_algorithm}:${row.best_classic_qoe?.toFixed(2)}` : "-",
  vs_basic: row.advanced_vs_best_basic_percent?.toFixed(2),
  vs_classic: row.advanced_vs_best_classic_percent?.toFixed(2),
  gates:
    row.pass_basic_gate &&
    row.pass_classic_gate &&
    row.pass_hls_gate &&
    row.pass_bitrate_behavior_gate
      ? "PASS"
      : "FAIL",
  source: row.comparator_source
}));

console.table(table);
console.table(
  Object.entries(aggregate).map(([difficulty, item]) => ({
    difficulty,
    traces: item.traces,
    adv_qoe: item.advanced_avg_qoe.toFixed(2),
    buffer_basic: hasBasicComparators
      ? mean(rows.filter(r => r.difficulty === difficulty).map(r => r.comparators.buffer_basic?.qoe).filter(Number.isFinite)).toFixed(2)
      : "-",
    throughput_basic: hasBasicComparators
      ? mean(rows.filter(r => r.difficulty === difficulty).map(r => r.comparators.throughput_basic?.qoe).filter(Number.isFinite)).toFixed(2)
      : "-",
    ewma: hasClassicComparators
      ? mean(rows.filter(r => r.difficulty === difficulty).map(r => r.comparators.ewma_throughput?.qoe).filter(Number.isFinite)).toFixed(2)
      : "-",
    hybrid: hasClassicComparators
      ? mean(rows.filter(r => r.difficulty === difficulty).map(r => r.comparators.hybrid_buffer_throughput?.qoe).filter(Number.isFinite)).toFixed(2)
      : "-",
    best_basic: item.best_basic_avg_qoe != null ? item.best_basic_avg_qoe.toFixed(2) : "-",
    best_classic: item.best_classic_avg_qoe != null ? item.best_classic_avg_qoe.toFixed(2) : "-",
    vs_basic: item.advanced_vs_best_basic_percent != null ? item.advanced_vs_best_basic_percent.toFixed(2) : "-",
    vs_classic: item.advanced_vs_best_classic_percent != null ? item.advanced_vs_best_classic_percent.toFixed(2) : "-",
    adv_br: item.advanced_avg_bitrate.toFixed(0),
    "707%": item.avg_707_share.toFixed(1),
    higher: item.avg_higher_share.toFixed(1),
    basic_passes: `${item.basic_passes}/${item.traces}`,
    classic_passes: `${item.classic_passes}/${item.traces}`,
    bitrate_passes: `${item.bitrate_behavior_passes}/${item.traces}`
  }))
);

const payload = {
  generated_at: new Date().toISOString(),
  estimated: false,
  seed,
  qoe_version_note: `required_${requiredQoeVersion}`,
  advanced_qoe_version: rows[0]?.advanced?.qoe_objective_version || null,
  comparator_default_version: requiredQoeVersion,
  advanced_dir: path.relative(projectRoot, advancedDir),
  comparator_dir: path.relative(projectRoot, defaultComparatorDir),
  comparator_algorithms: comparatorAlgorithms,
  comparator_policy: "comparators loaded from SCOPE_COMPARATOR_DIR using required QoE version filter.",
  rows,
  aggregate
};

fs.mkdirSync(resultsDir, { recursive: true });
fs.writeFileSync(
  path.join(resultsDir, "seed7_short_test_comparison.json"),
  JSON.stringify(payload, null, 2)
);
fs.writeFileSync(
  path.join(resultsDir, "advanced_bitrate_utilization.json"),
  JSON.stringify({
    generated_at: payload.generated_at,
    seed,
    qoe_version: requiredQoeVersion,
    comparator_algorithms: comparatorAlgorithms,
    comparator_dir: path.relative(projectRoot, defaultComparatorDir),
    rows: rows.map(row => ({
      trace: row.trace,
      difficulty: row.difficulty,
      qoe: row.advanced.qoe,
      avg_bitrate: row.advanced.avg_bitrate,
      avg_target_bitrate: row.advanced.avg_target_bitrate,
      delivered_distribution: row.advanced.delivered_distribution,
      target_distribution: row.advanced.target_distribution,
      stalls: row.advanced.stalls,
      stall_s: row.advanced.stall_s,
      switches: row.advanced.switches
    }))
  }, null, 2)
);
fs.writeFileSync(
  path.join(resultsDir, "ml_improvement_report.json"),
  JSON.stringify(payload, null, 2)
);

const hardOrMedium = rows.filter(row => row.difficulty === "medium" || row.difficulty === "hard");
const allPass = hardOrMedium.every(row =>
  row.pass_basic_gate &&
  row.pass_classic_gate &&
  row.pass_hls_gate &&
  row.pass_bitrate_behavior_gate
);

console.log(`\nSeed-${seed} medium/hard gate status: ${allPass ? "PASS" : "FAIL"}`);
console.log("Wrote results/seed7_short_test_comparison.json");
console.log("Wrote results/advanced_bitrate_utilization.json");
console.log("Wrote results/ml_improvement_report.json");

  if (!allPass) {
  const failed = hardOrMedium.filter(row =>
    !row.pass_basic_gate ||
    !row.pass_classic_gate ||
    !row.pass_hls_gate ||
    !row.pass_bitrate_behavior_gate
  );
  console.log("\nFailed medium/hard traces:");
  for (const row of failed) {
    console.log(
      `- ${row.trace}: basic=${row.advanced_vs_best_basic_percent?.toFixed(2)} classic=${row.advanced_vs_best_classic_percent?.toFixed(2)} 707=${row.advanced.delivered_707_share.toFixed(1)} hlsFatal=${row.advanced.hls_fatal} overrides=${row.advanced.hls_abr_overrides}`
    );
  }
}
