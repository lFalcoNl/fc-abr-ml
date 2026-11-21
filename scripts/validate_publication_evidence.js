#!/usr/bin/env node

const fs = require("fs");
const path = require("path");
const {
    orderedProfiles
} = require("../backend/experiments/benchmarkTargets");

const resultsDir =
    process.argv[2] ||
    path.join(process.cwd(), "backend", "final_results");

const defaultProfiles = orderedProfiles();

function listEnv(name, fallback) {
    const value = process.env[name];

    if (!value) {
        return fallback;
    }

    return value
        .split(",")
        .map(item => item.trim())
        .filter(Boolean);
}

function fail(message) {
    console.error(`ERROR: ${message}`);
    process.exit(1);
}

function readJson(file) {
    return JSON.parse(
        fs.readFileSync(file, "utf8")
    );
}

const requiredProfiles =
    listEnv("REQUIRED_PROFILES", defaultProfiles);

const requiredAlgorithms =
    listEnv("REQUIRED_ALGORITHMS", [
        "ewma_throughput",
        "hybrid_buffer_throughput",
        "advanced_full"
    ]);

const requiredSeeds =
    listEnv("REQUIRED_SEEDS", ["7", "42", "123", "999"])
        .map(seed => Number(seed));

if (!fs.existsSync(resultsDir)) {
    fail(`missing results directory: ${resultsDir}`);
}

const files = fs.readdirSync(resultsDir)
    .filter(file => file.endsWith(".json"))
    .filter(file => file !== "run_manifest.json")
    .map(file => path.join(resultsDir, file))
    .sort();

if (!files.length) {
    fail(`no result JSON files found in ${resultsDir}`);
}

const rows = files.map(file => {
    const payload = readJson(file);
    const metadata = payload.metadata || {};
    const summary = payload.summary || {};
    const results = payload.results || [];
    const final = results[results.length - 1] || {};

    return {
        file: path.basename(file),
        profile: metadata.profile,
        algorithm: metadata.algo || metadata.algorithm,
        seed: Number(metadata.seed),
        samples: results.length,
        qoe_version:
            metadata.qoe_objective_version ||
            summary.qoe_objective_version ||
            "",
        mean_qoe: Number(summary.mean_qoe),
        hls_fatal:
            Number(metadata.hls_fatal_errors ?? final.hlsFatalCount ?? 0),
        hls_abr_overrides:
            Number(
                metadata.hls_default_abr_overrides ??
                final.hlsDefaultAbrOverrideCount ??
                0
            )
    };
});

const keySet = new Set(
    rows.map(row =>
        `${row.profile}|${row.algorithm}|${row.seed}`
    )
);

const errors = [];

for (const profile of requiredProfiles) {
    for (const seed of requiredSeeds) {
        for (const algorithm of requiredAlgorithms) {
            const key = `${profile}|${algorithm}|${seed}`;

            if (!keySet.has(key)) {
                errors.push(`missing ${key}`);
            }
        }
    }
}

for (const row of rows) {
    if (row.samples < 100) {
        errors.push(`${row.file}: too few samples for 120s publication evidence (${row.samples})`);
    }

    if (!Number.isFinite(row.mean_qoe)) {
        errors.push(`${row.file}: missing finite summary.mean_qoe`);
    }

    // Accept the current canonical name and its backward-compatible aliases.
    const acceptedQoeVersions = [
        "qoe_0_100_v9_survival",
        "qoe_0_100_v8_standard",
        "qoe_0_100_v7_balanced_opportunity",
        "qoe_0_100_v6_publication"
    ];
    if (!acceptedQoeVersions.includes(row.qoe_version)) {
        errors.push(`${row.file}: QoE version ${row.qoe_version || "(missing)"} not in ${acceptedQoeVersions.join(", ")}`);
    }

    if (row.hls_fatal > 0) {
        errors.push(`${row.file}: HLS fatal count is ${row.hls_fatal}`);
    }

    if (row.hls_abr_overrides > 0) {
        errors.push(`${row.file}: HLS default ABR override count is ${row.hls_abr_overrides}`);
    }
}

console.log(`Publication evidence directory: ${resultsDir}`);
console.log(`Files: ${rows.length}`);
console.log(`Required profiles: ${requiredProfiles.join(",")}`);
console.log(`Required algorithms: ${requiredAlgorithms.join(",")}`);
console.log(`Required seeds: ${requiredSeeds.join(",")}`);

if (errors.length) {
    console.error("Publication evidence validation failed:");

    for (const error of errors.slice(0, 80)) {
        console.error(`- ${error}`);
    }

    if (errors.length > 80) {
        console.error(`... ${errors.length - 80} more`);
    }

    process.exit(1);
}

console.log("OK: publication evidence matrix is complete and comparable");
