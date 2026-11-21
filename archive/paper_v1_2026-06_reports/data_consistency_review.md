# Data Consistency Review

Evidence chain: raw JSON source directories -> generated Scopus cleaning pass -> cleaned summaries -> chart data JSON -> Makohon_Publishing.docx.

- JSON files parsed/used in final paper: 120
- Quarantined JSON files: 0
- Algorithms: Proposed QoE Aware ML ABR, EWMA Throughput ABR, Hybrid Buffer Throughput ABR
- Advanced source: `scopus_legit_files/advanced_best_by_seed_v5`
- Classic source: `scopus_json` and `scopus_json`
- QoE objective shown in validated files: `qoe_0_100_v5`

## Advisor-safe conclusions

- All displayed aggregate values are computed from cleaned result summaries, not manually edited tables.
- Main comparisons use only the two practical rule-based ABR policies and the proposed ML policy.
- Decision windows are explanatory case studies selected by objective rules; they do not replace aggregate metrics.
- Weak or seed-strict cases are discussed as limitations instead of hidden.
