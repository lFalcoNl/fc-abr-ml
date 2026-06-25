# Scopus Draft Output

Generated from per-algorithm sources:
- `Proposed QoE Aware ML ABR` (`advanced_full`): `scopus_legit_files/advanced_best_by_seed_v5`
- `EWMA Throughput ABR` (`ewma_throughput`): `scopus_json`
- `Hybrid Buffer Throughput ABR` (`hybrid_buffer_throughput`): `scopus_json`

- JSON files valid after cleaning: 120
- JSON files included in final paper charts/tables: 120
- JSON files quarantined: 0
- Algorithms found: EWMA Throughput ABR, Hybrid Buffer Throughput ABR, Proposed QoE Aware ML ABR
- Scenarios found: competing_video_call, docsis_bufferbloat_upload, fake_recovery_mobile, home_evening_mild_congestion, lte_5g_handover, office_wifi_easy, stable_wifi_easy, stadium_congestion_collapse, starlink_jitter_dropouts, train_tunnel_fades
- Charts: `charts/`
- Tables: `tables/`
- Final paper: `final_scopus_paper.docx` and `final_scopus_paper.md`
- Provenance: `result_provenance.json`
- Internal validation notes: `internal_validation_notes.md`

The decision timeframe figures are selected by deterministic rules, not by manual visual cherry-picking. Full aggregate distribution statistics are preserved in internal validation outputs, but the main Scopus visual story emphasizes QoE, stall avoidance, buffer stability, and decision-critical behavior.
