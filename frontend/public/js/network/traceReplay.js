export class TraceReplay {

    constructor () {

        this.trace = null;

        this.active = false;

        this.startedAt = 0;

        this.duration = 0;

        this.lastIndex = 0;

        this.defaultSample = {

            t: 0,
            bw: 3000,
            latency: 80
        };
    }

    /* =====================================
       LOAD TRACE
    ===================================== */

    load(tracePayload) {

        if (
            !tracePayload ||
            !tracePayload.data ||
            !Array.isArray(tracePayload.data)
        ) {

            throw new Error(
                "Invalid trace payload"
            );
        }

        this.trace =
            tracePayload.data;

        this.duration =
            this.trace.length;

        this.startedAt =
            performance.now();

        this.active = true;

        this.lastIndex = 0;

        console.log(
            "📡 Trace loaded:",
            tracePayload.metadata
        );

        console.log(
            `📈 Trace length: ${this.duration}s`
        );
    }

    loaded() {

        return (
            Array.isArray(this.trace) &&
            this.trace.length > 0
        );
    }

    restart() {

        if (!this.loaded()) {
            return;
        }

        this.startedAt =
            performance.now();

        this.active = true;

        this.lastIndex = 0;
    }

    /* =====================================
       RESET
    ===================================== */

    reset() {

        this.trace = null;

        this.active = false;

        this.startedAt = 0;

        this.duration = 0;

        this.lastIndex = 0;
    }

    /* =====================================
       ELAPSED TIME
    ===================================== */

    elapsedSeconds() {

        if (!this.active) {

            return 0;
        }

        return Math.max(

            0,

            Math.floor(

                (
                    performance.now() -
                    this.startedAt
                ) / 1000
            )
        );
    }

    /* =====================================
       INDEX
    ===================================== */

    currentIndex() {

        if (
            !this.trace ||
            this.trace.length === 0
        ) {

            return 0;
        }

        const elapsed =
            this.elapsedSeconds();

        return Math.min(

            elapsed,

            this.trace.length - 1
        );
    }

    /* =====================================
       CURRENT SAMPLE
    ===================================== */

    current() {

        if (
            !this.trace ||
            this.trace.length === 0
        ) {

            return this.defaultSample;
        }

        const idx =
            this.currentIndex();

        this.lastIndex = idx;

        return (

            this.trace[idx] ||

            this.defaultSample
        );
    }

    /* =====================================
       NEXT
       kept for compatibility
    ===================================== */

    next() {

        return this.current();
    }

    /* =====================================
       HAS NEXT
    ===================================== */

    hasNext() {

        if (
            !this.trace ||
            this.trace.length === 0
        ) {

            return false;
        }

        return (

            this.currentIndex() <

            this.trace.length - 1
        );
    }

    /* =====================================
       POSITION
    ===================================== */

    position() {

        return this.currentIndex();
    }

    /* =====================================
       LENGTH
    ===================================== */

    length() {

        return this.trace
            ? this.trace.length
            : 0;
    }

    /* =====================================
       PROGRESS
    ===================================== */

    progress() {

        if (
            !this.trace ||
            this.trace.length === 0
        ) {

            return 0;
        }

        return (

            this.currentIndex() /

            this.trace.length
        );
    }

    /* =====================================
       INFO
    ===================================== */

    info() {

        return {

            active:
                this.active,

            loaded:
                !!this.trace,

            elapsed:
                this.elapsedSeconds(),

            index:
                this.currentIndex(),

            total:
                this.length(),

            progress:
                this.progress()
        };
    }
}

/* =====================================================
   GLOBAL SINGLETON
===================================================== */

export const traceReplay =
    new TraceReplay();
