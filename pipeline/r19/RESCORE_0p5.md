# Minimum criterion under the 0.5 VMAF tolerance (DECISIONS 2026-11-08 09:20), every scored variant

PASS = gate_holds AND all 10 primary z >= 4 AND no primary cell harmed (vmaf_mean cells: significantly worse than -0.5; other cells: significantly worse than 0; Holm 10, one-sided 0.05).

| variant | full 4000 | half A (i even) | half B (i odd) | old strict rule (full; cells) | vmaf vs R15 | informational losses | R19 target |
|---|---|---|---|---|---|---|---|
| R19a | PASS (z 7.55, gate True, viol 0, harmed 0) | PASS (z 6.66, gate True, viol 0, harmed 0) | PASS (z 4.21, gate True, viol 0, harmed 0) | FAIL (3) | -0.1198 | 5 | False |
| R19b | PASS (z 7.4, gate True, viol 0, harmed 0) | PASS (z 6.59, gate True, viol 0, harmed 0) | PASS (z 4.09, gate True, viol 0, harmed 0) | FAIL (3) | -0.1186 | 5 | False |
| R19c | PASS (z 7.56, gate True, viol 0, harmed 0) | PASS (z 6.8, gate True, viol 0, harmed 0) | PASS (z 4.14, gate True, viol 0, harmed 0) | FAIL (3) | -0.1081 | 5 | False |
| R19e_s2 | PASS (z 7.25, gate True, viol 0, harmed 0) | PASS (z 6.45, gate True, viol 0, harmed 0) | PASS (z 4.04, gate True, viol 0, harmed 0) | FAIL (3) | -0.1137 | 5 | False |
| R19d_f15 | PASS (z 7.51, gate True, viol 0, harmed 0) | PASS (z 6.72, gate True, viol 0, harmed 0) | PASS (z 4.14, gate True, viol 0, harmed 0) | FAIL (3) | -0.0981 | 4 | False |
| R19f | FAIL (z 7.09, gate False, viol 2, harmed 0) | FAIL (z 6.31, gate False, viol 2, harmed 0) | FAIL (z 3.99, gate True, viol 0, harmed 0) | FAIL (0) | 0.01 | 4 | False |
| R19g_m0 | FAIL (z 6.85, gate False, viol 2, harmed 0) | FAIL (z 5.89, gate False, viol 2, harmed 0) | FAIL (z 3.99, gate True, viol 0, harmed 0) | FAIL (0) | 0.0354 | 4 | False |
| R19h | PASS (z 7.24, gate True, viol 0, harmed 0) | PASS (z 6.26, gate True, viol 0, harmed 0) | PASS (z 4.14, gate True, viol 0, harmed 0) | FAIL (3) | -0.0727 | 4 | False |
| R19i | FAIL (z 6.85, gate False, viol 2, harmed 0) | FAIL (z 5.89, gate False, viol 2, harmed 0) | FAIL (z 3.99, gate True, viol 0, harmed 0) | FAIL (0) | 0.0354 | 4 | False |
| R19m_c3 | FAIL (z 6.46, gate False, viol 3, harmed 0) | FAIL (z 5.88, gate False, viol 2, harmed 0) | FAIL (z 3.48, gate True, viol 0, harmed 0) | FAIL (0) | 0.0563 | 4 | False |
| R19l | PASS (z 6.83, gate True, viol 0, harmed 0) | PASS (z 6.24, gate True, viol 0, harmed 0) | FAIL (z 3.61, gate True, viol 0, harmed 0) | FAIL (3) | -0.0518 | 4 | False |
