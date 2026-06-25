export class DeterministicLoader {

    constructor (config) {

        this.config = config;

        this.loadConfig = null;

        this.context = null;

        this.callbacks = null;

        this.requestController = null;

        this.completed = false;

        this.timeoutId = null;

        this.stats = {

            aborted: false,

            loaded: 0,

            retry: 0,

            total: 0,

            chunkCount: 0,

            bwEstimate: 0,

            loading: {
                start: 0,
                first: 0,
                end: 0
            },

            parsing: {
                start: 0,
                end: 0
            },

            buffering: {
                start: 0,
                first: 0,
                end: 0
            }
        };

        this.stats.trequest = 0;

        this.stats.tfirst = 0;

        this.stats.tload = 0;
    }

    /* =====================================================
       DESTROY
    ===================================================== */

    destroy() {

        this.abort();

        this.context = null;

        this.callbacks = null;
    }

    /* =====================================================
       ABORT
    ===================================================== */

    abort() {

        try {

            if (this.timeoutId) {

                clearTimeout(
                    this.timeoutId
                );

                this.timeoutId = null;
            }

            if (this.completed) {

                return;
            }

            if (
                this.requestController &&
                !this.requestController
                    .signal
                    .aborted
            ) {

                this.requestController.abort();
            }

        } catch { }

        this.stats.aborted = true;
    }

    /* =====================================================
       LOAD
    ===================================================== */

    load(
        context,
        config,
        callbacks
    ) {

        this.context = context;

        this.callbacks = callbacks;

        this.loadConfig = config;

        this.stats.aborted = false;

        this.completed = false;

        const now =
            performance.now();

        this.stats.loading.start =
            now;

        this.stats.loading.first =
            now;

        this.stats.loading.end =
            now;

        this.stats.trequest =
            now;

        this.stats.tfirst =
            now;

        this.stats.tload =
            now;

        this.stats.loaded = 0;

        this.stats.total = 0;

        this.performRequest();
    }

    getTraceSample() {

        if (
            window.traceReplay
        ) {

            return window
                .traceReplay
                .current();
        }

        return {
            bw: 3000,
            latency: 80
        };
    }

    updatePlayerNetworkState(
        bandwidth,
        latency
    ) {

        if (
            window.__PLAYER_STATE__
        ) {

            window.__PLAYER_STATE__
                .deliveryRate =
                bandwidth;

            window.__PLAYER_STATE__
                .estimatedBandwidth =
                bandwidth;

            window.__PLAYER_STATE__
                .rtt =
                latency;

            window.__PLAYER_STATE__
                .lastLoaderProgressTime =
                Date.now();
        }
    }

    normalizeTraceSample(sample = {}) {

        const bandwidth =
            Math.max(
                80,
                Number(
                    sample.bw ??
                    sample.bandwidth
                ) || 3000
            );

        const latency =
            Math.max(
                5,
                Number(
                    sample.latency ??
                    sample.rtt
                ) || 80
            );

        const queueDelay =
            Math.max(
                0,
                Number(
                    sample.queue_delay ??
                    sample.queueDelay
                ) || 0
            );

        const jitter =
            Math.max(
                0,
                Number(sample.jitter) || 0
            );

        const packetLossRaw =
            Math.max(
                0,
                Number(
                    sample.packet_loss ??
                    sample.loss
                ) || 0
            );

        const packetLoss =
            packetLossRaw > 1
                ? packetLossRaw / 100
                : packetLossRaw;

        const crossTraffic =
            Math.max(
                0,
                Math.min(
                    1,
                    Number(sample.cross_traffic) || 0
                )
            );

        /*
           Queue delay, jitter, loss, and cross traffic must affect fragment
           completion time, not only telemetry.  The previous mapping was too
           soft for bufferbloat/fade traces: bandwidth-only policies could keep
           high renditions through severe queue/loss periods with no stalls.
           These deterministic factors remain bounded and reproducible, but
           make high-latency congestion materially reduce usable throughput.
        */
        const queueFactor =
            1 -
            Math.min(
                0.62,
                queueDelay / 620
            );

        const jitterFactor =
            1 -
            Math.min(
                0.34,
                jitter / 620
            );

        const lossFactor =
            1 -
            Math.min(
                0.72,
                packetLoss * 8.0
            );

        const crossTrafficFactor =
            1 -
            Math.min(
                0.38,
                crossTraffic * 0.36
            );

        /*
           FIX-7 (2026-06-11): honor the trace's playability floor. The hard
           traces were floor-lifted to 320 kbps RAW bandwidth so the lowest
           rung (200k; needs ~258 kbps effective with latency) stays playable
           inside outage windows — but the overlay factors above were still
           applied AFTER that lift, pinning effective goodput at the old
           60 kbps formula floor (e.g. 320 * 0.2554 -> max(60, 82) = 82 kbps),
           so a 200k segment took ~13s and "any stall inside a lifted window
           = policy failure" was false for EVERY algorithm. The effective
           bandwidth now never drops below min(320, raw bandwidth): inside
           lifted windows the floor rung downloads at >= ~1.24x realtime,
           while un-lifted (raw < 320) trace points keep their true raw value
           as the cap. Symmetric: identical for all algorithms, same
           trace-hash mechanics.
        */
        const effectiveBandwidth =
            Math.max(
                Math.min(320, bandwidth),
                bandwidth *
                queueFactor *
                jitterFactor *
                lossFactor *
                crossTrafficFactor
            );

        const effectiveLatency =
            latency +
            queueDelay +
            jitter * 0.45 +
            packetLoss * 1400;

        const deterministicLossDelay =
            packetLoss > 0
                ? Math.min(
                    1300,
                    packetLoss * 6200 +
                    jitter * 0.55
                )
                : 0;

        return {
            bandwidth,
            latency,
            queueDelay,
            jitter,
            packetLoss,
            crossTraffic,
            effectiveBandwidth,
            effectiveLatency,
            deterministicLossDelay
        };
    }

    updateLoaderDebug(payload) {

        if (
            window.__PLAYER_STATE__
        ) {

            window.__PLAYER_STATE__
                .lastLoaderDebug = {

                    ...payload,

                    at:
                        Date.now()
                };
        }
    }

    getFragmentCache() {

        if (!window.__DETERMINISTIC_FRAGMENT_CACHE__) {

            window.__DETERMINISTIC_FRAGMENT_CACHE__ =
                new Map();
        }

        return window.__DETERMINISTIC_FRAGMENT_CACHE__;
    }

    rememberCompletedFragment(url, data, totalBytes) {

        if (
            !url ||
            !data ||
            !Number.isFinite(totalBytes) ||
            totalBytes <= 0
        ) {
            return;
        }

        const cache =
            this.getFragmentCache();

        cache.set(
            url,
            {
                data:
                    data.slice
                        ? data.slice(0)
                        : data,
                totalBytes,
                storedAt:
                    Date.now()
            }
        );

        while (cache.size > 80) {

            const oldest =
                cache.keys().next().value;

            cache.delete(oldest);
        }
    }

    async serveCompletedFragmentFromCache(
        url,
        cached
    ) {

        const simulatedStarted =
            performance.now();

        const network =
            await this.simulateNetworkTransfer(
                cached.totalBytes,
                true,
                simulatedStarted,
                url
            );

        if (
            this.stats.aborted
        ) {

            return;
        }

        const now =
            performance.now();

        this.stats.loading.first =
            now;

        this.stats.loading.end =
            now;

        this.stats.tfirst =
            now;

        this.stats.tload =
            now;

        this.stats.parsing.start =
            now;

        this.stats.parsing.end =
            now;

        this.stats.buffering.start =
            now;

        this.stats.buffering.first =
            now;

        this.stats.buffering.end =
            now;

        this.stats.loaded =
            cached.totalBytes;

        this.stats.total =
            cached.totalBytes;

        this.stats.bwEstimate =
            network.bandwidth * 1000;

        const completeNetworkSample =
            this.normalizeTraceSample(
                this.getTraceSample()
            );

        this.updateLoaderDebug({
            phase: 'cache_hit_simulated',
            url,
            isFragment: true,
            isPlaylist: false,
            totalBytes:
                cached.totalBytes,
            bandwidth:
                network.bandwidth,
            effectiveBandwidth:
                network.bandwidth,
            latency:
                network.latency,
            effectiveLatency:
                network.latency,
            queueDelay:
                completeNetworkSample.queueDelay,
            jitter:
                completeNetworkSample.jitter,
            packetLoss:
                completeNetworkSample.packetLoss,
            crossTraffic:
                completeNetworkSample.crossTraffic,
            loadedBytes:
                cached.totalBytes,
            cacheHit: true,
            simulatedTotalMs:
                network.simulatedTotalMs,
            traceIndex:
                window.traceReplay?.position?.() || 0
        });

        this.completed = true;

        if (this.timeoutId) {

            clearTimeout(
                this.timeoutId
            );

            this.timeoutId = null;
        }

        this.callbacks?.onSuccess?.(

            {
                data:
                    cached.data?.slice
                        ? cached.data.slice(0)
                        : cached.data,
                url
            },

            this.stats,

            this.context,

            null
        );
    }

    async waitWithAbort(ms) {

        const end =
            performance.now() + ms;

        while (
            performance.now() < end
        ) {

            if (
                this.stats.aborted ||
                this.requestController
                    ?.signal
                    ?.aborted
            ) {

                throw new DOMException(
                    'Request aborted',
                    'AbortError'
                );
            }

            const remaining =
                end - performance.now();

            await new Promise(
                resolve =>
                    setTimeout(
                        resolve,
                        Math.min(
                            250,
                            Math.max(
                                0,
                                remaining
                            )
                        )
                    )
            );
        }
    }

    async simulateNetworkTransfer(
        totalBytes,
        isFragment,
        fetchStarted,
        url
    ) {

        const firstNetwork =
            this.normalizeTraceSample(
                this.getTraceSample()
            );

        let bandwidth =
            firstNetwork.effectiveBandwidth;

        let latency =
            firstNetwork.effectiveLatency;

        this.updatePlayerNetworkState(
            bandwidth,
            latency
        );

        this.updateLoaderDebug({
            phase: 'latency',
            url,
            isFragment,
            totalBytes,
            bandwidth:
                firstNetwork.bandwidth,
            effectiveBandwidth:
                firstNetwork.effectiveBandwidth,
            latency:
                firstNetwork.latency,
            effectiveLatency:
                firstNetwork.effectiveLatency,
            queueDelay:
                firstNetwork.queueDelay,
            jitter:
                firstNetwork.jitter,
            packetLoss:
                firstNetwork.packetLoss,
            crossTraffic:
                firstNetwork.crossTraffic,
            loadedBytes: 0,
            traceIndex:
                window.traceReplay?.position?.() || 0
        });

        this.stats.loading.first =
            this.stats.loading.start +
            latency;

        this.stats.tfirst =
            this.stats.loading.first;

        const elapsedBeforeDelay =
            performance.now() -
            fetchStarted;

        await this.waitWithAbort(
            Math.max(
                0,
                latency -
                elapsedBeforeDelay
            )
        );

        if (!isFragment) {

            return {
                bandwidth,
                latency,
                simulatedTotalMs:
                    latency
            };
        }

        let remainingBits =
            totalBytes * 8;

        const transferStarted =
            performance.now();

        while (
            remainingBits > 0
        ) {

            const sample =
                this.getTraceSample();

            const network =
                this.normalizeTraceSample(sample);

            bandwidth =
                network.effectiveBandwidth;

            latency =
                network.effectiveLatency;

            this.updatePlayerNetworkState(
                bandwidth,
                latency
            );

            const stepMs =
                250 +
                Math.min(
                    220,
                    network.queueDelay * 0.10 +
                    network.jitter * 0.18
                );

            const bitsThisStep =
                bandwidth *
                1000 *
                (
                    stepMs / 1000
                );

            remainingBits -=
                bitsThisStep;

            const loadedBytes =
                Math.max(
                    0,
                    Math.min(
                        totalBytes,
                        totalBytes -
                        remainingBits / 8
                    )
                );

            this.stats.loaded =
                Math.floor(
                    loadedBytes
                );

            this.stats.bwEstimate =
                bandwidth * 1000;

            this.updateLoaderDebug({
                phase: 'transfer',
                url,
                isFragment,
                totalBytes,
                bandwidth:
                    network.bandwidth,
                effectiveBandwidth:
                    network.effectiveBandwidth,
                latency:
                    network.latency,
                effectiveLatency:
                    network.effectiveLatency,
                queueDelay:
                    network.queueDelay,
                jitter:
                    network.jitter,
                packetLoss:
                    network.packetLoss,
                crossTraffic:
                    network.crossTraffic,
                loadedBytes:
                    this.stats.loaded,
                traceIndex:
                    window.traceReplay?.position?.() || 0
            });

            await this.waitWithAbort(
                stepMs +
                network.deterministicLossDelay
            );
        }

        return {
            bandwidth,
            latency,
            simulatedTotalMs:
                latency +
                (
                    performance.now() -
                    transferStarted
                )
        };
    }

    /* =====================================================
       MAIN REQUEST
    ===================================================== */

    async performRequest() {

        try {

            const url =
                this.context?.url || '';

            const isPlaylist =

                url.includes('.m3u8');

            const isFragment =

                url.includes('.ts') ||

                url.includes('.m4s');

            if (isFragment) {

                const cached =
                    this
                        .getFragmentCache()
                        .get(url);

                if (cached) {

                    await this
                        .serveCompletedFragmentFromCache(
                            url,
                            cached
                        );

                    return;
                }
            }

            /* =====================================
               TRACE SAMPLE
            ===================================== */

            /* =====================================
               REQUEST
            ===================================== */

            this.requestController =
                new AbortController();

            const loaderTimeout =
                Number(
                    this.loadConfig?.timeout
                ) || (
                    isFragment
                        ? 90000
                        : 15000
                );

            this.timeoutId =
                setTimeout(() => {

                    try {

                        this.requestController
                            .abort();

                    } catch { }

                }, loaderTimeout);

            const fetchStarted =
                performance.now();

            const response =
                await fetch(
                    url,
                    {

                        signal:
                            this.requestController
                                .signal,

                        cache:
                            'no-store'
                    }
                );

            if (!response.ok) {

                throw new Error(
                    `HTTP ${response.status}`
                );
            }

            /* =====================================
               DATA
            ===================================== */

            let data;

            if (isPlaylist) {

                data =
                    await response.text();

            } else {

                data =
                    await response.arrayBuffer();
            }

            if (
                this.stats.aborted
            ) {

                return;
            }

            /* =====================================
               SIZE
            ===================================== */

            const totalBytes =

                isPlaylist

                    ? data.length

                    : data.byteLength;

            const network =
                await this.simulateNetworkTransfer(
                    totalBytes,
                    isFragment,
                    fetchStarted,
                    url
                );

            if (
                this.stats.aborted
            ) {

                return;
            }

            /* =====================================
               STATS
            ===================================== */

            const endTs =
                performance.now();

            this.stats.loading.end =
                endTs;

            this.stats.tload =
                endTs;

            this.stats.parsing.start =
                endTs;

            this.stats.parsing.end =
                endTs;

            this.stats.buffering.start =
                endTs;

            this.stats.buffering.first =
                endTs;

            this.stats.buffering.end =
                endTs;

            this.stats.loaded =
                totalBytes;

            this.stats.total =
                totalBytes;

            this.stats.bwEstimate =
                network.bandwidth * 1000;

            const completeNetworkSample =
                this.normalizeTraceSample(
                    this.getTraceSample()
                );

            this.updateLoaderDebug({
                phase: 'complete',
                url,
                isFragment,
                isPlaylist,
                totalBytes,
            bandwidth:
                network.bandwidth,
            effectiveBandwidth:
                network.bandwidth,
            latency:
                network.latency,
            effectiveLatency:
                network.latency,
            queueDelay:
                completeNetworkSample.queueDelay,
            jitter:
                completeNetworkSample.jitter,
            packetLoss:
                completeNetworkSample.packetLoss,
            crossTraffic:
                completeNetworkSample.crossTraffic,
            simulatedTotalMs:
                network.simulatedTotalMs,
            realFetchMs:
                performance.now() -
                    fetchStarted,
                traceIndex:
                    window.traceReplay?.position?.() || 0
            });

            this.completed = true;

            if (isFragment) {

                this.rememberCompletedFragment(
                    response.url || url,
                    data,
                    totalBytes
                );
            }

            if (this.timeoutId) {

                clearTimeout(
                    this.timeoutId
                );

                this.timeoutId = null;
            }

            /* =====================================
               SUCCESS
            ===================================== */

            this.callbacks?.onSuccess?.(

                {
                    data,
                    url: response.url
                },

                this.stats,

                this.context,

                response
            );

        } catch (err) {

            /* =====================================
               NORMAL ABORT
            ===================================== */

            if (
                err?.name ===
                'AbortError'
            ) {

                if (this.timeoutId) {

                    clearTimeout(
                        this.timeoutId
                    );

                    this.timeoutId = null;
                }

                this.callbacks?.onAbort?.(

                    this.stats,

                    this.context,

                    null
                );

                return;
            }

            console.error(
                'DeterministicLoader error:',
                err
            );

            if (this.timeoutId) {

                clearTimeout(
                    this.timeoutId
                );

                this.timeoutId = null;
            }

            this.callbacks?.onError?.(

                {
                    code: 0,
                    text:
                        err.message ||
                        'network error'
                },

                this.context,

                null,

                this.stats
            );
        }
    }
}
