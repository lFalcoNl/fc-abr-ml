# Citation verification, 2 October 2026

Method: every DOI printed in either manuscript was resolved against the Crossref REST
API and its record type recorded. Entries without a DOI were checked by bibliographic
query, and where that failed, against the arXiv API or the publisher page. Nothing in
this file is asserted from memory, and no DOI was added to a manuscript that a lookup
did not return.

## DOIs: 17 unique across both papers, all resolve, all peer-reviewed types

| DOI | type | work |
|---|---|---|
| 10.1007/b106715 | book | Algorithmic Learning in a Random World |
| 10.1109/COMST.2018.2862938 | journal-article | A Survey on Bitrate Adaptation Schemes |
| 10.1109/INFOCOM.2016.7524428 | proceedings-article | BOLA |
| 10.1109/LCOMM.2016.2601087 | journal-article | HTTP/2-Based Adaptive Streaming of HEVC (Belgium 4G dataset) |
| 10.1109/TMLCN.2023.3319282 | journal-article | Calibrating AI Models for Wireless Communications |
| 10.1145/2398776.2398799 | proceedings-article | Video stream quality impacts viewer behavior |
| 10.1145/2483977.2483991 | proceedings-article | Commute path bandwidth traces (Norway 3G dataset) |
| 10.1145/2619239.2626296 | proceedings-article | A buffer-based approach to rate adaptation |
| 10.1145/2785956.2787486 | proceedings-article | A Control-Theoretic Approach (RobustMPC) |
| 10.1145/3098822.3098843 | proceedings-article | Pensieve |
| 10.1145/3343031.3351014 | proceedings-article | Comyco |
| 10.1145/3503161.3548331 | proceedings-article | MERINA |
| 10.1145/3544216.3544243 | proceedings-article | Genet |
| 10.1145/3592473.3592563 | proceedings-article | Cross that boundary |
| 10.1145/3766882.3767186 | proceedings-article | Into the Wild |
| 10.1145/3798065.3798085 | proceedings-article | Risk as a Resource |
| 10.1609/aaai.v32i1.11797 | journal-article | Safe RL via Shielding |

No DOI in either manuscript resolves to a preprint record.

## One change made as a result

Reference [31] was cited as `arXiv:2212.07775`. It has a peer-reviewed version, and
the manuscript now cites that instead: IEEE Transactions on Machine Learning in
Communications and Networking, vol. 1, pp. 296-312, 2023,
doi:10.1109/TMLCN.2023.3319282, verified on Crossref as a journal-article.

## One preprint remains, and it needs a decision from the author

**EN [22], UA [14]: SafeSABR.** H. Xie, J. Zhu, Z. Shao, C. Fan, Z. Zhang, G. Yang and
P. Luo, "SafeSABR: Risk-Calibrated Adaptive Bitrate Streaming over Starlink Networks",
arXiv:2605.23560.

Verified against the arXiv page: the paper exists, the title and the seven-author list
match the manuscript entry exactly, v1 was submitted 22 May 2026 and v2 on 27 May 2026,
and there is no journal-ref, so it has not been peer reviewed. Both manuscripts now
label it a preprint explicitly rather than leaving a reader to infer peer review.

It is not a decorative citation. It is the paper the related-work section calls the
most direct foil, so dropping it would remove the closest comparison and would look
like an omission to a reviewer who knows the area. Keeping it means one unrefereed
reference. **The author decides; see HANDOFF.md.**

### A claim about it was narrowed

Both manuscripts asserted that SafeSABR reports no real-client evaluation. Its abstract
confirms the other two parts of our characterisation, that it claims no distribution-free
coverage guarantee and no formal reachability certificate, but it states its evaluation
only as experiments on real Starlink traces without naming the client. Asserting the
absence of a real-client evaluation was therefore a negative we had not verified. Both
versions now say what the source supports: that it reports experiments on real Starlink
traces without reporting a real-client deployment.

## Entries Crossref does not index

The rest of the list resolves by venue rather than by DOI, because Crossref's coverage of
USENIX (NSDI), NeurIPS, ICML/PMLR, JMLR, ACM MobiCom and HotMobile, and ITU-T
recommendations is incomplete, and its fuzzy title search returns unrelated records for
them. Their absence from a Crossref query is a property of the index, not evidence
against the reference. These are: Oboe (SIGCOMM 2018), Puffer (NSDI 2020), piStream
(MobiCom 2015), CQIC (HotMobile 2015), CausalSim (NSDI 2023), CS2P (SIGCOMM 2016),
Conformalized Quantile Regression (NeurIPS 2019), Adaptive Conformal Inference Under
Distribution Shift (NeurIPS 2021), A3C (ICML 2016), the Safe RL survey (JMLR 16, 2015),
and ITU-T P.1203. No DOI was invented for any of them.
