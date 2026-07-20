const path = require("path");

function numberEnv(name, fallback) {

    const value =
        Number(process.env[name]);

    return Number.isFinite(value)
        ? value
        : fallback;
}

function listEnv(name, fallback) {

    const value =
        process.env[name];

    if (!value) {
        return fallback;
    }

    return value
        .split(",")
        .map(x => x.trim())
        .filter(Boolean);
}

module.exports = {

    // =====================================
    // SERVER
    // =====================================

    BASE_URL:
        process.env.BASE_URL ||
        "http://localhost:4000",

    // =====================================
    // REPRODUCIBILITY
    // =====================================

    TRACE_SEED:
        numberEnv(
            "TRACE_SEED",
            42
        ),

    TRACE_SEEDS:
        listEnv(
            "TRACE_SEEDS",
            ["42"]
        ).map(Number),

    DETERMINISTIC_MODE: true,

    DATASET_VERSION: 3,

    // =====================================
    // ALGORITHMS
    // =====================================

    ALGORITHMS:
        listEnv(
            "ALGORITHMS",
            [
                "ewma_throughput",
                "hybrid_buffer_throughput",
                "advanced_full"
            ]
        ),

    // =====================================
    // NETWORK PROFILES
    // =====================================

    NETWORK_PROFILES: listEnv(
        "NETWORK_PROFILES",
        [

            "stable_wifi_easy",

            "office_wifi_easy",

            "home_evening_mild_congestion",

            "fake_recovery_mobile",

            "lte_5g_handover",

            "fcc_broadband_variable",

            "train_tunnel_fades",

            "stadium_congestion_collapse",

            "docsis_bufferbloat_upload",

            "competing_video_call",

            "starlink_jitter_dropouts",

            "cell_edge_handover_gap"
        ]
    ),

    // =====================================
    // EXPERIMENTS
    // =====================================

    EXPERIMENT_DURATION_SEC:
        numberEnv(
            "EXPERIMENT_DURATION_SEC",
            120
        ),

    MAX_ROUNDS:
        numberEnv(
            "MAX_ROUNDS",
            3
        ),

    WARMUP_SECONDS:
        numberEnv(
            "WARMUP_SECONDS",
            5
        ),

    STARTUP_BUFFER_SECONDS:
        numberEnv(
            "STARTUP_BUFFER_SECONDS",
            1.5
        ),

    RUN_DURATION_SEC:
        numberEnv(
            "RUN_DURATION_SEC",
            0
        ),

    BUFFER_BOOTSTRAP_TIMEOUT: 15,

    COOLDOWN_BETWEEN_ALGO:
        numberEnv(
            "COOLDOWN_BETWEEN_ALGO",
            4000
        ),

    STRESS_CPU_LOAD:
        numberEnv(
            "STRESS_CPU_LOAD",
            35
        ),

    STRESS_RAM_LOAD:
        numberEnv(
            "STRESS_RAM_LOAD",
            18
        ),

    // =====================================
    // ML SAFETY
    // =====================================

    MAX_INFERENCE_MS: 40,

    MIN_VALID_BUFFER: 0.4,

    MAX_SWITCHES_PER_MINUTE: 18,

    // =====================================
    // RESULTS
    // =====================================

    RESULTS_LOCAL_DIR: path.join(
        __dirname,
        "results"
    ),

    FINAL_RESULTS_DIR: path.join(
        __dirname,
        "..",
        "final_results"
    ),

    ARTIFACTS_DIR: path.join(
        __dirname,
        "artifacts"
    ),

    // =====================================
    // TRACE FEATURES
    // =====================================

    ENABLE_LONG_DRIFT: true,

    ENABLE_MICRO_DROPS: true,

    ENABLE_CONGESTION: true,

    ENABLE_RECOVERY_WAVES: true,

    ENABLE_RTT_PREDICTION: true,

    ENABLE_OSCILLATION: true
};
