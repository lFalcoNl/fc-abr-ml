#!/usr/bin/env node

const fs = require("fs");
const path = require("path");
const {
    evaluateTarget
} = require("../backend/experiments/benchmarkTargets");

const BASELINES = [
    "throughput_basic",
    "buffer_basic",
    "ewma_throughput",
    "hybrid_buffer_throughput",
    // Legacy aliases are retained only for historical archives.
    "throughput",
    "buffer",
    "throughput_enhanced",
    "buffer_enhanced"
];

const PROPOSED = [
    "advanced_full",
    "advanced"
];

function arg(name, fallback = "") {
    const prefix = `--${name}=`;
    const found = process.argv.find(item =>
        item.startsWith(prefix)
    );

    return found
        ? found.slice(prefix.length)
        : fallback;
}

function numberArg(name, fallback = 0) {
    const value = Number(arg(name, ""));

    return Number.isFinite(value)
        ? value
        : fallback;
}

function boolArg(name, fallback = false) {
    const value = arg(name, "");

    if (!value) {
        return fallback;
    }

    return ["1", "true", "yes"].includes(
        value.toLowerCase()
    );
}

function readJson(file) {
    return JSON.parse(
        fs.readFileSync(file, "utf8")
    );
}

function mean(values) {
    const clean = values.filter(Number.isFinite);

    return clean.length
        ? clean.reduce((a, b) => a + b, 0) / clean.length
        : null;
}

function valueFromSummary(payload, key, alternatives = []) {
    const summary = payload.summary || {};

    for (const name of [key, ...alternatives]) {
        const value = Number(summary[name]);

        if (Number.isFinite(value)) {
            return value;
        }
    }

    return null;
}

function summarizeFile(file) {
    const payload = readJson(file);
    const metadata = payload.metadata || {};
    const summary = payload.summary || {};
    const results = payload.results || [];

    return {
        file: path.basename(file),
        profile:
            metadata.profile ||
            metadata.trace ||
            "",
        algorithm:
            metadata.algo ||
            metadata.algorithm ||
            "",
        seed:
            Number(metadata.seed),
        samples:
            results.length,
        qoe_version:
            metadata.qoe_objective_version ||
            summary.qoe_objective_version ||
            "",
        mean_qoe:
            valueFromSummary(
                payload,
                "mean_qoe",
                ["avgQoe", "meanQoE"]
            ),
        mean_interval_qoe:
            valueFromSummary(
                payload,
                "mean_interval_qoe",
                ["avgQoe", "meanQoE"]
            ),
        mean_bitrate:
            valueFromSummary(
                payload,
                "mean_bitrate",
                ["avgBitrate", "avg_bitrate"]
            ),
        mean_buffer:
            valueFromSummary(
                payload,
                "mean_buffer",
                ["avgBuffer", "avg_buffer"]
            ),
        stalls:
            valueFromSummary(
                payload,
                "total_stalls",
                ["stalls"]
            ),
        stall_duration_s:
            valueFromSummary(
                payload,
                "total_stall_duration_s",
                ["stallDuration"]
            ),
        switches:
            valueFromSummary(
                payload,
                "total_switches",
                ["switches"]
            ),
        hls_warnings:
            Number(metadata.hls_warnings) ||
            Math.max(
                0,
                ...results.map(item =>
                    Number(item.hlsWarningCount) || 0
                )
            ),
        hls_fatal:
            Number(metadata.hls_fatal_errors) ||
            Math.max(
                0,
                ...results.map(item =>
                    Number(item.hlsFatalCount) || 0
                )
            ),
        hls_abr_overrides:
            Number(metadata.hls_default_abr_overrides) ||
            Math.max(
                0,
                ...results.map(item =>
                    Number(item.hlsDefaultAbrOverrideCount) || 0
                )
            )
    };
}

function aggregateRows(rows) {
    const groups = new Map();

    for (const row of rows) {
        const key = `${row.profile}|${row.algorithm}`;

        if (!groups.has(key)) {
            groups.set(key, []);
        }

        groups.get(key).push(row);
    }

    return [...groups.entries()].map(([key, items]) => {
        const [profile, algorithm] = key.split("|");

        return {
            profile,
            algorithm,
            runs: items.length,
            seeds: [...new Set(items.map(item => item.seed))]
                .sort((a, b) => a - b),
            samples: mean(items.map(item => item.samples)),
            mean_qoe: mean(items.map(item => item.mean_qoe)),
            mean_interval_qoe:
                mean(items.map(item => item.mean_interval_qoe)),
            mean_bitrate:
                mean(items.map(item => item.mean_bitrate)),
            mean_buffer:
                mean(items.map(item => item.mean_buffer)),
            stalls:
                mean(items.map(item => item.stalls)),
            stall_duration_s:
                mean(items.map(item => item.stall_duration_s)),
            switches:
                mean(items.map(item => item.switches)),
            hls_warnings:
                mean(items.map(item => item.hls_warnings)),
            hls_fatal:
                mean(items.map(item => item.hls_fatal)),
            hls_abr_overrides:
                mean(items.map(item => item.hls_abr_overrides))
        };
    });
}

function compare(aggregates) {
    const profiles = [...new Set(
        aggregates.map(row => row.profile)
    )].sort();

    return profiles.map(profile => {
        const byAlgorithm = Object.fromEntries(
            aggregates
                .filter(row => row.profile === profile)
                .map(row => [row.algorithm, row])
        );

        const advanced = PROPOSED
            .map(name => byAlgorithm[name])
            .find(Boolean);
        const bestBaseline = BASELINES
            .map(name => byAlgorithm[name])
            .filter(Boolean)
            .sort((a, b) =>
                (b.mean_qoe || 0) - (a.mean_qoe || 0)
            )[0];

        const improvement =
            advanced &&
            bestBaseline &&
            bestBaseline.mean_qoe > 0
                ? (
                    (advanced.mean_qoe - bestBaseline.mean_qoe) /
                    bestBaseline.mean_qoe
                ) * 100
                : null;

        const target =
            evaluateTarget(
                profile,
                improvement
            );

        return {
            profile,
            difficulty:
                target.difficulty,
            target:
                target.label,
            required_improvement_pct:
                target.requiredImprovementPct,
            advanced_qoe:
                advanced?.mean_qoe ?? null,
            best_baseline_algorithm:
                bestBaseline?.algorithm ?? null,
            best_baseline_qoe:
                bestBaseline?.mean_qoe ?? null,
            ml_improvement_pct:
                improvement,
            target_pass:
                target.pass,
            easy_close:
                target.close,
            advanced_stall_duration_s:
                advanced?.stall_duration_s ?? null,
            baseline_stall_duration_s:
                bestBaseline?.stall_duration_s ?? null,
            advanced_switches:
                advanced?.switches ?? null,
            baseline_switches:
                bestBaseline?.switches ?? null
        };
    });
}

function groupSummary(comparisons) {
    const out = {};

    for (const difficulty of ["easy", "medium", "hard"]) {
        const rows = comparisons.filter(row =>
            row.difficulty === difficulty &&
            row.ml_improvement_pct != null
        );
        const passing = rows.filter(row =>
            row.target_pass
        ).length;

        out[difficulty] = {
            traces: rows.length,
            passing,
            fair_win_rate:
                rows.length
                    ? passing / rows.length
                    : null,
            mean_improvement_pct:
                mean(rows.map(row => row.ml_improvement_pct)),
            mean_qoe_delta:
                mean(rows.map(row =>
                    row.advanced_qoe - row.best_baseline_qoe
                ))
        };
    }

    return out;
}

function main() {
    const resultsDir = arg("results-dir");
    const output = arg("output");

    if (!resultsDir || !output) {
        throw new Error(
            "Usage: node scripts/write_result_artifacts.js --results-dir=DIR --output=FILE [--label=...]"
        );
    }

    const files = fs.readdirSync(resultsDir)
        .filter(file => /^R.*\.json$/.test(file))
        .map(file => path.join(resultsDir, file))
        .sort();

    const rows = files
        .map(summarizeFile)
        .filter(row =>
            row.profile &&
            row.algorithm
        );

    const aggregates = aggregateRows(rows);
    const comparisons = compare(aggregates);
    const summary = groupSummary(comparisons);

    const payload = {
        label: arg("label", "unnamed"),
        timestamp_utc: new Date().toISOString(),
        estimated: boolArg("estimated", true),
        results_dir: resultsDir,
        commands_used: arg("command", "")
            ? [arg("command")]
            : [],
        runtime_sec:
            numberArg("runtime-sec", 0),
        scenario_count:
            new Set(rows.map(row => row.profile)).size,
        sample_count:
            rows.reduce(
                (sum, row) => sum + row.samples,
                0
            ),
        result_file_count:
            rows.length,
        summary,
        comparisons,
        aggregates
    };

    fs.mkdirSync(
        path.dirname(output),
        {
            recursive: true
        }
    );

    fs.writeFileSync(
        output,
        JSON.stringify(payload, null, 2) + "\n"
    );

    console.log(`wrote ${output}`);
}

main();
