# Метадані для форми подання OJS (копіювати поля як є)

Джерело – `../stattia_fcabr_tit.md`; перезібрати: `python3 make_docs.py`. Ключові слова вводити по одному (Enter після кожного). У полі «Список літератури» – по одному джерелу на рядок, без номерів.

## Назва (укр.)

Керування бітрейтом відео на зважених за ризиком квантильних сценаріях: попередньо зафіксована перевірка в браузері

## Title (EN)

Video bitrate control on risk-weighted quantile scenarios: a pre-specified evaluation in a browser

## Анотація (укр.)

Під час потокового передавання відео програвач перед кожним сегментом обирає бітрейт за змінної пропускної здатності мережі, і від цього вибору залежать якість зображення, кількість зупинок відтворення і плавність показу. Мета роботи – розробити контролер адаптивного керування бітрейтом (adaptive bitrate, ABR) для програвача dash.js, який підвищує якість сприйняття (quality of experience, QoE) відео за протоколом DASH, і перевірити його перевагу на даних, не використаних під час розроблення. Запропоновано контролер FC-ABR, у якому калібрований квантильний прогноз пропускної здатності поєднано з прогнозним керуванням із рухомим горизонтом на трьох зважених за ризиком сценаріях і моделлю програвача. Експеримент із двома класичними та двома інтелектуальними алгоритмами порівняння виконано за наперед зафіксованим протоколом на 6000 вікнах реальних мережевих трас платформи Puffer. Кожне вікно відтворено всіма алгоритмами в браузері Chromium через емулятор мережі (30 000 сеансів) і в трасовому симуляторі. У браузері перевагу FC-ABR за QoE, часткою зупинок і якістю зображення підтверджено за всіма 10 первинними гіпотезами з поправкою Холма на множинні порівняння. У повільних мережах QoE FC-ABR становить 2268 ум. од. проти 1401–1728 в алгоритмів порівняння, тобто на 31–62 % більше. На всій вибірці хоча б одну зупинку мають 13,7 % сеансів FC-ABR проти 29,3–46,3 %, а перемикань якості – на 55–70 % менше. Наукова новизна полягає в удосконаленні прогнозного керування бітрейтом: планування ведеться на зважених за ризиком квантильних сценаріях каліброваного прогнозу з моделлю програвача і правилом розгону на старті сеансу. Крім того, до задачі ABR застосовано протокол перевірки, зафіксований до отримання даних, з єдиним критерієм для симулятора і браузера. Практичне значення: контролер підключається до dash.js як власне правило без зміни коду програвача і в типовому випадку ухвалює рішення за 24 мс.

## Abstract (EN)

During video streaming, the player chooses a bitrate for every segment while network capacity varies, and this choice determines picture quality, playback stalls and smoothness. The aim of the work is to develop an adaptive bitrate (ABR) controller for the dash.js video player that improves the quality of experience (QoE) of DASH video streaming, and to test its advantage on data not used during development. The paper proposes the FC-ABR controller, which combines a calibrated quantile forecast of network capacity with receding-horizon model predictive control over three risk-weighted scenarios and a model of the player. The experiment against two classical and two intelligent algorithms followed a pre-specified protocol on 6,000 windows of real network traces from the Puffer platform. Every window was played by all algorithms in a Chromium browser over a network emulator (30,000 sessions) and in a trace-driven simulator. In the browser, the advantage of FC-ABR in QoE, stall share and picture quality was confirmed on all 10 primary hypotheses with the Holm correction for multiple comparisons. In slow networks, the QoE of FC-ABR is 2,268 units against 1,401–1,728 for the compared algorithms, i.e. 31–62% higher. Over the whole sample, at least one stall occurs in 13.7% of FC-ABR sessions against 29.3–46.3%, and there are 55–70% fewer quality switches. The scientific novelty lies in improving model predictive bitrate control: planning is performed over risk-weighted quantile scenarios of a calibrated forecast with a player model and a start-up ramp rule. In addition, an evaluation protocol fixed before the data were obtained, with a single criterion for the simulator and the browser, is applied to the ABR problem. Practical value: the controller plugs into dash.js as a custom rule without changes to the player code and typically makes a decision in 24 ms.

## Ключові слова (укр.)

- адаптивна потокова передача відео
- керування бітрейтом
- DASH
- квантильний прогноз
- прогнозне керування
- якість сприйняття
- dash.js

## Keywords (EN)

- adaptive video streaming
- bitrate adaptation
- DASH
- quantile forecast
- model predictive control
- quality of experience
- dash.js

## Список літератури – поле «Список літератури» / References (латиницею, рекомендовано)

Bentaleb, A., Taani, B., Begen, A. C., Timmerer, C., & Zimmermann, R. (2019). A survey on bitrate adaptation schemes for streaming media over HTTP. IEEE Communications Surveys & Tutorials, 21(1), 562–585. https://doi.org/10.1109/COMST.2018.2862938
Sodagar, I. (2011). The MPEG-DASH standard for multimedia streaming over the Internet. IEEE MultiMedia, 18(4), 62–67. https://doi.org/10.1109/MMUL.2011.71
Seufert, M., Egger, S., Slanina, M., Zinner, T., Hoßfeld, T., & Tran-Gia, P. (2015). A survey on quality of experience of HTTP adaptive streaming. IEEE Communications Surveys & Tutorials, 17(1), 469–492. https://doi.org/10.1109/COMST.2014.2360940
Dobrian, F., Sekar, V., Awan, A., Stoica, I., Joseph, D., Ganjam, A., Zhan, J., & Zhang, H. (2011). Understanding the impact of video quality on user engagement. In Proceedings of the ACM SIGCOMM 2011 Conference (pp. 362–373). ACM. https://doi.org/10.1145/2018436.2018478
Krishnan, S. S., & Sitaraman, R. K. (2012). Video stream quality impacts viewer behavior: Inferring causality using quasi-experimental designs. In Proceedings of the 2012 Internet Measurement Conference (pp. 211–224). ACM. https://doi.org/10.1145/2398776.2398799
Yan, F. Y., Ayers, H., Zhu, C., Fouladi, S., Hong, J., Zhang, K., Levis, P., & Winstein, K. (2020). Learning in situ: A randomized experiment in video streaming. In 17th USENIX Symposium on Networked Systems Design and Implementation (NSDI 20) (pp. 495–511). USENIX Association. https://www.usenix.org/conference/nsdi20/presentation/yan
Alomar, A., Hamadanian, P., Nasr-Esfahany, A., Agarwal, A., Alizadeh, M., & Shah, D. (2023). CausalSim: A causal framework for unbiased trace-driven simulation. In 20th USENIX Symposium on Networked Systems Design and Implementation (NSDI 23) (pp. 1115–1147). USENIX Association. https://www.usenix.org/conference/nsdi23/presentation/alomar
Dash Industry Forum. (n.d.). dash.js: Reference client implementation for the playback of MPEG-DASH via JavaScript (Version 4.7.4) [Computer software]. https://github.com/Dash-Industry-Forum/dash.js
Spiteri, K., Sitaraman, R., & Sparacio, D. (2018). From theory to practice: Improving bitrate adaptation in the DASH reference player. In Proceedings of the 9th ACM Multimedia Systems Conference (pp. 123–137). ACM. https://doi.org/10.1145/3204949.3204953
Huang, T.-Y., Johari, R., McKeown, N., Trunnell, M., & Watson, M. (2014). A buffer-based approach to rate adaptation: Evidence from a large video streaming service. In Proceedings of the 2014 ACM Conference on SIGCOMM (pp. 187–198). ACM. https://doi.org/10.1145/2619239.2626296
Spiteri, K., Urgaonkar, R., & Sitaraman, R. K. (2016). BOLA: Near-optimal bitrate adaptation for online videos. In IEEE INFOCOM 2016 – The 35th Annual IEEE International Conference on Computer Communications (pp. 1–9). IEEE. https://doi.org/10.1109/INFOCOM.2016.7524428
Yin, X., Jindal, A., Sekar, V., & Sinopoli, B. (2015). A control-theoretic approach for dynamic adaptive video streaming over HTTP. In Proceedings of the 2015 ACM Conference on Special Interest Group on Data Communication (pp. 325–338). ACM. https://doi.org/10.1145/2785956.2787486
Mao, H., Netravali, R., & Alizadeh, M. (2017). Neural adaptive video streaming with Pensieve. In Proceedings of the Conference of the ACM Special Interest Group on Data Communication (pp. 197–210). ACM. https://doi.org/10.1145/3098822.3098843
Huang, T., Zhou, C., Zhang, R.-X., Wu, C., Yao, X., & Sun, L. (2019). Comyco: Quality-aware adaptive video streaming via imitation learning. In Proceedings of the 27th ACM International Conference on Multimedia (pp. 429–437). ACM. https://doi.org/10.1145/3343031.3351014
Zhong, Z., Liu, M., Yang, L., Wang, Y., Xu, Y., & Hwang, J.-N. (2025). Video streaming with Kairos: An MPC-based ABR with streaming-aware throughput prediction. In Proceedings of the 35th Workshop on Network and Operating System Support for Digital Audio and Video. ACM. https://doi.org/10.1145/3712678.3721886
Medvetskyi, M., Beshley, M., & Pryslupskyi, A. (2021). Metod upravlinnia yakistiu spryiniattia posluh dlia prohramno-konfihurovanykh merezh, osnovanykh na namirakh [A quality of experience management method for intent-based software-defined networks]. Infocommunication Technologies and Electronic Engineering, 1(1), 76–85. https://ena.lpnu.ua/handle/ntb/57485
Medvetskyi, M., Beshley, M., & Beshley, H. (2023). Polipshennia yakosti spryiniattia video v bezprovidnykh prohramno-konfihurovanykh merezhakh z vykorystanniam multypidkliuchennia [Enhancing video quality in wireless software-defined networks using multi-connection]. Infocommunication Technologies and Electronic Engineering, 3(2), 1–11. https://doi.org/10.23939/ictee2023.02.001
Pelekh, P. (2024). Otsinka QoE na osnovi vymiriuvannia QoS dlia video realnoho chasu u bezprovidnykh merezhakh [QoE estimation based on QoS measurement for real-time video in wireless networks]. Herald of Khmelnytskyi National University. Technical Sciences, 3(2)(337), 237–245. https://doi.org/10.31891/2307-5732-2024-337-3-35
Nosek, B. A., Ebersole, C. R., DeHaven, A. C., & Mellor, D. T. (2018). The preregistration revolution. Proceedings of the National Academy of Sciences, 115(11), 2600–2606. https://doi.org/10.1073/pnas.1708274114
Recht, B., Roelofs, R., Schmidt, L., & Shankar, V. (2019). Do ImageNet classifiers generalize to ImageNet? In Proceedings of the 36th International Conference on Machine Learning (PMLR Vol. 97, pp. 5389–5400). https://proceedings.mlr.press/v97/recht19a.html
Holm, S. (1979). A simple sequentially rejective multiple test procedure. Scandinavian Journal of Statistics, 6(2), 65–70. https://www.jstor.org/stable/4615733
Efron, B., & Tibshirani, R. J. (1993). An introduction to the bootstrap. Chapman & Hall.
Cameron, A. C., Gelbach, J. B., & Miller, D. L. (2008). Bootstrap-based improvements for inference with clustered errors. The Review of Economics and Statistics, 90(3), 414–427. https://doi.org/10.1162/rest.90.3.414
Piaggio, G., Elbourne, D. R., Pocock, S. J., Evans, S. J. W., & Altman, D. G. (2012). Reporting of noninferiority and equivalence randomized trials: Extension of the CONSORT 2010 statement. JAMA, 308(24), 2594–2604. https://doi.org/10.1001/jama.2012.87802
Schultzberg, M., Ankargren, S., & Frånberg, M. (2024). Risk-aware product decisions in A/B tests with multiple metrics. arXiv. https://arxiv.org/abs/2402.11609
Netravali, R., Sivaraman, A., Das, S., Goyal, A., Winstein, K., Mickens, J., & Balakrishnan, H. (2015). Mahimahi: Accurate record-and-replay for HTTP. In 2015 USENIX Annual Technical Conference (USENIX ATC 15) (pp. 417–429). USENIX Association. https://www.usenix.org/conference/atc15/technical-session/presentation/netravali
Koenker, R., & Bassett, G., Jr. (1978). Regression quantiles. Econometrica, 46(1), 33–50. https://doi.org/10.2307/1913643
Kuleshov, V., Fenner, N., & Ermon, S. (2018). Accurate uncertainties for deep learning using calibrated regression. In Proceedings of the 35th International Conference on Machine Learning (PMLR Vol. 80, pp. 2796–2804). https://proceedings.mlr.press/v80/kuleshov18a.html
Huang, T.-Y., Handigol, N., Heller, B., McKeown, N., & Johari, R. (2012). Confused, timid, and unstable: Picking a video streaming rate is hard. In Proceedings of the 2012 Internet Measurement Conference (pp. 225–238). ACM. https://doi.org/10.1145/2398776.2398800
Li, Z., Aaron, A., Katsavounidis, I., Moorthy, A., & Manohara, M. (2016, June 6). Toward a practical perceptual video quality metric. Netflix Technology Blog. https://medium.com/netflix-techblog/toward-a-practical-perceptual-video-quality-metric-653f208b9652
International Telecommunication Union. (2017). Parametric bitstream-based quality assessment of progressive download and adaptive audiovisual streaming services over reliable transport (ITU-T Recommendation P.1203). https://www.itu.int/rec/T-REC-P.1203-201710-I/en
Robitza, W., Göring, S., Raake, A., Lindegren, D., Heikkilä, G., Gustafsson, J., List, P., Feiten, B., Wüstenhagen, U., Garcia, M.-N., Yamagishi, K., & Broom, S. (2018). HTTP adaptive streaming QoE estimation with ITU-T Rec. P.1203: Open databases and software. In Proceedings of the 9th ACM Multimedia Systems Conference (pp. 466–471). ACM. https://doi.org/10.1145/3204949.3208124

## Список використаної літератури мовою оригіналу (якщо форма просить і його)

Bentaleb, A., Taani, B., Begen, A. C., Timmerer, C., & Zimmermann, R. (2019). A survey on bitrate adaptation schemes for streaming media over HTTP. IEEE Communications Surveys & Tutorials, 21(1), 562–585. https://doi.org/10.1109/COMST.2018.2862938
Sodagar, I. (2011). The MPEG-DASH standard for multimedia streaming over the Internet. IEEE MultiMedia, 18(4), 62–67. https://doi.org/10.1109/MMUL.2011.71
Seufert, M., Egger, S., Slanina, M., Zinner, T., Hoßfeld, T., & Tran-Gia, P. (2015). A survey on quality of experience of HTTP adaptive streaming. IEEE Communications Surveys & Tutorials, 17(1), 469–492. https://doi.org/10.1109/COMST.2014.2360940
Dobrian, F., Sekar, V., Awan, A., Stoica, I., Joseph, D., Ganjam, A., Zhan, J., & Zhang, H. (2011). Understanding the impact of video quality on user engagement. In Proceedings of the ACM SIGCOMM 2011 Conference (pp. 362–373). ACM. https://doi.org/10.1145/2018436.2018478
Krishnan, S. S., & Sitaraman, R. K. (2012). Video stream quality impacts viewer behavior: Inferring causality using quasi-experimental designs. In Proceedings of the 2012 Internet Measurement Conference (pp. 211–224). ACM. https://doi.org/10.1145/2398776.2398799
Yan, F. Y., Ayers, H., Zhu, C., Fouladi, S., Hong, J., Zhang, K., Levis, P., & Winstein, K. (2020). Learning in situ: A randomized experiment in video streaming. In 17th USENIX Symposium on Networked Systems Design and Implementation (NSDI 20) (pp. 495–511). USENIX Association. https://www.usenix.org/conference/nsdi20/presentation/yan
Alomar, A., Hamadanian, P., Nasr-Esfahany, A., Agarwal, A., Alizadeh, M., & Shah, D. (2023). CausalSim: A causal framework for unbiased trace-driven simulation. In 20th USENIX Symposium on Networked Systems Design and Implementation (NSDI 23) (pp. 1115–1147). USENIX Association. https://www.usenix.org/conference/nsdi23/presentation/alomar
Dash Industry Forum. (n.d.). dash.js: Reference client implementation for the playback of MPEG-DASH via JavaScript (Version 4.7.4) [Computer software]. https://github.com/Dash-Industry-Forum/dash.js
Spiteri, K., Sitaraman, R., & Sparacio, D. (2018). From theory to practice: Improving bitrate adaptation in the DASH reference player. In Proceedings of the 9th ACM Multimedia Systems Conference (pp. 123–137). ACM. https://doi.org/10.1145/3204949.3204953
Huang, T.-Y., Johari, R., McKeown, N., Trunnell, M., & Watson, M. (2014). A buffer-based approach to rate adaptation: Evidence from a large video streaming service. In Proceedings of the 2014 ACM Conference on SIGCOMM (pp. 187–198). ACM. https://doi.org/10.1145/2619239.2626296
Spiteri, K., Urgaonkar, R., & Sitaraman, R. K. (2016). BOLA: Near-optimal bitrate adaptation for online videos. In IEEE INFOCOM 2016 – The 35th Annual IEEE International Conference on Computer Communications (pp. 1–9). IEEE. https://doi.org/10.1109/INFOCOM.2016.7524428
Yin, X., Jindal, A., Sekar, V., & Sinopoli, B. (2015). A control-theoretic approach for dynamic adaptive video streaming over HTTP. In Proceedings of the 2015 ACM Conference on Special Interest Group on Data Communication (pp. 325–338). ACM. https://doi.org/10.1145/2785956.2787486
Mao, H., Netravali, R., & Alizadeh, M. (2017). Neural adaptive video streaming with Pensieve. In Proceedings of the Conference of the ACM Special Interest Group on Data Communication (pp. 197–210). ACM. https://doi.org/10.1145/3098822.3098843
Huang, T., Zhou, C., Zhang, R.-X., Wu, C., Yao, X., & Sun, L. (2019). Comyco: Quality-aware adaptive video streaming via imitation learning. In Proceedings of the 27th ACM International Conference on Multimedia (pp. 429–437). ACM. https://doi.org/10.1145/3343031.3351014
Zhong, Z., Liu, M., Yang, L., Wang, Y., Xu, Y., & Hwang, J.-N. (2025). Video streaming with Kairos: An MPC-based ABR with streaming-aware throughput prediction. In Proceedings of the 35th Workshop on Network and Operating System Support for Digital Audio and Video. ACM. https://doi.org/10.1145/3712678.3721886
Медвецький, М., Бешлей, М., & Прислупський, А. (2021). Метод управління якістю сприйняття послуг для програмно-конфігурованих мереж, основаних на намірах. Інфокомунікаційні технології та електронна інженерія, 1(1), 76–85. https://ena.lpnu.ua/handle/ntb/57485
Медвецький, М., Бешлей, М., & Бешлей, Г. (2023). Поліпшення якості сприйняття відео в безпровідних програмно-конфігурованих мережах з використанням мультипідключення. Інфокомунікаційні технології та електронна інженерія, 3(2), 1–11. https://doi.org/10.23939/ictee2023.02.001
Пелех, П. (2024). Оцінка QoE на основі вимірювання QoS для відео реального часу у безпровідних мережах. Вісник Хмельницького національного університету. Технічні науки, 3(2)(337), 237–245. https://doi.org/10.31891/2307-5732-2024-337-3-35
Nosek, B. A., Ebersole, C. R., DeHaven, A. C., & Mellor, D. T. (2018). The preregistration revolution. Proceedings of the National Academy of Sciences, 115(11), 2600–2606. https://doi.org/10.1073/pnas.1708274114
Recht, B., Roelofs, R., Schmidt, L., & Shankar, V. (2019). Do ImageNet classifiers generalize to ImageNet? In Proceedings of the 36th International Conference on Machine Learning (PMLR Vol. 97, pp. 5389–5400). https://proceedings.mlr.press/v97/recht19a.html
Holm, S. (1979). A simple sequentially rejective multiple test procedure. Scandinavian Journal of Statistics, 6(2), 65–70. https://www.jstor.org/stable/4615733
Efron, B., & Tibshirani, R. J. (1993). An introduction to the bootstrap. Chapman & Hall.
Cameron, A. C., Gelbach, J. B., & Miller, D. L. (2008). Bootstrap-based improvements for inference with clustered errors. The Review of Economics and Statistics, 90(3), 414–427. https://doi.org/10.1162/rest.90.3.414
Piaggio, G., Elbourne, D. R., Pocock, S. J., Evans, S. J. W., & Altman, D. G. (2012). Reporting of noninferiority and equivalence randomized trials: Extension of the CONSORT 2010 statement. JAMA, 308(24), 2594–2604. https://doi.org/10.1001/jama.2012.87802
Schultzberg, M., Ankargren, S., & Frånberg, M. (2024). Risk-aware product decisions in A/B tests with multiple metrics. arXiv. https://arxiv.org/abs/2402.11609
Netravali, R., Sivaraman, A., Das, S., Goyal, A., Winstein, K., Mickens, J., & Balakrishnan, H. (2015). Mahimahi: Accurate record-and-replay for HTTP. In 2015 USENIX Annual Technical Conference (USENIX ATC 15) (pp. 417–429). USENIX Association. https://www.usenix.org/conference/atc15/technical-session/presentation/netravali
Koenker, R., & Bassett, G., Jr. (1978). Regression quantiles. Econometrica, 46(1), 33–50. https://doi.org/10.2307/1913643
Kuleshov, V., Fenner, N., & Ermon, S. (2018). Accurate uncertainties for deep learning using calibrated regression. In Proceedings of the 35th International Conference on Machine Learning (PMLR Vol. 80, pp. 2796–2804). https://proceedings.mlr.press/v80/kuleshov18a.html
Huang, T.-Y., Handigol, N., Heller, B., McKeown, N., & Johari, R. (2012). Confused, timid, and unstable: Picking a video streaming rate is hard. In Proceedings of the 2012 Internet Measurement Conference (pp. 225–238). ACM. https://doi.org/10.1145/2398776.2398800
Li, Z., Aaron, A., Katsavounidis, I., Moorthy, A., & Manohara, M. (2016, June 6). Toward a practical perceptual video quality metric. Netflix Technology Blog. https://medium.com/netflix-techblog/toward-a-practical-perceptual-video-quality-metric-653f208b9652
International Telecommunication Union. (2017). Parametric bitstream-based quality assessment of progressive download and adaptive audiovisual streaming services over reliable transport (ITU-T Recommendation P.1203). https://www.itu.int/rec/T-REC-P.1203-201710-I/en
Robitza, W., Göring, S., Raake, A., Lindegren, D., Heikkilä, G., Gustafsson, J., List, P., Feiten, B., Wüstenhagen, U., Garcia, M.-N., Yamagishi, K., & Broom, S. (2018). HTTP adaptive streaming QoE estimation with ITU-T Rec. P.1203: Open databases and software. In Proceedings of the 9th ACM Multimedia Systems Conference (pp. 466–471). ACM. https://doi.org/10.1145/3204949.3208124

## Декларація про ШІ (для поля «Коментарі для редактора», разом із текстом супровідного листа)

Генеративний ШІ ([ПОТРІБНІ ДАНІ: назва інструмента]) використано під контролем автора для написання програмного коду й обчислень (п. 5.1–5.7), підготовки рис. 1–8 і чернетки тексту всіх розділів та анотацій. Автор перевірив код, результати, рисунки й текст і несе повну відповідальність за зміст статті.
