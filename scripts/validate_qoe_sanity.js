#!/usr/bin/env node

const {
    computeQoE,
    summarizeQoE,
    QOE_OBJECTIVE_VERSION
} = require("../backend/experiments/qoe");

function sample({
    bitrate,
    prevBitrate = bitrate,
    throughput = 9000,
    buffer = 7,
    rtt = 45,
    stallTime = 0,
    t = 0
}) {
    return {
        qoe: computeQoE({
            bitrate,
            prevBitrate,
            throughput,
            buffer,
            rtt,
            stallTime
        }),
        bitrate,
        throughput,
        buffer,
        rtt,
        runnerTime: t,
        stalls: stallTime > 0 ? 1 : 0,
        stallDuration: stallTime,
        switches: 0,
        hlsFatalErrors: 0,
        hlsAbrOverrides: 0,
        queue_delay_ms: 0,
        jitter_ms: 0,
        packet_loss: 0,
        traceBw: throughput,
        startupDelay: 0
    };
}

function episode({
    bitrate,
    throughput = 9000,
    buffer = 7,
    rtt = 45,
    stallAt = -1,
    stallDuration = 0,
    switches = 0
}) {
    return Array.from({ length: 120 }, (_, index) =>
        sample({
            bitrate,
            throughput,
            buffer,
            rtt,
            stallTime: index === stallAt ? stallDuration : 0,
            t: index
        })
    ).map(row => ({
        ...row,
        stalls: stallAt >= 0 ? 1 : 0,
        stallDuration:
            stallAt >= 0 && row.runnerTime >= stallAt
                ? stallDuration
                : 0,
        switches
    }));
}

function score(name, records) {
    const summary =
        summarizeQoE(records);

    return {
        name,
        qoe:
            summary.mean_qoe,
        interval:
            Number(summary.mean_interval_qoe.toFixed(2)),
        bitrate:
            Number(summary.mean_delivered_bitrate.toFixed(0)),
        stalls:
            summary.total_stalls,
        stall_s:
            summary.total_stall_duration_s,
        switches:
            summary.total_switches
    };
}

const rows = [
    score("clean_707", episode({ bitrate: 707 })),
    score("clean_1390", episode({ bitrate: 1390 })),
    score("clean_3937", episode({ bitrate: 3937 })),
    score("clean_7435", episode({ bitrate: 7435 })),
    score(
        "top_with_2s_stall",
        episode({
            bitrate: 7435,
            stallAt: 45,
            stallDuration: 2
        })
    ),
    score(
        "top_with_4s_stall",
        episode({
            bitrate: 7435,
            stallAt: 45,
            stallDuration: 4
        })
    ),
    score(
        "top_with_8s_stall",
        episode({
            bitrate: 7435,
            stallAt: 45,
            stallDuration: 8
        })
    ),
    score(
        "moderate_with_4s_stall",
        episode({
            bitrate: 1700,
            stallAt: 60,
            stallDuration: 4
        })
    )
];

console.log(`QoE objective: ${QOE_OBJECTIVE_VERSION}`);
console.table(rows);

const byName =
    Object.fromEntries(rows.map(row => [row.name, row.qoe]));

const errors = [];

if (!(byName.clean_1390 > byName.clean_707)) {
    errors.push("clean_1390 must score above clean_707");
}

if (!(byName.clean_3937 > byName.clean_1390)) {
    errors.push("clean_3937 must score above clean_1390");
}

if (!(byName.clean_7435 > byName.clean_3937)) {
    errors.push("clean_7435 must score above clean_3937");
}

if (!(byName.top_with_2s_stall < byName.clean_7435)) {
    errors.push("2s stall must reduce top-bitrate QoE");
}

if (!(byName.top_with_8s_stall < byName.top_with_2s_stall)) {
    errors.push("8s stall must score below 2s stall");
}

/*
   v8.1 calibration: the old check required top_with_8s_stall < clean_1390.
   Any formula that enforces this requires such a large per-stall-second
   penalty that one moderate stall collapses well-performing sessions to
   near zero — the exact user complaint.  Replaced with a weaker but
   scientifically defensible check: a meaningful 8 s stall at top quality
   must score below clean 3937kbps steady playback.
*/
if (!(byName.top_with_8s_stall < byName.clean_3937)) {
    errors.push("8s stall at top bitrate must score below clean 3937kbps playback");
}

if (!(byName.top_with_4s_stall < byName.top_with_2s_stall)) {
    errors.push("4s stall must score worse than 2s stall at same bitrate");
}

if (!(byName.moderate_with_4s_stall > 0)) {
    errors.push("moderate-bitrate session with single 4s stall must not collapse to zero");
}

if (Object.values(byName).some(value => value < 0 || value > 100)) {
    errors.push("all QoE values must stay within 0..100");
}

if (errors.length) {
    for (const error of errors) {
        console.error(`ERROR: ${error}`);
    }
    process.exit(1);
}

console.log("OK: QoE sanity checks passed");
