const ort = window.ort;

export class MLRuntime {

    constructor (modelPath) {

        this.modelPath = modelPath;

        this.modelBasePath =
            modelPath.split("?")[0];

        this.metadataPath =
            this.modelBasePath.replace(
                /[^/]+$/,
                "model_metadata.json"
            );

        this.schemaPath =
            this.modelBasePath.replace(
                /[^/]+$/,
                "feature_schema.json"
            );

        this.session = null;

        this.inputName = null;

        this.actorOutput = null;

        this.valueOutput = null;

        this.futureOutput = null;

        this.actionValueOutput = null;

        this.stallRiskOutput = null;

        /* Action-space size: 8 rungs on the 144p->4K ladder (actor / action-value
           / stall-risk heads are all this wide). Was 4 on the old ladder; must
           match advancedPolicy.MODEL_BITRATES and the trained ONNX output dim. */
        this.NUM_ACTIONS = 8;

        this.lastStallRisk = null;

        this.initialized = false;

        this.inputBuffer = null;

        this.lastLatency = 0;

        this.windowSize = 10;

        this.featureSize = 54;

        this.expectedSchemaVersion =
            "abr_lstm_v8";

        this.expectedFeatures = [
            "throughput_kbps",
            "buffer_s",
            "rtt_ms",
            "stall_chain_s",
            "bitrate_kbps",
            "pressure_ratio",
            "throughput_delta_kbps",
            "buffer_delta_s",
            "rtt_delta_ms",
            "throughput_accel_kbps",
            "rtt_accel_ms",
            "stall_events_total",
            "stall_duration_total_s",
            "buffer_to_download_ratio",
            "throughput_margin_kbps",
            "queue_delay_ms",
            "jitter_ms",
            "packet_loss",
            "cross_traffic",
            "throughput_harmonic_kbps",
            "throughput_median_kbps",
            "throughput_cv",
            "rtt_cv",
            "queue_pressure",
            "safe_headroom_ratio",
            "fake_recovery_risk",
            "buffer_health",
            "download_time_s",
            "safe_capacity_kbps",
            "switch_count_total",
            "time_since_last_switch_s",
            "time_since_last_stall_s",
            "hls_warning_count",
            "hls_fatal_count",
            "active_buffer_gap_s",
            "buffered_range_count",
            "video_ready_state",
            "startup_completed",
            "qoe_sample",
            "qoe_rolling_5s",
            "qoe_trend",
            "cpu_percent",
            "ram_percent",
            "inference_latency_ms",
            "deceptive_reconnect_active",
            "loss_at_high_tp",
            "obstruction_freq",
            "recent_min_throughput_kbps",
            "throughput_cv_long",
            "throughput_trend_long_kbps",
            "rtt_trend_long_ms",
            "buffer_drain_rate_s",
            "time_to_empty_s",
            "throughput_burst_ratio"
        ];

        this.futureScales = [
            12000,
            8,
            1200,
            4,
            1,
            1
        ];

        this.failedRuns = 0;

        this.maxFailures = 10;

        this.lastOutput = null;

        this.lastFuturePrediction = null;

        this.lastActionValues = null;

        this.entropyCollapseCount = 0;

        this.running = false;

        this.metadata = null;

        this.featureSchema = null;
    }

    async fetchJsonNoStore(path) {

        const separator =
            path.includes("?") ? "&" : "?";

        const response =
            await fetch(
                `${path}${separator}t=${Date.now()}`,
                {
                    cache: "no-store"
                }
            );

        if (!response.ok) {

            throw new Error(
                `HTTP ${response.status} ${path}`
            );
        }

        return await response.json();
    }

    validateFeatureSchema(schema) {

        const featureNames =
            schema?.features?.map(item =>
                item.name
            ) || [];

        const sameOrder =
            this.expectedFeatures.length ===
            featureNames.length &&
            this.expectedFeatures.every(
                (name, index) =>
                    name === featureNames[index]
            );

        if (
            schema?.schema_version !==
            this.expectedSchemaVersion ||
            Number(schema?.window) !== 10 ||
            !sameOrder
        ) {

            throw new Error(
                "Feature schema mismatch between browser runtime and model artifact"
            );
        }
    }

    /* =====================================================
       INIT
    ===================================================== */

    async init() {

        try {

            if (

                !ort ||

                !ort.InferenceSession

            ) {

                throw new Error(
                    "ONNX Runtime missing"
                );
            }

            /* =====================================
               WASM CONFIG
            ===================================== */

            ort.env.wasm.simd = true;

            ort.env.wasm.numThreads = 1;

            ort.env.wasm.proxy = false;

            ort.env.wasm.wasmPaths =
                "https://cdn.jsdelivr.net/npm/onnxruntime-web@1.17.1/dist/";

            console.log(
                `🚀 Loading ONNX model: ${this.modelPath}`
            );

            this.featureSchema =
                await this.fetchJsonNoStore(
                    this.schemaPath
                );

            this.validateFeatureSchema(
                this.featureSchema
            );

            this.metadata =
                await this.fetchJsonNoStore(
                    this.metadataPath
                );

            this.validateFeatureSchema(
                this.metadata.feature_schema
            );

            this.futureScales =
                (
                    this.featureSchema
                        ?.future_targets || []
                ).map(item =>
                    Number(item.scale) || 1
                );

            const version =
                this.metadata.model_version ||
                this.metadata.onnx_sha256 ||
                Date.now();

            const cacheBustedModelPath =
                `${this.modelBasePath}?v=${encodeURIComponent(version)}`;

            /* =====================================
               SESSION
            ===================================== */

            this.session =
                await ort.InferenceSession.create(

                    cacheBustedModelPath,

                    {

                        executionProviders: [
                            "wasm"
                        ],

                        graphOptimizationLevel:
                            "all",

                        executionMode:
                            "sequential"
                    }
                );

            console.log(
                "✅ ONNX session created"
            );

            console.log(
                "ONNX inputs:",
                this.session.inputNames
            );

            console.log(
                "ONNX outputs:",
                this.session.outputNames
            );

            this.inputName =
                this.session.inputNames[0];

            /* =====================================
               OUTPUTS
            ===================================== */

            this.actorOutput =
                this.session.outputNames.find(

                    n =>

                        n.includes("actor") ||

                        n.includes("prob")
                );

            this.valueOutput =
                this.session.outputNames.find(

                    n =>
                        n.includes("value")
                );

            this.futureOutput =
                this.session.outputNames.find(

                    n =>
                        n.includes("future")
                );

            this.actionValueOutput =
                this.session.outputNames.find(

                    n =>
                        n.includes("action_value") ||
                        n.includes("q_values") ||
                        n.includes("qoe_values")
                );

            this.stallRiskOutput =
                this.session.outputNames.find(

                    n =>
                        n.includes("stall_risk") ||
                        n.includes("stall")
                );

            if (!this.actorOutput) {

                throw new Error(
                    "Actor output missing"
                );
            }

            if (!this.futureOutput) {

                throw new Error(
                    "Future output missing"
                );
            }

            /* =====================================
   INPUT METADATA
===================================== */

            const meta =
                Array.isArray(
                    this.session.inputMetadata
                )

                    ? this.session.inputMetadata.find(
                        item =>
                            item.name ===
                            this.inputName
                    )

                    : this.session.inputMetadata?.[
                    this.inputName
                    ];

            if (
                (
                    meta?.dimensions ||
                    meta?.shape
                )?.length === 3
            ) {

                const dims =
                    meta.dimensions ||
                    meta.shape;

                console.log(
                    "ONNX input dimensions:",
                    dims
                );

                const windowDim =
                    Number(dims[1]);

                const featureDim =
                    Number(dims[2]);

                if (
                    Number.isFinite(windowDim) &&
                    windowDim > 0
                ) {

                    this.windowSize =
                        windowDim;
                }

                if (
                    Number.isFinite(featureDim) &&
                    featureDim > 0
                ) {

                    this.featureSize =
                        featureDim;
                }
            }

            console.log(
                "Window:",
                this.windowSize
            );

            console.log(
                "Features:",
                this.featureSize
            );

            /* =====================================
               VALIDATE
            ===================================== */

            if (
                this.windowSize !== 10
            ) {

                throw new Error(

                    `Expected window=10, got ${this.windowSize}`
                );
            }

            if (
                this.featureSize !==
                this.expectedFeatures.length
            ) {

                console.error(
                    "⚠️ WRONG MODEL LOADED"
                );

                console.error(
                    `Expected feature size ${this.expectedFeatures.length}`
                );

                console.error(
                    "Loaded feature size:",
                    this.featureSize
                );

                console.error(
                    "Most likely cached old ONNX model"
                );

                throw new Error(

                    `Expected ${this.expectedFeatures.length} features, got ${this.featureSize}`
                );
            }

            /* =====================================
               INPUT BUFFER
            ===================================== */

            this.inputBuffer =
                new Float32Array(

                    this.windowSize *

                    this.featureSize
                );

            /* =====================================
               WARMUP
            ===================================== */

            await this.warmup();

            this.initialized = true;

            console.log(
                "🔥 MLRuntime initialized"
            );

            return true;

        } catch (e) {

            console.error(
                "❌ ONNX init failed:",
                e
            );

            this.initialized = false;

            return false;
        }
    }

    /* =====================================================
       WARMUP
    ===================================================== */

    async warmup() {

        const warm =
            new Float32Array(

                this.windowSize *

                this.featureSize
            );

        const tensor =
            new ort.Tensor(

                "float32",

                warm,

                [
                    1,
                    this.windowSize,
                    this.featureSize
                ]
            );

        const feeds = {};

        feeds[this.inputName] =
            tensor;

        await this.session.run(
            feeds
        );

        console.log(
            "🔥 ONNX warmup done"
        );
    }

    /* =====================================================
       SAFE ARRAY
    ===================================================== */

    sanitizeArray(arr) {

        return arr.map(v => {

            if (!isFinite(v)) {
                return 0;
            }

            return Math.max(
                -3,
                Math.min(3, v)
            );
        });
    }

    /* =====================================================
       RUN
    ===================================================== */

    async run(inputArray) {

        try {

            if (

                !this.initialized ||

                !this.session

            ) {

                return null;
            }

            /* =====================================
               OVERLAP PROTECTION
            ===================================== */

            if (this.running) {

                return {

                    probs:
                        this.lastOutput ||

                        new Array(this.NUM_ACTIONS).fill(
                            1 / this.NUM_ACTIONS
                        ),

                    actionValues:
                        this.lastActionValues,

                    stallRisk:
                        this.lastStallRisk,

                    entropy: 1.0,

                    future:
                        this.lastFuturePrediction
                };
            }

            this.running = true;

            const expected =

                this.windowSize *

                this.featureSize;

            if (

                !inputArray ||

                inputArray.length !== expected

            ) {

                console.error(

                    "❌ Invalid ML input shape",

                    inputArray?.length,

                    expected
                );

                return null;
            }

            /* =====================================
               INPUT VALIDATION
            ===================================== */

            const safeInput =
                this.sanitizeArray(
                    inputArray
                );

            for (
                let i = 0;
                i < safeInput.length;
                i++
            ) {

                this.inputBuffer[i] =
                    safeInput[i];
            }

            /* =====================================
               TENSOR
            ===================================== */

            const tensor =
                new ort.Tensor(

                    "float32",

                    this.inputBuffer.slice(),

                    [
                        1,
                        this.windowSize,
                        this.featureSize
                    ]
                );

            const feeds = {};

            feeds[this.inputName] =
                tensor;

            /* =====================================
               INFERENCE
            ===================================== */

            const start =
                performance.now();

            const results =
                await this.session.run(
                    feeds
                );

            this.lastLatency =
                performance.now() - start;

            /* =====================================
               ACTOR OUTPUT
            ===================================== */

            const actorTensor =
                results[
                this.actorOutput
                ];

            if (!actorTensor) {

                console.error(
                    "❌ Missing actor output"
                );

                return null;
            }

            let probs =
                Array.from(
                    actorTensor.data
                );

            if (
                probs.length !== this.NUM_ACTIONS
            ) {

                console.error(
                    "❌ Invalid actor size"
                );

                return null;
            }

            probs = probs.map(v =>

                isFinite(v)

                    ? Math.max(
                        1e-6,
                        Math.min(
                            0.999,
                            v
                        )
                    )

                    : 1 / this.NUM_ACTIONS
            );

            /* =====================================
               NORMALIZE
            ===================================== */

            const sum =
                probs.reduce(
                    (a, b) => a + b,
                    0
                );

            if (
                !isFinite(sum) ||
                sum <= 0
            ) {

                return null;
            }

            probs =
                probs.map(
                    p => p / sum
                );

            /* =====================================
               ENTROPY
            ===================================== */

            const entropy =

                -probs.reduce(

                    (s, p) =>

                        s + p * Math.log(p),

                    0
                );

            /* =====================================
               ENTROPY COLLAPSE
            ===================================== */

            if (
                entropy < 0.04
            ) {

                this.entropyCollapseCount++;

                console.warn(
                    "⚠️ Entropy collapse",
                    probs
                );

            } else {

                this.entropyCollapseCount = 0;
            }

            /* =====================================
               FUTURE OUTPUT
            ===================================== */

            let futurePrediction = null;

            const futureTensor =
                results[
                this.futureOutput
                ];

            if (

                futureTensor &&

                futureTensor.data &&

                futureTensor.data.length === 6

            ) {

                const f =
                    this.sanitizeArray(
                        Array.from(
                            futureTensor.data
                        )
                    );

                futurePrediction = {

                    throughput:

                        Math.max(
                            0,
                            f[0] *
                            (this.futureScales[0] || 12000)
                        ),

                    buffer:

                        Math.max(
                            0,
                            f[1] *
                            (this.futureScales[1] || 15)
                        ),

                    rtt:

                        Math.max(
                            0,
                            f[2] *
                            (this.futureScales[2] || 1200)
                        ),

                    pressure:

                        Math.max(
                            0,
                            f[3] *
                            (this.futureScales[3] || 4)
                        ),

                    collapseRisk:

                        Math.max(
                            0,
                            Math.min(
                                1,
                                f[4]
                            )
                        ),

                    recoveryChance:

                        Math.max(
                            0,
                            Math.min(
                                1,
                                f[5]
                            )
                        )
                };
            }

            let actionValues = null;

            const actionValueTensor =
                this.actionValueOutput
                    ? results[
                        this.actionValueOutput
                    ]
                    : null;

            if (
                actionValueTensor &&
                actionValueTensor.data &&
                actionValueTensor.data.length === this.NUM_ACTIONS
            ) {

                actionValues =
                    Array.from(
                        actionValueTensor.data
                    ).map(value =>
                        Math.max(
                            0,
                            Math.min(
                                1,
                                Number(value) || 0
                            )
                        )
                    );
            }

            /* =====================================
               STALL RISK  (P(stall | bitrate_i))
            ===================================== */

            let stallRisk = null;

            const stallRiskTensor =
                this.stallRiskOutput
                    ? results[
                        this.stallRiskOutput
                    ]
                    : null;

            if (
                stallRiskTensor &&
                stallRiskTensor.data &&
                stallRiskTensor.data.length === this.NUM_ACTIONS
            ) {

                stallRisk =
                    Array.from(
                        stallRiskTensor.data
                    ).map(value =>
                        Math.max(
                            0,
                            Math.min(
                                1,
                                Number(value) || 0
                            )
                        )
                    );
            }

            /* =====================================
               SAVE
            ===================================== */

            this.lastOutput =
                probs;

            this.lastFuturePrediction =
                futurePrediction;

            this.lastActionValues =
                actionValues;

            this.lastStallRisk =
                stallRisk;

            this.failedRuns = 0;

            return {

                probs,

                actionValues,

                stallRisk,

                entropy,

                future:
                    futurePrediction
            };

        } catch (e) {

            this.failedRuns++;

            console.error(
                "❌ ONNX inference error:",
                e
            );

            if (

                this.failedRuns >=

                this.maxFailures

            ) {

                console.warn(
                    "⚠️ Excessive ML failures"
                );
            }

            return null;

        } finally {

            this.running = false;
        }
    }
}
