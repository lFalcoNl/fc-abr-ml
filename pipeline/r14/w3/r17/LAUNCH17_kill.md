# R17 job 1 launch template (§3 kill check of W6's F1/F2), prepared before the names land

Per variant V (W6's registered name, claude/r17-variants commit FC), cell id `c17_F1` / `c18_F2`:

0. Local pre-check (dev box, sparse fcabr worktree at FC): `fcabr.variants.named.resolve(V)` is not None, and `tree_sha256(V)` equals W6's
   registered tree_sha256 (identity, §7); `pytest` of W6's variant test at FC passes.
1. LEDGER prereg line (date -u) with V, FC, tree_sha256, cell id.
2. One runner session per variant (create_session, source claude/r14-w3, tag r17-w3-runner), prompt = the R16 c15 runner prompt with
   `runner16f.sh <cell> <V> <FC> "final_j0 final_j2 none_j0"` (sparse fcabr worktree, fail-safe preflight: the plain R15 config through
   that fcabr tree must reproduce the committed R15 SEL rows on i < 8). Rows: branches r16-w3-sel-<cell>-{final_j0,final_j2,none_j0}.
3. When both are done: `python3 -I r17/kill17.py c17_F1 c18_F2 --b 10000` -> r17/KILL17.md/.json (analysis14 19fbb188 asserted);
   commit, LEDGER result line, send the coordinator verdict + sha; archive the runners.

kill17.py parity (before any F row): on c16_rfB4_m0 (B 300) it reproduces C4_KILL16 (final dVMAF -0.109, other 9 all rejected,
secondary_ok True -> KILLED); smoke outputs deleted.
