**UDC 004.738.5:004.85**

DOI: [ПОТРІБНІ ДАНІ: присвоює редакція]

::: {custom-style="AuthorBlock"}
**Pavlo MAKOHON**

Lviv Polytechnic National University, [ПОТРІБНІ ДАНІ: назва кафедри англійською], Lviv, Ukraine

ORCID: [ПОТРІБНІ ДАНІ: ORCID]; e-mail: [ПОТРІБНІ ДАНІ: e-mail]
:::

# VIDEO BITRATE CONTROL ON RISK-WEIGHTED QUANTILE SCENARIOS: PRE-SPECIFIED BROWSER EVALUATION

::: {custom-style="AbstractBlock"}
**Relevance.** Before each segment a streaming video player selects a bitrate under varying throughput: a higher bitrate improves the picture but increases the risk of stalls. Adaptive bitrate (ABR) algorithms are usually evaluated in simulators on the data on which they were tuned, so their advantage in a real player often remains unconfirmed. **Aim and method.** The aim is to develop an ABR controller for DASH video streaming with the dash.js player and to test its advantage under a pre-specified protocol on unused data. The paper proposes the FC-ABR (Forecast-Calibrated ABR) controller: receding-horizon control over risk-weighted quantile scenarios of a calibrated forecast. The controller combines a calibrated quantile forecast of network throughput, planning over the P05, P20 and P50 throughput scenarios with weights 0.5, 0.3 and 0.2, a model of the dash.js 4.7.4 player and a ramp-up rule for the start of a session. FC-ABR was compared with two classical algorithms (ThroughputRule, BOLA) and two intelligent ones (Puffer RobustMPC, Puffer Fugu) in a confirmatory experiment on 6000 windows of real Puffer network traces from 10 months of 2025–2026 that were not used in development; each window was played by all five algorithms in a Chromium browser over a network emulator (30,000 sessions) and in a trace-driven simulator. **Novelty.** Predictive control over quantile scenarios has been improved; to the author's knowledge, for the first time in the ABR problem a protocol has been applied in which the decision criterion was fixed before the data were obtained, the result was unsealed once and confirmed by an independent recomputation, and a single criterion was tested both in the simulator and in the browser. **Main results.** In the browser FC-ABR won on all 10 primary hypotheses with the Holm correction, and the advantage is at least 8 times larger than its error (the smallest reliability margin is 8.24 against a threshold of 2.81; in the simulator 11.42 against a threshold of 4); all 12 non-inferiority checks were also met. Quality of experience (QoE) by the Yin model is higher by 7.5, 9.5, 17.1 and 12.3%, respectively, and mean VMAF by 2.82, 4.03, 2.60 and 0.64 points. In slow networks QoE is 2268 units against 1728, 1612, 1401 and 1547. At least one stall occurs in 13.7% of sessions against 29.3, 29.3, 44.2 and 46.3%, and there are 36% fewer stalls than with ThroughputRule, 71% fewer than with RobustMPC and 85% fewer than with Fugu. There are 55–70% fewer quality switches, and already downloaded segments are downloaded again 1.12 times per session against 6.6–13.8. **Practical value.** The controller is connected to dash.js as a custom rule without changing the player code; a decision typically takes 24 ms. Limits of the result: against BOLA the stalls are shown only to be “not worse”; start-up is 0.07 s slower than with the dash.js rules and, in the worst 1% of sessions, 1.18 s longer than with ThroughputRule; no start-up advantage over RobustMPC and Fugu is claimed; the delivered bitrate is 0.5% lower than with Fugu and the data volume is 0.8% larger than with BOLA. At the natural network mix (4% slow networks instead of 50% in the sample) the advantage over the dash.js rules is 0.7–1.1% of QoE. The non-inferiority margins were set after a preliminary experiment. The results were obtained in emulation with one video title and without viewers.

Keywords: adaptive video streaming; bitrate adaptation; DASH; quantile forecast; model predictive control; quality of experience; dash.js.
:::

::: {custom-style="AuthorBlock"}
**Павло МАКОГОН**

Національний університет «Львівська політехніка», [ПОТРІБНІ ДАНІ: назва кафедри], м. Львів, Україна
:::

::: {custom-style="TitleUk"}
КЕРУВАННЯ БІТРЕЙТОМ ВІДЕО НА ЗВАЖЕНИХ ЗА РИЗИКОМ КВАНТИЛЬНИХ СЦЕНАРІЯХ: ПОПЕРЕДНЬО ЗАФІКСОВАНА ПЕРЕВІРКА В БРАУЗЕРІ
:::

::: {custom-style="AbstractBlock"}
**Актуальність.** Програвач потокового відео перед кожним сегментом обирає бітрейт за змінної пропускної здатності: вищий бітрейт покращує зображення, але збільшує ризик зупинок. Алгоритми адаптивного керування бітрейтом (adaptive bitrate, ABR) зазвичай оцінюють у симуляторах на даних, на яких їх налаштовано, тож їхня перевага в реальному програвачі часто не підтверджена. **Мета і метод.** Мета – розробити контролер ABR для відео за протоколом DASH у програвачі dash.js і перевірити його перевагу за наперед зафіксованим протоколом на невикористаних даних. Запропоновано контролер FC-ABR (Forecast-Calibrated ABR) – прогнозне керування на зважених за ризиком квантильних сценаріях каліброваного прогнозу. У контролері поєднано калібрований квантильний прогноз пропускної здатності, планування з рухомим горизонтом на сценаріях P05, P20 і P50 з вагами 0,5; 0,3; 0,2, модель програвача dash.js 4.7.4 і правило розгону на початку сеансу. Порівняння з двома класичними алгоритмами (ThroughputRule, BOLA) і двома інтелектуальними (Puffer RobustMPC, Puffer Fugu) виконано в підтверджувальному експерименті на 6000 вікнах реальних мережевих трас Puffer за 10 місяців 2025–2026 рр., не використаних під час розроблення; кожне вікно відтворено всіма п'ятьма алгоритмами в браузері Chromium через емулятор мережі (30 000 сеансів) і в трасовому симуляторі. **Новизна.** Удосконалено прогнозне керування на квантильних сценаріях; уперше, наскільки відомо автору, у задачі ABR застосовано протокол, у якому критерій зафіксовано до отримання даних, результат розпечатано один раз і підтверджено незалежним перерахунком, а єдиний критерій перевірено і в симуляторі, і в браузері. **Основні результати.** У браузері FC-ABR виграв за всіма 10 первинними гіпотезами з поправкою Холма, причому перевага щонайменше у 8 разів більша за свою похибку (найменший запас надійності 8,24 за порогу 2,81; у симуляторі 11,42 за порогу 4); виконано і всі 12 перевірок неменшовартісності. Якість сприйняття (QoE) за моделлю Інь вища відповідно на 7,5; 9,5; 17,1 і 12,3 %, середній VMAF – на 2,82; 4,03; 2,60 і 0,64 бала. У повільних мережах QoE становить 2268 ум. од. проти 1728; 1612; 1401 і 1547. Хоча б одну зупинку мають 13,7 % сеансів проти 29,3; 29,3; 44,2 і 46,3 %, а зупинок менше на 36 %, ніж у ThroughputRule, на 71 %, ніж у RobustMPC, і на 85 %, ніж у Fugu. Перемикань якості на 55–70 % менше, повторних завантажень уже завантажених сегментів – 1,12 на сеанс проти 6,6–13,8. **Практичне значення.** Контролер підключається до dash.js як власне правило без зміни коду програвача; рішення в типовому випадку ухвалюється за 24 мс. Межі результату: проти BOLA за зупинками показано лише «не гірше»; запуск на 0,07 с повільніший, ніж у правил dash.js, а в найгіршому 1 % сеансів на 1,18 с довший, ніж у ThroughputRule; перевага за запуском над RobustMPC і Fugu не стверджується; доставлений бітрейт на 0,5 % нижчий, ніж у Fugu, обсяг даних на 0,8 % більший, ніж у BOLA. За природної суміші мереж (4 % повільних замість 50 % у вибірці) перевага над правилами dash.js становить 0,7–1,1 % QoE. Межі неменшовартісності встановлено після попереднього експерименту. Результати отримано в емуляції з одним відеорядом, без глядачів.

Ключові слова: адаптивна потокова передача відео; керування бітрейтом; DASH; квантильний прогноз; прогнозне керування; якість сприйняття; dash.js.
:::

## INTRODUCTION

Streaming video is one of the main types of traffic in access networks [1]. It is delivered mostly over the DASH protocol [2]: the video is divided into segments of a few seconds, each segment is encoded at several bitrates (“rungs”), and before each segment the player selects a rung. The channel throughput varies, and the requirements for this selection contradict one another. A higher bitrate improves the picture but increases the risk of a playback stall, while frequent switches themselves degrade the quality of experience (QoE) [1, 3]. According to large-scale measurements, an increase of the share of stall time by only 1% noticeably shortens the viewing time [4, 5].

The second problem is the reliability of comparison. ABR algorithms are mostly tuned and evaluated in trace-driven simulators, whereas in a real system the gain obtained there may disappear [6, 7]. In addition, the comparison is often made on the same data on which the design decisions were taken, without fixing the hypotheses in advance and without controlling for multiple comparisons. A controller is needed that is built into the standard dash.js player [8] and whose advantage has been tested against a criterion fixed in advance on data not used in development.

## RELATED WORKS

The surveys [1, 3] divide ABR algorithms by what they rely on: a throughput estimate, the buffer level, a combination of the two, or learning. The ThroughputRule of the dash.js player [9] selects the bitrate from a smoothed throughput estimate. The buffer-based algorithms BBA [10] and BOLA [11] do without a channel forecast; in BOLA the selection is formulated as Lyapunov optimization. Predictive control with a safety margin for the forecast error was introduced in MPC and RobustMPC [12]. In Pensieve [13] and Comyco [14] the bitrate selection rule is not specified but learned: by reinforcement learning and by imitation learning, respectively. The algorithms closest to this work combine predictive control with a probabilistic forecast. Fugu [6] plans over a learned distribution of the transmission time; it was tested in a randomized experiment with real viewers on the Puffer platform. Kairos [15] combines MPC with a quantile forecast. In this work the comparison is made only with ThroughputRule, BOLA, RobustMPC and Fugu. Ukrainian publications on the topic deal with quality-of-experience management in software-defined networks [16], video quality in wireless networks with multi-connectivity [17] and QoE estimation for real-time video [18]; ABR algorithms for DASH are not considered in them.

It is shown in [6] that reliable discrimination between algorithms requires years of accumulated viewing time per algorithm; in CausalSim [7] the bias of trace-driven simulation is removed with a causal model. Methodologically the work relies on preregistration [19], testing on unused data [20], the Holm correction [21], the bootstrap with clustering [22, 23] and non-inferiority with specified margins [24], which is applied to “guardrail” metrics in online experiments [25].

## PROBLEM STATEMENT, AIM AND CONTRIBUTION

**Unsolved parts of the general problem.** The author is not aware of publications in which the advantage of an ABR algorithm over several algorithms simultaneously in QoE, stalls and picture quality has been tested against a criterion fixed before the data were obtained. The form of such a criterion has not been settled either: with large samples the requirement “not worse on any metric” rejects practically insignificant differences, and there is no agreed alternative for ABR. Rules tuned in a simulator do not always transfer to a real player, especially at the start of a session.

**Aim and tasks.** The aim of the work is to develop an adaptive bitrate controller for the dash.js player and to test its advantage over four widely used algorithms under a pre-specified protocol on unused data in a simulator and in a real browser.

Tasks: 1) to build a controller based on a quantile throughput forecast and predictive control over risk-weighted scenarios with a model of the player; 2) to create a test bench in which the same network windows are played in the simulator and in the browser by all algorithms; 3) to fix the hypotheses, margins, decision rule and failure handling before the data are obtained; 4) to perform a one-time test and report the results in full, together with the losses.

**Scientific novelty.** Predictive control over quantile scenarios **has been improved**. Known components (a calibrated quantile forecast, risk-weighted planning, a model of the dash.js 4.7.4 player with the fast-switch mode chosen at every decision) are combined in the FC-ABR controller, which replaces the dash.js rule, and are supplemented with a ramp-up rule for the start of a session that takes its decision from the second (“warm”) download.

**To the author's knowledge, for the first time** in the ABR problem a protocol has been applied that was fixed in advance in a git repository with a hash manifest, with a one-time unsealing of unused data and a single criterion tested both in the simulator and in the browser. Unlike the randomized Puffer experiment [6], this is emulation and not a deployment with real viewers.

The scheme “superiority on primary metrics plus non-inferiority on guardrail metrics”, common in online experiments [25], **has been further developed**: it is transferred to the evaluation of ABR.

**Practical significance.** The controller is connected to dash.js 4.7.4 as a custom ABR rule without changing the player code. Decisions are taken by a separate service which the rule calls with a synchronous request after each segment; in the browser the decision latency was 24 ms in the typical case (median) and at most 74 ms in 99% of decisions (356,844 decisions in 5997 completed FC-ABR sessions). Deployment will require a decision server next to the client or moving the model into the browser; this was not tested. The controller has not been deployed in operating systems.

**Research steps.** The study was carried out in the following steps: the FC-ABR controller was developed (Section 1); the comparison algorithms were selected and described (Section 2); the experimental environment was built (Section 3), and the data and metrics were defined (Sections 4 and 5); the test protocol was fixed before the data were obtained (Section 6); a one-time test was performed and its results are reported (Section 7); the results are discussed together with the limitations (Section 8).

## 1. METHOD: FC-ABR CONTROLLER

The video is divided into segments of duration $\tau = 2$ s; segment $k$ is available at rungs $r \in \{1,\dots,8\}$ with bitrates of 145–6000 kbit/s, known sizes $s_k(r)$, bytes, and quality $v_k(r)$, VMAF points. After segment $k-1$ has been downloaded, the controller selects the rung $r_k$ and the fast-switch mode (fastSwitch) of the player. The structure of the controller is shown in Fig. 1.

![Fig. 1. FC-ABR controller: forecast, three throughput scenarios, planner with the player model and the ramp-up rule](figures_en/fig01_controller_v3.png){width=16cm}

The forecast is produced by a 28–256–256–180 multilayer perceptron. Its input is a vector of 28 features (the speeds of the last eight downloads relative to the session level, their sizes, the round-trip time (RTT), session statistics); its output is 15 quantiles of the logarithm of the mean throughput for 12 horizons from 1 to 48 s. The network is trained by minimizing the quantile loss function

$$L_q(y,\hat y_q) = \max(q\,(y-\hat y_q),\ (q-1)\,(y-\hat y_q)), \qquad (1)$$

where $y$ is the actual logarithm of the mean throughput over the horizon (dimensionless), $\hat y_q$ is the forecast of the quantile of level $q$, $q \in (0, 1)$. The formula is taken from [26]. The quantiles are additionally calibrated by the method of [27] so that the share of observations below $\hat y_q$ equals $q$. Quantile regression was chosen because a point estimate is not enough for the planner: it needs a pessimistic and a median scenario.

The planner works with three throughput scenarios $C^{(j)}(t)$, kbit/s, built from the quantiles $q_j \in \{0.05,\ 0.20,\ 0.50\}$. For each admissible $r_k$ and each scenario, the model of the dash.js 4.7.4 player (target buffer 12 s, and 30 s at the top rung; replacement of already downloaded segments; 0.36 s per rung change) reproduces the download and the playback; the plan is then continued greedily for 6 segments with a change of at most 2 rungs per step. The value of the plan on scenario $j$ equals

$$J^{(j)}(r_k) = \sum_{i \in \mathcal{P}} v_i - \mu\,T^{(j)}_{\mathrm{stall}} - \kappa \sum_{i}|\Delta_i| - \beta\,W + \gamma\,b_{\mathrm{end}}, \qquad (2)$$

where $\mathcal{P}$ is the set of segments played within the horizon; $v_i$ is the VMAF of the played copy of segment $i$, points; $T^{(j)}_{\mathrm{stall}}$ is the total stall and start-up time on scenario $j$, s; $\mu = 40$ VMAF points per second; $\Delta_i$ is the change of SSIM between adjacent segments, dB; $\kappa = 9.7$ points per dB; $W$ is the volume of downloaded data, bytes, with price $\beta$; $b_{\mathrm{end}}$ is the buffer at the end of the horizon, s, with value $\gamma$. The selected rung is

$$r_k^{*} = \arg\max_{r_k} \sum_{j=1}^{3} w_j\, J^{(j)}(r_k), \qquad w = (0.5,\ 0.3,\ 0.2). \qquad (3)$$

Formulas (2)–(3) modify the objective function of predictive control [12]. The bitrate is replaced with VMAF, as in [14]. Instead of the expectation over the distribution, which Fugu [6] uses, a weighted mean over three quantile scenarios is taken, and the pessimistic scenario has a weight of 0.5, larger than its probability. This is risk weighting and not a constraint on the stall probability. The numerical parameters were chosen on the development data.

The ramp-up rule is checked once, at the decision for $k = 2$:

$$g_1 > 1.5\,R_{\max} \quad \text{or} \quad (\hat C > 3\,R_{\max}\ \text{and}\ g_1 \ge 6000), \qquad (4)$$

where $g_1$ is the measured download speed of segment 1, kbit/s; $R_{\max} = 5902$ kbit/s is the actual mean bitrate of the top rung (nominally 6000 kbit/s); $\hat C$ is the throughput forecast after two downloads, kbit/s. If the condition holds, then for $2 \le k \le 8$, while the player remains at the starting rung, the weights in (3) are changed to $(0.2,\ 0.3,\ 0.5)$ and the penalty of the first switch equals zero. Condition (4) is the author's own; the thresholds and the value $k = 2$ were chosen on the development data among several variants and were not tuned on the test data. The variant with the check at the first download fired often in the simulator but in the browser only in 1 of 40 development windows: the speed of the first download is underestimated, which agrees with known observations on TCP slow start [10, 28]. When the check was moved to the second (“warm”) download, the firing rate evened out (12 of 40 in both environments).

```
Algorithm 1. FC-ABR decision for segment k
 1: x ← features(download history, RTT, session statistics)
 2: Q ← calibrated_quantile_forecast(x)
 3: C[1..3] ← scenarios(Q; P05, P20, P50)
 4: w ← (0.5, 0.3, 0.2)
 5: if k = 2 and (4) holds: ramp_up ← yes
 6: if ramp_up and 2 ≤ k ≤ 8 and the rung is the starting one: w ← (0.2, 0.3, 0.5); first-switch penalty ← 0
 7: for each admissible r and fastSwitch mode:
 8:     for j = 1..3: J[j] ← dash.js_model(r, C[j]) with greedy continuation for 6 segments
 9:     V[r] ← Σ w[j]·J[j]
10: return arg max V
```

One decision takes $O(R \cdot S \cdot H \cdot D)$ model runs, where $R = 8$ rungs, $S = 3$ scenarios, $H = 7$ segments of the horizon (the current one and the 6 following), $D \le 5$ continuation variants per step.

## 2. COMPARISON ALGORITHMS

FC-ABR was compared with four algorithms of two classes (Table 1). The two classical algorithms, the built-in rules of dash.js 4.7.4 with default settings, take decisions from current measurements (the throughput or the buffer level) and do not plan ahead. The two intelligent algorithms, like FC-ABR, plan their decisions several segments ahead with a model of the player; they were taken from the released code of the Puffer platform [6] with default parameters (the versions are given in Table 2).

**ThroughputRule** [9] is a classical algorithm based on a throughput estimate. After each segment the rule averages the speeds of several recent downloads, reduces this estimate by a safety factor and, with a correction for the request latency, selects the highest rung whose bitrate does not exceed the result. The rule takes into account neither the buffer level nor future changes of the channel.

**BOLA** [11] is a classical buffer-based algorithm. The rung selection is formulated as Lyapunov optimization: for each rung, the difference between the weighted utility of the rung (the logarithm of the relative bitrate) and the current buffer level is divided by the segment size, and the rung with the largest value is selected; the fuller the buffer, the higher the selected rung. BOLA does not use a channel forecast; only at the start of a session, while the buffer has not yet filled, does the dash.js implementation select the rung from a throughput estimate.

**RobustMPC** [12] is an intelligent model predictive control algorithm with a conservative channel estimate. After each segment the algorithm estimates the transmission time of one byte as the mean over the last five segments (which corresponds to the harmonic mean of the throughput) and increases this estimate by a factor of $(1 + e)$, where $e$ is the largest relative forecast error on the same segments. With this pessimistic estimate, for rung sequences over a horizon of up to 10 segments, dynamic programming over a discretized buffer level simulates the player and computes the value of the plan: the sum of the SSIM of the played segments, dB, minus the absolute change of SSIM between adjacent segments (coefficient 1), minus 20 for each second of stall. The first step of the best plan is executed; the channel uncertainty is represented by a single number, the margin for the largest recent error.

**Fugu** [6] is an intelligent algorithm that combines a neural network with model predictive control: the planner is of the same type, but instead of a point estimate of the channel it uses a trained neural network, the transmission time predictor (TTP). For each step of the horizon (up to 5 segments) a separate fully connected 62–64–64–21 network with ReLU activation takes as input the sizes and transmission times of the last 8 segments (in the bench, the segment download time; see Section 8), TCP statistics (congestion window, number of unacknowledged packets, minimum and smoothed RTT, delivery rate) and the size of the candidate segment, and outputs the probabilities of 21 transmission-time intervals (step 0.5 s). The network was trained with supervision (cross-entropy loss) on Puffer sessions. The planner maximizes the expectation of the same value (SSIM, change of SSIM, stalls with coefficients 1 and 20) over this distribution. The released model bbr-20220115-1 was used without retraining.

Thus the classical algorithms do not model the channel uncertainty explicitly: ThroughputRule leaves a margin to the estimate, and BOLA relies on the buffer. Among the intelligent ones, RobustMPC accounts for the uncertainty with a pessimistic estimate, Fugu with a full learned distribution, and FC-ABR with three weighted quantile scenarios.

Table: Table 1. Algorithms that took part in the test: two classical, two intelligent and the proposed one

| Algorithm | Class | Input data | Optimization objective | Channel forecast | Handling of uncertainty | Where it runs |
|---|---|---|---|---|---|---|
| ThroughputRule (dash.js 4.7.4, default settings) | classical, throughput-based | speed of recent downloads | highest bitrate within the estimate | smoothed estimate | margin to the estimate | in the player |
| BOLA (dash.js 4.7.4, default settings) | classical, buffer-based | buffer level | Lyapunov utility | none | implicit, through the buffer | in the player |
| Puffer RobustMPC (SSIM objective) | intelligent, model predictive control (MPC) | speed, buffer | SSIM, stalls, smoothness | harmonic mean with a correction | pessimistic estimate | decision service |
| Puffer Fugu (released TTP model) | intelligent, neural network + MPC | speed, sizes, TCP state | SSIM, stalls, smoothness | distribution of the transmission time | expectation over the distribution | decision service |
| FC-ABR | proposed, quantile forecast + MPC | speed, sizes, RTT, buffer | VMAF, stalls, smoothness, data volume | 15 quantiles, 12 horizons | weighted scenarios P05/P20/P50 | decision service |

## 3. EXPERIMENTAL ENVIRONMENT

The test bench consists of two environments in which the same windows are played (Fig. 2). In the browser environment Chrome for Testing (a Chromium build) with dash.js downloads segments from a local HTTP server through the mahimahi network emulator [29]. The ABR rule either works inside the player (ThroughputRule, BOLA) or calls the decision service (FC-ABR, RobustMPC, Fugu). The trace-driven simulator contains a model of the player and of the transport layer and runs the same algorithms without a browser.

![Fig. 2. Test bench: Puffer trace, network emulator, browser with dash.js, ABR rule, decision service; the trace-driven simulator plays the same windows](figures_en/fig02_bench_v3.png){width=16cm}

The page of the bench player during a session is shown in Fig. 3. The buffer settings are the same for all five algorithms, and the order of the algorithms within a window is random and set by a hash of the window number. Each session is started in a new browser profile without a cache after 20 s of channel warm-up. The processor load was recorded and did not differ between the algorithms. The parameters needed for reproduction are summarized in Table 2.

![Fig. 3. Page of the bench player during a session: dash.js 4.7.4 plays the test video title in Chrome for Testing 141 through mahimahi; on the right, values from the dash.js programming interface (the panel was added for the screenshot); a control session on a constant 3 Mbit/s link, ThroughputRule, not from the test data](figures_en/fig03_screenshot_v3.png){width=10.5cm}

Table: Table 2. Environment, versions and design of the test (data for reproduction)

| Parameter | Value |
|---|---|
| Computing nodes | Linux x86_64 cloud containers, 4 parallel sessions per container; mean processor load 26–27% for each algorithm; the distribution, the kernel and the exact Python version were not recorded in the run logs; [ПОТРІБНІ ДАНІ: модель процесора, кількість ядер і обсяг пам'яті вузлів] |
| Network | mahimahi emulator, commit f1346c3 (github.com/ravinet/mahimahi): per-second throughput of the trace; constant delay (half of the median RTT of the window); drop-tail queue of 0.5 s; no random losses and no background traffic; TCP congestion control: BBR |
| Browser | Chrome for Testing 141.0.7390.37 linux64 (archive verified by sha256), headless mode, separate process with a new profile |
| Player | dash.js 4.7.4 (npm, unmodified, verified by sha256); buffer 12 s (30 s at the top rung) |
| Server | local HTTP/1.1 without TLS and CDN |
| Video title | Tears of Steel, H.264 (High profile), 24 frames/s, no audio; 8 rungs of 145, 365, 730, 1100, 2000, 3000, 4500, 6000 kbit/s (nominal), from 416×174 to 1920×800; 2 s segments; session of 100 s from the first segment; encoder ffmpeg N-128352-gec887b13a8; VMAF model vmaf_v0.6.1 |
| Comparators | ThroughputRule and BOLA from dash.js 4.7.4; RobustMPC and Fugu: released Puffer code, commit 7694567 (github.com/StanfordSNR/puffer), Fugu model bbr-20220115-1 |
| Controller and analysis | Python 3; PyTorch 2.14.1 (CPU), NumPy 2.5.3, SciPy 1.18.1, pandas 3.0.5; ITU-T P.1203: reference implementation itu-p1203 1.11.0; decision service with a synchronous request; Node.js was not used |
| Simulator | trace-driven simulator of the bench kit (model of the dash.js player and of TCP); its code is fixed in the freeze manifest together with the controller |
| Data | Puffer traces [6]; windows of 240 s with per-second throughput and RTT; first week (days 1–7) of the months: 2025 – February, April, May, June, July, September, October; 2026 – February, June, September |
| Volume | 6000 windows (3000 slow + 3000 normal; 10 months × (300 + 300)), 5139 recordings; 5 algorithms per window: 30,000 sessions in the browser and the same windows in the simulator |
| Statistics | paired differences per window; bootstrap with clustering by recordings, B = 10,000, random number generator seed 19050 |
| Failures | failure of an FC-ABR session: the worst value in the window; failure of a comparator: the best value |

## 4. DATA

The Puffer traces [6] were cut into windows of 240 s and ordered by the sha256 hash, so the selection of windows does not depend on their content. Each window was assigned to the “slow” or the “normal” stratum by a rule fixed earlier. The forecaster was trained on traces from July 2021 to January 2022, and the controller was developed on 4000 windows of 2022–2024, which had been the test data of the preliminary experiment. The test pool included the months from January 2025 to October 2026; not a single row of them was read before the draw. The draw was performed once (random number generator seed 19): 10 months, with 300 slow and 300 normal windows in each. The recordings of the draw do not overlap with the recordings of the development data. To increase the power of the tests concerning stalls, slow networks are over-represented (50% against 4.0% in the natural mix), so the results were also recomputed for the natural mix.

## 5. METRICS

The primary quality-of-experience metric is the linear Yin model [12] in its bitrate form:

$$\mathrm{QoE} = \frac{1}{N}\left(\sum_{k=1}^{N} R_k - \lambda \sum_{k=1}^{N-1} | R_{k+1} - R_k| - \mu_r\,T_{\mathrm{reb}} - \mu_s\,T_{\mathrm{start}}\right), \qquad (5)$$

where $N$ is the number of played segments; $R_k$ is the bitrate of the played segment $k$, kbit/s; $T_{\mathrm{reb}}$ is the total stall duration, s; $T_{\mathrm{start}}$ is the start-up time, s; $\lambda = 1$; $\mu_r = \mu_s = 3000$ kbit/s per second. The formula is taken from [12] with the parameters of the “balanced” set; the normalization is changed (by $N$) and weighting of quality by the playback time of the segment copy is added. The bitrate reflects picture quality only indirectly, so VMAF and P.1203 are reported alongside.

The share of stall time (rebuffering ratio) is

$$\rho = \frac{T_{\mathrm{reb}}}{T_{\mathrm{reb}} + T_{\mathrm{media}}}, \qquad (6)$$

where $T_{\mathrm{media}}$ is the duration of the played video, s. The number of stalls and their total duration are reported separately: the same share may consist of one long stall or of several short ones [3].

Picture quality is assessed with the VMAF metric [30] (model vmaf_v0.6.1), computed for each segment and rung. The session-level indicators are the mean and the 5th percentile over the played segments:

$$\overline{V} = \frac{1}{N}\sum_{k=1}^{N} v_k, \qquad V_{p5} = \mathrm{quantile}_{0.05}\{v_1,\dots,v_N\}. \qquad (7)$$

The VMAF table of the test video is also used by the controller itself, so SSIM and the ITU-T P.1203 score [31, 32] (mode 0, output O.46), which combines quality, stalls and switches into one score on a 1–5 scale, are given as a control. In addition, the start-up time (from the playback request to the first frame, s), the number of switches, the delivered bitrate and the data volume are reported. The distributions of the start-up time and of the stall duration are heavy-tailed, so for them the worst 10% and the worst 1% of sessions are considered alongside the mean. Subjective viewer ratings were not collected.

For a metric $m$ and a comparator $c$, the advantage on window $i$ equals $d_i = \pm\,(m_i^{\mathrm{FC}} - m_i^{c})$ with the sign “better for FC-ABR”, and the estimate of the advantage is $\bar d$. The uncertainty is estimated by the bootstrap [22] with clustering by recordings [23] (the windows of one recording are sampled together), $B = 10\,000$:

$$h = \frac{\bar d}{\mathrm{sd}_B(\bar d^{*})}, \qquad (8)$$

where $h$ is the reliability margin (a dimensionless quantity: how many times the advantage is larger than its error) and $\mathrm{sd}_B(\bar d^{*})$ is the standard deviation of the bootstrap estimates of the mean. The paired design is possible because all algorithms play the same window. The bootstrap was chosen because of the asymmetric distributions of the metrics with a large share of zeros, and clustering because the 6000 windows come from 5139 recordings. The ten one-sided superiority tests are adjusted with the Holm correction [21]. Non-inferiority [24] is checked with the lower one-sided 95% bound:

$$L_{0.95}(\bar d) > -\delta, \qquad (9)$$

where $\delta$ is the margin (0.25 s for start-up, 0.05 stalls per session, 1.0 point for $V_{p5}$); the Holm correction is also applied to the 12 checks. The metrics are summarized in Table 3.

Table: Table 3. Metrics: definitions, sources of use and reason for the choice

| Metric | Formula | Unit | Sources | Reason for the choice |
|---|---|---|---|---|
| QoE by Yin | (5) | units (kbit/s per segment) | [12, 13] | common metric for comparing ABR algorithms |
| Share of stall time | (6) | share | [4–6] | the strongest link with the viewing time |
| Number and duration of stalls | count | stalls, s | [3, 31] | distinguishes rare long stalls from frequent short ones |
| VMAF, mean and 5th percentile | (7) | points 0–100 | [14, 30] | picture quality and its worst moments |
| ITU-T P.1203 (O.46) | standard | points 1–5 | [31, 32] | standardized integral score independent of the controller |
| Start-up time: mean, worst 10% and 1% of sessions | measurement | s | [3, 5] | start delay and rare long delays |
| Number of switches | count | switches | [3, 12] | smoothness |
| Reliability margin $h$, Holm correction, non-inferiority | (8), (9) | – | [21–24] | paired design, asymmetric distributions, multiple comparisons |

## 6. TEST PROTOCOL

The protocol was fixed in the repository before the draw, after an independent review: the freeze of 8 November 2026 covered a manifest of 238 files, and the draw took place later on the same day. There are 10 primary hypotheses, all of them superiority tests (Table 4): QoE against the four algorithms, the share of stall time against ThroughputRule, RobustMPC and Fugu, and mean VMAF against ThroughputRule, BOLA and RobustMPC. The protocol does not include the share of stall time against BOLA and VMAF against Fugu among the primary ones; these two comparisons are reported only descriptively. The protocol forbids claiming an advantage in start-up over any algorithm and in the number of stalls over BOLA. The criterion is considered met if all 10 hypotheses are rejected with a reliability margin of at least 2.81 in the browser and at least 4 in the simulator and all 12 checks (9) are met.

The non-inferiority margins have the following history. In the preliminary experiment the previous version of the controller won on all 10 primary hypotheses but did not satisfy the stricter rule “no algorithm is significantly better on any of 80 metrics”: its start-up was slower by 0.04–0.07 s. This rule was then replaced with 12 non-inferiority checks. The margins were set when the results of the preliminary experiment were already known, and the previous version satisfies them. The criterion was fixed before the draw of the data of the confirmatory experiment.

The session logs were stored without metrics. After the run a completeness check was performed; its tool also computed the session metrics into a temporary file, but before the permission to unseal only the counters were read and printed. 119 windows (2.0%; 595 sessions), for which the row had been written but the log was lost at the boundary of a two-hour job, were fully replayed under the fixed rule; no earlier result existed for them. 35 sessions ended with a timeout (FC-ABR 3, RobustMPC 2, Fugu 30); under the rule they were filled with the worst value in the window for FC-ABR and with the best one for the comparators. After the freeze four tool defects unrelated to the algorithms, the data and the statistics were fixed; three unsealing attempts were interrupted before any computation. The criterion was evaluated once.

## 7. RESULTS

In the browser FC-ABR won on all 10 primary hypotheses (Table 4). The smallest reliability margin, 8.24 against a threshold of 2.81, belongs to the share of stall time against ThroughputRule; for the others it ranges from 35.5 to 75.3. In the simulator the smallest reliability margin is 11.42 against a threshold of 4. In both environments all 12 non-inferiority checks were also met (given below), that is, the criterion was met in full. The achieved power for the weakest hypothesis at the effects named in advance (the advantage of the previous version of the controller in the preliminary experiment and half of it) is 1.00 and 0.85.

Table: Table 4. Primary hypotheses (6000 windows, 5139 recordings; the advantage is in the direction “better for FC-ABR”; $h$ is the reliability margin by formula (8); the natural mix is a descriptive recomputation)

| No. | Comparator | Metric | FC-ABR | Comparator | Advantage [95% CI] | $h$, browser | $h$, simulator | Advantage at the natural mix [95% CI] |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P1 | ThroughputRule | QoE | 3959.3 | 3681.6 | +277.6 [262.3, 293.0] | 35.53 | 36.44 | +35.8 [26.4, 45.6] |
| P2 | ThroughputRule | share of stall time | 0.00450 | 0.00648 | +0.00198 [0.00151, 0.00245] | 8.24 | 11.42 | +0.00034 [0.00026, 0.00044] |
| P3 | ThroughputRule | VMAF, mean | 92.89 | 90.07 | +2.82 [2.68, 2.96] | 39.52 | 38.74 | +0.31 [0.27, 0.35] |
| P4 | BOLA | QoE | 3959.3 | 3614.8 | +344.4 [327.0, 362.3] | 38.67 | 39.29 | +57.3 [46.1, 69.1] |
| P5 | BOLA | VMAF, mean | 92.89 | 88.87 | +4.03 [3.84, 4.21] | 43.16 | 48.79 | +0.51 [0.45, 0.58] |
| P6 | RobustMPC | QoE | 3959.3 | 3382.5 | +576.8 [562.1, 592.1] | 75.33 | 69.68 | +309.2 [298.4, 320.4] |
| P7 | RobustMPC | share of stall time | 0.00450 | 0.02253 | +0.01804 [0.01707, 0.01902] | 36.34 | 36.02 | +0.00191 [0.00173, 0.00212] |
| P8 | RobustMPC | VMAF, mean | 92.89 | 90.29 | +2.60 [2.48, 2.74] | 39.28 | 41.45 | +0.50 [0.46, 0.55] |
| P9 | Fugu | QoE | 3959.3 | 3526.2 | +433.1 [415.8, 450.5] | 49.19 | 14.87 | +167.5 [160.9, 174.1] |
| P10 | Fugu | share of stall time | 0.00450 | 0.03763 | +0.03313 [0.03172, 0.03458] | 45.80 | 42.04 | +0.00348 [0.00319, 0.00380] |

The same advantages in percent are shown in Fig. 4. The QoE of FC-ABR is higher by 7.5% (against ThroughputRule), 9.5% (BOLA), 17.1% (RobustMPC) and 12.3% (Fugu); mean VMAF is higher by 2.82, 4.03 and 2.60 points, and against Fugu by 0.64 points (a descriptive comparison, reliability margin 22.99). No interval of the primary hypotheses contains zero. The sign of the advantage on all primary hypotheses is preserved in both strata and in each of the 10 months of the draw.

![Fig. 4. Advantage of FC-ABR over each algorithm on the three primary metrics, % (browser, 6000 windows); the whiskers are 95% confidence intervals; the light hatched bars are the two descriptive comparisons](figures_en/fig04_advantage_v3.png){width=16cm}

The advantage is concentrated where it is needed most, in slow networks (Fig. 5). On the 3000 slow windows FC-ABR has a QoE of 2268 units against 1728 for ThroughputRule, 1612 for BOLA, 1401 for RobustMPC and 1547 for Fugu, that is, 31–62% higher, and 1.02 stalls per session against 1.22–6.85. The averaged course of a session in slow networks is shown in Fig. 6. After the first 20 s FC-ABR holds 2.8 Mbit/s on average against 2.2–2.4 for BOLA, RobustMPC and ThroughputRule, and its stalls accumulate most slowly: 0.9 per 100 s against 1.1 for BOLA, 1.4 for ThroughputRule, 3.2 for RobustMPC and 6.0 for Fugu. Fugu holds a close bitrate (2.9 Mbit/s), but at the cost of stalls. In normal networks the median throughput exceeds the bitrate of the top rung many times over, and all algorithms operate near the quality ceiling: the QoE of FC-ABR is 5650 units against 5636 for ThroughputRule and 5618 for BOLA, and stalls are rare for all of them (0.004 per session for FC-ABR, 0.03–0.14 for the others).

![Fig. 5. The five algorithms in slow and in normal networks (browser, 3000 windows each); the whiskers are 95% confidence intervals](figures_en/fig05_strata_v3.png){width=16cm}

![Fig. 6. Averaged course of a session in slow networks (browser, 3000 windows): mean video bitrate and accumulated number of stalls; the numbers in the legend are the mean bitrate after the 20th second, Mbit/s, and the number of stalls per 100 s](figures_en/fig06_timeline_v3.png){width=16cm}

The share of sessions with stalls is shown in Fig. 7. At least one stall occurs in 13.7% of FC-ABR sessions against 29.3% for ThroughputRule and BOLA, 44.2% for RobustMPC and 46.3% for Fugu; a total stall duration of more than 2 s occurs in 5.0% of sessions against 9.3, 6.5, 34 and 43%. The stalls themselves are 36% fewer than with ThroughputRule, 71% fewer than with RobustMPC and 85% fewer than with Fugu, and in the worst 10% of sessions the stalls of FC-ABR are the shortest (from 0.43 s against 1.26–12.10 s for the others). Very long stalls (more than 10 s in total per session) occur with FC-ABR as rarely as with the dash.js rules (1.1% against 1.0 and 0.7%). The share of sessions with a slow start-up is almost the same for all algorithms (over 2 s: 15–19%; over 5 s: 1.4–1.8%).

![Fig. 7. Share of sessions with stalls and with a slow start-up for the five algorithms (browser, completed sessions); the whiskers are 95% confidence intervals](figures_en/fig07_shares_v3.png){width=16cm}

FC-ABR makes 4.15 switches per session against 9.29–13.65, that is, 55–70% fewer. Repeated downloads of already downloaded segments number 1.12 per session for FC-ABR against 8.76 for ThroughputRule, 11.22 for BOLA, 13.75 for RobustMPC and 6.64 for Fugu; stalls that coincided in time with such a download account for 4–18% of the stall duration (a coincidence in time and not a proven cause). Formula (5) has four terms, so the QoE advantage is decomposed into the contributions of a higher bitrate, a smaller switching penalty, a smaller stall penalty and the start-up penalty (Table 5; a descriptive decomposition on the windows where the sessions of all five algorithms were completed, approximate because of the constant number of segments per session). Against ThroughputRule and BOLA the advantage comes from a higher bitrate (41 and 58%) and a smaller number of switches (55 and 42%). Against RobustMPC about one fifth is due to stalls. Against Fugu the bitrate is slightly lower, and the whole advantage comes from switches and stalls in roughly equal parts. Thus FC-ABR gives a more stable picture at a higher bitrate than ThroughputRule, BOLA and RobustMPC and at a somewhat lower one (by 0.5%) than Fugu. This conclusion partly depends on the metric: it penalizes switches, and FC-ABR is tuned with such a penalty taken into account. However, mean VMAF, which does not include switches, is higher for FC-ABR against all four algorithms.

Table: Table 5. Decomposition of the QoE advantage of FC-ABR into the terms of formula (5), units (browser; “+” is in favour of FC-ABR; the positive “Start-up” term against RobustMPC and Fugu is an artefact of the bench)

| Networks | Comparator | QoE advantage | Higher bitrate | Fewer switches | Fewer stalls | Start-up |
| --- | --- | --- | --- | --- | --- | --- |
| all | ThroughputRule | +282 | +115 | +157 | +13 | −3 |
| all | BOLA | +350 | +203 | +146 | +3 | −3 |
| all | RobustMPC | +580 | +234 | +218 | +119 | +8 |
| all | Fugu | +439 | −41 | +235 | +233 | +11 |
| slow | ThroughputRule | +553 | +245 | +286 | +26 | −4 |
| slow | BOLA | +670 | +402 | +266 | +6 | −4 |
| slow | RobustMPC | +877 | +351 | +281 | +237 | +9 |
| slow | Fugu | +736 | −81 | +344 | +462 | +12 |
| normal | ThroughputRule | +15 | −13 | +29 | +1 | −2 |
| normal | BOLA | +32 | +6 | +27 | +1 | −2 |
| normal | RobustMPC | +286 | +119 | +156 | +3 | +8 |
| normal | Fugu | +144 | −1 | +128 | +6 | +11 |

Nine metrics are summarized in Fig. 8: each cell gives the value of the comparator and by how many percent FC-ABR is better or worse. The full set of 23 metrics for both environments is given in the repository materials. By Puffer's own objective function (SSIM) FC-ABR is also better: by 7.2% against RobustMPC and by 9.4% against Fugu.

![Fig. 8. Nine metrics in the browser: the value of each algorithm and the relative difference from FC-ABR; dark cells: FC-ABR is significantly better; hatched cells: significantly worse (by the 95% confidence interval); the light “not worse” cells are the number of stalls against BOLA and the 5th percentile of VMAF against Fugu, for which only non-inferiority was checked (Table 6); the start-up time is given in Tables 6 and 7](figures_en/fig08_heatmap_v3.png){width=16cm}

Among the 12 non-inferiority checks, the smallest slack in the browser belongs to the number of stalls against BOLA (Table 6: lower bound +0.066 against a margin of −0.05; the achieved power at the effect named in advance, +0.042, is 0.94). The positive start-up values against RobustMPC and Fugu in the browser (+0.141 and +0.165 s) are an artefact of the bench and not an advantage: the first decision of these services starts a process and takes about 170 and 205 ms (medians), and in the simulator the difference equals 0.000 s. Because of this artefact the QoE advantage over RobustMPC and Fugu in the browser is slightly overestimated: it accounts for the “Start-up” term in Table 5 (+8 and +11 units out of 580 and 439).

Table: Table 6. Non-inferiority checks (advantage of FC-ABR in the units of the metric; “+” is better; the positive start-up values against RobustMPC and Fugu in the browser are an artefact of the bench, see the text)

| Comparator | Metric | Margin | Browser: advantage | Browser: lower 95% bound | Simulator: advantage | Simulator: lower 95% bound | Natural mix (browser): advantage [95% CI] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ThroughputRule | start-up time, s | 0.25 | −0.068 | −0.090 | −0.026 | −0.035 | −0.034 [−0.038, −0.030] |
| ThroughputRule | number of stalls | 0.05 | +0.285 | +0.235 | +0.335 | +0.294 | +0.055 [0.044, 0.067] |
| ThroughputRule | VMAF, 5th percentile | 1.00 | +5.563 | +5.296 | +5.924 | +5.636 | +0.858 [0.646, 1.085] |
| BOLA | start-up time, s | 0.25 | −0.066 | −0.088 | −0.026 | −0.035 | −0.034 [−0.038, −0.030] |
| BOLA | number of stalls | 0.05 | +0.113 | +0.066 | +0.167 | +0.130 | +0.036 [0.027, 0.046] |
| BOLA | VMAF, 5th percentile | 1.00 | +10.925 | +10.524 | +15.061 | +14.603 | +1.868 [1.586, 2.167] |
| RobustMPC | start-up time, s | 0.25 | +0.141 | +0.138 | +0.000 | +0.000 | +0.141 [0.137, 0.144] |
| RobustMPC | number of stalls | 0.05 | +1.242 | +1.181 | +1.242 | +1.185 | +0.159 [0.141, 0.180] |
| RobustMPC | VMAF, 5th percentile | 1.00 | +6.611 | +6.326 | +5.413 | +5.163 | +2.294 [2.045, 2.543] |
| Fugu | start-up time, s | 0.25 | +0.165 | +0.144 | +0.000 | +0.000 | +0.188 [0.182, 0.194] |
| Fugu | number of stalls | 0.05 | +2.979 | +2.879 | +3.023 | +2.926 | +0.360 [0.322, 0.399] |
| Fugu | VMAF, 5th percentile | 1.00 | +0.900 | +0.755 | −0.429 | −0.565 | −0.346 [−0.426, −0.265] |

The losses can be seen in Table 7, where FC-ABR is set against the best of the comparators on each metric. Against BOLA only “not worse” is shown for the number of stalls, while the share and the duration of stalls do not differ significantly (share: reliability margin 1.99, the 95% interval contains zero). The start-up of FC-ABR is 0.068 s slower than that of ThroughputRule and 0.066 s slower than that of BOLA; the difference is significant but lies within the 0.25 s margin. In the worst 1% of sessions the start-up is 1.18 s longer than with ThroughputRule (significant after the Holm correction) and 1.10 s longer than with BOLA (significant only without the correction), and the stalls are 3.30 s longer than with BOLA (difference −3.30 s [−5.32, −1.13]). The delivered bitrate is 20 kbit/s (0.5%) lower than with Fugu, and the data volume is 0.52 MB (0.8%) larger than with BOLA. For this reason FC-ABR does not satisfy the rule of the preliminary experiment (80 metrics with zero tolerance). In the browser there are 6 violations that are significant after the Holm correction: the mean start-up time against ThroughputRule and BOLA, the data volume against BOLA, the start-up in the worst 10% of sessions against both and in the worst 1% against ThroughputRule. In the simulator there are 2: the mean start-up time against both.

The sample deliberately contains 50% of slow networks. After recomputation for the natural mix (4% slow; the natural-mix columns in Tables 4, 6 and 7) the advantage over ThroughputRule and BOLA is small: 35.8 and 57.3 units in QoE (0.7 and 1.1%; 5514 units against 5479 and 5457), 0.31 and 0.51 points in mean VMAF, and 0.04 stalls per session against 0.10 and 0.08. Over RobustMPC and Fugu the advantage in QoE (309 and 168 units) and in the number of stalls (0.16 and 0.36 per session) remains substantial. The 5th percentile of VMAF against Fugu at the natural mix is worse by 0.35 points [−0.43, −0.27]: this is within the margin of 1.0, but the sign is reversed.

Table: Table 7. FC-ABR against the best of the comparators on each metric (browser)

| Metric | FC-ABR | Best comparator | Difference, 50/50 sample [95% CI] | Difference, natural mix [95% CI] | Status |
| --- | --- | --- | --- | --- | --- |
| QoE (Yin), units | 3959.3 | ThroughputRule: 3681.6 | +277.6 [262.3, 293.0] | +35.8 [26.4, 45.6] | superiority (primary hypothesis) |
| ITU-T P.1203, points | 4.040 | ThroughputRule: 3.752 | +0.288 [0.275, 0.302] | +0.043 [0.038, 0.049] | better (descriptive) |
| VMAF, mean | 92.89 | Fugu: 92.25 | +0.64 [0.59, 0.70] | +0.02 [0.01, 0.04] | better (descriptive) |
| VMAF, 5th percentile | 84.20 | Fugu: 83.30 | +0.90 [0.72, 1.08] | −0.35 [−0.43, −0.27] | not worse (non-inferiority check) |
| Share of stall time | 0.00450 | BOLA: 0.00494 | +0.00044 [−0.00000, 0.00087] | +0.00020 [0.00012, 0.00027] | no significant difference (descriptive) |
| Number of stalls | 0.513 | BOLA: 0.626 | +0.113 [0.056, 0.166] | +0.036 [0.027, 0.046] | not worse (non-inferiority check) |
| Stall duration, s | 0.565 | BOLA: 0.579 | +0.014 [−0.044, 0.069] | +0.018 [0.010, 0.026] | no significant difference (descriptive) |
| Number of switches | 4.15 | ThroughputRule: 9.29 | +5.13 [4.89, 5.38] | +0.93 [0.83, 1.04] | better (descriptive) |
| Start-up time, s | 1.267 | ThroughputRule: 1.199 | −0.068 [−0.095, −0.050] | −0.034 [−0.038, −0.030] | worse (within the 0.25 s margin) |
| Delivered bitrate, kbit/s | 4186 | Fugu: 4205 | −20 [−30, −9] | −11 [−17, −5] | worse (descriptive) |
| Data volume, MB | 66.54 | BOLA: 66.02 | −0.52 [−0.69, −0.34] | +0.59 [0.46, 0.71] | worse (descriptive) |

The sensitivity check did not change the result: the criterion is met with symmetric filling with the worst value (the smallest reliability margin is 8.24), on complete windows only (5969 windows, 9.83), without the replayed windows (5881 windows, 8.27) and with five other bootstrap seeds (8.11–8.28). An independent recomputation from the raw logs with separate code coincided with the fixed result.

## 8. DISCUSSION AND LIMITATIONS

In the browser and in the simulator the sign of the effect coincides in 89 of 92 “metric – algorithm” pairs (23 metrics × 4 comparators). Two of the three discrepancies concern the start-up time against RobustMPC and Fugu, and the third concerns the 5th percentile of VMAF against Fugu (−0.43 in the simulator and +0.90 in the browser). The effect sizes differ: the difference in start-up time against ThroughputRule is −0.026 s in the simulator and −0.068 s in the browser, and the reduction of the number of switches against ThroughputRule is 27 and 55%. The simulator is therefore suitable for selecting variants by the direction of the effect but not for estimating its size.

The firing of the ramp-up rule (4) was not recorded in the logs, so its rate was reproduced by re-running the frozen controller on the recorded calls (the selected rung matched the log in 5995 of 5997 sessions). In the browser the rule fired in 45.7% of sessions (6.9% in slow networks and 84.4% in normal ones), in the simulator in 48.8% (9.8 and 87.8%); on the same windows the outcome coincided in 5520 of 5997 cases. After firing, the rule acts for one decision on average, because it is switched off as soon as the player leaves the starting rung. Thus the firing rate in the two environments is close, unlike the variant with the check at the first download (Section 1).

FC-ABR was compared with the previous version of the controller only descriptively, in the simulator. On the same windows FC-ABR has a QoE higher by 29.1 [27.2, 31.1] (0.7%), VMAF higher by 0.061, 0.20 fewer switches, with no change in the number of stalls and in the start-up time; the largest switching step is larger by 0.22 rungs. The previous version also meets the criterion in this simulator (the smallest reliability margin is 11.00). What has been confirmed, therefore, is the advantage of FC-ABR over the four algorithms, but not over the previous version.

The limitations of the result are as follows.

1. This is trace-driven emulation and not a deployment: the delay is constant within a window, and there are no random losses, background traffic, TLS or CDN; there are no viewers and no subjective ratings.
2. One video title, one ladder with a top rung of 6000 kbit/s, sessions of 100 s from the first segment; the controller uses the VMAF table of this video title.
3. One population of networks (Puffer, USA), one browser and one version of the player; other browsers, mobile devices and other hardware were not tested.
4. ThroughputRule and BOLA are the released rules of dash.js 4.7.4 with default settings; RobustMPC and Fugu are the ported released Puffer code with default parameters on the rung ladder of this bench, and they optimize SSIM and not QoE by the Yin model or VMAF. FC-ABR is tuned on this bench and on these metrics, while the comparators are not. The default dash.js strategy (Dynamic), which switches between ThroughputRule and BOLA, was not compared. In the ported code a decision is taken once per segment, without aborting downloads, with a buffer model of 15 s, and with the segment download time instead of the TCP transmission time at the input of the Fugu model; this model was trained on Puffer data of 2022; all 30 Fugu timeouts fell on slow windows.
5. The player settings are not identical: FC-ABR chooses the fast-switch mode at every decision, the others work with the default one, and the difference in the number of repeated downloads (Section 7) may partly stem from this. A replication with fast switching disabled for all algorithms was not performed.
6. The non-inferiority margins were set after the preliminary experiment (Section 6); FC-ABR was chosen among 13 launched variants on the development data, so the only evidence is the test on new data.
7. The decision service responds synchronously and blocks the player thread for the time of the decision.

## CONCLUSIONS

1. In the confirmatory experiment the FC-ABR controller won against ThroughputRule, BOLA, RobustMPC and Fugu on all 10 primary hypotheses and met all 12 non-inferiority checks; the smallest reliability margin is 8.24 in the browser (threshold 2.81) and 11.42 in the simulator (threshold 4). QoE is higher by 7.5–17.1% and mean VMAF by 0.64–4.03 points (tasks 1 and 4).
2. The largest gain was obtained in slow networks: a QoE of 2268 units against 1401–1728. On the whole sample at least one stall occurs in 13.7% of sessions against 29.3–46.3%, there are 55–70% fewer switches, and repeated segment downloads number 1.12 per session against 6.6–13.8. A decision typically takes 24 ms.
3. The result was obtained against a criterion fixed before the draw of the data, with a single unsealing, and was confirmed by an independent recomputation. The bench played 6000 windows with five algorithms in the browser (30,000 sessions) and in the simulator; the sign of the effects in the two environments coincides in 89 of 92 “metric – algorithm” pairs, while the sizes do not (tasks 2 and 3).
4. The result has limits. Against BOLA the stalls are only “not worse”. Start-up is 0.07 s slower than with the dash.js rules and, in the worst 1% of sessions, 1.18 s longer than with ThroughputRule; no start-up advantage over RobustMPC and Fugu is claimed. At the natural network mix the advantage over the dash.js rules is 0.7–1.1% of QoE. The non-inferiority margins were set after the preliminary experiment, and the advantage over the previous version of the controller has not been confirmed.

Further research should cover a new experiment with external registration of the protocol and a wider set of algorithms, including other learned ones and the dash.js Dynamic strategy; ablations of the ramp-up rule, the scenario weights and fast switching; several video titles and a higher ladder; variable delay and losses; a fix of the bench so that the first decision of the services does not delay start-up; and trials with viewers.

## DECLARATIONS

**Funding.** [ПОТРІБНІ ДАНІ: джерело фінансування англійською або «The research received no external funding»].

**Conflict of interest.** The author declares no conflict of interest.

**Data and code availability.** The protocol, hash manifests, the code of the controller and of the bench, session logs, result files and the analysis and figure scripts: [ПОТРІБНІ ДАНІ: URL публічного архіву і DOI Zenodo]. The Puffer traces are available on the project website [6].

## DECLARATION ON THE USE OF GENERATIVE ARTIFICIAL INTELLIGENCE TOOLS

[ПОТРІБНІ ДАНІ: назва інструменту] was used for translation and language editing; the author revised and checked the result and is responsible for the content.

## REFERENCES

1. Bentaleb A., Taani B., Begen A. C., Timmerer C., Zimmermann R. A Survey on Bitrate Adaptation Schemes for Streaming Media Over HTTP. *IEEE Communications Surveys & Tutorials*. 2019. Vol. 21, no. 1. P. 562–585. DOI: 10.1109/COMST.2018.2862938.
2. Sodagar I. The MPEG-DASH Standard for Multimedia Streaming Over the Internet. *IEEE MultiMedia*. 2011. Vol. 18, no. 4. P. 62–67. DOI: 10.1109/MMUL.2011.71.
3. Seufert M., Egger S., Slanina M., Zinner T., Hoßfeld T., Tran-Gia P. A Survey on Quality of Experience of HTTP Adaptive Streaming. *IEEE Communications Surveys & Tutorials*. 2015. Vol. 17, no. 1. P. 469–492. DOI: 10.1109/COMST.2014.2360940.
4. Dobrian F., Sekar V., Awan A., Stoica I., Joseph D., Ganjam A., Zhan J., Zhang H. Understanding the Impact of Video Quality on User Engagement. *Proc. ACM SIGCOMM 2011*. Toronto, 2011. P. 362–373. DOI: 10.1145/2018436.2018478.
5. Krishnan S. S., Sitaraman R. K. Video Stream Quality Impacts Viewer Behavior: Inferring Causality Using Quasi-Experimental Designs. *Proc. 2012 Internet Measurement Conference (IMC '12)*. Boston, 2012. P. 211–224. DOI: 10.1145/2398776.2398799.
6. Yan F. Y., Ayers H., Zhu C., Fouladi S., Hong J., Zhang K., Levis P., Winstein K. Learning in situ: a randomized experiment in video streaming. *Proc. 17th USENIX Symposium on Networked Systems Design and Implementation (NSDI '20)*. Santa Clara, 2020. P. 495–511. URL: https://www.usenix.org/conference/nsdi20/presentation/yan (date of access: 11.11.2026).
7. Alomar A., Hamadanian P., Nasr-Esfahany A., Agarwal A., Alizadeh M., Shah D. CausalSim: A Causal Framework for Unbiased Trace-Driven Simulation. *Proc. 20th USENIX Symposium on Networked Systems Design and Implementation (NSDI '23)*. Boston, 2023. P. 1115–1147. URL: https://www.usenix.org/conference/nsdi23/presentation/alomar (date of access: 11.11.2026).
8. Dash Industry Forum. dash.js: reference client implementation for the playback of MPEG-DASH via JavaScript. Version 4.7.4. URL: https://github.com/Dash-Industry-Forum/dash.js (date of access: 11.11.2026).
9. Spiteri K., Sitaraman R., Sparacio D. From Theory to Practice: Improving Bitrate Adaptation in the DASH Reference Player. *Proc. 9th ACM Multimedia Systems Conference (MMSys '18)*. Amsterdam, 2018. P. 123–137. DOI: 10.1145/3204949.3204953.
10. Huang T.-Y., Johari R., McKeown N., Trunnell M., Watson M. A Buffer-Based Approach to Rate Adaptation: Evidence from a Large Video Streaming Service. *Proc. ACM SIGCOMM 2014*. Chicago, 2014. P. 187–198. DOI: 10.1145/2619239.2626296.
11. Spiteri K., Urgaonkar R., Sitaraman R. K. BOLA: Near-Optimal Bitrate Adaptation for Online Videos. *Proc. IEEE INFOCOM 2016*. San Francisco, 2016. P. 1–9. DOI: 10.1109/INFOCOM.2016.7524428.
12. Yin X., Jindal A., Sekar V., Sinopoli B. A Control-Theoretic Approach for Dynamic Adaptive Video Streaming over HTTP. *Proc. ACM SIGCOMM 2015*. London, 2015. P. 325–338. DOI: 10.1145/2785956.2787486.
13. Mao H., Netravali R., Alizadeh M. Neural Adaptive Video Streaming with Pensieve. *Proc. ACM SIGCOMM 2017*. Los Angeles, 2017. P. 197–210. DOI: 10.1145/3098822.3098843.
14. Huang T., Zhou C., Zhang R.-X., Wu C., Yao X., Sun L. Comyco: Quality-Aware Adaptive Video Streaming via Imitation Learning. *Proc. 27th ACM Int. Conf. on Multimedia (MM '19)*. Nice, 2019. P. 429–437. DOI: 10.1145/3343031.3351014.
15. Zhong Z., Liu M., Yang L., Wang Y., Xu Y., Hwang J.-N. Video Streaming with Kairos: An MPC-Based ABR with Streaming-Aware Throughput Prediction. *Proc. 35th Workshop on Network and Operating System Support for Digital Audio and Video (NOSSDAV '25)*. Stellenbosch, 2025. 8 p. DOI: 10.1145/3712678.3721886.
16. Медвецький М., Бешлей М., Прислупський А. Метод управління якістю сприйняття послуг для програмно-конфігурованих мереж, основаних на намірах. *Інфокомунікаційні технології та електронна інженерія*. 2021. Т. 1, № 1. С. 76–85. URL: https://ena.lpnu.ua/handle/ntb/57485 (date of access: 11.11.2026).
17. Медвецький М., Бешлей М., Бешлей Г. Поліпшення якості сприйняття відео в безпровідних програмно-конфігурованих мережах з використанням мультипідключення. *Інфокомунікаційні технології та електронна інженерія*. 2023. Т. 3, № 2. С. 1–11. DOI: 10.23939/ictee2023.02.001.
18. Пелех П. Оцінка QoE на основі вимірювання QoS для відео реального часу у безпровідних мережах. *Вісник Хмельницького національного університету. Технічні науки*. 2024. № 3(2) (337). С. 237–245. DOI: 10.31891/2307-5732-2024-337-3-35.
19. Nosek B. A., Ebersole C. R., DeHaven A. C., Mellor D. T. The preregistration revolution. *Proceedings of the National Academy of Sciences*. 2018. Vol. 115, no. 11. P. 2600–2606. DOI: 10.1073/pnas.1708274114.
20. Recht B., Roelofs R., Schmidt L., Shankar V. Do ImageNet Classifiers Generalize to ImageNet? *Proc. 36th Int. Conf. on Machine Learning (ICML 2019)*. Long Beach, 2019. PMLR. Vol. 97. P. 5389–5400. URL: https://proceedings.mlr.press/v97/recht19a.html (date of access: 11.11.2026).
21. Holm S. A Simple Sequentially Rejective Multiple Test Procedure. *Scandinavian Journal of Statistics*. 1979. Vol. 6, no. 2. P. 65–70. URL: https://www.jstor.org/stable/4615733 (date of access: 11.11.2026).
22. Efron B., Tibshirani R. J. An Introduction to the Bootstrap. New York : Chapman & Hall, 1993. 436 p.
23. Cameron A. C., Gelbach J. B., Miller D. L. Bootstrap-Based Improvements for Inference with Clustered Errors. *The Review of Economics and Statistics*. 2008. Vol. 90, no. 3. P. 414–427. DOI: 10.1162/rest.90.3.414.
24. Piaggio G., Elbourne D. R., Pocock S. J., Evans S. J. W., Altman D. G. Reporting of Noninferiority and Equivalence Randomized Trials: Extension of the CONSORT 2010 Statement. *JAMA*. 2012. Vol. 308, no. 24. P. 2594–2604. DOI: 10.1001/jama.2012.87802.
25. Schultzberg M., Ankargren S., Frånberg M. Risk-aware product decisions in A/B tests with multiple metrics. arXiv preprint arXiv:2402.11609. 2024. URL: https://arxiv.org/abs/2402.11609 (date of access: 11.11.2026).
26. Koenker R., Bassett G. Regression Quantiles. *Econometrica*. 1978. Vol. 46, no. 1. P. 33–50. DOI: 10.2307/1913643.
27. Kuleshov V., Fenner N., Ermon S. Accurate Uncertainties for Deep Learning Using Calibrated Regression. *Proc. 35th Int. Conf. on Machine Learning (ICML 2018)*. Stockholm, 2018. PMLR. Vol. 80. P. 2796–2804. URL: https://proceedings.mlr.press/v80/kuleshov18a.html (date of access: 11.11.2026).
28. Huang T.-Y., Handigol N., Heller B., McKeown N., Johari R. Confused, Timid, and Unstable: Picking a Video Streaming Rate is Hard. *Proc. 2012 Internet Measurement Conference (IMC '12)*. Boston, 2012. P. 225–238. DOI: 10.1145/2398776.2398800.
29. Netravali R., Sivaraman A., Das S., Goyal A., Winstein K., Mickens J., Balakrishnan H. Mahimahi: Accurate Record-and-Replay for HTTP. *Proc. 2015 USENIX Annual Technical Conference (USENIX ATC '15)*. Santa Clara, 2015. P. 417–429. URL: https://www.usenix.org/conference/atc15/technical-session/presentation/netravali (date of access: 11.11.2026).
30. Li Z., Aaron A., Katsavounidis I., Moorthy A., Manohara M. Toward A Practical Perceptual Video Quality Metric. *Netflix Technology Blog*. 06.06.2016. URL: https://medium.com/netflix-techblog/toward-a-practical-perceptual-video-quality-metric-653f208b9652 (date of access: 11.11.2026).
31. ITU-T Recommendation P.1203. Parametric bitstream-based quality assessment of progressive download and adaptive audiovisual streaming services over reliable transport. Geneva : International Telecommunication Union, 2017. URL: https://www.itu.int/rec/T-REC-P.1203-201710-I/en (date of access: 11.11.2026).
32. Robitza W., Göring S., Raake A., Lindegren D., Heikkilä G., Gustafsson J., List P., Feiten B., Wüstenhagen U., Garcia M.-N., Yamagishi K., Broom S. HTTP Adaptive Streaming QoE Estimation with ITU-T Rec. P.1203 – Open Databases and Software. *Proc. 9th ACM Multimedia Systems Conference (MMSys '18)*. Amsterdam, 2018. P. 466–471. DOI: 10.1145/3204949.3208124.
