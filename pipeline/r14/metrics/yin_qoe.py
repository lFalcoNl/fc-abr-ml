"""Linear QoE of Yin, Jindal, Sekar, Sinopoli, "A Control-Theoretic Approach for Dynamic Adaptive Video Streaming
over HTTP", ACM SIGCOMM 2015, Sec. 3 Eq. (1)-(5):

    QoE = sum_k q(R_k) - lambda * sum_k |q(R_{k+1}) - q(R_k)| - mu * sum_k rebuffer_k - mu_s * T_s

q = identity on the NOMINAL ladder bitrate of the rung played, in kbps (Yin's R_k is the chosen track's bitrate, not the
bytes delivered; DECISIONS 2026-11-04 17:20Z item 6). Primary weights: the paper's "Balanced" set lambda=1, mu=mu_s=3000.
Registered weight sensitivity (DECISIONS 17:20Z item 6; Yin et al. Sec. 7 presets): WEIGHTS below, incl.
"avoid_rebuffering" = lambda 1, mu = mu_s = 6000.
Variant (NOT in Yin): q = VMAF (0-100), lambda=1, mu=mu_s=100 VMAF-points per second, the scale Puffer
(Yan et al. NSDI 2020) uses for SSIM-dB. Both are reported per segment (divide by n).
"""
from __future__ import annotations

LAMBDA, MU, MU_S = 1.0, 3000.0, 3000.0
LAMBDA_V, MU_V, MU_S_V = 1.0, 100.0, 100.0
# (lambda, mu, mu_s) of Yin et al. 2015 Sec. 7 ("Balanced", "Avoid Instability", "Avoid Rebuffering")
WEIGHTS = {"balanced": (1.0, 3000.0, 3000.0), "avoid_instability": (3.0, 3000.0, 3000.0),
           "avoid_rebuffering": (1.0, 6000.0, 6000.0)}
# Puffer's own MPC / Fugu objective at pin 7694567: per chunk SSIM(dB) - SSIM_DIFF_COEFF * |dSSIM(dB)|
# - REBUFFER_LENGTH_COEFF * stall_s, with SSIM_DIFF_COEFF = 1 (src/abr/puffer.hh:23, src/abr/mpc.hh:22) and
# REBUFFER_LENGTH_COEFF = 20 (src/abr/puffer.hh:22, src/abr/mpc.hh:21); StanfordSNR/puffer@7694567162669c9067123bcf09c7f1a712f42e7e
# (file:line as checked token-by-token in pipeline/comparator_defaults14.json, branch claude/r14-w1).
PUFFER_SSIM_DIFF_COEFF, PUFFER_REBUFFER_LENGTH_COEFF = 1.0, 20.0


def linear_qoe(q: list[float], rebuffer_s: float, startup_s: float, lam: float, mu: float, mu_s: float) -> float:
    if not q:
        return 0.0
    smooth = sum(abs(b - a) for a, b in zip(q, q[1:]))
    return (sum(q) - lam * smooth - mu * rebuffer_s - mu_s * startup_s) / len(q)


def yin_bitrate_qoe(rate_kbps: list[float], rebuffer_s: float, startup_s: float) -> float:
    return linear_qoe(rate_kbps, rebuffer_s, startup_s, LAMBDA, MU, MU_S)


def yin_vmaf_qoe(vmaf: list[float], rebuffer_s: float, startup_s: float) -> float:
    return linear_qoe(vmaf, rebuffer_s, startup_s, LAMBDA_V, MU_V, MU_S_V)


def yin_bitrate_qoe_weights(rate_kbps: list[float], rebuffer_s: float, startup_s: float, preset: str) -> float:
    lam, mu, mu_s = WEIGHTS[preset]
    return linear_qoe(rate_kbps, rebuffer_s, startup_s, lam, mu, mu_s)


def puffer_objective(ssim_db: list[float], stall_s: float) -> float:
    """Puffer's objective per played segment: (sum SSIM_dB - 1 * sum |dSSIM_dB| - 20 * stall_s) / n. Startup is not in
    Puffer's per-chunk objective and is left out (it is reported on its own)."""
    return linear_qoe(ssim_db, stall_s, 0.0, PUFFER_SSIM_DIFF_COEFF, PUFFER_REBUFFER_LENGTH_COEFF, 0.0)
