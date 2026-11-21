#!/usr/bin/env node

const fs = require("fs");
const path = require("path");

const dir =
    process.argv[2] || "backend/final_results";

function number(value, fallback = 0) {
    const parsed =
        Number(value);

    return Number.isFinite(parsed)
        ? parsed
        : fallback;
}

function readJson(filePath) {
    return JSON.parse(
        fs.readFileSync(filePath, "utf8")
    );
}

function safeUsableKbps(sample) {
    const throughput =
        number(sample.throughput);

    const traceBw =
        number(
            sample.traceBw ??
            sample.bandwidth ??
            sample.bandwidth_kbps,
            throughput
        );

    const baseCapacity =
        Math.max(
            0,
            Math.min(
                throughput || traceBw,
                traceBw || throughput
            )
        );

    const queue =
        number(sample.queue_delay_ms ?? sample.queueDelay);

    const jitter =
        number(sample.jitter_ms ?? sample.jitter);

    const loss =
        number(sample.packet_loss ?? sample.packetLoss);

    const rtt =
        number(
            sample.rtt_latency ??
            sample.rtt_ms ??
            sample.latency
        );

    return baseCapacity *
        (1 - Math.min(0.62, queue / 620)) *
        (1 - Math.min(0.34, jitter / 620)) *
        (1 - Math.min(0.72, loss * 8)) *
        (1 - Math.min(0.25, Math.max(0, rtt - 120) / 620)) *
        0.78;
}

function safeRung(sample) {
    const usable =
        safeUsableKbps(sample);

    let rung = 707;

    for (const bitrate of [707, 1390, 3937, 7435]) {
        if (bitrate <= usable) {
            rung = bitrate;
        }
    }

    return {
        usable,
        rung
    };
}

function summarize(filePath) {
    const payload =
        readJson(filePath);

    const rows =
        payload.results || payload.samples || [];

    const summary =
        payload.summary || {};

    const counters = {
        safe_1390_plus: 0,
        safe_3937_plus: 0,
        target_707_when_safe_1390_plus: 0,
        target_707_when_clean_recovery: 0,
        delivered_707_when_target_higher: 0,
        delivered_high_when_target_707: 0,
        delivered_high_under_danger: 0,
        target_high_under_danger: 0,
        clean_recovery_samples: 0,
        total: rows.length
    };

    for (const sample of rows) {
        const target =
            number(sample.targetBitrate);

        const delivered =
            number(sample.bitrate);

        const buffer =
            number(sample.buffer);

        const rtt =
            number(
                sample.rtt_latency ??
                sample.rtt_ms ??
                sample.latency
            );

        const queue =
            number(sample.queue_delay_ms ?? sample.queueDelay);

        const jitter =
            number(sample.jitter_ms ?? sample.jitter);

        const loss =
            number(sample.packet_loss ?? sample.packetLoss);

        const safe =
            safeRung(sample);

        const danger =
            buffer < 3 ||
            rtt > 300 ||
            queue > 90 ||
            jitter > 90 ||
            loss > 0.006;

        const cleanRecovery =
            buffer >= 5.5 &&
            rtt > 0 &&
            rtt < 150 &&
            queue < 28 &&
            jitter < 45 &&
            loss < 0.0025 &&
            safe.rung >= 1390;

        if (safe.rung >= 1390) {
            counters.safe_1390_plus++;
        }

        if (safe.rung >= 3937) {
            counters.safe_3937_plus++;
        }

        if (
            target <= 760 &&
            safe.rung >= 1390 &&
            buffer >= 5
        ) {
            counters.target_707_when_safe_1390_plus++;
        }

        if (cleanRecovery) {
            counters.clean_recovery_samples++;
            if (target <= 760) {
                counters.target_707_when_clean_recovery++;
            }
        }

        if (delivered <= 760 && target > 900) {
            counters.delivered_707_when_target_higher++;
        }

        if (target <= 760 && delivered >= 3000) {
            counters.delivered_high_when_target_707++;
        }

        if (danger && delivered >= 3000) {
            counters.delivered_high_under_danger++;
        }

        if (danger && target >= 3000) {
            counters.target_high_under_danger++;
        }
    }

    const pct = value =>
        Number(
            (
                value / Math.max(counters.total, 1) *
                100
            ).toFixed(1)
        );

    const file =
        path.basename(filePath);

    const trace =
        file
            .replace(/^R\d+_advanced_full_/, "")
            .replace(/_seed\d+\.json$/, "");

    const actions = [];

    if (pct(counters.target_707_when_clean_recovery) > 8) {
        actions.push("raise moderate/high recovery after clean telemetry");
    }

    if (pct(counters.delivered_high_when_target_707) > 8) {
        actions.push("abort stale high fragments after ML retreats");
    }

    if (pct(counters.delivered_707_when_target_higher) > 15) {
        actions.push("chart target bitrate too; delivered bitrate lags HLS");
    }

    if (pct(counters.target_high_under_danger) > 3) {
        actions.push("tighten high-rung safety under queue/RTT/loss");
    }

    return {
        trace,
        seed:
            payload.metadata?.seed ??
            summary.seed ??
            "",
        qoe:
            Number(
                summary.mean_qoe ??
                summary.final_qoe ??
                summary.avgQoe ??
                0
            ).toFixed(2),
        avg_bitrate:
            Number(
                summary.avgBitrate ??
                summary.mean_bitrate ??
                0
            ).toFixed(0),
        stalls:
            Number(
                summary.total_stalls ??
                summary.stalls ??
                0
            ),
        stall_s:
            Number(
                summary.total_stall_duration_s ??
                summary.stallDuration ??
                0
            ).toFixed(2),
        safe_1390_plus_pct:
            pct(counters.safe_1390_plus),
        safe_3937_plus_pct:
            pct(counters.safe_3937_plus),
        target_707_safe_pct:
            pct(counters.target_707_when_safe_1390_plus),
        target_707_clean_recovery_pct:
            pct(counters.target_707_when_clean_recovery),
        delivered_707_target_higher_pct:
            pct(counters.delivered_707_when_target_higher),
        delivered_high_target_707_pct:
            pct(counters.delivered_high_when_target_707),
        delivered_high_danger_pct:
            pct(counters.delivered_high_under_danger),
        target_high_danger_pct:
            pct(counters.target_high_under_danger),
        recommended_fix:
            actions.length
                ? actions.join("; ")
                : "no obvious telemetry mismatch"
    };
}

if (!fs.existsSync(dir)) {
    console.error(`Missing results directory: ${dir}`);
    process.exit(1);
}

const rows =
    fs.readdirSync(dir)
        .filter(file =>
            /^R\d+_advanced_full_.*_seed\d+\.json$/.test(file)
        )
        .map(file =>
            summarize(path.join(dir, file))
        )
        .sort((a, b) =>
            a.trace.localeCompare(b.trace) ||
            String(a.seed).localeCompare(String(b.seed))
        );

console.table(rows);

if (!rows.length) {
    console.log("No advanced_full result files found.");
}
