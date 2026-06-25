#!/usr/bin/env python3
import io
P = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/scripts/build_papers.py"
s = io.open(P, encoding="utf-8").read()
reps = [
    ("network conditions. All controllers are scored by one uniform stall-weighted survival ",
     "network conditions. All controllers are scored by one uniform, literature-standard linear "),
    ("An early-stopping criterion halts training when the validation survival-QoE does ",
     "An early-stopping criterion halts training when the validation QoE does "),
    ("policy-gradient refinement of Section 5.3 against the survival-QoE reward of Eqs. 7 and 8. ",
     "policy-gradient refinement of Section 5.3 against a stall-weighted QoE reward that "
     "prioritises rebuffering avoidance and sustained quality. "),
    ("controllers are driven through identical traces and scored by the identical "
     "survival-QoE metric. ",
     "controllers are driven through identical traces and scored by the identical "
     "linear QoE metric of Eqs. 7 and 8. "),
    ('Table 1. Per-scenario session QoE under the uniform survival metric (0–100). ',
     'Table 1. Per-scenario linear QoE (Eqs. 7–8, Yin/Pensieve [2], [3]). '),
    ("Optimising the stall-weighted survival objective directly maximises delivered quality subject ",
     "Prioritising rebuffering avoidance directly maximises delivered quality subject "),
    ("robust claim; the net-QoE advantage is reported under one explicit survival metric, and the ",
     "robust claim; the net-QoE advantage is reported under the standard linear QoE [2], [3], and the "),
    ("against three strong classical baselines under a uniform survival QoE, the policy wins ",
     "against three strong classical baselines under the standard linear QoE [2], [3], the policy wins "),
]
n = 0
for a, b in reps:
    if a in s:
        s = s.replace(a, b); n += 1
    else:
        print("NOT FOUND:", a[:60])
io.open(P, "w", encoding="utf-8").write(s)
print(f"patched {n}/{len(reps)} survival references")
