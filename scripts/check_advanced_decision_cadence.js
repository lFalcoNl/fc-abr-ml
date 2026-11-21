#!/usr/bin/env node

const fs = require("fs");
const path = require("path");

const root = process.cwd();
const inputDir = process.argv[2] || path.join(root, "backend", "final_results");
const outputPath = path.join(root, "results", "advanced_decision_cadence_report.json");

function readJson(file) {
    return JSON.parse(fs.readFileSync(file, "utf8"));
}

function number(value, fallback = 0) {
    const n = Number(value);
    return Number.isFinite(n) ? n : fallback;
}

function rowsOf(payload) {
    return Array.isArray(payload.results)
        ? payload.results
        : Array.isArray(payload.samples)
            ? payload.samples
            : [];
}

function rowTime(row, index) {
    return number(
        row.sample_time_s ??
        row.expTime ??
        row.runnerTime ??
        row.elapsed_sec,
        index + 1
    );
}

function mlDecision(row) {
    return row.ml_decision || row.mlDecision || null;
}

function bitrate(row, fieldNames) {
    for (const field of fieldNames) {
        const value = number(row[field], NaN);
        if (Number.isFinite(value) && value > 0) {
            return value;
        }
    }
    return 0;
}

function pct(count, total) {
    return total ? (count / total) * 100 : 0;
}

function summarize(file) {
    const payload = readJson(file);
    const rows = rowsOf(payload);
    const metadata = payload.metadata || {};
    const profile =
        metadata.network_profile ||
        metadata.trace_name ||
        metadata.profile ||
        path.basename(file).replace(/^R\d+_advanced_full_/, "").replace(/_seed\d+\.json$/, "");
    const seed =
        String(metadata.seed ?? metadata.trace_seed ?? path.basename(file).match(/seed(\d+)/)?.[1] ?? "");

    const early = rows.filter((row, index) => rowTime(row, index) <= 10);
    const full = rows.filter((row, index) => rowTime(row, index) > 10);

    const earlyMl = early
        .map(mlDecision)
        .filter(Boolean);
    const fullMl = full
        .map(mlDecision)
        .filter(Boolean);

    const earlyPartial = earlyMl.filter(item => item.partialWindow === true).length;
    const fullWindow = fullMl.filter(item => item.partialWindow === false).length;

    const intervalValues = rows
        .map(row => number(row.abr_decision_interval_ms, NaN))
        .filter(Number.isFinite);

    const decisionAgeValues = rows
        .map(row => number(row.last_algorithm_decision_age_ms, NaN))
        .filter(Number.isFinite)
        .filter(value => value >= 0);

    const targetAbove707Early = early.filter(row =>
        bitrate(row, ["targetBitrate", "target_bitrate", "algorithmTargetBitrate", "algorithm_target_bitrate"]) > 800
    ).length;

    const deliveredAbove707Early = early.filter(row =>
        bitrate(row, ["bitrate", "delivered_bitrate", "deliveredBitrate", "currentBitrate", "current_bitrate"]) > 800
    ).length;

    const targetAbove707All = rows.filter(row =>
        bitrate(row, ["targetBitrate", "target_bitrate", "algorithmTargetBitrate", "algorithm_target_bitrate"]) > 800
    ).length;

    const deliveredAbove707All = rows.filter(row =>
        bitrate(row, ["bitrate", "delivered_bitrate", "deliveredBitrate", "currentBitrate", "current_bitrate"]) > 800
    ).length;

    const mean = values =>
        values.length
            ? values.reduce((sum, value) => sum + value, 0) / values.length
            : null;

    return {
        file: path.relative(root, file),
        profile,
        seed,
        samples: rows.length,
        early_samples: early.length,
        early_ml_decision_samples: earlyMl.length,
        early_partial_window_samples: earlyPartial,
        full_window_ml_samples_after_10s: fullWindow,
        mean_abr_decision_interval_ms: mean(intervalValues),
        mean_last_algorithm_decision_age_ms: mean(decisionAgeValues),
        early_target_above_707_percent: pct(targetAbove707Early, early.length),
        early_delivered_above_707_percent: pct(deliveredAbove707Early, early.length),
        total_target_above_707_percent: pct(targetAbove707All, rows.length),
        total_delivered_above_707_percent: pct(deliveredAbove707All, rows.length),
        pass_partial_window_before_10s:
            early.length > 0 &&
            earlyPartial > 0,
        pass_full_window_after_10s:
            full.length > 0 &&
            fullWindow > 0,
        pass_one_second_cadence:
            intervalValues.length === 0
                ? null
                : mean(intervalValues) <= 1100
    };
}

function main() {
    if (!fs.existsSync(inputDir)) {
        console.error(`Missing results directory: ${inputDir}`);
        process.exit(1);
    }

    const files = fs.readdirSync(inputDir)
        .filter(name => name.endsWith(".json") && name.includes("advanced_full"))
        .sort()
        .map(name => path.join(inputDir, name));

    const runs = files.map(summarize);
    const failures = runs.filter(run =>
        run.pass_partial_window_before_10s === false ||
        run.pass_full_window_after_10s === false ||
        run.pass_one_second_cadence === false
    );

    const report = {
        generated_at: new Date().toISOString(),
        input_dir: path.relative(root, inputDir),
        advanced_files: files.length,
        status:
            files.length === 0
                ? "no_advanced_results"
                : failures.length
                    ? "failed"
                    : "passed",
        runs,
        failures
    };

    fs.mkdirSync(path.dirname(outputPath), { recursive: true });
    fs.writeFileSync(outputPath, `${JSON.stringify(report, null, 2)}\n`);

    console.table(runs.map(run => ({
        profile: run.profile,
        seed: run.seed,
        samples: run.samples,
        early_partial: run.early_partial_window_samples,
        full_after_10s: run.full_window_ml_samples_after_10s,
        interval_ms: run.mean_abr_decision_interval_ms === null
            ? "n/a"
            : run.mean_abr_decision_interval_ms.toFixed(0),
        early_target_gt707: run.early_target_above_707_percent.toFixed(1),
        target_gt707: run.total_target_above_707_percent.toFixed(1),
        delivered_gt707: run.total_delivered_above_707_percent.toFixed(1)
    })));

    console.log(`Wrote ${path.relative(root, outputPath)}`);

    if (files.length === 0 || failures.length) {
        process.exitCode = 1;
    }
}

main();
