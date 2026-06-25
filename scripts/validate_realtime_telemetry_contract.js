#!/usr/bin/env node

const fs = require("fs");
const path = require("path");

// Accept the current canonical name and its backward-compatible aliases.
const ACCEPTED_QOE_VERSIONS = [
    "qoe_0_100_v9_survival",
    "qoe_0_100_v8_standard",
    "qoe_0_100_v7_balanced_opportunity",
    "qoe_0_100_v6_publication"
];
const EXPECTED_QOE = ACCEPTED_QOE_VERSIONS[0];

const EXPECTED_SAMPLES =
    Number(process.env.EXPECTED_SAMPLES || 120);

const TRAINING_ONLY_KEY_PATTERN =
    /(oracle|lookahead|future_qoe|action_value_target|rebuffer_risk_target|safe_upgrade_target|teacher)/i;

const REQUIRED_SAMPLE_GROUPS = {
    timing:
        ["sample_index", "runnerTime", "expTime", "t"],
    network:
        ["traceBw", "traceLatency", "queue_delay_ms", "jitter_ms", "packet_loss", "cross_traffic"],
    playback:
        ["buffer", "raw_buffer_s", "rtt_latency", "qoe", "startup_completed"],
    bitrate:
        ["delivered_bitrate", "deliveredBitrate", "target_bitrate", "targetBitrate", "algorithm_target_bitrate", "algorithmTargetBitrate"],
    control:
        ["lastAlgorithmLevel", "lastAlgorithmBitrate", "lastAlgorithmDecisionSource"],
    hls:
        ["hlsFatalCount", "hls_fatal_count", "hlsDefaultAbrOverrideCount"]
};

function collectFiles(target) {
    if (!fs.existsSync(target)) {
        throw new Error(`missing path: ${target}`);
    }

    const stat =
        fs.statSync(target);

    if (stat.isFile()) {
        return [target];
    }

    return fs.readdirSync(target)
        .filter(file => file.endsWith(".json"))
        .filter(file => file !== "run_manifest.json")
        .map(file => path.join(target, file))
        .sort();
}

function number(value, fallback = 0) {
    const numeric =
        Number(value);

    return Number.isFinite(numeric)
        ? numeric
        : fallback;
}

function hasAny(row, keys) {
    return keys.some(key =>
        Object.prototype.hasOwnProperty.call(row, key)
    );
}

function flattenKeys(value, prefix = "", out = []) {
    if (!value || typeof value !== "object") {
        return out;
    }

    for (const key of Object.keys(value)) {
        const full =
            prefix
                ? `${prefix}.${key}`
                : key;

        out.push(full);

        if (
            value[key] &&
            typeof value[key] === "object" &&
            !Array.isArray(value[key])
        ) {
            flattenKeys(value[key], full, out);
        }
    }

    return out;
}

function validatePayload(file) {
    const payload =
        JSON.parse(fs.readFileSync(file, "utf8"));

    const metadata =
        payload.metadata || {};

    const summary =
        payload.summary || {};

    const rows =
        payload.results ||
        payload.timeline ||
        [];

    const errors = [];
    const warnings = [];

    const qoeVersion =
        metadata.qoe_objective_version ||
        summary.qoe_objective_version;

    if (!ACCEPTED_QOE_VERSIONS.includes(qoeVersion)) {
        errors.push(`QoE version ${qoeVersion || "(missing)"} not in ${ACCEPTED_QOE_VERSIONS.join(", ")}`);
    }

    if (rows.length !== EXPECTED_SAMPLES) {
        errors.push(`sample count ${rows.length} != ${EXPECTED_SAMPLES}`);
    }

    const allKeys =
        flattenKeys(payload);

    const leakedKeys =
        allKeys.filter(key =>
            TRAINING_ONLY_KEY_PATTERN.test(key)
        );

    if (leakedKeys.length) {
        errors.push(`runtime JSON contains training-only/oracle-like keys: ${leakedKeys.slice(0, 8).join(", ")}`);
    }

    let previousTime = -Infinity;
    let previousTraceIndex = -Infinity;
    let badGapCount = 0;
    let missingGroupCount = 0;
    let hlsAutoSamples = 0;
    let hlsDefaultOverrideMax = 0;
    let fatalMax = 0;
    let delivered707 = 0;
    let target707 = 0;
    let earlyAdvancedDecisionCount = 0;
    let partialModelDecisionCount = 0;

    rows.forEach((row, index) => {
        for (const [group, keys] of Object.entries(REQUIRED_SAMPLE_GROUPS)) {
            if (!hasAny(row, keys)) {
                missingGroupCount++;
                if (missingGroupCount <= 12) {
                    errors.push(`sample ${index} missing ${group} telemetry (${keys.join("|")})`);
                }
            }
        }

        const t =
            number(
                row.sample_index ??
                row.runnerTime ??
                row.expTime ??
                row.t,
                NaN
            );

        if (!Number.isFinite(t)) {
            errors.push(`sample ${index} missing finite experiment time`);
        } else if (t <= previousTime) {
            errors.push(`sample ${index} non-monotonic experiment time ${t} after ${previousTime}`);
        }

        previousTime =
            Number.isFinite(t)
                ? t
                : previousTime;

        const traceIndex =
            number(row.traceIndex ?? row.trace_index, NaN);

        if (!Number.isFinite(traceIndex)) {
            errors.push(`sample ${index} missing finite traceIndex`);
        } else if (traceIndex < previousTraceIndex) {
            errors.push(`sample ${index} traceIndex moved backward ${traceIndex} after ${previousTraceIndex}`);
        }

        previousTraceIndex =
            Number.isFinite(traceIndex)
                ? traceIndex
                : previousTraceIndex;

        const delivered =
            number(row.delivered_bitrate ?? row.deliveredBitrate ?? row.bitrate, NaN);

        const target =
            number(row.target_bitrate ?? row.targetBitrate ?? row.algorithm_target_bitrate ?? row.algorithmTargetBitrate, NaN);

        const gap =
            number(row.target_delivered_gap_kbps ?? row.targetDeliveredGapKbps, target - delivered);

        if (
            Number.isFinite(delivered) &&
            Number.isFinite(target) &&
            Math.abs((target - delivered) - gap) > 2
        ) {
            badGapCount++;
        }

        if (Math.round(delivered) === 707) {
            delivered707++;
        }

        if (Math.round(target) === 707) {
            target707++;
        }

        const isAdvanced =
            /advanced/i.test(
                String(metadata.algo || metadata.algorithm || "")
            );

        if (
            isAdvanced &&
            index < Math.min(10, rows.length)
        ) {
            const decision =
                row.mlDecision ||
                row.advancedStartupBootstrap ||
                {};

            const source =
                String(
                    decision.decisionSource ||
                    row.lastAlgorithmDecisionSource ||
                    ""
                );

            const partialWindow =
                decision.partialWindow === true ||
                number(decision.partialWindowSize, 10) < 10 ||
                /early|startup|warmup|partial/i.test(source);

            const hasDecision =
                Number.isFinite(
                    number(
                        decision.finalDecision ??
                        decision.warmupDecision ??
                        row.targetBitrate ??
                        row.target_bitrate,
                        NaN
                    )
                );

            if (partialWindow && hasDecision) {
                earlyAdvancedDecisionCount++;
            }

            if (/partial_window/i.test(source)) {
                partialModelDecisionCount++;
            }
        }

        hlsAutoSamples +=
            number(row.hlsAutoLevelEnabled ?? row.hls_auto_level_enabled) > 0
                ? 1
                : 0;

        hlsDefaultOverrideMax =
            Math.max(
                hlsDefaultOverrideMax,
                number(row.hlsDefaultAbrOverrideCount ?? row.hls_default_abr_override_count)
            );

        fatalMax =
            Math.max(
                fatalMax,
                number(row.hlsFatalCount ?? row.hls_fatal_count)
            );
    });

    if (badGapCount) {
        errors.push(`${badGapCount} samples have inconsistent target-delivered gap`);
    }

    const metadataOverrides =
        number(metadata.hls_default_abr_overrides ?? summary.hls_abr_overrides);

    if (metadataOverrides > 0 || hlsDefaultOverrideMax > 0 || hlsAutoSamples > 0) {
        errors.push(
            `HLS default ABR/control ownership violation: metadata_overrides=${metadataOverrides}, sample_overrides=${hlsDefaultOverrideMax}, auto_samples=${hlsAutoSamples}`
        );
    }

    const metadataFatal =
        number(metadata.hls_fatal_errors ?? summary.hls_fatal_errors);

    if (metadataFatal > 0 || fatalMax > 0) {
        errors.push(`HLS fatal errors present: metadata=${metadataFatal}, samples=${fatalMax}`);
    }

    if (
        /advanced/i.test(String(metadata.algo || metadata.algorithm || "")) &&
        rows.length >= 10 &&
        earlyAdvancedDecisionCount === 0
    ) {
        errors.push("advanced policy has no auditable pre-10-sample decision metadata");
    }

    const lowDeliveredPct =
        rows.length
            ? (delivered707 / rows.length) * 100
            : 0;

    const lowTargetPct =
        rows.length
            ? (target707 / rows.length) * 100
            : 0;

    if (lowTargetPct > 90) {
        warnings.push(`target bitrate is 707 for ${lowTargetPct.toFixed(1)}% of samples`);
    }

    return {
        file:
            path.basename(file),
        profile:
            metadata.profile || "",
        algorithm:
            metadata.algo || metadata.algorithm || "",
        seed:
            metadata.seed ?? "",
        samples:
            rows.length,
        qoe:
            number(
                summary.qoe_0_100_v8_standard ??
                summary.mean_qoe
            ),
        delivered707:
            lowDeliveredPct,
        target707:
            lowTargetPct,
        hlsAutoSamples,
        hlsDefaultOverrideMax,
        fatalMax,
        earlyAdvancedDecisionCount,
        partialModelDecisionCount,
        errors,
        warnings
    };
}

function main() {
    const target =
        process.argv[2] ||
        path.join(process.cwd(), "backend", "final_results");

    const files =
        collectFiles(target);

    if (!files.length) {
        throw new Error(`no JSON files found under ${target}`);
    }

    const rows =
        files.map(validatePayload);

    console.log(`Realtime telemetry contract path: ${target}`);
    console.log(`Files: ${rows.length}`);
    console.table(
        rows.map(row => ({
            file:
                row.file,
            profile:
                row.profile,
            algorithm:
                row.algorithm,
            seed:
                row.seed,
            samples:
                row.samples,
            qoe:
                row.qoe.toFixed(2),
            delivered_707_pct:
                row.delivered707.toFixed(1),
            target_707_pct:
                row.target707.toFixed(1),
            hls_auto_samples:
                row.hlsAutoSamples,
            hls_abr_overrides:
                row.hlsDefaultOverrideMax,
            hls_fatal:
                row.fatalMax,
            early_decisions:
                row.earlyAdvancedDecisionCount,
            partial_model:
                row.partialModelDecisionCount,
            warnings:
                row.warnings.length,
            status:
                row.errors.length ? "FAIL" : "OK"
        }))
    );

    const failures =
        rows.filter(row => row.errors.length);

    if (failures.length) {
        for (const row of failures) {
            console.error(`\n${row.file}`);
            for (const error of row.errors.slice(0, 20)) {
                console.error(`  - ${error}`);
            }
            if (row.errors.length > 20) {
                console.error(`  ... ${row.errors.length - 20} more`);
            }
        }

        process.exit(1);
    }

    const warningRows =
        rows.filter(row => row.warnings.length);

    for (const row of warningRows) {
        console.warn(`\n${row.file}`);
        for (const warning of row.warnings) {
            console.warn(`  - warning: ${warning}`);
        }
    }

    console.log("OK: realtime telemetry is research-eligible");
}

main();
