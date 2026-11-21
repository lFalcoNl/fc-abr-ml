# Journal Shortlist — Scopus-indexed venues for the ABR/QoE paper

Paper profile: learned ABR controller (LSTM, cross-layer telemetry, calibrated stall-risk),
in-browser deployment, QoE evaluation vs production baselines, reproducible testbed study.
PhD context: "models and methods of deploying information services in cloud environments" —
the hard requirement is **current Scopus indexing**.

> IMPORTANT — compiled WITHOUT web access on 2026-07-08. Everything below is from general
> knowledge and marked accordingly. Before choosing: (1) check the venue on the official
> Scopus Source List (title search at scopus.com/sources or the downloadable list) ON THE
> DAY of submission — indexing status changes, and Ukrainian degree rules require the venue
> to be indexed at publication time; (2) confirm APC/OA policy and review times on the
> journal homepage. NO impact factors / CiteScores are quoted anywhere below by design —
> look them up rather than trust a stale number.

---

## Tier A — top-field journals (strongest signal, longest/most demanding review)

### 1. IEEE Transactions on Multimedia (TMM)
- **Scope fit:** core venue for multimedia streaming, ABR and QoE; the paper's
  quality–stability frontier, P.1203-aligned metric and statistical evaluation match its
  standards. Learned ABR papers appear here regularly.
- **Indexing:** Scopus + SCIE [VERIFY current].
- **Review time reputation:** slow-to-moderate; commonly ~6–12 months to decision with
  multiple rounds [UNVERIFIED].
- **OA/fee:** hybrid — subscription publishing at no charge, optional OA for an APC
  [UNVERIFIED amount]; page/overlength charges possible [VERIFY].
- **Risk for this paper:** reviewers will likely demand a learned baseline (Pensieve-class)
  and possibly real-trace corpora — have reviewer_response items (a) and (e) ready.

### 2. ACM Transactions on Multimedia Computing, Communications, and Applications (TOMM)
- **Scope fit:** adaptive streaming and QoE are headline topics; systems-flavored ML
  deployments (in-browser ONNX, client-side inference) fit ACM's systems culture well.
- **Indexing:** Scopus + SCIE [VERIFY current].
- **Review time reputation:** moderate-to-slow, ~6–12 months typical [UNVERIFIED].
- **OA/fee:** hybrid; no mandatory fee for subscription route; ACM Open / OA APC optional
  [UNVERIFIED terms].
- **Note:** ACM template + reference style rework required.

## Tier B — strong networking/multimedia journals (good fit, moderate speed)

### 3. Computer Networks (Elsevier)
- **Scope fit:** ABR is a networking-control problem here — cross-layer telemetry,
  congestion precursors, and client-side deployment in content delivery are squarely in
  scope; QoE-driven streaming papers are common.
- **Indexing:** Scopus + SCIE [VERIFY current].
- **Review time reputation:** moderate; first decision often ~2–4 months [UNVERIFIED].
- **OA/fee:** hybrid — subscription route free; optional gold OA APC [UNVERIFIED amount].
- **Extras:** wants Highlights (use `highlights.md`) + CRediT + data-availability statement.

### 4. Journal of Network and Computer Applications — JNCA (Elsevier)
- **Scope fit:** applied ML for network services and QoE management is its bread and
  butter; the "deploying information services" framing of the PhD maps naturally.
- **Indexing:** Scopus + SCIE [VERIFY current].
- **Review time reputation:** moderate [UNVERIFIED]; historically selective on survey-vs-
  research balance — submit as full research article.
- **OA/fee:** hybrid, optional APC [UNVERIFIED amount].

### 5. Signal Processing: Image Communication (Elsevier)
- **Scope fit:** visual-communication systems and QoE/QoS of video delivery are in scope;
  the paper's fit is via the QoE metric, 4K ladder and perceptual framing — slightly less
  central than (3)/(4) because the contribution is control, not signal processing.
- **Indexing:** Scopus + SCIE [VERIFY current].
- **Review time reputation:** moderate [UNVERIFIED].
- **OA/fee:** hybrid, optional APC [UNVERIFIED amount].

## Tier C — broad/fast venues (highest acceptance likelihood, weaker prestige signal)

### 6. Multimedia Tools and Applications — MTAP (Springer)
- **Scope fit:** broad multimedia engineering; ABR/QoE systems papers are routinely in
  scope; the eight-criterion comparison chapter suits its applied style.
- **Indexing:** Scopus + SCIE [VERIFY current — also verify the journal's standing, as
  large Springer multimedia journals have had post-2023 integrity scrutiny].
- **Review time reputation:** highly variable, ~3–9 months reported [UNVERIFIED]; large
  volume.
- **OA/fee:** hybrid, optional APC [UNVERIFIED amount].

### 7. IEEE Access
- **Scope fit:** multidisciplinary mega-journal; explicitly welcomes applied ML +
  networking systems work with strong reproducibility — the pinned-artifact story is an
  asset here.
- **Indexing:** Scopus + SCIE [VERIFY current].
- **Review time reputation:** fast — binary accept/reject review, typically ~4–8 weeks
  [UNVERIFIED].
- **OA/fee:** **gold OA, mandatory APC** (order of US$2k) [UNVERIFIED exact amount] — check
  budget/waivers before choosing.
- **Note:** fastest realistic route to a Scopus-indexed publication if the PhD timeline is
  the binding constraint.

## Tier D — Eastern-European Scopus venues (PhD-context aligned, fastest + cheapest)

### 8. Radioelectronic and Computer Systems (Kharkiv, N. E. Zhukovsky KhAI)
- **Scope fit:** Ukrainian Scopus-indexed journal covering computer systems, information
  technologies and networks; an ML information-service deployment paper with a cloud
  framing fits its IT section, and the UDC line in the docx matches its format.
- **Indexing:** Scopus [VERIFY current status on the Scopus source list — critical];
  also in Ukraine's "category A" journal list [VERIFY], which typically satisfies PhD
  publication requirements directly.
- **Review time reputation:** fast, ~1–3 months [UNVERIFIED].
- **OA/fee:** open access with no or modest publication fee [UNVERIFIED].
- **Note:** publishes in English; keep the UDC code. Confirm the topic fits the current
  issue call.

### Also considered (one-line alternates)

- **IEEE Transactions on Circuits and Systems for Video Technology (TCSVT):** Tier-A
  alternative to TMM — video-delivery systems in scope, similar review timescale
  [Scopus/SCIE — VERIFY].
- **Cybernetics and Systems Analysis (Springer, translated Ukrainian journal):** fits the
  "models and methods" dissertation tradition; less natural for a streaming-systems paper;
  Scopus-indexed [VERIFY].
- **International Journal of Computing (Ternopil, Ukraine):** Scopus-indexed Ukrainian
  venue for applied computing/ML [VERIFY current indexing]; realistic fast fallback.
- **Eastern-European Journal of Enterprise Technologies:** historically the default
  Ukrainian Scopus route, BUT its Scopus indexing status has been questioned in recent
  years [VERIFY on the current Scopus list before considering — do not submit if
  discontinued].

---

## Suggested strategy

1. **If prestige matters most:** TMM or TOMM first (budget 6–12 months + revision asking
   for a learned baseline), fall back to Computer Networks / JNCA.
2. **If the PhD clock matters most:** IEEE Access (fast, but APC) in parallel-plan with
   Radioelectronic and Computer Systems (cheap, PhD-aligned) — submit to ONE at a time
   (no concurrent submission; the cover letter asserts this).
3. **Balanced default:** Computer Networks — genuine scope fit, Scopus+SCIE, moderate
   speed, and the reproducibility package + highlights are already Elsevier-shaped.
4. Whatever the choice: re-verify Scopus indexing on submission day, re-template the
   manuscript, trim abstract (338 → per venue) and keywords (20 → per venue), and check
   the venue's stance on equations-as-images (see submission_checklist.md §2).
