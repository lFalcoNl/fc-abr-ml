#!/usr/bin/env node

const baseUrl =
    (process.argv[2] || process.env.BASE_URL || "http://127.0.0.1:4000")
        .replace(/\/$/, "");

async function request(path, options = {}) {
    const response = await fetch(`${baseUrl}${path}`, options);
    const text = await response.text();
    let body = null;

    try {
        body = text ? JSON.parse(text) : null;
    } catch {
        body = text;
    }

    if (!response.ok) {
        throw new Error(
            `${path} returned HTTP ${response.status}: ${text.slice(0, 180)}`
        );
    }

    return body;
}

async function main() {
    const health = await request("/health");

    if (health.status !== "OK") {
        throw new Error("/health did not return status=OK");
    }

    const status = await request("/api/server-status");

    for (const field of ["cpu_percent", "ram_percent"]) {
        if (!Number.isFinite(Number(status[field]))) {
            throw new Error(`/api/server-status missing numeric ${field}`);
        }
    }

    const trace = await request("/api/defaultTrace?profile=stable_wifi_easy&seed=42");

    if (
        trace.type !== "stable_wifi_easy" ||
        !Number.isFinite(Number(trace.seed)) ||
        !Array.isArray(trace.data) ||
        trace.data.length !== 120
    ) {
        throw new Error("/api/defaultTrace returned invalid trace payload");
    }

    await request("/api/stress", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            action: "stop"
        })
    });

    const experimentId =
        `smoke_${Date.now()}`;

    await request("/api/experiment/start", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            experiment_id: experimentId
        })
    });

    await request("/api/clientMetrics", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            experiment_id: experimentId,
            t: 1,
            throughput: 3000,
            trace_bw: 3000,
            trace_latency: 45,
            bandwidth_est: 3000,
            buffer_s: 5,
            rtt_ms: 45,
            bitrate: 1390,
            switches: 0,
            total_stall_events: 0,
            total_stall_duration_s: 0,
            current_stall_chain_s: 0,
            qoe: 70,
            qoe_rolling_5s: 70,
            qoe_trend: 0,
            active_buffer_gap_s: 0,
            buffered_range_count: 1,
            video_ready_state: 4,
            startup_completed: 1,
            hls_warning_count: 0,
            hls_fatal_count: 0
        })
    });

    const metrics =
        await request(`/api/clientMetrics?experiment_id=${experimentId}`);

    if (
        !metrics.latest ||
        metrics.latest.qoe_rolling_5s !== 70 ||
        metrics.latest.video_ready_state !== 4
    ) {
        throw new Error("/api/clientMetrics did not preserve v7 telemetry fields");
    }

    const hls = await fetch(`${baseUrl}/hls/master.m3u8`);

    if (!hls.ok) {
        throw new Error(`/hls/master.m3u8 returned HTTP ${hls.status}`);
    }

    const model = await fetch(`${baseUrl}/models/v1/advanced_lstm.onnx`);

    if (!model.ok) {
        throw new Error(`/models/v1/advanced_lstm.onnx returned HTTP ${model.status}`);
    }

    console.log(`OK: backend smoke endpoints passed for ${baseUrl}`);
}

main().catch(error => {
    console.error(`ERROR: ${error.message}`);
    process.exit(1);
});
