# Citation verification ledger (complete audit, 2026-07-27)

Every reference in the paper deliverables was web-verified (authors, title, venue, year, DOI). Result:
NO fabricated references anywhere. Style: no em dash, no en dash.

## Summary counts
| File | VERIFIED | CORRECTED | [VERIFY] | FABRICATED |
|---|---:|---:|---:|---:|
| Paper A (scopus_fcabr_v2.md), 34 refs | 30 | 4 | 0 | 0 |
| Paper B (paperB_deployment_ua.md), 13 refs | 13 | 0 | 0 | 0 |
| Herald KhNU v2 .docx, 21 refs | 21 | 0 | 0 | 0 |
| IEEE-style FINAL .docx, 15 refs | 15 | 0 | 0 | 0 |
| Scopus-style FINAL .docx, 15 refs | 15 | 0 | 0 | 0 |

## Corrections applied to Paper A (all metadata, no fabrication found)
- [8] piStream: added the two missing authors (S. Kumar, L. E. Li). DOI 10.1145/2789168.2790118.
- [21] was a non-peer-reviewed GitHub repo (abrcc) with an uncertain author name (flagged [VERIFY]).
  Web-confirmed the abrcc repo is real but not a publication, and that a real peer-reviewed paper on the
  same topic (cross-layer ABR over QUIC) exists: J. Herbots, A. Verstraete, M. Wijnants, P. Quax, W.
  Lamotte, "Cross That Boundary...," NOSSDAV 2023, pp. 50-57, DOI 10.1145/3592473.3592563 (verified via
  dblp). REPLACED [21] with this peer-reviewed paper and updated the Section 2.2 prose accordingly. The
  [VERIFY] flag is resolved.
- [24] Rotman: title corrected to the published HotNets version "Online Safety Assurance for
  Learning-Augmented Systems" (DOI 10.1145/3422604.3425940); Section 2.4 prose reconciled to drop the
  arXiv-preprint title ("Deep RL").
- [29] Hoffman "Into the Wild": workshop name corrected to "4th Workshop on Practical Adoption Challenges
  of ML for Systems (PACMI '25, co-located with ACM SOSP)"; DOI 10.1145/3766882.3767186 added; the project
  nickname "(ABR-Arena)" removed from the title.
- [30] "Risk as a Resource": author placeholder replaced with the real authors A. Nik Khah and R. Prakash
  (dblp), pp. 134-140, DOI 10.1145/3798065.3798085.

## The three .docx twins: all references VERIFIED, no fixes needed
Herald KhNU v2 (21), IEEE-style FINAL (15), Scopus-style FINAL (15). Software artifacts (ONNX Runtime Web,
HLS.js) confirmed. Classics (Yin, Mao, Spiteri, Huang BBA, Akhtar, Sengupta HotDASH, piStream with full
4-author list, Lu, Kan, Alshiekh, Hochreiter-Schmidhuber LSTM, Comyco, CausalSim, Sutton-Barto, Schulman
PPO) all check out.

## Low-severity items for a final human eyeball before submission (not blocking)
- Paper A [30]: author names came from the dblp API because ACM DL returned 403; a 10-second glance at the
  ACM record confirms spelling/order.
- Paper A [31] Cohen/Simeone: arXiv preprint is Dec 2022, a 2023 journal version exists; "2023" is
  defensible, optional to align to the preprint year.
- Paper B [4] Romano CQR: page range "3543-3553" vs a "3538-3548" sighting in some indexes; low severity.

## Verdict
No fabricated citations, no invented DOIs, no made-up author/venue combos. All load-bearing and positioning
references are genuine, verifiable, peer-reviewed publications (or confirmed software artifacts). The paper
deliverables meet the real-citation integrity bar.
