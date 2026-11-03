# T2 side track: Sabre (UMass-LIDS/sabre) BOLA as a released-code comparator — HARD CUTOFF 2026-11-04 06:00Z

Read pipeline/r14f/briefs/resume/COMMON_R.md and pipeline/r14f/design_default_pool.md sections 3 and 6 (adapter pattern). Tag: sabre.
Owner (20:45Z): check Sabre for BOLA without delaying the freeze. Sabre, by the BOLA authors (Python), has BOLA/BOLA-E, the throughput
rule and the dynamic rule. Vendor it UNMODIFIED from the official upstream at a pinned commit (git ls-remote and
raw.githubusercontent.com work; gh api is blocked), with a manifest (URL, commit, sha256 per file) and a test that fails on any
difference, an I/O-only adapter to our simulator (segment sizes, throughput samples, buffer level; Sabre's published defaults;
abandonment only if Sabre's own BOLA-E does it), and a parity smoke on 20 rp9 windows (LEDGER R14F-dev-sabre-parity is committed:
descriptive, no acceptance). If it is not wired, tested and ready for the margin run by 06:00Z, BOLA stays out and is disclosed.
Files (yours only; another agent owns third_party/manifest14.json, vendor14.py, released14.py, puffer_shim: do not touch them):
third_party/sabre@<commit>/..., third_party/manifest_sabre14.json, pipeline/r14/vendor_sabre14.py (fetch/verify),
pipeline/r14/test_vendor_sabre14.py, pipeline/r14/sabre14.py (SabreArm with the simulator's Policy protocol as released14.py will
use it: find abr_v2/src/abr/eval/simulator.py's protocol, cite file:line; build_sabre(name) reading pipeline/comparator_defaults_sabre14.json
with every parameter's value, source file:line at the pinned commit, class; observation conversion only), pipeline/r14/test_sabre14.py
(pass-through; no wrapper of ours; defaults found at their cited lines), pipeline/r14/results_sabre14/parity_rp9.md.
Which Sabre variant is "Sabre's default" (BOLA vs BOLA-E vs dynamic) at its CLI defaults: state it with file:line; the registered arm is
that default, named sabre_<variant>. Sabre's player model (buffer size, segment handling) vs ours: the adapter feeds Sabre's abr class
only; disclose any Sabre-internal assumption that cannot be honoured. Run the parity with nice 19, <= 2 processes. Do not commit.
Report (short): pin, files, test results, the default variant, parity numbers, the exact wiring needed in claim14/gate/from_findings14,
and whether the 06:00Z cutoff is met.
