#!/usr/bin/env node

const fs = require("fs");
const path = require("path");

const resultsDir =
    process.argv[2] ||
    path.join(process.cwd(), "backend", "final_results");

const strict =
    process.argv.includes("--strict");

function readJson(file) {
    return JSON.parse(
        fs.readFileSync(file, "utf8")
    );
}

function maxField(rows, field) {
    return rows.reduce(
        (best, row) =>
            Math.max(best, Number(row[field]) || 0),
        0
    );
}

function finalSources(payload) {
    const metadata =
        payload.metadata || {};

    const results =
        payload.results || [];

    const final =
        results[results.length - 1] || {};

    return (
        metadata.level_switch_sources ||
        final.levelSwitchSourceCounts ||
        {}
    );
}

function main() {
    if (!fs.existsSync(resultsDir)) {
        console.error(`ERROR: missing results directory: ${resultsDir}`);
        process.exit(1);
    }

    const files =
        fs.readdirSync(resultsDir)
            .filter(file => file.endsWith(".json"))
            .filter(file => file !== "run_manifest.json")
            .sort();

    if (!files.length) {
        console.error(`ERROR: no result JSON files in ${resultsDir}`);
        process.exit(1);
    }

    const rows =
        files.map(file => {
            const payload =
                readJson(path.join(resultsDir, file));

            const metadata =
                payload.metadata || {};

            const results =
                payload.results || [];

            const sources =
                finalSources(payload);

            const hlsDefaultAbrOverrides =
                Number(
                    metadata.hls_default_abr_overrides ??
                    maxField(results, "hlsDefaultAbrOverrideCount")
                ) || 0;

            const hlsLevelDriftGuards =
                Number(
                    metadata.hls_level_drift_guards ??
                    maxField(results, "hlsLevelDriftGuardCount")
                ) || 0;

            const hlsManualLevelDrifts =
                Number(
                    metadata.hls_manual_level_drifts ??
                    maxField(results, "hlsManualLevelDriftCount")
                ) || 0;

            const hlsAutoLevelSamples =
                Number(
                    metadata.hls_auto_level_samples ??
                    results.filter(item =>
                        Number(item.hlsAutoLevelEnabled || 0) > 0
                    ).length
                ) || 0;

            const safe =
                hlsDefaultAbrOverrides === 0 &&
                hlsAutoLevelSamples === 0;

            return {
                file,
                profile:
                    metadata.profile || "",
                algorithm:
                    metadata.algo ||
                    metadata.algorithm ||
                    "",
                default_abr:
                    hlsDefaultAbrOverrides,
                auto_samples:
                    hlsAutoLevelSamples,
                drift_guards:
                    hlsLevelDriftGuards,
                manual_drifts:
                    hlsManualLevelDrifts,
                startup:
                    Number(sources.startup || 0),
                selected_algorithm:
                    Number(sources.selected_algorithm || 0),
                transition_lag:
                    Number(sources.algorithm_transition_lag || 0),
                buffered_playback:
                    Number(sources.buffered_playback_level || 0),
                emergency:
                    Number(sources.hls_emergency_recovery || 0),
                unknown:
                    Number(sources.unknown || 0),
                status:
                    safe ? "OK" : "CHECK"
            };
        });

    console.log(`HLS control attribution directory: ${resultsDir}`);
    console.log(`Files: ${rows.length}`);
    console.table(rows);

    const unsafe =
        rows.filter(row => row.status !== "OK");

    if (unsafe.length) {
        console.error(
            `HLS control attribution needs review: ${unsafe.length} files have true default ABR or auto-level samples.`
        );

        if (strict) {
            process.exit(1);
        }
    } else {
        console.log(
            "OK: no true hls.js default ABR control detected in result attribution."
        );
    }
}

main();
