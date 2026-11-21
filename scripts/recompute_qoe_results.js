#!/usr/bin/env node

const fs = require("fs");
const path = require("path");

const {
    computeQoE,
    QOE_OBJECTIVE_VERSION,
    summarizeQoE
} = require("../backend/experiments/qoe");

const sourceDir =
    process.argv[2] ||
    path.join(
        process.cwd(),
        "backend",
        "prev_results"
    );

const destDir =
    process.argv[3] ||
    path.join(
        process.cwd(),
        "backend",
        "final_results"
    );

function readJson(file) {
    return JSON.parse(
        fs.readFileSync(file, "utf8")
    );
}

function average(records, field) {
    if (!records.length) {
        return 0;
    }

    return records.reduce(
        (sum, item) =>
            sum + (Number(item[field]) || 0),
        0
    ) / records.length;
}

function toQoERecords(records) {
    return records.map((item, index) => ({
        qoe:
            Number(item.qoe) || 0,
        bitrate:
            Number(item.bitrate) || 0,
        buffer:
            Number(item.buffer) || 0,
        throughput:
            Number(item.throughput) || 0,
        stalls:
            Number(
                item.total_stall_events ??
                item.stalls
            ) || 0,
        switches:
            Number(item.switches) || 0,
        stallDuration:
            Number(
                item.total_stall_duration_s ??
                item.stallDuration
            ) || 0,
        hlsFatalErrors:
            Number(
                item.hls_fatal_count ??
                item.hlsFatalCount ??
                item.hlsFatalErrors
            ) || 0,
        hlsAbrOverrides:
            Number(
                item.hlsDefaultAbrOverrideCount ??
                item.hls_abr_overrides
            ) || 0,
        targetBitrate:
            Number(item.targetBitrate) || 0,
        traceBw:
            Number(item.traceBw) || 0,
        rtt:
            Number(item.rtt_latency ?? item.latency) || 0,
        queue_delay_ms:
            Number(item.queue_delay_ms) || 0,
        packet_loss:
            Number(item.packet_loss) || 0,
        startupDelay:
            Number(item.startup_delay_s) || 0,
        runnerTime:
            Number(
                item.runnerTime ??
                item.expTime ??
                index
            ) || index
    }));
}

function recomputeSampleQoE(records) {
    let previousBitrate = 0;
    let previousStallDuration = 0;

    return records.map((item, index) => {
        const bitrate =
            Number(item.bitrate) || 0;

        const totalStallDuration =
            Number(
                item.total_stall_duration_s ??
                item.stallDuration
            ) || 0;

        const stallTime =
            Math.max(
                0,
                totalStallDuration -
                previousStallDuration
            );

        const prevBitrate =
            index === 0
                ? Number(item.prevBitrate ?? item.previousBitrate ?? bitrate) || bitrate
                : previousBitrate || bitrate;

        const qoe =
            computeQoE({
                bitrate,
                prevBitrate,
                throughput:
                    Number(item.throughput) || 0,
                buffer:
                    Number(item.buffer) || 0,
                rtt:
                    Number(
                        item.rtt_latency ??
                        item.latency ??
                        item.rtt
                    ) || 0,
                stallTime
            });

        previousBitrate =
            bitrate || previousBitrate;

        previousStallDuration =
            Math.max(
                previousStallDuration,
                totalStallDuration
            );

        return {
            ...item,
            qoe
        };
    });
}

function buildSummary(records) {
    const qoeSummary =
        summarizeQoE(
            toQoERecords(records)
        );

    return {
        samples:
            records.length,

        avgQoe:
            qoeSummary.mean_interval_qoe,

        mean_qoe:
            qoeSummary.mean_qoe,

        final_qoe:
            qoeSummary.final_qoe,

        session_qoe:
            qoeSummary.session_qoe,

        mean_interval_qoe:
            qoeSummary.mean_interval_qoe,

        qoe_objective_version:
            QOE_OBJECTIVE_VERSION,

        qoe_penalties:
            qoeSummary.qoe_penalties,

        ...qoeSummary,

        avgBitrate:
            average(records, "bitrate"),

        mean_bitrate:
            average(records, "bitrate"),

        avgBuffer:
            average(records, "buffer"),

        mean_buffer:
            average(records, "buffer"),

        avgThroughput:
            average(records, "throughput"),

        mean_throughput:
            average(records, "throughput"),

        avgLatency:
            average(records, "rtt_latency"),

        mean_rtt:
            average(records, "rtt_latency"),

        avgInference:
            average(records, "inference"),

        mean_inference_latency:
            average(records, "inference"),

        avgCpu:
            average(records, "cpu"),

        avgRam:
            average(records, "ram"),

        stalls:
            qoeSummary.total_stalls,

        total_stalls:
            qoeSummary.total_stalls,

        stallDuration:
            qoeSummary.total_stall_duration_s,

        total_stall_duration_s:
            qoeSummary.total_stall_duration_s,

        rebuffer_ratio:
            qoeSummary.rebuffer_ratio,

        switches:
            qoeSummary.total_switches,

        total_switches:
            qoeSummary.total_switches
    };
}

function recomputeFile(sourceFile, destinationFile) {
    const payload = readJson(sourceFile);
    const records =
        recomputeSampleQoE(
            payload.results || []
        );

    payload.metadata = {
        ...(payload.metadata || {}),
        qoe_objective_version:
            QOE_OBJECTIVE_VERSION,
        qoe_recomputed_at:
            new Date().toISOString(),
        qoe_recomputed_from:
            path.resolve(sourceFile)
    };

    payload.summary =
        buildSummary(records);

    payload.results =
        records;

    if (payload.server_finalized_summary) {
        payload.server_finalized_summary = {
            ...payload.server_finalized_summary,
            mean_qoe:
                payload.summary.mean_qoe,
            final_qoe:
                payload.summary.final_qoe,
            session_qoe:
                payload.summary.session_qoe,
            mean_interval_qoe:
                payload.summary.mean_interval_qoe,
            qoe_objective_version:
                QOE_OBJECTIVE_VERSION,
            qoe_penalties:
                payload.summary.qoe_penalties,
            qoe_0_100_v7_balanced_opportunity:
                payload.summary.qoe_0_100_v7_balanced_opportunity,
            qoe_0_100_v6_publication:
                payload.summary.qoe_0_100_v6_publication,
            mean_delivered_bitrate:
                payload.summary.mean_delivered_bitrate,
            percent_time_at_707:
                payload.summary.percent_time_at_707,
            percent_time_at_top_bitrate:
                payload.summary.percent_time_at_top_bitrate,
            safe_upgrade_opportunity_count:
                payload.summary.safe_upgrade_opportunity_count,
            safe_upgrade_capture_rate:
                payload.summary.safe_upgrade_capture_rate,
            missed_safe_upgrade_count:
                payload.summary.missed_safe_upgrade_count,
            recovery_responsiveness_score:
                payload.summary.recovery_responsiveness_score,
            stall_seconds:
                payload.summary.stall_seconds,
            rebuffer_events:
                payload.summary.rebuffer_events,
            hlsFatalErrors:
                payload.summary.hlsFatalErrors,
            hls_abr_overrides:
                payload.summary.hls_abr_overrides,
            bitrate_switch_count:
                payload.summary.bitrate_switch_count,
            large_downswitch_count:
                payload.summary.large_downswitch_count,
            total_stalls:
                payload.summary.total_stalls,
            total_stall_duration_s:
                payload.summary.total_stall_duration_s,
            rebuffer_ratio:
                payload.summary.rebuffer_ratio,
            total_switches:
                payload.summary.total_switches,
            qoe_recomputed_from_runner_results:
                true
        };
    }

    fs.writeFileSync(
        destinationFile,
        `${JSON.stringify(payload, null, 2)}\n`
    );

    return payload.summary;
}

function main() {
    if (!fs.existsSync(sourceDir)) {
        throw new Error(
            `Missing source directory: ${sourceDir}`
        );
    }

    fs.mkdirSync(
        destDir,
        {
            recursive: true
        }
    );

    const files =
        fs.readdirSync(sourceDir)
            .filter(file => file.endsWith(".json"))
            .sort();

    const rows = [];

    for (const file of files) {
        const sourceFile =
            path.join(sourceDir, file);

        const destinationFile =
            path.join(destDir, file);

        const summary =
            recomputeFile(
                sourceFile,
                destinationFile
            );

        rows.push({
            file,
            mean_qoe:
                summary.mean_qoe.toFixed(2),
            interval_qoe:
                summary.mean_interval_qoe.toFixed(2),
            stalls:
                summary.total_stalls,
            stall_s:
                summary.total_stall_duration_s.toFixed(2),
            switches:
                summary.total_switches
        });
    }

    console.log(
        `Recomputed ${rows.length} result files with ${QOE_OBJECTIVE_VERSION}`
    );
    console.log(
        `Source: ${path.resolve(sourceDir)}`
    );
    console.log(
        `Destination: ${path.resolve(destDir)}`
    );
    console.table(rows);
}

main();
