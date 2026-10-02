# Filling the papers once the standings land

Both manuscripts carry `[[PLACEHOLDER]]` markers wherever a number from the
final run belongs. Nothing is invented: each marker names exactly what goes
there and where it comes from.

## Where the numbers come from

`abr_v2/artifacts/<run>/report_both.json`, written by `scripts_report_both.py`.
It carries, per substrate, the controller summaries, the paired comparisons
with BH-FDR, and the clairvoyant ceiling.

## Marker inventory

| marker | what it is | source |
|---|---|---|
| `[[REF_NORWAY]]` | Riiser et al., MMSys 2013, doi:10.1145/2483977.2483991 | fixed |
| `[[REF_BELGIUM]]` | van der Hooft et al., IEEE Comm. Letters 2016, doi:10.1109/LCOMM.2016.2601087 | fixed |
| `[[N_TRAIN_WINDOWS]]` `[[N_EVAL_WINDOWS]]` | real-trace window counts | `real_traces.train_suite` / `eval_suite` |
| `[[N_TRAIN_REC]]` `[[N_EVAL_REC]]` | distinct recordings each side | derived from window names |
| `[[N_REAL_EPISODES]]` | episodes per controller on real traces | `report_both.json: real.n_sessions` |
| `[[R_ROW_1..7]]` | one table row per controller, QoE ordered | `real.summaries` |
| `[[R_CMP_1..6]]` | one row per paired comparison | `real.comparisons_mu16` |
| `[[REAL_CEILING]]` `[[REAL_OURS]]` | ceiling and our QoE on real traces | `real.ceiling_mu16`, the method's row |
| `[[NORWAY_BELOW_FLOOR]]` | share of Norway samples below the lowest rung | measured from the dataset |
| `[[REAL_RESULT_NARRATIVE]]` | the honest reading: rank, what is significant, what is not | written from the table |
| `[[REAL_VS_SYNTH]]` | where the two substrates agree and where they do not | written from both tables |
| `[[RUN]]` | the artifacts directory of record | the run being reported |

## Rules for the narrative markers

These are the ones that can be written dishonestly, so the constraints are
explicit:

1. State the RANK on each substrate before stating any margin. If the
   controller is not first on a substrate, that sentence comes first.
2. A comparison that is not significant is reported as not significant, in the
   same sentence as its mean difference. No "trending towards".
3. Where an aggregate is driven by a small number of episodes, say so and give
   the median alongside the mean.
4. The Belgium subset is a ceiling regime; any aggregate that includes it must
   say that it cannot separate controllers.
5. The Norway subset has physically unavoidable rebuffering; the clairvoyant
   reference stalls there too, and that number is quoted whenever Norway
   rebuffering is discussed.

## Order of work

Ukrainian first, since it is submitted first, then the English twin. Both
builders verify after rendering: the Ukrainian one fails if any source
paragraph is dropped, and both audits must stay green
(`audit_prose.py`, `audit_eligibility.py`, `audit_figure_provenance.py`).
