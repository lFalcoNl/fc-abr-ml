#!/usr/bin/env node

const fs = require("fs");
const path = require("path");
const {
    QOE_OBJECTIVE_VERSION
} = require("../backend/experiments/qoe");

const resultsPath =
    process.argv[2] ||
    path.join(process.cwd(), "backend", "final_results");

const expectedSamples =
    Number(process.env.EXPECTED_SAMPLES || 30);

const requiredRecordFields = [
    "expTime",
    "traceIndex",
    "traceBw",
    "traceLatency",
    "queue_delay_ms",
    "jitter_ms",
    "packet_loss",
    "cross_traffic",
    "bitrate",
    "targetBitrate",
    "throughput",
    "buffer",
    "rtt_latency",
    "stalls",
    "switches",
    "stallDuration",
    "qoe",
    "qoe_rolling_5s",
    "qoe_trend",
    "inference_latency_ms",
    "playbackState",
    "active_buffer_gap_s",
    "buffered_range_count",
    "video_ready_state",
    "startup_completed",
    "hlsWarningCount",
    "hls_warning_count",
    "hlsFatalCount",
    "hls_fatal_count",
    "lastAlgorithmDecisionSource",
    "lastLevelSwitchSource",
    "levelSwitchSourceCounts"
];

function fail(message) {
    console.error(`ERROR: ${message}`);
    process.exit(1);
}

function readJson(file) {
    return JSON.parse(fs.readFileSync(file, "utf8"));
}

function isFiniteNumber(value) {
    return typeof value === "number" && Number.isFinite(value);
}

function validateFile(file) {
    const payload = readJson(file);
    const metadata = payload.metadata || {};
    const summary = payload.summary || {};
    const records = payload.results || [];
    const errors = [];

    if (metadata.training_only || metadata.teacher_policy) {
        errors.push("training-only teacher file appears in benchmark results");
    }

    if (!metadata.profile) {
        errors.push("missing metadata.profile");
    }

    if (!(metadata.algo || metadata.algorithm)) {
        errors.push("missing metadata algorithm");
    }

    if (metadata.seed == null) {
        errors.push("missing metadata.seed");
    }

    const qoeVersion =
        metadata.qoe_objective_version ||
        summary.qoe_objective_version;

    if (qoeVersion && qoeVersion !== QOE_OBJECTIVE_VERSION) {
        errors.push(
            `QoE version ${qoeVersion} != ${QOE_OBJECTIVE_VERSION}`
        );
    }

    if (records.length < expectedSamples) {
        errors.push(
            `too few telemetry samples: ${records.length}; expected at least ${expectedSamples}`
        );
    }

    records.forEach((record, index) => {
        for (const field of requiredRecordFields) {
            if (!(field in record)) {
                errors.push(`sample ${index} missing ${field}`);
                break;
            }
        }

        for (const field of [
            "traceBw",
            "traceLatency",
            "queue_delay_ms",
            "jitter_ms",
            "packet_loss",
            "cross_traffic",
            "bitrate",
            "targetBitrate",
            "throughput",
            "buffer",
            "rtt_latency",
            "qoe",
            "qoe_rolling_5s",
            "qoe_trend",
            "inference_latency_ms",
            "active_buffer_gap_s",
            "buffered_range_count",
            "video_ready_state",
            "startup_completed"
        ]) {
            if (field in record && !isFiniteNumber(Number(record[field]))) {
                errors.push(`sample ${index} invalid numeric field ${field}`);
                break;
            }
        }

        if (Number(record.bitrate) <= 0) {
            errors.push(`sample ${index} nonpositive bitrate`);
        }

        if (Number(record.buffer) < 0) {
            errors.push(`sample ${index} negative buffer`);
        }

        if (
            Number(record.qoe) < 0 ||
            Number(record.qoe) > 100
        ) {
            errors.push(`sample ${index} QoE outside 0..100`);
        }
    });

    const final = records[records.length - 1] || {};

    return {
        file: path.basename(file),
        profile: metadata.profile,
        algorithm: metadata.algo || metadata.algorithm,
        seed: metadata.seed,
        samples: records.length,
        qoeVersion: qoeVersion || "",
        hlsFatal:
            Number(metadata.hls_fatal_errors ?? final.hlsFatalCount ?? 0),
        hlsWarnings:
            Number(metadata.hls_warnings ?? final.hlsWarningCount ?? 0),
        hlsAbrOverrides:
            Number(
                metadata.hls_default_abr_overrides ??
                final.hlsDefaultAbrOverrideCount ??
                0
            ),
        errors
    };
}

function main() {
    if (!fs.existsSync(resultsPath)) {
        fail(`missing results path: ${resultsPath}`);
    }

    const stat = fs.statSync(resultsPath);
    const files = stat.isFile()
        ? [resultsPath]
        : fs.readdirSync(resultsPath)
            .filter(file => file.endsWith(".json"))
            .filter(file => file !== "run_manifest.json")
            .map(file => path.join(resultsPath, file))
            .sort();

    if (!files.length) {
        fail(`no result JSON files found in ${resultsPath}`);
    }

    const rows = files.map(validateFile);
    const failures = rows.filter(row => row.errors.length);

    console.log(`Validated result path: ${resultsPath}`);
    console.log(`Files: ${rows.length}`);
    console.table(
        rows.map(row => ({
            file: row.file,
            profile: row.profile,
            algorithm: row.algorithm,
            seed: row.seed,
            samples: row.samples,
            qoe: row.qoeVersion,
            hls_fatal: row.hlsFatal,
            hls_warnings: row.hlsWarnings,
            hls_abr_overrides: row.hlsAbrOverrides,
            status: row.errors.length ? "FAIL" : "OK"
        }))
    );

    if (failures.length) {
        for (const failure of failures) {
            console.error(`\n${failure.file}`);
            for (const error of failure.errors.slice(0, 20)) {
                console.error(`  - ${error}`);
            }
            if (failure.errors.length > 20) {
                console.error(`  ... ${failure.errors.length - 20} more`);
            }
        }
        process.exit(1);
    }

    console.log("OK: result files are schema-valid benchmark outputs");
}

main();
