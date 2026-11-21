# REFS.md — bibliographic check for the ABR article (checked 2026-11-11)

## 0. How far this can be trusted (read first)

**No publisher page, DOI resolver, Crossref, DBLP, ACM DL, IEEE Xplore, USENIX, arXiv, ITU, MON, rada.gov.ua or lpnu.ua page could be opened in this session.** The egress proxy refused every one of those hosts (403); only `raw.githubusercontent.com` was reachable. Everything below except the GitHub items therefore rests on **web-search result snippets**, not on opened pages.

Status codes used in every table:

| Code | Meaning |
|---|---|
| **G** | Read directly from a file on GitHub (raw) in this session |
| **S1** | Search snippet attributed to an authoritative source (USENIX, DBLP, PMLR, itu.int, arXiv, IEEE Xplore, official repository, journal's own site) |
| **S2** | Search snippet from a secondary index only (researchr, OpenAlex, Typeset, university repository, press) |
| **UNVERIFIED** | Not confirmed by any snippet; value is from memory or inferred, or simply not found |

To turn S1/S2/UNVERIFIED into verified, the hosts `doi.org`, `api.crossref.org`, `dblp.org`, `dl.acm.org`, `www.usenix.org`, `www.itu.int`, `mon.gov.ua`, `zakon.rada.gov.ua`, `science.lpnu.ua`, `tit.dut.edu.ua` need to be allowed in the session's network settings.

**Fields that most need a manual look before submission**

| Ref | Problem |
|---|---|
| 4 Dobrian | DOI 10.1145/2018436.2018478 not confirmed by any source |
| 5 Krishnan, Huang IMC 2012 | DOIs …2398799 / …2398800 and pages 211–224 not confirmed (only Huang pages 225–238 via DBLP) |
| 15 Kairos | proceedings page range not found |
| 16 BayesMPC | DOI 10.1145/3458306.3458872 not confirmed by any source |
| 17 OSCAR | page numbering conflicts between sources |
| 18 Xatu | DOI is **10.1145/3491056** per snippet (check against what the manuscript has) |
| 1, 9, 23, 26 | DOI or full record not re-confirmed |
| BOLA-E, GENET | page ranges not confirmed |
| Puffer data licence | no licence statement found |
| Part 4 | category B status of all five journals after 01.06.2026 not confirmed |

---

## PART 1 — existing references

### 1.1 Verification table

| # | Authors (in order) | Title | Venue, year, pages | DOI / URL | Status |
|---|---|---|---|---|---|
| 1 | Sodagar I. | The MPEG-DASH Standard for Multimedia Streaming Over the Internet | IEEE MultiMedia, 2011, 18(4), 62–67 | 10.1109/MMUL.2011.71 | vol/issue/pages S2; **DOI UNVERIFIED** (memory) |
| 2 | Seufert M., Egger S., Slanina M., Zinner T., Hoßfeld T., Tran-Gia P. | A Survey on Quality of Experience of HTTP Adaptive Streaming | IEEE Commun. Surveys & Tutorials, 2015, 17(1), 469–492 | 10.1109/COMST.2014.2360940 | S2 (several repositories agree) |
| 3 | Bentaleb A., Taani B., Begen A. C., Timmerer C., Zimmermann R. | A Survey on Bitrate Adaptation Schemes for Streaming Media Over HTTP | IEEE Commun. Surveys & Tutorials, 2019, 21(1), 562–585 | 10.1109/COMST.2018.2862938 | S1 (IEEE Xplore doc 8424813 in results) |
| 4 | Dobrian F., Sekar V., Awan A., Stoica I., Joseph D., Ganjam A., Zhan J., Zhang H. | Understanding the Impact of Video Quality on User Engagement | Proc. ACM SIGCOMM 2011, Toronto, 362–373 | 10.1145/2018436.2018478 | authors, pages S2; **DOI UNVERIFIED** (memory; two searches did not find it) |
| 5 | Krishnan S. S., Sitaraman R. K. | Video Stream Quality Impacts Viewer Behavior: Inferring Causality Using Quasi-Experimental Designs | Proc. IMC 2012, Boston, 211–224 | 10.1145/2398776.2398799 | venue S1 (Akamai PDF); **pages and DOI UNVERIFIED** (memory; consistent with Huang at 225–238) |
| 6 | Huang T.-Y., Johari R., McKeown N., Trunnell M., Watson M. | A Buffer-Based Approach to Rate Adaptation: Evidence from a Large Video Streaming Service | Proc. ACM SIGCOMM 2014, Chicago, 187–198 | 10.1145/2619239.2626296 | S1 (DBLP; DOI on paper PDF) |
| 7 | Jiang J., Sekar V., Zhang H. | Improving Fairness, Efficiency, and Stability in HTTP-Based Adaptive Video Streaming with FESTIVE | Proc. CoNEXT 2012, Nice, 97–108 | 10.1145/2413176.2413189 | DOI S2 (OpenAlex record); pages S2 (Typeset) |
| 8 | Spiteri K., Urgaonkar R., Sitaraman R. K. | BOLA: Near-Optimal Bitrate Adaptation for Online Videos | Proc. IEEE INFOCOM 2016, San Francisco, 1–9 | 10.1109/INFOCOM.2016.7524428 | S2 (researchr BibTeX) |
| 9 | Yin X., Jindal A., Sekar V., Sinopoli B. | A Control-Theoretic Approach for Dynamic Adaptive Video Streaming over HTTP | Proc. ACM SIGCOMM 2015, London, 325–338 | 10.1145/2785956.2787486 | **UNVERIFIED this session** (not searched; matches the entry you supplied) |
| 10 | Sun Y., Yin X., Jiang J., Sekar V., Lin F., Wang N., Liu T., Sinopoli B. | CS2P: Improving Video Bitrate Selection and Adaptation with Data-Driven Throughput Prediction | Proc. ACM SIGCOMM 2016, Florianópolis, 272–285 | 10.1145/2934872.2934898 | S1 (DBLP) |
| 11 | Mao H., Netravali R., Alizadeh M. | Neural Adaptive Video Streaming with Pensieve | Proc. ACM SIGCOMM 2017, Los Angeles, 197–210 | 10.1145/3098822.3098843 | S1 (DOI on paper PDF; pages from Princeton record) |
| 12 | Akhtar Z., Nam Y. S., Govindan R., Rao S., Chen J., Katz-Bassett E., Ribeiro B., Zhan J., Zhang H. | Oboe: Auto-tuning Video ABR Algorithms to Network Conditions | Proc. ACM SIGCOMM 2018, Budapest, 44–58 | 10.1145/3230543.3230558 | S1 (DBLP) |
| 13 | Yan F. Y., Ayers H., Zhu C., Fouladi S., Hong J., Zhang K., Levis P., Winstein K. | Learning in situ: a randomized experiment in video streaming | Proc. 17th USENIX NSDI '20, Santa Clara, CA, 495–511 | https://www.usenix.org/conference/nsdi20/presentation/yan (no DOI) | S1 (USENIX BibTeX) |
| 14 | Alomar A., Hamadanian P., Nasr-Esfahany A., Agarwal A., Alizadeh M., Shah D. | CausalSim: A Causal Framework for Unbiased Trace-Driven Simulation | Proc. 20th USENIX NSDI '23, Boston, MA, 1115–1147 | https://www.usenix.org/conference/nsdi23/presentation/alomar (no DOI) | S1 (DBLP, arXiv listing). City from memory |
| 15 | Zhong Z., Liu M., Yang L., Wang Y., Xu Y., Hwang J.-N. | Video Streaming with Kairos: An MPC-Based ABR with Streaming-Aware Throughput Prediction | Proc. 35th NOSSDAV '25, Stellenbosch, South Africa, 2025; 8 pp. | 10.1145/3712678.3721886 (preprint arXiv:2503.14271) | title, authors, DOI S1 (arXiv copy with ACM reference format); **page range UNVERIFIED** |
| 16 | Kan N., Li C., Yang C., Dai W., Zou J., Xiong H. | Uncertainty-Aware Robust Adaptive Video Streaming with Bayesian Neural Network and Model Predictive Control | Proc. 31st NOSSDAV '21, Istanbul, 17–24 | 10.1145/3458306.3458872 | authors, title, pages S2 (researchr); **DOI UNVERIFIED** (prefix fits NOSSDAV '21, exact string not found) |
| 17 | Zahran A. H., Quinlan J. J., Raca D., Sreenan C. J., Halepovic E., Sinha R. K., Jana R., Gopalakrishnan V. | OSCAR: An Optimized Stall-Cautious Adaptive Bitrate Streaming Algorithm for Mobile Networks | Proc. 8th Int. Workshop on Mobile Video (MoVid '16), Klagenfurt, 2016 | 10.1145/2910018.2910655 | DOI S2 (UCC CORA record). **Pages conflict**: DBLP "2:1–2:6" (article 2), CORA "1–6", UCC portal "7–12". Use "Art. 2, 6 p." Authors 7–8 inferred from DBLP key `ZahranQRSHSJG16` + memory |
| 18 | Nam Y. S., Gao J., Bothra C., Ghabashneh E., Rao S., Ribeiro B., Zhan J., Zhang H. | Xatu: Richer Neural Network Based Prediction for Video Streaming | Proc. ACM Meas. Anal. Comput. Syst. (POMACS), 2021, 5(3), Article 44 | **10.1145/3491056** | S1 (ACM reference format on NSF PAR copy). Do not confuse with the 2-page SIGMETRICS '22 abstract 10.1145/3489048.3522641 |
| 19 | Netravali R., Sivaraman A., Das S., Goyal A., Winstein K., Mickens J., Balakrishnan H. | Mahimahi: Accurate Record-and-Replay for HTTP | Proc. 2015 USENIX ATC, Santa Clara, CA, 417–429 | https://www.usenix.org/conference/atc15/technical-session/presentation/netravali | S1 (USENIX BibTeX) |
| 20 | Li Z., Aaron A., Katsavounidis I., Moorthy A., Manohara M. | Toward A Practical Perceptual Video Quality Metric | Netflix Technology Blog, 6 June 2016 | https://medium.com/netflix-techblog/toward-a-practical-perceptual-video-quality-metric-653f208b9652 | title, date, URL **G** (Netflix/vmaf `resource/doc/references.md`); authors 3–5 **UNVERIFIED** (only "Zhi Li, Anne Aaron et al." seen) |
| 21 | ITU-T | Recommendation P.1203: Parametric bitstream-based quality assessment of progressive download and adaptive audiovisual streaming services over reliable transport | Geneva: ITU, **10/2017** (edition 2.0, approved 2017-10-29, in force; 2016 edition superseded) | https://www.itu.int/rec/T-REC-P.1203-201710-I/en | S1 (itu.int snippet) |
| 22 | Robitza W., Göring S., Raake A., Lindegren D., Heikkilä G., Gustafsson J., List P., Feiten B., Wüstenhagen U., Garcia M.-N., Yamagishi K., Broom S. | HTTP Adaptive Streaming QoE Estimation with ITU-T Rec. P.1203 – Open Databases and Software | Proc. 9th ACM MMSys '18, Amsterdam, 466–471 | 10.1145/3204949.3208124 | S1 (DBLP) |
| 23 | Koenker R., Bassett G., Jr. | Regression Quantiles | Econometrica, 1978, 46(1), 33–50 | 10.2307/1913643 | vol/pages S1 (Econometric Society); **DOI UNVERIFIED** (JSTOR DOI from memory) |
| 25 | Holm S. | A Simple Sequentially Rejective Multiple Test Procedure | Scandinavian Journal of Statistics, 1979, 6(2), 65–70 | no DOI; JSTOR stable 4615733 (https://www.jstor.org/stable/4615733) | S2 |
| 26 | Efron B., Tibshirani R. J. | An Introduction to the Bootstrap | New York: Chapman & Hall, 1993. xvi, 436 p. (Monographs on Statistics and Applied Probability; 57). ISBN 0-412-04231-2 | 10.1201/9780429246593 | publisher, year, pages, ISBN S2 (library catalogues); **DOI UNVERIFIED** — safer to cite with ISBN only |
| 27 | Cameron A. C., Gelbach J. B., Miller D. L. | Bootstrap-Based Improvements for Inference with Clustered Errors | Review of Economics and Statistics, 2008, 90(3), 414–427 | 10.1162/rest.90.3.414 | S2 (RePEc) |
| 28 | Nosek B. A., Ebersole C. R., DeHaven A. C., Mellor D. T. | The preregistration revolution | PNAS, 2018, 115(11), 2600–2606 | 10.1073/pnas.1708274114 | S1 (PMC5856500) |
| 29 | Piaggio G., Elbourne D. R., Pocock S. J., Evans S. J. W., Altman D. G.; CONSORT Group | Reporting of Noninferiority and Equivalence Randomized Trials: Extension of the CONSORT 2010 Statement | JAMA, 2012, 308(24), 2594–2604 | 10.1001/jama.2012.87802 | S2 (EQUATOR Network; PMID 23268518) |
| 30 | Kuleshov V., Fenner N., Ermon S. | Accurate Uncertainties for Deep Learning Using Calibrated Regression | Proc. 35th ICML, PMLR 80, 2018, 2796–2804 | https://proceedings.mlr.press/v80/kuleshov18a.html (no DOI) | S1 (PMLR) |

Ref 24 was not in the request and was not checked.

### 1.2 Corrected entries — (a) ДСТУ 8302:2015

1. Sodagar I. The MPEG-DASH Standard for Multimedia Streaming Over the Internet. *IEEE MultiMedia*. 2011. Vol. 18, no. 4. P. 62–67. DOI: 10.1109/MMUL.2011.71.
2. Seufert M., Egger S., Slanina M., Zinner T., Hoßfeld T., Tran-Gia P. A Survey on Quality of Experience of HTTP Adaptive Streaming. *IEEE Communications Surveys & Tutorials*. 2015. Vol. 17, no. 1. P. 469–492. DOI: 10.1109/COMST.2014.2360940.
3. Bentaleb A., Taani B., Begen A. C., Timmerer C., Zimmermann R. A Survey on Bitrate Adaptation Schemes for Streaming Media Over HTTP. *IEEE Communications Surveys & Tutorials*. 2019. Vol. 21, no. 1. P. 562–585. DOI: 10.1109/COMST.2018.2862938.
4. Dobrian F., Sekar V., Awan A., Stoica I., Joseph D., Ganjam A., Zhan J., Zhang H. Understanding the Impact of Video Quality on User Engagement. *Proc. ACM SIGCOMM 2011*. Toronto, 2011. P. 362–373. DOI: 10.1145/2018436.2018478.
5. Krishnan S. S., Sitaraman R. K. Video Stream Quality Impacts Viewer Behavior: Inferring Causality Using Quasi-Experimental Designs. *Proc. 2012 Internet Measurement Conference (IMC '12)*. Boston, 2012. P. 211–224. DOI: 10.1145/2398776.2398799.
6. Huang T.-Y., Johari R., McKeown N., Trunnell M., Watson M. A Buffer-Based Approach to Rate Adaptation: Evidence from a Large Video Streaming Service. *Proc. ACM SIGCOMM 2014*. Chicago, 2014. P. 187–198. DOI: 10.1145/2619239.2626296.
7. Jiang J., Sekar V., Zhang H. Improving Fairness, Efficiency, and Stability in HTTP-Based Adaptive Video Streaming with FESTIVE. *Proc. 8th Int. Conf. on Emerging Networking Experiments and Technologies (CoNEXT '12)*. Nice, 2012. P. 97–108. DOI: 10.1145/2413176.2413189.
8. Spiteri K., Urgaonkar R., Sitaraman R. K. BOLA: Near-Optimal Bitrate Adaptation for Online Videos. *Proc. IEEE INFOCOM 2016*. San Francisco, 2016. P. 1–9. DOI: 10.1109/INFOCOM.2016.7524428.
9. Yin X., Jindal A., Sekar V., Sinopoli B. A Control-Theoretic Approach for Dynamic Adaptive Video Streaming over HTTP. *Proc. ACM SIGCOMM 2015*. London, 2015. P. 325–338. DOI: 10.1145/2785956.2787486.
10. Sun Y., Yin X., Jiang J., Sekar V., Lin F., Wang N., Liu T., Sinopoli B. CS2P: Improving Video Bitrate Selection and Adaptation with Data-Driven Throughput Prediction. *Proc. ACM SIGCOMM 2016*. Florianópolis, 2016. P. 272–285. DOI: 10.1145/2934872.2934898.
11. Mao H., Netravali R., Alizadeh M. Neural Adaptive Video Streaming with Pensieve. *Proc. ACM SIGCOMM 2017*. Los Angeles, 2017. P. 197–210. DOI: 10.1145/3098822.3098843.
12. Akhtar Z., Nam Y. S., Govindan R., Rao S., Chen J., Katz-Bassett E., Ribeiro B., Zhan J., Zhang H. Oboe: Auto-tuning Video ABR Algorithms to Network Conditions. *Proc. ACM SIGCOMM 2018*. Budapest, 2018. P. 44–58. DOI: 10.1145/3230543.3230558.
13. Yan F. Y., Ayers H., Zhu C., Fouladi S., Hong J., Zhang K., Levis P., Winstein K. Learning in situ: a randomized experiment in video streaming. *Proc. 17th USENIX Symposium on Networked Systems Design and Implementation (NSDI '20)*. Santa Clara, 2020. P. 495–511. URL: https://www.usenix.org/conference/nsdi20/presentation/yan (дата звернення: 11.11.2026).
14. Alomar A., Hamadanian P., Nasr-Esfahany A., Agarwal A., Alizadeh M., Shah D. CausalSim: A Causal Framework for Unbiased Trace-Driven Simulation. *Proc. 20th USENIX Symposium on Networked Systems Design and Implementation (NSDI '23)*. Boston, 2023. P. 1115–1147. URL: https://www.usenix.org/conference/nsdi23/presentation/alomar (дата звернення: 11.11.2026).
15. Zhong Z., Liu M., Yang L., Wang Y., Xu Y., Hwang J.-N. Video Streaming with Kairos: An MPC-Based ABR with Streaming-Aware Throughput Prediction. *Proc. 35th Workshop on Network and Operating System Support for Digital Audio and Video (NOSSDAV '25)*. Stellenbosch, 2025. 8 p. DOI: 10.1145/3712678.3721886. *(replace "8 p." with the page range once checked)*
16. Kan N., Li C., Yang C., Dai W., Zou J., Xiong H. Uncertainty-Aware Robust Adaptive Video Streaming with Bayesian Neural Network and Model Predictive Control. *Proc. 31st ACM Workshop on Network and Operating Systems Support for Digital Audio and Video (NOSSDAV '21)*. Istanbul, 2021. P. 17–24. DOI: 10.1145/3458306.3458872.
17. Zahran A. H., Quinlan J. J., Raca D., Sreenan C. J., Halepovic E., Sinha R. K., Jana R., Gopalakrishnan V. OSCAR: An Optimized Stall-Cautious Adaptive Bitrate Streaming Algorithm for Mobile Networks. *Proc. 8th Int. Workshop on Mobile Video (MoVid '16)*. Klagenfurt, 2016. Art. 2. 6 p. DOI: 10.1145/2910018.2910655.
18. Nam Y. S., Gao J., Bothra C., Ghabashneh E., Rao S., Ribeiro B., Zhan J., Zhang H. Xatu: Richer Neural Network Based Prediction for Video Streaming. *Proceedings of the ACM on Measurement and Analysis of Computing Systems*. 2021. Vol. 5, no. 3. Art. 44. DOI: 10.1145/3491056.
19. Netravali R., Sivaraman A., Das S., Goyal A., Winstein K., Mickens J., Balakrishnan H. Mahimahi: Accurate Record-and-Replay for HTTP. *Proc. 2015 USENIX Annual Technical Conference (USENIX ATC '15)*. Santa Clara, 2015. P. 417–429. URL: https://www.usenix.org/conference/atc15/technical-session/presentation/netravali (дата звернення: 11.11.2026).
20. Li Z., Aaron A., Katsavounidis I., Moorthy A., Manohara M. Toward A Practical Perceptual Video Quality Metric. *Netflix Technology Blog*. 06.06.2016. URL: https://medium.com/netflix-techblog/toward-a-practical-perceptual-video-quality-metric-653f208b9652 (дата звернення: 11.11.2026).
21. ITU-T Recommendation P.1203. Parametric bitstream-based quality assessment of progressive download and adaptive audiovisual streaming services over reliable transport. Geneva : International Telecommunication Union, 2017. URL: https://www.itu.int/rec/T-REC-P.1203-201710-I/en (дата звернення: 11.11.2026).
22. Robitza W., Göring S., Raake A., Lindegren D., Heikkilä G., Gustafsson J., List P., Feiten B., Wüstenhagen U., Garcia M.-N., Yamagishi K., Broom S. HTTP Adaptive Streaming QoE Estimation with ITU-T Rec. P.1203 – Open Databases and Software. *Proc. 9th ACM Multimedia Systems Conference (MMSys '18)*. Amsterdam, 2018. P. 466–471. DOI: 10.1145/3204949.3208124.
23. Koenker R., Bassett G. Regression Quantiles. *Econometrica*. 1978. Vol. 46, no. 1. P. 33–50. DOI: 10.2307/1913643.
25. Holm S. A Simple Sequentially Rejective Multiple Test Procedure. *Scandinavian Journal of Statistics*. 1979. Vol. 6, no. 2. P. 65–70. URL: https://www.jstor.org/stable/4615733 (дата звернення: 11.11.2026).
26. Efron B., Tibshirani R. J. An Introduction to the Bootstrap. New York : Chapman & Hall, 1993. 436 p.
27. Cameron A. C., Gelbach J. B., Miller D. L. Bootstrap-Based Improvements for Inference with Clustered Errors. *The Review of Economics and Statistics*. 2008. Vol. 90, no. 3. P. 414–427. DOI: 10.1162/rest.90.3.414.
28. Nosek B. A., Ebersole C. R., DeHaven A. C., Mellor D. T. The preregistration revolution. *Proceedings of the National Academy of Sciences*. 2018. Vol. 115, no. 11. P. 2600–2606. DOI: 10.1073/pnas.1708274114.
29. Piaggio G., Elbourne D. R., Pocock S. J., Evans S. J. W., Altman D. G. Reporting of Noninferiority and Equivalence Randomized Trials: Extension of the CONSORT 2010 Statement. *JAMA*. 2012. Vol. 308, no. 24. P. 2594–2604. DOI: 10.1001/jama.2012.87802.
30. Kuleshov V., Fenner N., Ermon S. Accurate Uncertainties for Deep Learning Using Calibrated Regression. *Proc. 35th Int. Conf. on Machine Learning (ICML 2018)*. Stockholm, 2018. PMLR. Vol. 80. P. 2796–2804. URL: https://proceedings.mlr.press/v80/kuleshov18a.html (дата звернення: 11.11.2026).

### 1.3 Corrected entries — (b) APA 7

1. Sodagar, I. (2011). The MPEG-DASH standard for multimedia streaming over the Internet. *IEEE MultiMedia, 18*(4), 62–67. https://doi.org/10.1109/MMUL.2011.71
2. Seufert, M., Egger, S., Slanina, M., Zinner, T., Hoßfeld, T., & Tran-Gia, P. (2015). A survey on quality of experience of HTTP adaptive streaming. *IEEE Communications Surveys & Tutorials, 17*(1), 469–492. https://doi.org/10.1109/COMST.2014.2360940
3. Bentaleb, A., Taani, B., Begen, A. C., Timmerer, C., & Zimmermann, R. (2019). A survey on bitrate adaptation schemes for streaming media over HTTP. *IEEE Communications Surveys & Tutorials, 21*(1), 562–585. https://doi.org/10.1109/COMST.2018.2862938
4. Dobrian, F., Sekar, V., Awan, A., Stoica, I., Joseph, D., Ganjam, A., Zhan, J., & Zhang, H. (2011). Understanding the impact of video quality on user engagement. In *Proceedings of the ACM SIGCOMM 2011 Conference* (pp. 362–373). ACM. https://doi.org/10.1145/2018436.2018478
5. Krishnan, S. S., & Sitaraman, R. K. (2012). Video stream quality impacts viewer behavior: Inferring causality using quasi-experimental designs. In *Proceedings of the 2012 Internet Measurement Conference* (pp. 211–224). ACM. https://doi.org/10.1145/2398776.2398799
6. Huang, T.-Y., Johari, R., McKeown, N., Trunnell, M., & Watson, M. (2014). A buffer-based approach to rate adaptation: Evidence from a large video streaming service. In *Proceedings of the 2014 ACM Conference on SIGCOMM* (pp. 187–198). ACM. https://doi.org/10.1145/2619239.2626296
7. Jiang, J., Sekar, V., & Zhang, H. (2012). Improving fairness, efficiency, and stability in HTTP-based adaptive video streaming with FESTIVE. In *Proceedings of the 8th International Conference on Emerging Networking Experiments and Technologies* (pp. 97–108). ACM. https://doi.org/10.1145/2413176.2413189
8. Spiteri, K., Urgaonkar, R., & Sitaraman, R. K. (2016). BOLA: Near-optimal bitrate adaptation for online videos. In *IEEE INFOCOM 2016 – The 35th Annual IEEE International Conference on Computer Communications* (pp. 1–9). IEEE. https://doi.org/10.1109/INFOCOM.2016.7524428
9. Yin, X., Jindal, A., Sekar, V., & Sinopoli, B. (2015). A control-theoretic approach for dynamic adaptive video streaming over HTTP. In *Proceedings of the 2015 ACM Conference on Special Interest Group on Data Communication* (pp. 325–338). ACM. https://doi.org/10.1145/2785956.2787486
10. Sun, Y., Yin, X., Jiang, J., Sekar, V., Lin, F., Wang, N., Liu, T., & Sinopoli, B. (2016). CS2P: Improving video bitrate selection and adaptation with data-driven throughput prediction. In *Proceedings of the 2016 ACM SIGCOMM Conference* (pp. 272–285). ACM. https://doi.org/10.1145/2934872.2934898
11. Mao, H., Netravali, R., & Alizadeh, M. (2017). Neural adaptive video streaming with Pensieve. In *Proceedings of the Conference of the ACM Special Interest Group on Data Communication* (pp. 197–210). ACM. https://doi.org/10.1145/3098822.3098843
12. Akhtar, Z., Nam, Y. S., Govindan, R., Rao, S., Chen, J., Katz-Bassett, E., Ribeiro, B., Zhan, J., & Zhang, H. (2018). Oboe: Auto-tuning video ABR algorithms to network conditions. In *Proceedings of the 2018 Conference of the ACM Special Interest Group on Data Communication* (pp. 44–58). ACM. https://doi.org/10.1145/3230543.3230558
13. Yan, F. Y., Ayers, H., Zhu, C., Fouladi, S., Hong, J., Zhang, K., Levis, P., & Winstein, K. (2020). Learning in situ: A randomized experiment in video streaming. In *17th USENIX Symposium on Networked Systems Design and Implementation (NSDI 20)* (pp. 495–511). USENIX Association. https://www.usenix.org/conference/nsdi20/presentation/yan
14. Alomar, A., Hamadanian, P., Nasr-Esfahany, A., Agarwal, A., Alizadeh, M., & Shah, D. (2023). CausalSim: A causal framework for unbiased trace-driven simulation. In *20th USENIX Symposium on Networked Systems Design and Implementation (NSDI 23)* (pp. 1115–1147). USENIX Association. https://www.usenix.org/conference/nsdi23/presentation/alomar
15. Zhong, Z., Liu, M., Yang, L., Wang, Y., Xu, Y., & Hwang, J.-N. (2025). Video streaming with Kairos: An MPC-based ABR with streaming-aware throughput prediction. In *Proceedings of the 35th Workshop on Network and Operating System Support for Digital Audio and Video*. ACM. https://doi.org/10.1145/3712678.3721886
16. Kan, N., Li, C., Yang, C., Dai, W., Zou, J., & Xiong, H. (2021). Uncertainty-aware robust adaptive video streaming with Bayesian neural network and model predictive control. In *Proceedings of the 31st ACM Workshop on Network and Operating Systems Support for Digital Audio and Video* (pp. 17–24). ACM. https://doi.org/10.1145/3458306.3458872
17. Zahran, A. H., Quinlan, J. J., Raca, D., Sreenan, C. J., Halepovic, E., Sinha, R. K., Jana, R., & Gopalakrishnan, V. (2016). OSCAR: An optimized stall-cautious adaptive bitrate streaming algorithm for mobile networks. In *Proceedings of the 8th International Workshop on Mobile Video* (Article 2). ACM. https://doi.org/10.1145/2910018.2910655
18. Nam, Y. S., Gao, J., Bothra, C., Ghabashneh, E., Rao, S., Ribeiro, B., Zhan, J., & Zhang, H. (2021). Xatu: Richer neural network based prediction for video streaming. *Proceedings of the ACM on Measurement and Analysis of Computing Systems, 5*(3), Article 44. https://doi.org/10.1145/3491056
19. Netravali, R., Sivaraman, A., Das, S., Goyal, A., Winstein, K., Mickens, J., & Balakrishnan, H. (2015). Mahimahi: Accurate record-and-replay for HTTP. In *2015 USENIX Annual Technical Conference (USENIX ATC 15)* (pp. 417–429). USENIX Association. https://www.usenix.org/conference/atc15/technical-session/presentation/netravali
20. Li, Z., Aaron, A., Katsavounidis, I., Moorthy, A., & Manohara, M. (2016, June 6). *Toward a practical perceptual video quality metric*. Netflix Technology Blog. https://medium.com/netflix-techblog/toward-a-practical-perceptual-video-quality-metric-653f208b9652
21. International Telecommunication Union. (2017). *Parametric bitstream-based quality assessment of progressive download and adaptive audiovisual streaming services over reliable transport* (ITU-T Recommendation P.1203). https://www.itu.int/rec/T-REC-P.1203-201710-I/en
22. Robitza, W., Göring, S., Raake, A., Lindegren, D., Heikkilä, G., Gustafsson, J., List, P., Feiten, B., Wüstenhagen, U., Garcia, M.-N., Yamagishi, K., & Broom, S. (2018). HTTP adaptive streaming QoE estimation with ITU-T Rec. P.1203: Open databases and software. In *Proceedings of the 9th ACM Multimedia Systems Conference* (pp. 466–471). ACM. https://doi.org/10.1145/3204949.3208124
23. Koenker, R., & Bassett, G., Jr. (1978). Regression quantiles. *Econometrica, 46*(1), 33–50. https://doi.org/10.2307/1913643
25. Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics, 6*(2), 65–70. https://www.jstor.org/stable/4615733
26. Efron, B., & Tibshirani, R. J. (1993). *An introduction to the bootstrap*. Chapman & Hall.
27. Cameron, A. C., Gelbach, J. B., & Miller, D. L. (2008). Bootstrap-based improvements for inference with clustered errors. *The Review of Economics and Statistics, 90*(3), 414–427. https://doi.org/10.1162/rest.90.3.414
28. Nosek, B. A., Ebersole, C. R., DeHaven, A. C., & Mellor, D. T. (2018). The preregistration revolution. *Proceedings of the National Academy of Sciences, 115*(11), 2600–2606. https://doi.org/10.1073/pnas.1708274114
29. Piaggio, G., Elbourne, D. R., Pocock, S. J., Evans, S. J. W., & Altman, D. G. (2012). Reporting of noninferiority and equivalence randomized trials: Extension of the CONSORT 2010 statement. *JAMA, 308*(24), 2594–2604. https://doi.org/10.1001/jama.2012.87802
30. Kuleshov, V., Fenner, N., & Ermon, S. (2018). Accurate uncertainties for deep learning using calibrated regression. In *Proceedings of the 35th International Conference on Machine Learning* (PMLR Vol. 80, pp. 2796–2804). https://proceedings.mlr.press/v80/kuleshov18a.html

---

## PART 2 — references to add

### 2.1 Papers

| Key | ДСТУ 8302:2015 entry | Status |
|---|---|---|
| Huang 2012 | Huang T.-Y., Handigol N., Heller B., McKeown N., Johari R. Confused, Timid, and Unstable: Picking a Video Streaming Rate is Hard. *Proc. 2012 Internet Measurement Conference (IMC '12)*. Boston, 2012. P. 225–238. DOI: 10.1145/2398776.2398800. | authors, pages S1 (DBLP); **DOI UNVERIFIED** (memory; consistent with neighbouring DOI …2398802 = pp. 239–252) |
| BOLA-E | Spiteri K., Sitaraman R., Sparacio D. From Theory to Practice: Improving Bitrate Adaptation in the DASH Reference Player. *Proc. 9th ACM Multimedia Systems Conference (MMSys '18)*. Amsterdam, 2018. P. 123–137. DOI: 10.1145/3204949.3204953. | authors, title, DOI S1 (ACM reference format on author copy); **pages 123–137 UNVERIFIED** (author copy says "16 pages", so the range may be off by one). Journal version: ACM TOMM, 2019, 15(2s), Art. 67, DOI 10.1145/3336497 (S2) |
| SODA | Chen T., Lin Y., Christianson N., Akhtar Z., Dharmaji S., Hajiesmaili M., Wierman A., Sitaraman R. K. SODA: An Adaptive Bitrate Controller for Consistent High-Quality Video Streaming. *Proc. ACM SIGCOMM 2024*. Sydney, 2024. P. 613–644. DOI: 10.1145/3651890.3672260. | S1 (DBLP). Note the real title: SODA = "Smoothness Optimized Dynamic Adaptive controller"; "smooth optimal" is not in the title |
| Comyco | Huang T., Zhou C., Zhang R.-X., Wu C., Yao X., Sun L. Comyco: Quality-Aware Adaptive Video Streaming via Imitation Learning. *Proc. 27th ACM Int. Conf. on Multimedia (MM '19)*. Nice, 2019. P. 429–437. DOI: 10.1145/3343031.3351014. | DOI S1 (arXiv:1908.02270 ACM block); pages S2 (BibTeX in thu-media/Comyco repo) |
| GENET | Xia Z., Zhou Y., Yan F. Y., Jiang J. Genet: Automatic Curriculum Generation for Learning Adaptation in Networking. *Proc. ACM SIGCOMM 2022*. Amsterdam, 2022. P. 397–413. DOI: 10.1145/3544216.3544243. | authors, DOI S1 (arXiv:2202.05940 ACM block); **pages UNVERIFIED** (memory) |
| NetLLM | Wu D., Wang X., Qiao Y., Wang Z., Jiang J., Cui S., Wang F. NetLLM: Adapting Large Language Models for Networking. *Proc. ACM SIGCOMM 2024*. Sydney, 2024. P. 661–678. DOI: 10.1145/3651890.3672268. | authors, DOI S1 (arXiv:2402.02338); pages S2 (BibTeX in project repo mirror) |
| CellReplay | Sentosa W., Chandrasekaran B., Godfrey P. B., Hassanieh H. CellReplay: Towards accurate record-and-replay for cellular networks. *Proc. 22nd USENIX Symposium on Networked Systems Design and Implementation (NSDI '25)*. Philadelphia, 2025. P. 1169–1186. URL: https://www.usenix.org/conference/nsdi25/presentation/sentosa | S1 (USENIX). City from memory |
| Schultzberg | Schultzberg M., Ankargren S., Frånberg M. Risk-aware product decisions in A/B tests with multiple metrics. arXiv preprint arXiv:2402.11609. 2024. URL: https://arxiv.org/abs/2402.11609 | S1 (arXiv; submitted 18 Feb 2024, stat.ME). Preprint, not peer-reviewed |
| Ernst | Ernst N. A., Baldassarre M. T. Registered reports in software engineering. *Empirical Software Engineering*. 2023. Vol. 28. Art. 55. DOI: 10.1007/s10664-022-10277-5. | S1 (Springer PDF header, DBLP). It is an editorial |
| Recht | Recht B., Roelofs R., Schmidt L., Shankar V. Do ImageNet Classifiers Generalize to ImageNet? *Proc. 36th Int. Conf. on Machine Learning (ICML 2019)*. Long Beach, 2019. PMLR. Vol. 97. P. 5389–5400. URL: https://proceedings.mlr.press/v97/recht19a.html | S1 (PMLR) |

APA 7 for the same:

- Huang, T.-Y., Handigol, N., Heller, B., McKeown, N., & Johari, R. (2012). Confused, timid, and unstable: Picking a video streaming rate is hard. In *Proceedings of the 2012 Internet Measurement Conference* (pp. 225–238). ACM. https://doi.org/10.1145/2398776.2398800
- Spiteri, K., Sitaraman, R., & Sparacio, D. (2018). From theory to practice: Improving bitrate adaptation in the DASH reference player. In *Proceedings of the 9th ACM Multimedia Systems Conference* (pp. 123–137). ACM. https://doi.org/10.1145/3204949.3204953
- Chen, T., Lin, Y., Christianson, N., Akhtar, Z., Dharmaji, S., Hajiesmaili, M., Wierman, A., & Sitaraman, R. K. (2024). SODA: An adaptive bitrate controller for consistent high-quality video streaming. In *Proceedings of the ACM SIGCOMM 2024 Conference* (pp. 613–644). ACM. https://doi.org/10.1145/3651890.3672260
- Huang, T., Zhou, C., Zhang, R.-X., Wu, C., Yao, X., & Sun, L. (2019). Comyco: Quality-aware adaptive video streaming via imitation learning. In *Proceedings of the 27th ACM International Conference on Multimedia* (pp. 429–437). ACM. https://doi.org/10.1145/3343031.3351014
- Xia, Z., Zhou, Y., Yan, F. Y., & Jiang, J. (2022). Genet: Automatic curriculum generation for learning adaptation in networking. In *Proceedings of the ACM SIGCOMM 2022 Conference* (pp. 397–413). ACM. https://doi.org/10.1145/3544216.3544243
- Wu, D., Wang, X., Qiao, Y., Wang, Z., Jiang, J., Cui, S., & Wang, F. (2024). NetLLM: Adapting large language models for networking. In *Proceedings of the ACM SIGCOMM 2024 Conference* (pp. 661–678). ACM. https://doi.org/10.1145/3651890.3672268
- Sentosa, W., Chandrasekaran, B., Godfrey, P. B., & Hassanieh, H. (2025). CellReplay: Towards accurate record-and-replay for cellular networks. In *22nd USENIX Symposium on Networked Systems Design and Implementation (NSDI 25)* (pp. 1169–1186). USENIX Association. https://www.usenix.org/conference/nsdi25/presentation/sentosa
- Schultzberg, M., Ankargren, S., & Frånberg, M. (2024). *Risk-aware product decisions in A/B tests with multiple metrics*. arXiv. https://arxiv.org/abs/2402.11609
- Ernst, N. A., & Baldassarre, M. T. (2023). Registered reports in software engineering. *Empirical Software Engineering, 28*, Article 55. https://doi.org/10.1007/s10664-022-10277-5
- Recht, B., Roelofs, R., Schmidt, L., & Shankar, V. (2019). Do ImageNet classifiers generalize to ImageNet? In *Proceedings of the 36th International Conference on Machine Learning* (PMLR Vol. 97, pp. 5389–5400). https://proceedings.mlr.press/v97/recht19a.html

### 2.2 Software, data, standards, reports

| Item | Citable form | What was established | Status |
|---|---|---|---|
| dash.js | Dash Industry Forum. dash.js: reference client implementation for the playback of MPEG-DASH via JavaScript. Version 5.x. URL: https://github.com/Dash-Industry-Forum/dash.js (дата звернення: 11.11.2026). | `package.json`: version 5.4.0 on `development`, 5.3.0 on `master`; licence BSD-3-Clause, © 2015 Dash Industry Forum; reference player at https://reference.dashif.org/dash.js/latest/samples/dash-if-reference-player/index.html. Cite the exact version you ran. Peer-reviewed companion: BOLA-E paper above | **G** |
| QoE_lin | No separate source needed: defined in Yin et al. 2015 (ref 9), used as QoE_lin in Pensieve (ref 11); also used in Oboe (12) and Comyco | section numbers not checked | UNVERIFIED (memory) |
| Video traffic share (fixed + mobile) | Sandvine. The Global Internet Phenomena Report. March 2024. URL: https://www.sandvine.com/hubfs/Sandvine_Redesign_2019/Downloads/2024/GIPR/GIPR%202024.pdf (landing page: https://www.sandvine.com/global-internet-phenomena-report-2024). Company now trades as AppLogic Networks (https://www.applogicnetworks.com/phenomena) | Title and date S1 (PDF snippet). **The figure itself is UNVERIFIED**: snippets gave conflicting numbers ("video 38% of downstream" vs "65% of total internet volume"; press on the January 2023 edition says video ≈ 65% of all traffic in 2022). Open the PDF and quote the exact sentence and page before using a number. No 2025 edition found | S1 title / UNVERIFIED figure |
| Video traffic share (mobile) | Ericsson. Ericsson Mobility Report. November 2024. URL: https://www.ericsson.com/en/reports-and-papers/mobility-report | Press coverage: video ≈ 74% of mobile data traffic at end of 2024. Report URL from memory, figure only from press | S2 figure / UNVERIFIED URL |
| Puffer | Puffer: Stanford University research study on video streaming. URL: https://puffer.stanford.edu ; data description: https://puffer.stanford.edu/data-description/ ; code: https://github.com/StanfordSNR/puffer | Data description page says anonymized data is published for the research community, posted daily, back to January 2019. **No licence statement for the data was found in any snippet** — do not write "CC BY" or "public domain" for Puffer data without opening the page. Repo README confirms the site and the NSDI '20 paper as the reference | README **G**; data page S1; **data licence UNVERIFIED** |
| Tears of Steel | Tears of Steel [film]. Blender Foundation, 2012. URL: https://mango.blender.org (licence: CC BY 3.0). Attribution line: "(CC) Blender Foundation \| mango.blender.org" | mango.blender.org/about: "licensed as Creative Commons Attribution 3.0". Caveats: logos/trademarks excluded; a Blender download file states the original soundtrack is CC BY-ND 3.0 — relevant if audio is re-encoded | S1 |
| VMAF | (a) Ref 20 blog, 6 June 2016. (b) Li Z. et al. VMAF: The Journey Continues. *Netflix Technology Blog*. 25.10.2018. URL: https://medium.com/netflix-techblog/vmaf-the-journey-continues-44b51ee9ed12 (c) Netflix. VMAF – Video Multi-Method Assessment Fusion. URL: https://github.com/Netflix/vmaf (licence BSD-2-Clause-Patent) | Dates and URLs from Netflix's own `references.md`. Netflix lists **no single peer-reviewed VMAF paper**; the repo is the canonical citation. Co-authors of the 2018 post not confirmed. The README announces new **VMAF v1 models (2026-06)** — state which model version (e.g. `vmaf_v0.6.1`) was used | **G** (dates, URLs, licence); authors UNVERIFIED |
| ITU-T P.1203.1 | ITU-T Rec. P.1203.1. Parametric bitstream-based quality assessment of progressive download and adaptive audiovisual streaming services over reliable transport – Video quality estimation module. Geneva : ITU, 2019 (01/2019). URL: https://www.itu.int/rec/T-REC-P.1203.1 | Edition date 01/2019 seen in a reference list and on GlobalSpec; ITU status page not seen. Subtitle from memory | S2 |
| ITU-T P.1203.3 | ITU-T Rec. P.1203.3. … – Quality integration module. Geneva : ITU, 2019 (01/2019), with Amd. 1 (05/2020) and Cor. 1 (06/2021, in force). URL: https://www.itu.int/rec/T-REC-P.1203.3 | Amd. 1 approved 2020-05-29, Cor. 1 approved 2021-06-13 | S1 (itu.int snippets) |
| P.1203 software (mode 0) | Robitza W., Göring S. et al. ITU-T Rec. P.1203 Standalone Implementation. URL: https://github.com/itu-p1203/itu-p1203 | README: Mode 0 = metadata only (bitrate, frame rate, resolution). **Licence: non-commercial research use only**; redistribution forbidden. Flag `--amendment-1-app-2` enables P.1203.3 Amd. 1 App. 2 — say whether it was used | **G** |

---

## PART 3 — Ukrainian sources (2020–2025)

No Ukrainian-journal article specifically on DASH/ABR algorithms or ML throughput prediction for video was found. The closest real items are QoE and video-delivery work from Lviv Polytechnic. None was opened; all are from snippets.

| # | Entry (ДСТУ 8302:2015) | URL / DOI | Content (one line) | Status |
|---|---|---|---|---|
| U1 | Медвецький М., Бешлей М., Бешлей Г. Підвищення якості сприйняття відео у безпровідних програмно-конфігурованих мережах із використанням мультипідключення. *Інфокомунікаційні технології та електронна інженерія*. 2023. Т. 3, № 2. С. 1–11. DOI: 10.23939/ictee2023.02.001. | https://science.lpnu.ua/node/31550 ; https://ena.lpnu.ua/handle/ntb/111442 | Video streaming over several aggregated wireless interfaces in SDN; quality assessed by PSNR | S1 (journal PDF + repository). Title variant in repository: «Поліпшення якості сприйняття відео в безпровідних … з використанням мультипідключення» — take the wording from the PDF. Most relevant of the set |
| U2 | Медвецький М., Бешлей М., Прислупський А. Метод управління якістю сприйняття послуг для програмно-конфігурованих мереж, основаних на намірах. *Інфокомунікаційні технології та електронна інженерія*. 2021. Т. 1, № 2. С. 76–85. | https://ena.lpnu.ua/handle/ntb/57485 ; https://science.lpnu.ua/node/25680 | QoE monitoring system for intent-based SDN; audio/video traffic generated in Mininet/ONOS | title, authors, year, pages S1; **volume/issue inferred** (December 2021 issue); **DOI UNVERIFIED** (pattern suggests 10.23939/ictee2021.02.076) |
| U3 | Медвецький М., Бешлей М., Прислупський А., Бешлей Г. Метод ініціації хендоверу в програмно-конфігурованій безпровідній мережі на основі показника якості сприйняття послуг. *Інфокомунікаційні технології та електронна інженерія*. 2022. | https://ena.lpnu.ua/handle/ntb/57488 | Wi-Fi access-point selection by an integral real-time QoE criterion (signal level, throughput, loss, delay) | title, authors, journal S1; **volume, issue, pages, DOI UNVERIFIED** (PDF sits in the March 2022 folder as article 1) |
| U4 | Пелех П. Оцінка QoE на основі вимірювання QoS для відео реального часу у безпровідних мережах. *Вісник Хмельницького національного університету. Технічні науки*. 2024. № 3(2) (337). С. 237–245. DOI: 10.31891/2307-5732-2024-337-3-35. | https://heraldts.khmnu.edu.ua/index.php/heraldts/en/article/view/62 | Three QoS-to-QoE models for real-time video (throughput vs perception, error resilience); RF/SVM/NN estimators | S1 (journal site). Single author per PDF; issue notation as given in snippet |
| U5 (2026, outside range) | Pelekh P. Methods and Models for Ensuring Quality of Experience in Information and Communication Systems. *Електроніка та інформаційні технології*. 2026. Вип. 34. С. 195–206. DOI: 10.30970/eli.34.12. | https://publications.lnu.edu.ua/collections/index.php/electronics/article/download/5245/5924 | Review of QoE assurance methods/models | S1; published 2026, so outside the requested 2020–2025 window; relevance to video not confirmed |

Also seen but not usable as journal articles: Медвецький М. Б. PhD dissertation, Lviv Polytechnic, 2025 (https://lpnu.ua/sites/default/files/2025/radaphd/32066/dis-medvetskyimb.pdf).

---

## PART 4 — journals and legal basis

### 4.1 Legal basis (changed in 2026)

| Question | Finding | Source | Status |
|---|---|---|---|
| Is MON order № 32 of 15.01.2018 still in force? | Yes as the base act (registered in Minjust 06.02.2018, № 148/31600), but the Порядок itself was **replaced by a new redaction** under MON order **№ 56 of 19.01.2026** (registered in Minjust 28.01.2026, № 129/45523) | https://mon.gov.ua/npa/pro-vnesennia-zmin-do-poriadku-formuvannia-pereliku-naukovykh-fakhovykh-vydan-ukrainy-zareiestrovanyi-u-ministerstvi-iustytsii-ukrainy-28-sichnia-2026-roku-za-12945523 ; https://osvita.ua/legislation/other/96276/ ; FAQ https://nauka.gov.ua/docs/284/FAQ_nakazMON56_Version_2._docx.pdf | S1 (snippets) |
| What is order № 928? | MON order **№ 928 of 11.06.2026** "Про включення наукових періодичних видань до Переліку наукових фахових видань України": the new category B list, by clusters, valid **01.06.2026–31.05.2029**. It is the list, not the procedure | https://mon.gov.ua/npa/pro-vkliuchennia-naukovykh-periodychnykh-vydan-do-pereliku-naukovykh-fakhovykh-vydan-ukrainy ; https://osvita.ua/legislation/Vishya_osvita/97117/ | S1 |
| What happened to the old category B? | Journals in category B on the day order № 56 took effect stayed listed only **until 01.06.2026**; re-application via URIS was due by 30.04.2026 | MON / KMU news | S1 |
| New rule on specialties | A category B journal may declare several specialties but **only within one cluster**; no numeric cap | FAQ to order № 56 | S1 |
| Current consolidated list | https://mon.gov.ua/static-objects/mon/sites/1/atestatsiya-kadriv-vyshchoi-kvalifikatisii/2026/09/aktualnii-perelik-faxovix-vidan-ukrayini.pdf ; MON dashboard «Фахові видання України» | search result URL only | not opened |
| Article-level requirements in the new Порядок (peer review, DOI, ORCID, abstract) | Not found in snippets | — | UNVERIFIED |
| Specialty classification | КМУ постанова **№ 1021 of 30.08.2024** amends № 266 of 29.04.2015, new list in force from **01.11.2024**; those admitted earlier continue under old codes | https://osvita.ua/legislation/Vishya_osvita/93976/ | S1 |
| New codes | F2 Інженерія програмного забезпечення (was 121), F3 Комп'ютерні науки (122), F7 Комп'ютерна інженерія (123) — old/new pairing for F3 and F7 seen in university file names; F1 Прикладна математика, F4 Системний аналіз та наука про дані, F5 Кібербезпека та захист інформації, F6 Інформаційні системи та технології, G5 Електроніка, електронні комунікації, приладобудування та радіотехніка (was 171/172) | appendix to № 1021 not seen | F3, F7 S2; **the rest UNVERIFIED (memory)** |

**Consequence:** whether each journal below is in category B today depends on its presence in order № 928. That was **not confirmed for any of the five**. Check the consolidated MON list before choosing a journal.

### 4.2 Journals

Nothing in this table comes from an opened official page. Empty cells mean "not found — UNVERIFIED".

| Field | (1) UJIT | (2) Комп'ютерні системи та мережі (CSN) | (3) Вісник НУЛП. Інформаційні системи та мережі (SISN) | (4) ІКТЕЕ | (5) Телекомунікаційні та інформаційні технології (ДУІКТ, formerly ДУТ) |
|---|---|---|---|---|---|
| Official URL | https://science.lpnu.ua/ujit ; instructions https://science.lpnu.ua/ujit/instructions-authors | https://science.lpnu.ua/csn ; https://science.lpnu.ua/csn/requirements ; submission https://submit.lpnu.ua/csn | https://science.lpnu.ua/sisn ; https://ism.lpnu.ua/en/journal ; submission https://submit.lpnu.ua/sisn | https://science.lpnu.ua/ictee | https://tit.dut.edu.ua |
| Category now (order № 928) and cluster/specialties | UNVERIFIED | UNVERIFIED | UNVERIFIED ("included in the list of professional publications, technical sciences" on ism.lpnu.ua, undated) | UNVERIFIED | UNVERIFIED |
| Identifiers | e-mail ujit@lpnu.ua | DOI prefix 10.23939/csn; ISSN 2707-2371 | — | DOI prefix 10.23939/ictee | ISSN 2412-4338; DOI prefix 10.31673/2412-4338 |
| Languages | Ukrainian, English | UNVERIFIED | Ukrainian or English | UNVERIFIED | UNVERIFIED |
| Required structure | A Lviv Polytechnic instructions page (sciencetst.lpnu.ua/node/20840) lists: introduction, problem statement, relevance, aim and tasks, review of recent research … — **not confirmed to be UJIT's page** | UNVERIFIED | UNVERIFIED | UNVERIFIED | Separate «Вимоги до оформлення статей» document exists; content not seen |
| Length limit | UNVERIFIED | UNVERIFIED | 7–20 pages (ism.lpnu.ua snippet) | UNVERIFIED | UNVERIFIED |
| Abstract (UA / EN) | UNVERIFIED | Abstracts in Ukrainian and English before the text; length not found | A "≥ 4,000 characters with spaces" requirement appears in a truncated snippet; what it applies to is unclear | A Google Docs template mentioning this journal: single paragraph, ≥ 1800 characters without spaces — not confirmed as the official template | ≥ 1800 characters in both Ukrainian and English (journal template) |
| Keywords | UNVERIFIED | Given in each language after the abstracts; count not found | UNVERIFIED | UNVERIFIED | 3–8 (journal template) |
| Reference style | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Figures (colour, dpi) | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Fee | "Does not charge authors a publication fee" (sciencetst.lpnu.ua/ujit snippet) | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Review / timing | UNVERIFIED | Peer review; plagiarism check, > 25% rejected (journal not clearly identified in snippet); "published once a year in November" (snippet, may be outdated) | Internal review; cover letter on letterhead if any co-author is external | UNVERIFIED | UNVERIFIED |
| Generative AI policy | UNVERIFIED | UNVERIFIED | «Декларація щодо використання штучного інтелекту в наукових публікаціях» (Oct 2025): AI only as an auxiliary tool (language editing, translation, visualisation, formatting); may not generate theory, method, conclusions or references; cannot be an author; tool name and purpose must be declared; concealment can lead to rejection or retraction. https://science.lpnu.ua/sites/default/files/attachments/2025/oct/40110/deklaraciyashchodovykorystannyashtuchnogointelektuvnaukovyhpublikaciyah.docx | UNVERIFIED | UNVERIFIED |
| Data availability policy | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| Template URL | UNVERIFIED | UNVERIFIED | .docx template mentioned on https://science.lpnu.ua/node/9478 (not seen) | UNVERIFIED | https://duikt.edu.ua/uploads/p_130_55825695.docx |

University-wide document that may apply to journals 1–4: Lviv Polytechnic publication policy (https://lpnu.ua/sites/default/files/2024/pages/26078/enpublication-policy-lpnu.pdf) — not opened.

---

## PART 5 — УДК

UDC codes were assigned from general knowledge of the classification; the UDC summary could not be consulted online.

| Code | Meaning | Verdict |
|---|---|---|
| 004.738.5 | Internet (services delivered over it) | **Use** — HTTP adaptive streaming is an Internet application-layer service |
| 004.85 | Machine learning | **Use** — the throughput predictor is the ML contribution |
| 004.7 | Computer networks, general | Acceptable broader alternative to 004.738.5; do not list both |
| 621.397 | Video engineering, television | Add only for a telecom-profile journal (ІКТЕЕ, ТІТ) |
| 004.932 | Image processing | **Do not use** — the article is about delivery control, not image/video processing |

**Recommendation:** `УДК 004.738.5:004.85` for IT-profile journals (UJIT, CSN, SISN); `УДК 621.397:004.738.5:004.85` (or `621.391:004.7`) for telecom-profile journals (ІКТЕЕ, ТІТ). Justification: primary subject is control of an Internet video-streaming service, the method is machine learning, the colon expresses the relation between them.
