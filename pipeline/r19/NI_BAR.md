# Confirmatory non-inferiority bar on the full dev 4000 (12 cells: startup <= 0.25 s, stall_count <= 0.05, vmaf_p5 <= 1.0 worse, vs each comparator, pooled; one-sided 95% bootstrap lower bound; Holm over 12)

Each cell: ML advantage lower bound (margin); non-inferior = bound above -margin. Holm verdict in the last row.

| variant | dashjs startup_ | dashjs stall_co | dashjs vmaf_p5 | dashjs startup_ | dashjs stall_co | dashjs vmaf_p5 | robust startup_ | robust stall_co | robust vmaf_p5 | fugu startup_ | fugu stall_co | fugu vmaf_p5 | NI bar (Holm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| r19n | -0.0547 (-0.25) | 0.219 (-0.05) | 5.47 (-1) | -0.0547 (-0.25) | 0.078 (-0.05) | 14.7 (-1) | 0 (-0.25) | 1.32 (-0.05) | 5.17 (-1) | 0 (-0.25) | 3.16 (-0.05) | -0.382 (-1) | MET |
