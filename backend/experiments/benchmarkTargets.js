const DIFFICULTY_GROUPS = {
    easy: [
        "stable_wifi_easy",
        "office_wifi_easy"
    ],
    medium: [
        "home_evening_mild_congestion",
        "fake_recovery_mobile",
        "lte_5g_handover",
        "fcc_broadband_variable"
    ],
    hard: [
        "train_tunnel_fades",
        "stadium_congestion_collapse",
        "docsis_bufferbloat_upload",
        "competing_video_call",
        "starlink_jitter_dropouts",
        "cell_edge_handover_gap"
    ]
};

const TARGETS = {
    easy: {
        label: "classic +1%",
        requiredImprovementPct: 1,
        closeBandPct: 10,
        description:
            "Advanced should be at least 1% above the best classic policy on easy traces while staying high-quality and stall-free."
    },
    medium: {
        label: "classic +30%",
        requiredImprovementPct: 30,
        requiredBasicImprovementPct: null,
        requiredClassicImprovementPct: 30,
        closeBandPct: null,
        description:
            "Advanced should improve QoE by at least 30% over the best classic algorithm."
    },
    hard: {
        label: "classic +50%",
        requiredImprovementPct: 50,
        requiredBasicImprovementPct: null,
        requiredClassicImprovementPct: 50,
        closeBandPct: null,
        description:
            "Advanced should improve QoE by at least 50% over the best classic algorithm."
    }
};

function difficultyForProfile(profile) {
    for (const [difficulty, profiles] of Object.entries(DIFFICULTY_GROUPS)) {
        if (profiles.includes(profile)) {
            return difficulty;
        }
    }

    return "unknown";
}

function targetForProfile(profile) {
    const difficulty = difficultyForProfile(profile);

    return {
        difficulty,
        ...(TARGETS[difficulty] || {
            label: "unclassified",
            requiredImprovementPct: 0,
            closeBandPct: null,
            description:
                "Profile is not part of the 2 easy / 3 medium / 5 hard benchmark taxonomy."
        })
    };
}

function evaluateTarget(profile, improvementPct) {
    const target = targetForProfile(profile);

    if (!Number.isFinite(improvementPct)) {
        return {
            ...target,
            pass: false,
            close: null,
            status: "missing"
        };
    }

    const pass =
        improvementPct >= target.requiredImprovementPct;

    const close =
        target.closeBandPct == null
            ? null
            : Math.abs(improvementPct) <= target.closeBandPct;

    return {
        ...target,
        pass,
        close,
        status:
            pass
                ? "pass"
                : "fail"
    };
}

function requiredImprovementForDifficulty(difficulty) {
    return TARGETS[difficulty]?.requiredImprovementPct ?? 0;
}

function orderedProfiles() {
    return [
        ...DIFFICULTY_GROUPS.easy,
        ...DIFFICULTY_GROUPS.medium,
        ...DIFFICULTY_GROUPS.hard
    ];
}

module.exports = {
    DIFFICULTY_GROUPS,
    TARGETS,
    difficultyForProfile,
    requiredImprovementForDifficulty,
    targetForProfile,
    evaluateTarget,
    orderedProfiles
};
