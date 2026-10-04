# V13 phase declaration (committed before any v13 design work)

Goal: a controller that is significantly better than every baseline in each of the ten synthetic
environment types (abr.data.scenarios), and then on the real GPS pool.

* Seeds 300..339 were scored once in the regime study (8ea113a). From now on they are
  DEVELOPMENT data for v13: designs may be studied and tuned on them, openly.
* Confirmation data, used for nothing until a v13 rule is committed: fresh seeds 400..439
  (40 per type), scored once. The real GPS pool (2 scorings left under V12) only after that.
* Training stays on train traces (synthetic train seeds + expanded_norway real train).
