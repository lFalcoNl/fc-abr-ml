# Vendored UNCHANGED from origin/claude/r14-w2 58371180be9b91ca8304eaf14335246eaaa343f3, pipeline/r14/metrics/yin_qoe.py
"""Linear QoE of Yin, Jindal, Sekar, Sinopoli, "A Control-Theoretic Approach for Dynamic Adaptive Video Streaming
over HTTP", ACM SIGCOMM 2015, Sec. 3 Eq. (1)-(5):

    QoE = sum_k q(R_k) - lambda * sum_k |q(R_{k+1}) - q(R_k)| - mu * sum_k rebuffer_k - mu_s * T_s

q = identity on bitrate in kbps; paper's "Balanced" weights lambda=1, mu=mu_s=3000.
Variant (NOT in Yin): q = VMAF (0-100), lambda=1, mu=mu_s=100 VMAF-points per second, the scale Puffer
(Yan et al. NSDI 2020) uses for SSIM-dB. Both are reported per segment (divide by n).
"""
from __future__ import annotations

LAMBDA, MU, MU_S = 1.0, 3000.0, 3000.0
LAMBDA_V, MU_V, MU_S_V = 1.0, 100.0, 100.0


def linear_qoe(q: list[float], rebuffer_s: float, startup_s: float, lam: float, mu: float, mu_s: float) -> float:
    if not q:
        return 0.0
    smooth = sum(abs(b - a) for a, b in zip(q, q[1:]))
    return (sum(q) - lam * smooth - mu * rebuffer_s - mu_s * startup_s) / len(q)


def yin_bitrate_qoe(rate_kbps: list[float], rebuffer_s: float, startup_s: float) -> float:
    return linear_qoe(rate_kbps, rebuffer_s, startup_s, LAMBDA, MU, MU_S)


def yin_vmaf_qoe(vmaf: list[float], rebuffer_s: float, startup_s: float) -> float:
    return linear_qoe(vmaf, rebuffer_s, startup_s, LAMBDA_V, MU_V, MU_S_V)
