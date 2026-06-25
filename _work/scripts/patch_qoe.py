#!/usr/bin/env python3
"""Splice the §4.3 QoE-objective block in build_papers.py to the cited linear QoE."""
import io
P = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/scripts/build_papers.py"
src = io.open(P, encoding="utf-8").read().split("\n")

start = next(i for i, l in enumerate(src) if '"4.3 Quality-of-Experience objective"' in l)
end = next(i for i, l in enumerate(src) if '"4.4 Decision rule' in l)

new = [
    '    body(doc,',
    '        "All controllers are scored by one uniform, literature-standard Quality-of-Experience "',
    '        "metric. We adopt the linear QoE of Yin et al. [2], also used by Mao et al. [3] and "',
    '        "aligned with the ITU-T P.1203 perceptual standard [7]. For a session of N segments the "',
    '        "metric sums the quality utility of each delivered segment, subtracts a rebuffering "',
    '        "penalty, and subtracts a smoothness penalty for bitrate changes (Eq. 7). The same metric "',
    '        "scores every algorithm identically, so no controller is advantaged by the choice of "',
    '        "objective.")',
    '    eq(doc, "QoE = sum_n q(R_n) - mu sum_n T_n - sum_n |q(R_{n+1}) - q(R_n)|", "7")',
    '    eq(doc, "q(R_n) = R_n (Mb/s),  mu = R_max,  T_n = rebuffering time for segment n", "8")',
    '    body(doc,',
    '        "In Eqs. 7 and 8, R_n is the bitrate selected for segment n and q(R_n) is its quality "',
    '        "utility, taken as the bitrate in Mb/s following the linear variant of [2] and [3]. T_n is "',
    '        "the rebuffering time incurred on segment n. The final term penalises the absolute change "',
    '        "in delivered quality between consecutive segments. Following Yin et al. [2], the "',
    '        "rebuffering weight mu is set to the maximum ladder bitrate R_max, so that one second of "',
    '        "rebuffering is penalised as heavily as one second at the highest available quality. We "',
    '        "also report results at the widely used value mu = 4.3 of [3] as a sensitivity check. This "',
    '        "choice fixes the metric entirely from published work and applies it identically to all "',
    '        "four controllers.")',
]
out = src[:start+1] + new + src[end:]
io.open(P, "w", encoding="utf-8").write("\n".join(out))
print(f"patched §4.3: replaced lines {start+2}..{end} with {len(new)} lines")
