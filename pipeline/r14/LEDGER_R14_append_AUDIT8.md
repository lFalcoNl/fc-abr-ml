# Text for AUDIT_R14.md section 8 (to insert after 8.8; not applied by this pass)

Status: written by the LEDGER gap-fill pass on 2026-11-03. This pass was not allowed to write `pipeline/AUDIT_R14.md`, so the
paragraph below is for the agent or coordinator that owns that file. Verification status is stated inside it.

### 8.9 LEDGER R14-* entries (prepared, not appended)

`pipeline/r14/LEDGER_R14_append.jsonl` holds one JSON line per deliverable, ready for the coordinator to append to
`pipeline/LEDGER.jsonl` (which has 395 lines and no `R14` string: `wc -l`, `grep -c R14` -> 395, 0):
`R14-real-trigger`, `R14-tcpinfo-planner`, `R14-ssim-bounded`, `R14-outage-forecast`, `R14-comparator-hardening`,
`R14-from-findings` (files with sha256 and mtime, the pre-stated acceptance rule with `file:line`, result, decision,
verification status), `R14-audit`, `R14-pipeline`, and one `note` line `R14-ledger-provenance`. Before this file, only
`fix_comparator_hardening.md:316` and `fix_tcpinfo_planner.md:216` carried suggested LEDGER text. Two other fix files
(`fix_outage_forecast.md:182-183`) say the rejection itself is the entry.

**Order of rules and results is not externally verifiable.** The acceptance rules were written into untracked files
(`fix_*.md`, `exp_*.py`) before the full runs, but no commit or external timestamp exists (`git status --short` shows
`?? pipeline/r14/`), and filesystem mtimes record only the last write. In fact no full run exists for any of the six
fixes. The evidence is dry runs, 20-window pilots, and for 8.1 and 8.4 the offline gate and E1-E3. The mtimes show that for
8.4 `exp_outage_forecast.py` (02:39:54Z, holds the gate) is later than every result file (latest 02:38:04Z), and for 8.1
`exp_real_trigger.py` (02:05:34Z) is later than `offline.json` (01:54:34Z), so "gate written before the first number" is
not verifiable for either. To fix this, commit `pipeline/r14/` before any further run and cite the commit hash in the ledger.

Re-run in the gap-fill pass: `exp_real_trigger.gate_status()` and `exp_outage_forecast.gate_status()` (both False, same
strings as 8.8); `test_comparator14.py` 7 passed; `test_from_findings14.run_all()` 16 of 16 (pytest collects 15 from that
file); `gate_r14.py --self-test` OK. Not re-run: every full-run figure, the browser items, `lock_r14.py`, `draw_r14.py`,
`claim14.py`.
