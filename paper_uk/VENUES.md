# Venue check for the FC-ABR paper

Written 2026-11-02 for the publication package (branch `claude/r14-audit`). English. The paper: a learned ABR
controller (dynamic-programming planner with a neural transmission-time predictor, a stall-risk constraint and a
learned download-abandonment rule), tested against six comparators under pre-registered protocols in a trace-driven
simulator (PREREG9) and in a real Chromium browser over mahimahi (RP10); see `pipeline/FINAL_REPORT_2026.md`.
**RP13 (the current browser test) is running and has no result: every mention of it in any manuscript stays a
placeholder.** The Ukrainian draft is `paper_uk/stattia_fcabr_uk.md` (about 8 journal pages, Ukrainian
"fakhove vydannia" structure).

## 0. How this was checked, and the limits of the check

- Only `WebSearch` worked in this session. Direct page access (`WebFetch`, `curl`) to every publisher and index host was
  refused by the session's network policy (HTTP 403 on CONNECT: dl.acm.org, link.springer.com, www.scimagojr.com,
  www.scopus.com, www.elsevier.com, journalinsights.elsevier.com, ieeeaccess.ieee.org, ieee-cas.org,
  signalprocessingsociety.org, ric.zp.edu.ua, journals.uran.ua, infotelesc.kpi.ua, openscience.in.ua,
  2026.acmmmsys.org). **No page below was opened directly.** Every statement rests on text that the search tool quoted
  from the cited page. Where only third-party aggregators (Editage, Researcher.life, Peeref, LetPub, academicjobs,
  SciJournal, resurchify) carried a figure, it is marked "(third-party)".
- **Scopus label used here.** `yes` = the journal's own page, the publisher's page, or a Scopus-derived record
  (SCImago profile or 2024/2025 SJR/CiteScore) states current coverage, as quoted in search results. `unverified` =
  only third-party aggregators, or nothing found. `no` = the journal's own indexing statement omits Scopus and an
  independent index (MIAR, or KPI's category list) shows no Scopus coverage. **Before submitting, open the Scopus
  source list (search by ISSN) and the journal's author page yourself**; the ISSNs are given below for that purpose.
- APCs and review times are quoted as found. Review-time statements from publishers exist only for Multimedia
  Systems and IEEE Access; the rest are aggregator estimates or anecdotes and are labelled as such.

## 1. What the paper needs from a venue

- An audience in multimedia systems / networking that values a real-player evaluation and a pre-registered,
  group-sequential statistical protocol; tolerance for an ML component (the planner and the learned trigger).
- Page budget: the protocol, two evaluation environments, the ablation and the limitations need roughly 12-14
  two-column pages in English. Tight limits (IEEE TMM: 13 pages at submission, charges from page 9) force cuts.
- Language: all international venues below are English-only. The Ukrainian draft fits only the Ukrainian journals
  that accept Ukrainian (section 4).
- Timing: RP13 is running. A submission now can report PREREG9 and RP10 (both complete) and describe RP13 as a
  registered, running test (placeholder), or wait for RP13. Do not submit a value for RP13.

## 2. Summary table

| # | Venue | Publisher | Type | Scopus (evidence) | Fit for this paper | OA / APC | Review time | Language | Sources |
|---|---|---|---|---|---|---|---|---|---|
| 1 | IEEE Transactions on Multimedia (TMM) | IEEE (Signal Processing Society lead) | journal | **yes** (SCImago 2025: SJR 1.989, Q1, H 173; aggregator coverage 1999-2025) | high: multimedia networking and systems are in scope | hybrid; no fee for the subscription route; OA APC: IEEE hybrid US$2,645 (open.ieee.org, undated) to US$2,800 (society pages, 2026 submissions); TMM row of the 2026 list not seen | no official figure found; aggregator "60-90 days to first decision" (third-party); one author anecdote of ~11 months to first review (2022) | English | S1-S4, S7-S10 |
| 2 | ACM TOMM (Trans. on Multimedia Computing, Communications and Applications) | ACM SIGMM | journal | **yes** (SCImago record 16857; SJR 2025 0.925 reported from SCImago data; Q1 in a 2024 institutional record) | very high: scope names multimedia communications, real-time protocols, resource-adaptive systems, multimedia streaming, quality of experience | ACM fully OA from 1 Jan 2026; APC waived for ACM Open institutions; list APC US$1,800 (US$1,300 ACM/SIG member) (third-party); 2026 subsidised US$1,450 / US$950 (third-party); waivers for low-income countries | no official figure; aggregators "6-8 months" and ">12 weeks" (third-party); one anecdote ~10 months to first major revision (2021-22) | English | S11-S13, S15-S18 |
| 3 | IEEE TCSVT (Trans. on Circuits and Systems for Video Technology) | IEEE Circuits and Systems Society | journal | **yes** (SCImago 2025: SJR 2.215, Q1, H 206, "Scopus data as of March 2026") | medium: scope is "circuits and systems aspects of all video technologies" with a "Communication, Networking, and Broadcast Technologies" area; ABR control is peripheral to its coding-centred core | hybrid; OA APC US$2,800 for 2026 submissions, 5% IEEE-member discount (official page); 14-page limit for Transactions Papers; overlength charges (official pages disagree: from page 12, or US$175/page from page 9) | not found | English | S2, S5, S6 |
| 4 | Computer Networks | Elsevier | journal | **yes** (Scopus-derived indicators relayed: SJR 2024 1.17 Q1 (university open data), SJR 2025 1.144 and CiteScore 10.7 (third-party); SCImago record 26811 not opened) | medium-high: "all topics of interest to those involved in the computer communications networking area", incl. multimedia quality of service and multimedia services; the ML planner needs a networking framing | hybrid; no fee for the subscription route; OA APC about US$3,440 / EUR 3,090 (third-party) | no official figure; "45 days to first decision", "2-3 months" (third-party); a reviewer reports "less than two months" per round | English | S19-S21 |
| 5 | Multimedia Systems | Springer Nature | journal | **yes** (publisher page lists SCOPUS; SCImago coverage 1993-2000, 2002-2023 as of March 2024 data) | high: "all aspects of multimedia computing, communication, storage, and applications"; theoretical, experimental and survey articles | hybrid (CC BY option); OA APC about EUR 2,990 (third-party); no fee for the subscription route | **publisher figure**: submission to first decision, median 20 days (2022 metrics); 31 days in another year's listing | English | S22-S25 |
| 6 | IEEE Access | IEEE | journal (gold OA, multidisciplinary) | **yes** (the journal's own bibliometrics page reports SJR 0.849 from 2024 Scopus data) | medium: in scope, but generalist; binary review gives little expert feedback | gold OA only; APC US$2,075 (journal's 2025 reviewer document and open.ieee.org); one third-party page says US$1,995 (Apr 2026) | **publisher figure**: about 4 weeks to an accept/reject decision; 4-6 weeks submission to publication; binary decisions; acceptance about 27% | English | S4, S26, S27 |
| 7 | ACM MMSys 2027 (conference, for comparison) | ACM SIGMM | conference, proceedings in ACM DL | unverified (proceedings record not retrieved; ACM proceedings are normally Scopus-covered, not checked here) | very high: the research track is the home of ABR and streaming-systems work | ACM OA for conferences from 2026: APC US$350 (no ACM/SIG member) / US$250 (member) unless the institution is in ACM Open (official FAQ); registration not researched | fixed cycle: **round 2 registration 12 Nov 2026, submission 19 Nov 2026, notification 22 Dec 2026**, camera-ready 19 Feb 2027 (official deadlines page); round 1 closed 17 Sep 2026; conference 30 Mar-2 Apr 2027, Ghent, Belgium | English | S14, S28-S30 |
| 8 | Radio Electronics, Computer Science, Control (RIC), ISSN 1607-3274 / 2313-688X | National University "Zaporizhzhia Polytechnic" | journal | **no** (journal's own pages name Web of Science only; MIAR lists ESCI as its only citation database) -- WoS ESCI and DOAJ | medium-high: computer networks and telecommunications, computer hardware/software, algorithms, optimisation | diamond OA, no APC (DOAJ/JOPE; the journal's issue PDFs: "published free of charge in English, Russian and Ukrainian"); CC BY-SA | not found; four issues a year | **Ukrainian accepted**, also English | S31-S35 |
| 9 | Eastern-European Journal of Enterprise Technologies (EEJET), ISSN 1729-3774 / 1729-4061 | PC Technology Center, Kharkiv | journal | **yes** (SCImago: coverage 2013-2025, SJR 2025 0.247, Q3; journal's indexing page lists Scopus; CiteScore 2024 2.4) | medium: broad applied-engineering journal with information-technology content; fit depends on the IT section | OA, author-paid: "published only after full payment" (official General Terms); amounts EUR 225 (third-party) to EUR 325 (older third-party note) | not found; six issues a year; double-anonymous review (third-party) | library catalogue and a third-party listing give English, Russian, Ukrainian; the journal's own language rule was not retrieved -- **confirm on its "Requirements for articles" page** | S36-S41 |
| 10 | Cybernetics and Systems Analysis, ISSN 1060-0396 / 1573-8337 (Springer translation of "Kibernetyka ta systemnyi analiz", ISSN 1019-5262 / 2522-9664, V. M. Glushkov Institute of Cybernetics, NAS of Ukraine) | Springer Nature (translation); Glushkov Institute (original) | journal | **yes** (SCImago profile: SJR 2025 0.293, Q3, Computer Science (miscellaneous), yearly data 1999-2025) | medium-low: cybernetics, systems analysis, algorithm theory and information technologies; an empirical streaming-controller evaluation is peripheral | Springer hybrid; APC not retrieved; original edition's fee not retrieved | not found; original edition: six issues a year | submission is to the Ukrainian edition; its current language rule was not retrieved (a 2013 encyclopaedia entry says Russian and English); Springer edition is English | S42-S45 |
| 11 | Information and Telecommunication Sciences (ITS), ISSN 2312-4121 / 2411-2976 | Igor Sikorsky Kyiv Polytechnic Institute | journal | **no** (KPI lists it in category B; category A is the Scopus/WoS tier; the journal names EBSCOhost, ProQuest, WorldCat, OpenAIRE, BASE; indexing "being updated") | high topical fit (telecommunications and information sciences), low visibility | open access; fee not retrieved | not found; two issues a year | **English only** (journal's About page) | S46 |
| 12 | Radioelectronic and Computer Systems, ISSN 1814-4225 / 2663-2012 | National Aerospace University "KhAI", Kharkiv | journal | **yes** (SCImago entry under Ukraine, publisher KhAI, "Powered by Scopus"; SNIP 2024 0.56) | medium-high: radio electronics, computer systems, infocommunications | OA, CC BY-NC; APC EUR 100 (third-party) | not found; double-anonymous (third-party) | **English and Ukrainian** (third-party listing and a library catalogue: partly English, partly Ukrainian) | S47-S49 |
| 13 | System Research and Information Technologies, Igor Sikorsky KPI (IASA) | KPI, Politekhnika publishing | journal | **yes** (journal site lists Scopus, DOAJ, EBSCO; CiteScore 0.2, SJR Q4 (third-party)) | medium: system analysis and information technologies | gold OA; **APC EUR 250 (about UAH 10,500) per manuscript up to 20 pages, print copy extra** (official editorial policies page) | not found; quarterly; blind peer review | library catalogue lists Ukrainian, English, Russian; author rule not retrieved | S50 |
| 14 | Advanced Information Systems ("Suchasni informatsiini systemy"), ISSN 2522-9052 | NTU "Kharkiv Polytechnic Institute" | journal | **yes** (SCImago entry; Q3 in SCImago's Ukraine ranking) | medium: information systems modelling, optimisation, intelligent systems | OA; APC up to UAH 500 with a waiver policy (DOAJ) | not found | **Ukrainian and English** (third-party directories; author rule not retrieved) | S47, S51 |
| 15 | International Journal of Computing, ISSN 1727-6209 / 2312-5381 | WUNU Ternopil (Research Institute for Intelligent Computer Systems) with the Glushkov Institute | journal | **yes** (journal site lists Scopus; SCImago SJR 2025 0.220, Q3) | medium-high: AI and computer networks are its largest topic clusters | OA; fee not retrieved | not found; quarterly | **English only** (official site) | S47, S52 |
| 16 | Journal of Edge Computing, e-ISSN 2837-181X | Academy of Cognitive and Natural Sciences (Ukraine), with Zhytomyr Polytechnic | journal | **yes, new** (journal announcement of Scopus acceptance, 18 May 2025; Q2 in SCImago's Ukraine ranking) | medium-low: edge computing; streaming fits only as an edge-delivery framing | diamond OA, no APC (DOAJ) | not found | English (DOAJ metadata) | S47, S53 |
| 17 | Cybernetics and Computer Engineering, ISSN 2663-2578 / 2663-2586 | Glushkov Institute / Akademperiodika | journal | unverified (OUCI record is self-contradictory on Scopus; WoS and DOAJ listed) | medium-low | not retrieved | not found | not retrieved | S54 |
| 18 | Visnyk NTUU KPI, Seriia Radiotekhnika Radioaparatobuduvannia, e-ISSN 2310-0389 | Igor Sikorsky KPI | journal | unverified (a directory lists Web of Science and DOAJ only) | medium-low (radio engineering) | not retrieved | not found | not retrieved | S55 |

Discovery of items 12-18 used SCImago's Ukraine ranking (86 Scopus-covered Ukrainian journals by SJR 2025, S47)
and the searches listed in section 6. Third-party copies of Scopus's discontinued-title lists (S56) did not name any
journal recommended below; the official Elsevier list was not opened.

## 3. Notes on the international venues

**IEEE TMM.** Scope: "the various aspects of research in multimedia technology and applications of multimedia",
including circuits, networking, signal processing and systems (S1). Prestige is the highest in this list (SCImago
2025 SJR 1.989, Q1, S2). Constraints: 13 double-column pages at submission; overlength charges from the 9th
published page at US$220/page (SPS FAQ, S3). Hybrid; the OA fee is the IEEE hybrid APC (US$2,645 on open.ieee.org,
US$2,800 on 2026 society pages, S4, S7); the official 2026 APC list exists (S8) but the TMM row was not seen. No
official review-time figure was found; third-party estimates and anecdotes range from 2-3 months to about a year
to first review (S9, S10).

**ACM TOMM.** The scope text (mirrored on S11) names "multimedia communications (research on computer networks
support), real-time protocols, resource-adaptive systems, ... multimedia streaming" and "quality of experience":
the closest journal match for this paper. ACM is fully open access since 1 January 2026 (S17); authors at ACM Open
institutions pay nothing, others pay an APC (list US$1,800, member US$1,300; 2026 subsidised US$1,450 / US$950 per
S15-S16, all third-party; check ACM's waiver policy for Ukraine). Review is slow by all third-party accounts
(6-12 months, S16, S18). A directory gives a 30-page limit including references and double-anonymous review (S18,
unverified).

**IEEE TCSVT.** Official guidelines (S5): "circuits and systems aspects of all video technologies", topic areas
including "Communication, Networking, and Broadcast Technologies"; APC US$2,800 for 2026 submissions with a 5%
member discount; 14-page limit for Transactions Papers (S6). The journal's centre is coding and processing; an ABR
controller paper is in scope but not central.

**Computer Networks.** "An international, archival journal providing a publication vehicle for complete coverage
of all topics of interest to those involved in the computer communications networking area"; topics include
"multimedia quality of service" and "multimedia services" (S19). Hybrid; OA APC about US$3,440 (third-party, S21).
Time to first decision about 45 days to 2-3 months (third-party, S21; a reviewer's "less than two months" per
round, S19). A good fit if the paper is framed around the network-side evidence (mahimahi replay of Puffer
throughput traces, startup and rebuffering under real links).

**Multimedia Systems (Springer).** "All aspects of multimedia computing, communication, storage, and
applications" (S22). The only journal here with a publisher-stated speed: median 20 days (2022 metrics) or 31 days
(another year) from submission to first decision (S22). Hybrid with CC BY option (S23); APC about EUR 2,990
(third-party, S24). Scopus listed on the publisher page (S22); SCImago coverage shown to 2023 in a March-2024 data
snapshot (S25), later snapshots exist but were not read.

**IEEE Access.** Gold OA, multidisciplinary; APC US$2,075 (S26; US$1,995 per a third-party page, S27). About four
weeks to a binary accept/reject decision, 4-6 weeks to publication, acceptance about 27% (official pages, S26).
Suitable as a fast fallback, not as a first choice: no specialist audience and no revision cycle.

**ACM MMSys 2027.** Official site (S28): Ghent, Belgium, 30 March-2 April 2027. Research track round 2:
registration 12 November 2026, submission 19 November 2026, notification 22 December 2026, camera-ready
19 February 2027. Round 1 closed on 17 September 2026. ACM's 2026 conference OA fee is US$350 (US$250 with an
ACM/SIG member author) unless the institution is in ACM Open (S14). Page limits were not retrieved. Scopus coverage
of the proceedings was not verified in this session.

## 4. Notes on the Ukrainian journals

**Language.** Accept Ukrainian: RIC (Ukrainian, English; Russian historically, S34), Radioelectronic and Computer
Systems (English and Ukrainian, S49), Advanced Information Systems (Ukrainian and English, third-party, S51),
System Research and Information Technologies (catalogue: Ukrainian, English, Russian, S50), EEJET (catalogue and a
third-party listing: English, Russian, Ukrainian; own rule not retrieved, S39-S40). English only: ITS (S46),
International Journal of Computing (S52), Journal of Edge Computing (S53). Cybernetics and Systems Analysis: the
Ukrainian edition's current rule was not retrieved (S44); the Springer edition is a translation.

**Scopus / Web of Science for the Ukrainian attestation list.** KPI's own listing shows the convention: category A
is the Scopus-or-WoS tier (S46). RIC is WoS (ESCI) but not Scopus (S31-S32); EEJET, Radioelectronic and Computer
Systems, Advanced Information Systems, System Research and IT, International Journal of Computing, Cybernetics and
Systems Analysis and Journal of Edge Computing are Scopus by the evidence in section 2; ITS is neither.

**Fees.** RIC: none (S33-S34). Radioelectronic and Computer Systems: EUR 100 (third-party, S49). Advanced
Information Systems: up to UAH 500 with waivers (DOAJ, S51). System Research and IT: EUR 250 per manuscript up to 20
pages (official, S50). EEJET: payment required before publication (official, S36), EUR 225-325 (third-party, S39,
S41). Journal of Edge Computing: none (S53). Others: not retrieved.

**Scope fit.** Best topical matches for an ABR/streaming paper among the Ukrainian titles: RIC (computer networks
and telecommunications, S35), Radioelectronic and Computer Systems (computer systems and infocommunications, S48),
ITS (telecommunications, S46), International Journal of Computing (computer networks and AI clusters, S52). EEJET,
Advanced Information Systems and System Research and IT take it under information technology / information
systems. Cybernetics and Systems Analysis would take it only as applied systems analysis.

## 5. Ranked recommendation

### Track A: the English paper with the full result (journal)

1. **ACM TOMM** -- first choice for the journal version. Reasons: the scope names streaming, resource-adaptive
   systems and QoE (S11); Scopus Q1 (S12-S13); the 30-page budget (S18, unverified) leaves room for the
   pre-registration protocol, both environments and the ablation; open access with no fee for ACM Open institutions
   and a waiver policy (S15-S17). Cost: the slowest expected review in this list (6-12 months by third-party
   accounts, S16, S18). Suits a paper that waits for RP13 and reports it in revision.
2. **Multimedia Systems (Springer)** -- second choice, or first if speed matters. Reasons: direct scope fit (S22);
   the only journal here with a publisher-stated fast first decision (median 20-31 days, S22); hybrid, so no fee on
   the subscription route (S23); Scopus (S22). Cost: lower prestige than TMM/TOMM.
3. **IEEE TMM** -- the prestige choice (SJR 1.989 Q1, S2). Costs: 13 pages at submission and overlength charges
   from page 9 (S3) force the protocol into supplementary material; no official review-time data and slow
   anecdotes (S9-S10); US$2,645-2,800 only if OA is wanted (S4, S7).
4. **Computer Networks** -- if the paper is reframed as network-side QoE evidence. Hybrid, no fee on the
   subscription route, 1.5-3 months to first decision (third-party, S21). Reviewers will ask for more on the
   network model (mahimahi, trace replay) and less on the ML.
5. **IEEE TCSVT** -- only with a video-delivery framing; the audience is coding-centred (S5). APC US$2,800 if OA.
6. **IEEE Access** -- fallback when a fast, Scopus-indexed, open-access record is the goal and the US$2,075 APC
   is acceptable (S26). Binary review: the paper must be final at submission.

**Conference option for comparison: ACM MMSys 2027, round 2 (submission 19 November 2026, notification
22 December 2026, S28).** The best audience for ABR work and the fastest decision available; a 2026 ACM OA fee of
US$350 (S14). It is realistic only if the English manuscript can be complete by 19 November 2026 with PREREG9 and
RP10 as the registered results and RP13 described as running (placeholder). An MMSys paper can later be extended
to TOMM or Multimedia Systems; check each journal's rule on extended conference versions before planning that.

### Track B: the Ukrainian-language article (`paper_uk/stattia_fcabr_uk.md`)

1. **Radioelectronic and Computer Systems (KhAI)** -- Scopus (S48), accepts Ukrainian (S49), open access with a low
   fee (EUR 100, third-party, S49), and the closest Ukrainian scope (computer systems, infocommunications). Confirm
   the fee and the language rule on the journal's own author page (not reached from this session).
2. **Advanced Information Systems (KhPI)** -- Scopus Q3 (S47, S51), Ukrainian and English (S51), APC up to UAH 500
   with waivers (S51). Fit is through "intelligent information systems".
3. **Eastern-European Journal of Enterprise Technologies** -- Scopus with coverage to 2025 and Q3 (S37-S38), six
   issues a year, broad scope. Costs: author-paid (EUR 225-325, third-party, S39, S41); the language rule must be
   confirmed on the journal's page (S36). Use if a fast Scopus record in a well-known Ukrainian title is the goal.
4. **System Research and Information Technologies (KPI)** -- Scopus but Q4 (S50), EUR 250 APC (official, S50);
   fit through system analysis and IT. Lower value for the cost.
5. **Radio Electronics, Computer Science, Control (Zaporizhzhia)** -- the best topical fit and free (S33-S35),
   accepts Ukrainian (S34), but **Web of Science (ESCI) only, not Scopus** (S31-S32). The right choice if WoS ESCI
   satisfies the owner's requirement (category A, S46) and Scopus specifically is not needed.
6. **Cybernetics and Systems Analysis** -- Scopus Q3 through the Springer translation (S43) and the standing of the
   Glushkov Institute, but a weaker fit for an empirical controller paper, and the Ukrainian edition's language and
   fee rules were not retrieved (S44).
7. **Information and Telecommunication Sciences (KPI)** -- best topical fit after RIC, but English only and in
   neither Scopus nor WoS (S46): only if indexing does not matter.
8. **International Journal of Computing** (Scopus Q3, English only, S52) and **Journal of Edge Computing** (Scopus
   since 2025, diamond OA, English, S53) -- options for an English short version, not for the Ukrainian text.

### Two cautions that apply to every choice

- **RP13 has no result.** Any manuscript submitted before RP13's single final analysis must report PREREG9 and RP10
  only and name RP13 as a registered, running test. No value, estimate or direction for RP13 anywhere.
- **Two publications of one result.** A Ukrainian article and an English paper on the same registered results may be
  treated as duplicate publication by ACM/IEEE/Elsevier/Springer and by the Ukrainian journals (EEJET's submission
  page requires that the manuscript is not published or under consideration "in any other language", S36). Check
  each venue's prior-publication policy; the safer design is to give the Ukrainian article a distinct contribution
  (for example the pre-registration and group-sequential protocol, or the browser test bed) and to cite the other
  paper.

## 6. Which venues require English

English only: IEEE TMM, ACM TOMM, IEEE TCSVT, Computer Networks, Multimedia Systems, IEEE Access, ACM MMSys,
Information and Telecommunication Sciences, International Journal of Computing, Journal of Edge Computing, and the
Springer edition of Cybernetics and Systems Analysis (a translation; submission goes to the Ukrainian edition).
Ukrainian accepted: RIC, Radioelectronic and Computer Systems, Advanced Information Systems, System Research and
Information Technologies, and (to be confirmed on its own page) EEJET.

## 7. Items the owner must confirm before submitting (not reachable from this session)

1. Scopus coverage on the Scopus source list by ISSN for the chosen journal (section 2 gives the ISSNs; EEJET's
   Scopus source id is 21100450083, S37).
2. The chosen journal's current APC, page limit and language rule on its own author page; in particular EEJET's
   "Requirements for articles" and "Terms of Payment for Publication" pages (S36), the KhAI journal's author page,
   and the Ukrainian edition of Cybernetics and Systems Analysis (kibernetika.org, S44).
3. TMM's row in the 2026 IEEE APC list (S8) if open access at TMM is wanted.
4. MMSys 2027 page limits and whether the 19 November 2026 round-2 deadline still stands (S28).
5. ACM's APC waiver policy for authors from Ukraine (S15-S17).

## 8. Sources (search-result text; no page opened directly, see section 0)

- S1 https://ieee-cas.org/publication/ieee-transactions-multimedia -- TMM scope listing.
- S2 https://www.scimagojr.com/journalrank.php?category=2214 -- SCImago Media Technology ranking, 2025: TMM SJR 1.989 Q1 H 173; TCSVT SJR 2.215 Q1 H 206.
- S3 https://signalprocessingsociety.org/publications-resources/publications-faq -- TMM 13-page submission limit; overlength from 9th page, US$220/page.
- S4 https://open.ieee.org/for-authors/article-processing-charges/ -- IEEE hybrid APC US$2,645; IEEE Access US$2,075.
- S5 https://ieee-cas.org/publication/tcsvt/guidelines-authors -- TCSVT scope; APC US$2,800 (2026), 5% member discount; hybrid.
- S6 https://ieee-cas.org/node/3112 and https://ieee-cas.org/node/3113 -- TCSVT 14-page limit; overlength charge statements.
- S7 https://ieee-aess.org/apc-open-access -- IEEE hybrid APC US$2,800 for 2026 submissions (society page).
- S8 https://journals.ieeeauthorcenter.ieee.org/wp-content/uploads/sites/7/2026-07-30-IEEE-Article-Processing-Charges-List.pdf -- official 2026 IEEE APC list (TMM row not seen).
- S9 https://www.peeref.com/journals/3404 ; https://www.peeref.com/journals/reviews?jid=3404 -- TMM aggregator page; author review-time anecdotes (third-party).
- S10 https://academicjobs.com/academic-journals/ieee-transactions-on-multimedia/1232 -- "60-90 days" review estimate (third-party).
- S11 https://www.peeref.com/journals/38 ; https://www.myhuiban.com/journal/595 ; https://scholar.korea.ac.kr/journal/149 -- mirrors of TOMM's scope text.
- S12 https://www.scimagojr.com/journalsearch.php?q=16857 -- TOMM SCImago record.
- S13 https://www.scijournal.org/acm-t-multim-comput ; https://accedacris.ulpgc.es/cris/journals/journals88953/publicaciones.html -- TOMM SJR 2025 0.925; SJR 2024 0.885 Q1 (third-party / institutional).
- S14 https://acm.org/publications/open-access-model-for-acm-and-sig-sponsored-conferences-frequently-asked-questions -- ACM conference OA fee 2026: US$350 / US$250.
- S15 https://lib.intl.zju.edu.cn/index.php/node/4338 -- ACM journal APC list US$1,800 / US$1,300 (third-party).
- S16 https://www.realtimerendering.com/blog/?p=6277 ; https://forum.cspaper.org/post/426 -- 2026 subsidised ACM APC US$1,450 / US$950; TOMM review anecdote (third-party).
- S17 https://libraries.acm.org/acmopen/article-types ; https://sigdoc.acm.org/blog/2025/10/31/acm-transition-to-open-access/ -- ACM fully open access from 1 January 2026.
- S18 https://academicjobs.com/academic-journals/acm-transactions-on-multimedia-computing-communications-and-applications/2080 ; https://www.letpub.com/journal-selector/journal/38 -- TOMM "6-8 months", 30-page limit, double-anonymous; ">12 weeks" (third-party).
- S19 https://shop.elsevier.com/journals/computer-networks/1389-1286 ; https://www.peeref.com/journals/1991/computer-networks -- Computer Networks scope; CiteScore 10.7 Q1; reviewer anecdote.
- S20 https://opendata.unex.es/recurso/ciencia-tecnologia/investigacion/revistas/Revista/2020-2371 ; https://www.scijournal.org/comput-netw ; https://www.resurchify.com/impact/details/26811 -- SJR 2024 1.17 Q1; SJR 2025 1.144; coverage to 2025 (institutional / third-party).
- S21 https://www.academicjobs.com/academic-journals/computer-networks/1213 -- APC about US$3,440; 45 days to first decision (third-party).
- S22 https://www.springer.com/530/ ; https://x-mol.com/8Paper/go/website/1201710390870609920 -- Multimedia Systems: SCOPUS listed; first decision median 20 days (2022) / 31 days.
- S23 https://oapublishing.mpdl.mpg.de/journals/Record/Springer-530 -- hybrid OA, CC BY; ISSN 0942-4962 / 1432-1882.
- S24 https://academicjobs.com/academic-journals/multimedia-systems/1236 -- APC about EUR 2,990 (third-party).
- S25 https://as.nida.ac.th/~thitirat/homepage/img/scimago_multimediasystems2024.pdf -- SCImago snapshot: coverage 1993-2000, 2002-2023 (data as of March 2024).
- S26 https://ieeeaccess.ieee.org/about/ ; https://ieeeaccess.ieee.org/about/rapid-peer-review/ ; https://ieeeaccess.ieee.org/wp-content/uploads/2025/09/Reviewer-Information.pdf ; https://ieeeaccess.ieee.org/about/bibliometrics/ ; https://open.ieee.org/publishing-options/ieee-access/ -- 4-6 weeks; ~4 weeks to decision; binary; 27%; APC US$2,075; SJR 0.849 from 2024 Scopus data; gold OA.
- S27 https://manusights.com/blog/ieee-access-apc-open-access -- US$1,995 (third-party, April 2026).
- S28 https://2027.acmmmsys.org/ ; https://2027.acmmmsys.org/deadlines.html -- MMSys 2027 official dates.
- S29 https://acmmmsys.hosting2.acm.org/ -- MMSys series site.
- S30 https://www.myhuiban.com/conference/897 -- MMSys listing (third-party; dates and CORE rank).
- S31 https://ric.zp.edu.ua/ ; https://ric.zp.edu.ua/about ; https://ric.zp.edu.ua/information/authors -- RIC: publisher, ISSNs, "indexed in Web of Science".
- S32 https://miar.ub.edu/issn/1607-3274 -- MIAR: ESCI the only citation database; DOAJ.
- S33 https://jope.unimelb.edu.au/journal/137461/?q=radio -- RIC diamond OA, no APC (DOAJ data).
- S34 https://ric.zp.edu.ua/issue/download/15277/8423 -- RIC issue PDF: "published free of charge in English, Russian and Ukrainian".
- S35 https://eduindex.org/2017/08/06/radio-electronics-computer-science-control/ -- RIC scope listing (third-party).
- S36 https://journals.uran.ua/eejet/indexing ; https://journals.uran.ua/eejet/General_Terms_and_Conditions ; https://journals.uran.ua/eejet/about/submissions -- EEJET: Scopus listed; payment before publication; originality in any language.
- S37 https://www.scimagojr.com/journalsearch.php?q=21100450083&tip=sid -- EEJET SCImago: coverage 2013-2025; SJR 2025 0.247 Q3.
- S38 https://journalpublishingguide.vu.nl/WebQuery/vubrowser/38788 -- EEJET CiteScore 2024 2.4.
- S39 https://www.editage.com/research-solutions/journal/eastern-european-journal-of-enterprise-technologies/25403 -- EUR 225; languages EN/RU/UK; double-anonymous (third-party).
- S40 https://find.library.upatras.gr/Record/oai:doaj.org-journal:6f6d11bcdd9144b3ba39f05a02f4e956/Details -- catalogue: languages EN RU UK; publisher PC Technology Center.
- S41 https://nano2020.gtu.ge/?p=105 -- older "minimum 325 Euro" note (third-party).
- S42 https://link.springer.com/journal/10559 ; https://link.springer.com/journal/10559/aims-and-scope -- Cybernetics and Systems Analysis: translation of "Kibernetyka ta Systemnyi Analiz"; scope.
- S43 https://www.scimagojr.com/journalsearch.php?q=12933&tip=sid&clean=0 -- SCImago: SJR 2025 0.293 Q3; yearly data 1999-2025.
- S44 https://www.esu.com.ua/pdf/file/6751.pdf ; https://portal.issn.org/resource/ISSN/1019-5262 ; https://portal.issn.org/resource/ISSN/2522-9664 -- Ukrainian edition: Institute of Cybernetics NASU, six issues a year, 2013 language note; ISSNs.
- S45 https://ouci.dntb.gov.ua/works/400mAAYP -- journal history (founded 1965).
- S46 https://infotelesc.kpi.ua ; https://publish.kpi.ua/en/information-and-telecommunication-sciences/ ; https://www.library.kpi.ua/en/?p=835 ; https://science.kpi.ua/en/journals -- ITS: English only; indexing list; KPI category B (category A = Scopus/WoS).
- S47 https://www.scimagojr.com/journalrank.php?country=UA -- SCImago Ukraine ranking (86 journals, SJR 2025).
- S48 https://www.scimagojr.com/journalsearch.php?q=18144 -- SCImago entry quoted for Radioelectronic and Computer Systems (publisher KhAI).
- S49 https://researcher.life/journal/radioelectronic-and-computer-systems/38250 ; https://hds.hebis.de/herder/Record/HEB480406898/Description ; https://www.journalindicators.com/indicators/journal/21101038702 -- languages EN/UK; APC EUR 100; CC BY-NC (third-party); SNIP 2024 0.56.
- S50 https://journal.iasa.kpi.ua ; https://journal.iasa.kpi.ua/editorial_policies ; https://www.oeaw.ac.at/resources/Record/993574742804498 -- SRIT: Scopus listed; APC EUR 250; quarterly; blind review; catalogue languages.
- S51 https://www.scimagojr.com/journalsearch.php?q=29052 ; https://ais.khpi.edu.ua/about ; https://doaj.org/toc/2522-9052 ; https://researcher.life/amp/journal/advanced-information-systems/43184 -- AIS: SCImago entry; OA; APC up to UAH 500 with waivers; languages UK/EN (third-party).
- S52 https://ics.wunu.edu.ua/ijc/ ; https://www.scimagojr.com/journalsearch.php?q=21100820054&tip=sid&clean=0 -- IJC: English, quarterly, Scopus; SJR 2025 0.220 Q3.
- S53 https://acnsci.org/journal/index.php/jec/about ; https://acnsci.org/journal/index.php/jec/announcement ; https://doaj.org/toc/2837-181X -- JEC: Scopus acceptance announced 18 May 2025; no APC; English.
- S54 https://ouci.dntb.gov.ua/en/editions/R508zZnP/ ; https://portal.issn.org/resource/ISSN/2663-2586 -- Cybernetics and Computer Engineering (Scopus field contradictory).
- S55 https://researcher.life/amp/journal/visnyk-ntuu-kpi-seriia-radiotekhnika-radioaparatobuduvannia/35085 -- Visnyk KPI Radiotekhnika: WoS, DOAJ (third-party).
- S56 https://lppm.uph.edu/?p=2335 ; https://library.uthm.edu.my/images/Picture/Research%20Support/Predatory%20Journal/Discontinued%20title%20February%202026.pdf -- third-party copies of Scopus discontinued-title lists (none of the recommended titles named in the search summaries).
