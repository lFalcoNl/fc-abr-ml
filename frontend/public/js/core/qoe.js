export function computeQoE({

    bitrate,
    prevBitrate,
    stallTime,
    buffer,
    throughput,
    rtt
}) {

    bitrate =
        Math.max(
            1,
            Number(bitrate) || 1
        );

    prevBitrate =
        Math.max(
            1,
            Number(prevBitrate) || bitrate
        );

    throughput =
        Math.max(
            1,
            Number(throughput) || 1
        );

    buffer =
        Math.max(
            0,
            Number(buffer) || 0
        );

    stallTime =
        Math.max(
            0,
            Number(stallTime) || 0
        );

    rtt =
        Math.max(
            0,
            Number(rtt) || 0
        );

    const MIN_BITRATE = 707;

    const MAX_BITRATE = 7435;

    const logQuality =
        Math.log2(
            1 + bitrate / MIN_BITRATE
        ) /
        Math.log2(
            1 + MAX_BITRATE / MIN_BITRATE
        );

    const linearQuality =
        Math.max(
            0,
            Math.min(
                1,
                (bitrate - MIN_BITRATE) /
                (MAX_BITRATE - MIN_BITRATE)
            )
        );

    let qualityScore =
        Math.max(
            0,
            Math.min(
                1,
                logQuality * 0.55 +
                Math.pow(linearQuality, 0.85) * 0.45
            )
        );

    const bitrateDelta =
        Math.abs(
            bitrate - prevBitrate
        );

    const switchRatio =
        Math.min(
            1,
            bitrateDelta / MAX_BITRATE
        );

    const smoothnessScore =
        1 - switchRatio;

    const pressure =
        bitrate /
        Math.max(
            throughput,
            300
        );

    let sustainabilityScore = 1;

    if (pressure > 1) {

        sustainabilityScore =
            Math.max(
                0,
                1 -
                Math.pow(
                    pressure - 1,
                    1.75
                ) * 1.35
            );

    } else if (pressure < 0.45) {

        sustainabilityScore =
            Math.min(
                1,
                Math.max(
                    0,
                    0.75 +
                    (pressure / 0.45) * 0.25
                )
            );
    }

    let bufferScore = 1;

    if (buffer < 1) {

        bufferScore =
            buffer * 0.05;

    } else if (buffer < 3) {

        bufferScore =
            0.05 +
            ((buffer - 1) / 2) * 0.35;

    } else if (buffer < 8) {

        bufferScore =
            0.40 +
            ((buffer - 3) / 5) * 0.50;
    }

    let latencyScore = 1;

    if (rtt > 80) {

        latencyScore =
            Math.max(
                0,
                1 -
                Math.min(
                    1,
                    (rtt - 80) / 700
                ) * 0.70
            );
    }

    const qoeRaw =

        qualityScore * 0.62 +

        sustainabilityScore * 0.16 +

        bufferScore * 0.10 +

        smoothnessScore * 0.08 +

        latencyScore * 0.04;

    let qoe =
        Math.max(
            0,
            Math.min(
                100,
                qoeRaw * 100
            )
        );

    if (bitrate <= MIN_BITRATE * 1.08) {

        qoe =
            Math.min(
                qoe,
                36
            );

    } else if (bitrate <= MIN_BITRATE * 2.05) {

        qoe =
            Math.min(
                qoe,
                68
            );
    }

    if (buffer < 1 && pressure > 0.80) {

        qoe =
            Math.min(
                qoe,
                25
            );

    } else if (buffer < 2 && pressure > 0.95) {

        qoe =
            Math.min(
                qoe,
                45
            );

    } else if (buffer < 3 && pressure > 1.10) {

        qoe =
            Math.min(
                qoe,
                58
            );
    }

    qoe =
        Math.max(
            0,
            qoe -
            Math.pow(
                switchRatio,
                0.85
            ) * 30
        );

    if (stallTime > 0.05) {

        const stallSamplePenalty =
            10 +
            Math.min(
                30,
                stallTime * 12
            );

        qoe =
            Math.max(
                5,
                qoe *
                Math.exp(
                    -0.58 * stallTime
                ) -
                stallSamplePenalty
            );
    }

    return Number(
        qoe.toFixed(2)
    );
}
