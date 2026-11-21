::: {custom-style="PT UDC"}
УДК 004.738.5:004.85
:::

::: {custom-style="PT Author"}
П. Макогон
:::

::: {custom-style="PT Affil"}
Національний університет «Львівська політехніка», кафедра [ПОТРІБНІ ДАНІ: назва кафедри], м. Львів, Україна\
ORCID: [ПОТРІБНІ ДАНІ: ORCID]; e-mail: [ПОТРІБНІ ДАНІ: e-mail]
:::

::: {custom-style="PT Title"}
КЕРУВАННЯ БІТРЕЙТОМ ВІДЕО НА ЗВАЖЕНИХ ЗА РИЗИКОМ КВАНТИЛЬНИХ СЦЕНАРІЯХ: ПОПЕРЕДНЬО ЗАФІКСОВАНА ПЕРЕВІРКА В БРАУЗЕРІ
:::

::: {custom-style="PT Abstract"}
**Актуальність.** Алгоритми адаптивного керування бітрейтом (ABR) відео зазвичай оцінюють у симуляторах на даних, на яких їх налаштовано, тож їхня перевага в реальному програвачі часто не підтверджена. **Мета і метод.** Для програвача dash.js запропоновано контролер FC-ABR – прогнозне керування на зважених за ризиком квантильних сценаріях (P05, P20 і P50 з вагами 0,5; 0,3; 0,2) каліброваного прогнозу пропускної здатності з моделлю програвача і правилом розгону. За критерієм, зафіксованим до отримання даних, його порівняно з двома класичними (ThroughputRule, BOLA) і двома інтелектуальними (Puffer RobustMPC, Puffer Fugu) алгоритмами з типовими налаштуваннями на 6000 невикористаних вікнах трас Puffer у браузері Chromium (30 000 сеансів) і в симуляторі. **Новизна.** Удосконалено прогнозне керування на квантильних сценаріях; уперше, наскільки відомо автору, у задачі ABR застосовано наперед зафіксований протокол з одноразовим розпечатуванням. **Результати.** FC-ABR виграв за всіма 10 первинними гіпотезами з поправкою Холма (найменший запас надійності 8,24 за порогу 2,81) і виконав усі 12 перевірок неменшовартісності. QoE вища на 7,5–17,1 %, середній VMAF – на 0,64–4,03 бала; хоча б одну зупинку мають 13,7 % сеансів проти 29,3–46,3 %. Проти BOLA за зупинками показано лише «не гірше»; запуск на 0,07 с повільніший, ніж у правил dash.js, а в найгіршому 1 % сеансів на 1,18 с довший, ніж у ThroughputRule; перевага за запуском над RobustMPC і Fugu не стверджується; за природної суміші мереж перевага над правилами dash.js – 0,7–1,1 % QoE; межі неменшовартісності встановлено після попереднього експерименту. **Практичне значення.** Контролер підключається до dash.js без зміни коду програвача, рішення ухвалюється за 24 мс (медіана). Результати отримано в емуляції з одним відеорядом, без глядачів.
:::

::: {custom-style="PT Keywords"}
**Ключові слова:** адаптивна потокова передача відео, керування бітрейтом, DASH, квантильний прогноз, прогнозне керування, якість сприйняття, dash.js.
:::

# Вступ

**Постановка проблеми.** Потокове відео передають переважно за протоколом DASH (Bentaleb et al., 2019; Sodagar, 2011): відео поділено на сегменти по кілька секунд, кожен сегмент закодовано з кількома бітрейтами («щаблями»), і перед кожним сегментом програвач обирає щабель. За змінної пропускної здатності вищий бітрейт покращує зображення, проте збільшує ризик зупинки відтворення, а часті перемикання погіршують якість сприйняття (quality of experience, QoE) (Seufert et al., 2015); зростання частки часу зупинок лише на 1 % помітно скорочує час перегляду (Dobrian et al., 2011; Krishnan and Sitaraman, 2012). Друга проблема – достовірність порівняння: алгоритми ABR здебільшого налаштовують і оцінюють у трасових симуляторах на тих самих даних, на яких ухвалювали проєктні рішення, не фіксуючи гіпотез наперед, а в реальній системі отриманий там виграш може зникати (Yan et al., 2020; Alomar et al., 2023). Потрібен контролер для стандартного програвача dash.js (Dash Industry Forum, n.d.), перевагу якого перевірено за наперед зафіксованим критерієм на даних, не використаних під час розроблення.

**Аналіз останніх досліджень і публікацій.** В оглядах (Bentaleb et al., 2019; Seufert et al., 2015) алгоритми ABR поділено за тим, на що вони спираються: на оцінку пропускної здатності (ThroughputRule програвача dash.js; Spiteri, Sitaraman and Sparacio, 2018), на рівень буфера (BBA, Huang et al., 2014; BOLA, Spiteri, Urgaonkar and Sitaraman, 2016), на прогнозне керування із запасом на похибку прогнозу (MPC і RobustMPC, Yin et al., 2015) або на навчання (Pensieve, Mao, Netravali and Alizadeh, 2017; Comyco, Huang et al., 2019). Найближчі до цієї роботи Fugu (Yan et al., 2020), перевірений у рандомізованому експерименті з глядачами на платформі Puffer, і Kairos (Zhong et al., 2025) поєднують прогнозне керування з імовірнісним прогнозом. Українські публікації за темою стосуються керування якістю сприйняття в програмно-конфігурованих (Медвецький, Бешлей і Прислупський, 2021) і безпровідних мережах (Медвецький, Бешлей і Бешлей, 2023) та оцінювання QoE відео реального часу (Пелех, 2024); алгоритмів ABR для DASH у них не розглянуто. Методологічно робота спирається на попередню реєстрацію (Nosek et al., 2018), перевірку на невикористаних даних (Recht et al., 2019) і неменшовартісність, яку в онлайн-експериментах застосовують до «захисних» показників (Schultzberg, Ankargren and Frånberg, 2024).

**Невирішені частини проблеми.** Авторові не відомі публікації, у яких перевагу алгоритму ABR над кількома алгоритмами водночас за QoE, зупинками і якістю зображення перевірено за критерієм, зафіксованим до отримання даних; не усталилася й форма такого критерію, бо вимога «не гірше за жодним показником» за великих вибірок відкидає практично несуттєві відмінності.

**Мета і завдання дослідження.** Мета роботи – розробити контролер адаптивного керування бітрейтом для програвача dash.js і перевірити його перевагу над чотирма поширеними алгоритмами за попередньо зафіксованим протоколом на невикористаних даних у симуляторі та в реальному браузері. Завдання: 1) побудувати контролер на квантильному прогнозі пропускної здатності та прогнозному керуванні на зважених за ризиком сценаріях із моделлю програвача; 2) створити стенд, у якому ті самі мережеві вікна відтворюються в симуляторі та в браузері всіма алгоритмами; 3) до отримання даних зафіксувати гіпотези, межі, правило рішення та обробку збоїв; 4) виконати одноразову перевірку і подати результати повністю, разом із втратами. Кроки дослідження відповідають розділам: контролер (1), алгоритми порівняння (2), стенд і дані (3), метрики і протокол, зафіксований до отримання даних (4), одноразова перевірка (5), обговорення з обмеженнями (6).

# 1. Контролер FC-ABR

Відео поділено на сегменти тривалістю $\tau = 2$ с; сегмент $k$ доступний на щаблях $r \in \{1,\dots,8\}$ із бітрейтами 145–6000 кбіт/с і якістю $v_k(r)$, бали VMAF. Після завантаження сегмента $k-1$ контролер обирає щабель $r_k$ і режим швидкого перемикання (fastSwitch) програвача.

Прогноз дає багатошаровий перцептрон 28–256–256–180: за 28 ознаками (швидкості восьми останніх завантажень відносно рівня сеансу, їх розміри, час обігу пакета (RTT), статистики сеансу) він видає 15 квантилів логарифма середньої пропускної здатності для 12 горизонтів від 1 до 48 с. Мережу навчено мінімізацією квантильної функції втрат (Koenker and Bassett, 1978), а квантилі відкалібровано за методом (Kuleshov, Fenner and Ermon, 2018).

Планувальник працює з трьома сценаріями пропускної здатності, побудованими за квантилями $q_j \in \{0{,}05;\ 0{,}20;\ 0{,}50\}$. Для кожного допустимого $r_k$ і кожного сценарію модель програвача dash.js 4.7.4 (цільовий буфер 12 с, а на верхньому щаблі 30 с; заміна вже завантажених сегментів; 0,36 с на зміну щабля) відтворює завантаження і показ; далі план жадібно продовжується на 6 сегментів зі зміною не більше ніж на 2 щаблі за крок. Цінність плану на сценарії $j$ дорівнює

$$J^{(j)}(r_k) = \sum_{i \in \mathcal{P}} v_i - \mu\,T^{(j)}_{\text{stall}} - \kappa \sum_{i}|\Delta_i| - \beta\,W + \gamma\,b_{\text{end}}, \qquad (1)$$

де $\mathcal{P}$ – множина сегментів, показаних у межах горизонту; $v_i$ – VMAF показаної копії сегмента $i$; $T^{(j)}_{\text{stall}}$ – сумарний час зупинки і запуску на сценарії $j$, с; $\mu = 40$ балів VMAF за секунду; $\Delta_i$ – зміна SSIM між сусідніми сегментами, дБ; $\kappa = 9{,}7$ бала за дБ; $W$ – обсяг завантажених даних з ціною $\beta$; $b_{\text{end}}$ – буфер наприкінці горизонту, с, з цінністю $\gamma$. Обирається

$$r_k^{\text{*}} = \arg\max_{r_k} \sum_{j=1}^{3} w_j\, J^{(j)}(r_k), \qquad w = (0{,}5;\ 0{,}3;\ 0{,}2). \qquad (2)$$

Формули (1)–(2) модифікують цільову функцію прогнозного керування (Yin et al., 2015): бітрейт замінено на VMAF, як у Huang et al. (2019), а замість сподівання за розподілом, як у Fugu, узято зважене середнє за трьома квантильними сценаріями, де песимістичний сценарій має вагу 0,5, більшу за його ймовірність. Параметри обрано на даних розробки.

Правило розгону перевіряється один раз, на рішенні для $k = 2$:

$$g_1 > 1{,}5\,R_{\max} \quad \text{або} \quad (\hat C > 3\,R_{\max}\ \text{і}\ g_1 \ge 6000), \qquad (3)$$

де $g_1$ – виміряна швидкість завантаження сегмента 1, кбіт/с; $R_{\max} = 5902$ кбіт/с – фактичний середній бітрейт верхнього щабля; $\hat C$ – прогноз пропускної здатності після двох завантажень, кбіт/с. Якщо умова виконується, то для $2 \le k \le 8$, доки програвач залишається на стартовому щаблі, ваги в (2) змінюються на $(0{,}2;\ 0{,}3;\ 0{,}5)$, а штраф першого перемикання дорівнює нулю. Умова (3) авторська; пороги обрано на даних розробки і на даних перевірки не налаштовувалися. Перевірка за першим завантаженням у браузері спрацьовувала лише в 1 із 40 вікон розробки, що узгоджується зі спостереженнями про повільний старт TCP (Huang et al., 2012; Huang et al., 2014), а за другим («теплим») – у 12 із 40 в обох середовищах.

# 2. Алгоритми порівняння

FC-ABR порівнювали з двома класичними і двома інтелектуальними алгоритмами (табл. 1). Класичні – вбудовані правила dash.js 4.7.4 з типовими налаштуваннями – ухвалюють рішення за поточними вимірюваннями і наперед не планують. **ThroughputRule** усереднює швидкості кількох останніх завантажень, зменшує цю оцінку на коефіцієнт запасу і з поправкою на затримку запиту обирає найвищий щабель, бітрейт якого не перевищує результату. **BOLA** формулює вибір щабля як оптимізацію Ляпунова: обирається щабель із найбільшим відношенням різниці між зваженою корисністю щабля (логарифмом відносного бітрейту) і рівнем буфера до розміру сегмента, тож що повніший буфер, то вищий щабель; оцінку пропускної здатності реалізація dash.js використовує лише на старті сеансу.

Інтелектуальні алгоритми взято з випущеного коду Puffer (Yan et al., 2020) з типовими параметрами. Як і FC-ABR, вони планують на кілька сегментів наперед за моделлю програвача, максимізуючи суму SSIM показаних сегментів, дБ, мінус модуль зміни SSIM (коефіцієнт 1) мінус 20 за кожну секунду зупинки. **RobustMPC** оцінює час передавання байта як середнє за п'ятьма останніми сегментами, збільшене в $(1 + e)$ разів, де $e$ – найбільша недавня відносна похибка прогнозу, і за цією песимістичною оцінкою обирає план на горизонті до 10 сегментів. **Fugu** поєднує нейронну мережу з прогнозним керуванням: мережа 62–64–64–21 за історією 8 сегментів (у стенді – час завантаження сегмента), статистиками TCP і розміром кандидата дає розподіл часу передавання на 21 інтервал (крок 0,5 с) для кожного кроку горизонту (до 5 сегментів), а планувальник максимізує математичне сподівання цінності; використано випущену модель bbr-20220115-1 без перенавчання. Як кожен алгоритм ураховує невизначеність каналу, зведено в табл. 1.

Table: Таблиця 1 – Алгоритми, що брали участь у перевірці

| Алгоритм | Клас | Прогноз каналу | Урахування невизначеності | Де виконується |
|---|---|---|---|---|
| ThroughputRule | класичний | згладжена оцінка | запас до оцінки | у програвачі |
| BOLA | класичний (буферний) | немає | неявно, через буфер | у програвачі |
| RobustMPC | інтелектуальний (MPC) | гармонічне середнє з поправкою | песимістична оцінка | сервіс рішень |
| Fugu | інтелектуальний (нейромережа + MPC) | розподіл часу передавання | сподівання за розподілом | сервіс рішень |
| FC-ABR | запропонований (квантилі + MPC) | 15 квантилів, 12 горизонтів | сценарії P05/P20/P50 | сервіс рішень |

# 3. Стенд і дані

**Стенд і дані.** Ті самі вікна відтворюються в браузері і в трасовому симуляторі з моделлю програвача і транспортного рівня (табл. 2). У браузері незмінений dash.js завантажує сегменти з локального сервера через емулятор мережі mahimahi (Netravali et al., 2015); ThroughputRule і BOLA працюють у програвачі, а FC-ABR, RobustMPC і Fugu – у сервісі рішень, до якого правило звертається синхронним запитом. Налаштування буфера однакові для всіх алгоритмів, порядок алгоритмів у межах вікна випадковий; середнє завантаження процесора 26–27 % для кожного алгоритму. Траси Puffer (Yan et al., 2020) нарізано на вікна по 240 с і впорядковано за хешем sha256. Контролер розроблено на 4000 вікнах 2022–2024 рр.; до пулу перевірки ввійшли місяці із січня 2025 р. до жовтня 2026 р., жоден їхній рядок до жеребу не читався. Жереб виконано один раз: 10 місяців, у кожному 300 повільних і 300 нормальних вікон, разом 6000 вікон із 5139 записів (30 000 сеансів у браузері і ті самі вікна в симуляторі). Повільні мережі представлено з надлишком (50 % проти 4,0 % у природній суміші), тому результати перераховано і на природну суміш.

Table: Таблиця 2 – Середовище і версії (дані для відтворення)

| Параметр | Значення |
|---|---|
| Вузли | хмарні контейнери Linux x86_64; дистрибутив, ядро і точну версію Python у журналах прогону не записано; [ПОТРІБНІ ДАНІ: модель процесора, кількість ядер і обсяг пам'яті вузлів] |
| Мережа | mahimahi, коміт f1346c3: посекундна пропускна здатність траси; стала затримка (половина медіанного RTT вікна); черга drop-tail 0,5 с; без втрат і фонового трафіку; TCP BBR |
| Браузер, програвач | Chrome for Testing 141.0.7390.37, headless, новий профіль на сеанс; dash.js 4.7.4 (незмінений), буфер 12 с (30 с на верхньому щаблі); локальний HTTP/1.1-сервер без TLS і CDN |
| Відеоряд | Tears of Steel, H.264, 24 кадри/с; 8 щаблів 145–6000 кбіт/с; сегменти 2 с; сеанс 100 с; VMAF – модель vmaf_v0.6.1 |
| Алгоритми порівняння | ThroughputRule і BOLA з dash.js 4.7.4; RobustMPC і Fugu – випущений код Puffer, коміт 7694567, модель Fugu bbr-20220115-1 |
| Контролер, аналіз | Python 3; PyTorch 2.14.1 (CPU), NumPy 2.5.3, SciPy 1.18.1, pandas 3.0.5; itu-p1203 1.11.0; бутстреп B = 10 000, початкове значення генератора 19050 |

# 4. Метрики і протокол перевірки

**Метрики і статистика.** Первинною метрикою якості сприйняття є лінійна модель Інь (Yin et al., 2015) у бітрейтній формі:

$$\text{QoE} = \frac{1}{N}\left(\sum_{k=1}^{N} R_k - \lambda \sum_{k=1}^{N-1} | R_{k+1} - R_k| - \mu_r\,T_{\text{reb}} - \mu_s\,T_{\text{start}}\right), \qquad (4)$$

де $N$ – кількість показаних сегментів; $R_k$ – бітрейт показаного сегмента $k$, кбіт/с; $T_{\text{reb}}$ – сумарна тривалість зупинок, с; $T_{\text{start}}$ – час запуску, с; $\lambda = 1$; $\mu_r = \mu_s = 3000$ кбіт/с на секунду. Також подано частку часу зупинок $T_{\text{reb}} / (T_{\text{reb}} + T_{\text{media}})$, кількість і тривалість зупинок (Seufert et al., 2015), VMAF (Li et al., 2016) – середнє і 5-й перцентиль за показаними сегментами, а для контролю, оскільки таблицю VMAF використовує і сам контролер, – SSIM і ITU-T P.1203 (ITU-T, 2017; Robitza et al., 2018). Перевага на вікні $i$ дорівнює $d_i = \pm\,(m_i^{\text{FC}} - m_i^{c})$ зі знаком «краще для FC-ABR»; невизначеність оцінено бутстрепом (Efron and Tibshirani, 1993) з кластеризацією за записами (Cameron, Gelbach and Miller, 2008), $B = 10\,000$:

$$h = \frac{\overline{d}}{\text{sd}_B(\overline{d}^{\text{*}})}, \qquad (5)$$

де $h$ – запас надійності (у скільки разів перевага більша за свою похибку). Десять однобічних тестів переваги скориговано поправкою Холма (Holm, 1979). Неменшовартісність (Piaggio et al., 2012) перевірено за умовою $L_{0{,}95}(\overline{d}) > -\delta$, де $L_{0{,}95}$ – нижня однобічна 95-відсоткова межа, $\delta$ – межа (0,25 с для запуску, 0,05 зупинки на сеанс, 1,0 бала для 5-го перцентиля VMAF); для 12 перевірок також застосовано поправку Холма.

**Протокол.** Протокол зафіксовано в репозиторії до жеребу, після незалежного огляду: заморожування 8 листопада 2026 р. охопило маніфест із 238 файлів, а жереб відбувся пізніше того самого дня. Первинних гіпотез 10, усі вони є тестами переваги (табл. 3); частку зупинок проти BOLA і VMAF проти Fugu подано лише описово. Стверджувати перевагу за запуском над будь-яким алгоритмом і за кількістю зупинок над BOLA протокол забороняє. Критерій виконано, якщо всі 10 гіпотез відхилено із запасом надійності не менше 2,81 у браузері і не менше 4 у симуляторі та виконано всі 12 перевірок неменшовартісності. Межі неменшовартісності встановлено, коли результати попереднього експерименту вже були відомі: у ньому попередня версія контролера виграла за всіма 10 первинними гіпотезами, проте не виконала суворішого правила «жоден алгоритм не кращий значуще за жодним із 80 показників» (її запуск був повільніший на 0,04–0,07 с), і це правило замінили 12 перевірками неменшовартісності. 119 вікон (2,0 %), у яких журнал втрачено, повністю відтворено повторно за зафіксованим правилом; 35 сеансів із тайм-аутом (FC-ABR 3, RobustMPC 2, Fugu 30) заповнено найгіршим значенням у вікні для FC-ABR і найкращим для алгоритмів порівняння.

# 5. Результати

У браузері FC-ABR виграв за всіма 10 первинними гіпотезами (табл. 3). Найменший запас надійності, 8,24 за порогу 2,81, має частка зупинок проти ThroughputRule; для решти він становить від 35,5 до 75,3. У симуляторі найменший запас надійності 11,42 за порогу 4. В обох середовищах виконано й усі 12 перевірок неменшовартісності, тобто критерій виконано повністю. Критерій виконується й у перевірках чутливості (найменший запас надійності 8,11–9,83), а незалежний перерахунок із сирих журналів збігся із зафіксованим результатом.

Table: Таблиця 3 – Первинні гіпотези (6000 вікон; перевага «краще для FC-ABR»; $h$ – запас надійності (5); природна суміш – описово)

| № | Порівняння | Показник | Перевага [95 % ДІ] | $h$, браузер | $h$, симулятор | Перевага за природної суміші [95 % ДІ] |
| --- | --- | --- | --- | --- | --- | --- |
| P1 | ThroughputRule | QoE | +277,6 [262,3; 293,0] | 35,53 | 36,44 | +35,8 [26,4; 45,6] |
| P2 | ThroughputRule | частка зупинок | +0,00198 [0,00151; 0,00245] | 8,24 | 11,42 | +0,00034 [0,00026; 0,00044] |
| P3 | ThroughputRule | VMAF, середнє | +2,82 [2,68; 2,96] | 39,52 | 38,74 | +0,31 [0,27; 0,35] |
| P4 | BOLA | QoE | +344,4 [327,0; 362,3] | 38,67 | 39,29 | +57,3 [46,1; 69,1] |
| P5 | BOLA | VMAF, середнє | +4,03 [3,84; 4,21] | 43,16 | 48,79 | +0,51 [0,45; 0,58] |
| P6 | RobustMPC | QoE | +576,8 [562,1; 592,1] | 75,33 | 69,68 | +309,2 [298,4; 320,4] |
| P7 | RobustMPC | частка зупинок | +0,01804 [0,01707; 0,01902] | 36,34 | 36,02 | +0,00191 [0,00173; 0,00212] |
| P8 | RobustMPC | VMAF, середнє | +2,60 [2,48; 2,74] | 39,28 | 41,45 | +0,50 [0,46; 0,55] |
| P9 | Fugu | QoE | +433,1 [415,8; 450,5] | 49,19 | 14,87 | +167,5 [160,9; 174,1] |
| P10 | Fugu | частка зупинок | +0,03313 [0,03172; 0,03458] | 45,80 | 42,04 | +0,00348 [0,00319; 0,00380] |

QoE у FC-ABR вища на 7,5 % (проти ThroughputRule), 9,5 % (BOLA), 17,1 % (RobustMPC) і 12,3 % (Fugu); середній VMAF – на 2,82; 4,03; 2,60 бала, а проти Fugu на 0,64 бала (описове порівняння, запас надійності 22,99) (рис. 1). Знак переваги за всіма первинними гіпотезами зберігається в обох стратах і в кожному з 10 місяців жеребу. За власною цільовою функцією Puffer (SSIM) FC-ABR також кращий: на 7,2 % проти RobustMPC і на 9,4 % проти Fugu.

![Рис. 1. Перевага FC-ABR над кожним алгоритмом за трьома первинними показниками, % (браузер, 6000 вікон); відрізки – 95 % довірчі інтервали; світлі заштриховані стовпчики – два описові порівняння](journals/pt/fig_advantage_pt.png){width=16cm}

Перевага зосереджена там, де вона найпотрібніша, – у повільних мережах. На 3000 повільних вікнах FC-ABR має QoE 2268 од. проти 1728 у ThroughputRule, 1612 у BOLA, 1401 у RobustMPC і 1547 у Fugu, тобто на 31–62 % вищу, і 1,02 зупинки на сеанс проти 1,22–6,85. У нормальних мережах усі алгоритми працюють біля стелі якості: QoE FC-ABR 5650 од. проти 5636 у ThroughputRule і 5618 у BOLA.

Хоча б одну зупинку мають 13,7 % сеансів FC-ABR проти 29,3 % у ThroughputRule і BOLA, 44,2 % у RobustMPC і 46,3 % у Fugu. Самих зупинок менше на 36 %, ніж у ThroughputRule, на 71 %, ніж у RobustMPC, і на 85 %, ніж у Fugu. Перемикань на сеанс у FC-ABR 4,15 проти 9,29–13,65, тобто на 55–70 % менше; повторних завантажень уже завантажених сегментів 1,12 на сеанс проти 6,64–13,75. Частина переваги за QoE походить від штрафу за перемикання у формулі (4), проте середній VMAF, у який перемикання не входять, у FC-ABR вищий проти всіх чотирьох алгоритмів.

Серед 12 перевірок неменшовартісності найменший запас у браузері має кількість зупинок проти BOLA (нижня межа +0,066 за межі −0,05). Додатні значення запуску проти RobustMPC і Fugu в браузері (+0,141 і +0,165 с) є артефактом стенда, а не перевагою: перше рішення цих сервісів триває близько 170 і 205 мс, у симуляторі різниця дорівнює 0,000 с; на цей артефакт припадає +8 і +11 од. переваги за QoE над ними (із 580 і 439).

Втрати такі. Проти BOLA за кількістю зупинок показано лише «не гірше» (0,513 проти 0,626 на сеанс, різниця +0,113 [0,056; 0,166]), а частка і тривалість зупинок значуще не відрізняються. Запуск FC-ABR (1,267 с) на 0,068 с повільніший, ніж у ThroughputRule, і на 0,066 с – ніж у BOLA; різниця значуща, але лежить у межах 0,25 с. У найгіршому 1 % сеансів запуск довший на 1,18 с, ніж у ThroughputRule (значуще після поправки Холма), і на 1,10 с, ніж у BOLA (значуще лише без поправки), а зупинки довші, ніж у BOLA, на 3,30 с [−5,32; −1,13]. Доставлений бітрейт нижчий на 20 кбіт/с (0,5 %), ніж у Fugu, обсяг даних більший на 0,52 МБ (0,8 %), ніж у BOLA. Тому правила попереднього експерименту (80 показників із нульовим допуском) FC-ABR не виконує: у браузері значущих після поправки Холма порушень 6, у симуляторі 2.

Після перерахунку на природну суміш (4 % повільних) перевага над ThroughputRule і BOLA мала: за QoE 35,8 і 57,3 од. (0,7 і 1,1 %), за середнім VMAF 0,31 і 0,51 бала. Над RobustMPC і Fugu перевага за QoE (309 і 168 од.) і кількістю зупинок (0,16 і 0,36 на сеанс) залишається суттєвою. 5-й перцентиль VMAF проти Fugu за природної суміші гірший на 0,35 бала [−0,43; −0,27]: це в межах 1,0, але знак зворотний.

# 6. Обговорення

**Браузер і симулятор.** Знак ефекту в двох середовищах збігається в 89 із 92 пар «показник – алгоритм», а величини відрізняються, тому симулятор придатний для відбору варіантів за напрямом ефекту, але не для оцінки величини. Попередня версія контролера в симуляторі також виконує критерій, тож перевагу FC-ABR над нею (QoE вища на 29,1 [27,2; 31,1], 0,7 %, найбільший крок перемикання більший на 0,22 щабля; порівняння описове) не підтверджено.

**Наукова новизна.** *Удосконалено* прогнозне керування на квантильних сценаріях: калібрований квантильний прогноз, зважене за ризиком планування і модель програвача dash.js 4.7.4 поєднано в контролері FC-ABR і доповнено правилом розгону за другим («теплим») завантаженням. *Наскільки відомо автору, уперше* в задачі ABR застосовано протокол, зафіксований у git-репозиторії з маніфестом хешів, з одноразовим розпечатуванням невикористаних даних і єдиним критерієм для симулятора і браузера; на відміну від експерименту Puffer (Yan et al., 2020), це емуляція, а не розгортання з глядачами. *Набула подальшого розвитку* схема «перевага за первинними показниками плюс неменшовартісність за захисними» (Schultzberg, Ankargren and Frånberg, 2024): її перенесено на оцінювання ABR.

**Практичне значення.** Контролер підключається до dash.js 4.7.4 як власне правило ABR без зміни коду програвача; затримка рішення в браузері – 24 мс у типовому випадку (медіана) і не більше 74 мс у 99 % рішень. Для впровадження потрібен сервер рішень поруч із клієнтом або перенесення моделі в браузер (не перевірялося).

**Обмеження.** Це трасова емуляція з одним відеорядом, однією драбиною щаблів, однією популяцією мереж (Puffer, США), одним браузером і без глядачів; затримка стала, втрат і фонового трафіку немає. Алгоритми порівняння працювали з випущеними типовими налаштуваннями (розд. 2), а RobustMPC і Fugu оптимізують SSIM, а не QoE за моделлю Інь чи VMAF; FC-ABR налаштовано на цьому стенді й цих метриках, алгоритми порівняння – ні, а стратегію dash.js Dynamic не порівнювали. FC-ABR обирає режим швидкого перемикання на кожному рішенні, решта працює з типовим. FC-ABR обрано серед 13 запущених варіантів на даних розробки, тому доказом є лише перевірка на нових даних; межі неменшовартісності встановлено після попереднього експерименту. Сервіс рішень відповідає синхронно і на час рішення блокує потік програвача.

# Висновки

1. Контролер FC-ABR виграв у ThroughputRule, BOLA, RobustMPC і Fugu за всіма 10 первинними гіпотезами і виконав усі 12 перевірок неменшовартісності (найменший запас надійності 8,24 у браузері за порогу 2,81 і 11,42 у симуляторі за порогу 4); QoE вища на 7,5–17,1 %, середній VMAF – на 0,64–4,03 бала (завдання 1 і 4).
2. Найбільший виграш отримано в повільних мережах: QoE 2268 од. проти 1401–1728. На всій вибірці хоча б одну зупинку мають 13,7 % сеансів проти 29,3–46,3 %, перемикань менше на 55–70 %, повторних завантажень сегментів – 1,12 на сеанс проти 6,6–13,8.
3. Результат отримано за критерієм, зафіксованим до жеребу, одним розпечатуванням і підтверджено незалежним перерахунком; знак ефектів у браузері (30 000 сеансів) і симуляторі збігається в 89 із 92 пар, величини – ні (завдання 2 і 3).
4. Результат має межі. Проти BOLA за зупинками – лише «не гірше». Запуск повільніший на 0,07 с, ніж у правил dash.js, а в найгіршому 1 % сеансів на 1,18 с довший, ніж у ThroughputRule; перевага за запуском над RobustMPC і Fugu не стверджується. За природної суміші мереж перевага над правилами dash.js становить 0,7–1,1 % QoE. Межі неменшовартісності встановлено після попереднього експерименту, а перевагу над попередньою версією контролера не підтверджено.

Подальші дослідження: новий експеримент із зовнішньою реєстрацією протоколу і ширшим набором алгоритмів (інші навчені, dash.js Dynamic), абляції складових контролера, кілька відеорядів, змінна затримка і втрати, випробування з глядачами.

**Фінансування.** [ПОТРІБНІ ДАНІ: джерело фінансування або «Дослідження не мало зовнішнього фінансування»]. **Конфлікт інтересів.** Автор заявляє про відсутність конфлікту інтересів. **Доступність даних і коду.** Протокол, маніфести хешів, код, журнали сеансів, результати і скрипти аналізу: [ПОТРІБНІ ДАНІ: URL публічного архіву і DOI Zenodo]. Траси Puffer доступні на сайті проєкту (Yan et al., 2020).

# Список літератури

::: {custom-style="PT Ref"}
Медвецький, М., Бешлей, М. і Прислупський, А. (2021) 'Метод управління якістю сприйняття послуг для програмно-конфігурованих мереж, основаних на намірах', *Інфокомунікаційні технології та електронна інженерія*, 1(2), с. 76–85. Доступно на: https://ena.lpnu.ua/handle/ntb/57485 (дата звернення: 11.11.2026).
:::

::: {custom-style="PT Ref"}
Медвецький, М., Бешлей, М. і Бешлей, Г. (2023) 'Поліпшення якості сприйняття відео в безпровідних програмно-конфігурованих мережах з використанням мультипідключення', *Інфокомунікаційні технології та електронна інженерія*, 3(2), с. 1–11. doi: 10.23939/ictee2023.02.001.
:::

::: {custom-style="PT Ref"}
Пелех, П. (2024) 'Оцінка QoE на основі вимірювання QoS для відео реального часу у безпровідних мережах', *Вісник Хмельницького національного університету. Технічні науки*, 3(2)(337), с. 237–245. doi: 10.31891/2307-5732-2024-337-3-35.
:::

::: {custom-style="PT Ref"}
Alomar, A., Hamadanian, P., Nasr-Esfahany, A., Agarwal, A., Alizadeh, M. and Shah, D. (2023) 'CausalSim: a causal framework for unbiased trace-driven simulation', in *Proceedings of the 20th USENIX Symposium on Networked Systems Design and Implementation (NSDI '23)*. Boston: USENIX Association, pp. 1115–1147. Available at: https://www.usenix.org/conference/nsdi23/presentation/alomar (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Bentaleb, A., Taani, B., Begen, A.C., Timmerer, C. and Zimmermann, R. (2019) 'A survey on bitrate adaptation schemes for streaming media over HTTP', *IEEE Communications Surveys & Tutorials*, 21(1), pp. 562–585. doi: 10.1109/COMST.2018.2862938.
:::

::: {custom-style="PT Ref"}
Cameron, A.C., Gelbach, J.B. and Miller, D.L. (2008) 'Bootstrap-based improvements for inference with clustered errors', *The Review of Economics and Statistics*, 90(3), pp. 414–427. doi: 10.1162/rest.90.3.414.
:::

::: {custom-style="PT Ref"}
Dash Industry Forum (n.d.) *dash.js: reference client implementation for the playback of MPEG-DASH via JavaScript*. Version 4.7.4. Available at: https://github.com/Dash-Industry-Forum/dash.js (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Dobrian, F., Sekar, V., Awan, A., Stoica, I., Joseph, D., Ganjam, A., Zhan, J. and Zhang, H. (2011) 'Understanding the impact of video quality on user engagement', in *Proceedings of the ACM SIGCOMM 2011 Conference*. Toronto: ACM, pp. 362–373. doi: 10.1145/2018436.2018478.
:::

::: {custom-style="PT Ref"}
Efron, B. and Tibshirani, R.J. (1993) *An introduction to the bootstrap*. New York: Chapman & Hall.
:::

::: {custom-style="PT Ref"}
Holm, S. (1979) 'A simple sequentially rejective multiple test procedure', *Scandinavian Journal of Statistics*, 6(2), pp. 65–70. Available at: https://www.jstor.org/stable/4615733 (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Huang, T., Zhou, C., Zhang, R.-X., Wu, C., Yao, X. and Sun, L. (2019) 'Comyco: quality-aware adaptive video streaming via imitation learning', in *Proceedings of the 27th ACM International Conference on Multimedia (MM '19)*. Nice: ACM, pp. 429–437. doi: 10.1145/3343031.3351014.
:::

::: {custom-style="PT Ref"}
Huang, T.-Y., Handigol, N., Heller, B., McKeown, N. and Johari, R. (2012) 'Confused, timid, and unstable: picking a video streaming rate is hard', in *Proceedings of the 2012 Internet Measurement Conference (IMC '12)*. Boston: ACM, pp. 225–238. doi: 10.1145/2398776.2398800.
:::

::: {custom-style="PT Ref"}
Huang, T.-Y., Johari, R., McKeown, N., Trunnell, M. and Watson, M. (2014) 'A buffer-based approach to rate adaptation: evidence from a large video streaming service', in *Proceedings of the ACM SIGCOMM 2014 Conference*. Chicago: ACM, pp. 187–198. doi: 10.1145/2619239.2626296.
:::

::: {custom-style="PT Ref"}
ITU-T (2017) *Recommendation P.1203. Parametric bitstream-based quality assessment of progressive download and adaptive audiovisual streaming services over reliable transport*. Geneva: International Telecommunication Union. Available at: https://www.itu.int/rec/T-REC-P.1203-201710-I/en (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Koenker, R. and Bassett, G. (1978) 'Regression quantiles', *Econometrica*, 46(1), pp. 33–50. doi: 10.2307/1913643.
:::

::: {custom-style="PT Ref"}
Krishnan, S.S. and Sitaraman, R.K. (2012) 'Video stream quality impacts viewer behavior: inferring causality using quasi-experimental designs', in *Proceedings of the 2012 Internet Measurement Conference (IMC '12)*. Boston: ACM, pp. 211–224. doi: 10.1145/2398776.2398799.
:::

::: {custom-style="PT Ref"}
Kuleshov, V., Fenner, N. and Ermon, S. (2018) 'Accurate uncertainties for deep learning using calibrated regression', in *Proceedings of the 35th International Conference on Machine Learning (ICML 2018)*. PMLR, 80, pp. 2796–2804. Available at: https://proceedings.mlr.press/v80/kuleshov18a.html (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Li, Z., Aaron, A., Katsavounidis, I., Moorthy, A. and Manohara, M. (2016) 'Toward a practical perceptual video quality metric', *Netflix Technology Blog*, 6 June. Available at: https://medium.com/netflix-techblog/toward-a-practical-perceptual-video-quality-metric-653f208b9652 (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Mao, H., Netravali, R. and Alizadeh, M. (2017) 'Neural adaptive video streaming with Pensieve', in *Proceedings of the ACM SIGCOMM 2017 Conference*. Los Angeles: ACM, pp. 197–210. doi: 10.1145/3098822.3098843.
:::

::: {custom-style="PT Ref"}
Netravali, R., Sivaraman, A., Das, S., Goyal, A., Winstein, K., Mickens, J. and Balakrishnan, H. (2015) 'Mahimahi: accurate record-and-replay for HTTP', in *Proceedings of the 2015 USENIX Annual Technical Conference (USENIX ATC '15)*. Santa Clara: USENIX Association, pp. 417–429. Available at: https://www.usenix.org/conference/atc15/technical-session/presentation/netravali (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Nosek, B.A., Ebersole, C.R., DeHaven, A.C. and Mellor, D.T. (2018) 'The preregistration revolution', *Proceedings of the National Academy of Sciences*, 115(11), pp. 2600–2606. doi: 10.1073/pnas.1708274114.
:::

::: {custom-style="PT Ref"}
Piaggio, G., Elbourne, D.R., Pocock, S.J., Evans, S.J.W. and Altman, D.G. (2012) 'Reporting of noninferiority and equivalence randomized trials: extension of the CONSORT 2010 statement', *JAMA*, 308(24), pp. 2594–2604. doi: 10.1001/jama.2012.87802.
:::

::: {custom-style="PT Ref"}
Recht, B., Roelofs, R., Schmidt, L. and Shankar, V. (2019) 'Do ImageNet classifiers generalize to ImageNet?', in *Proceedings of the 36th International Conference on Machine Learning (ICML 2019)*. PMLR, 97, pp. 5389–5400. Available at: https://proceedings.mlr.press/v97/recht19a.html (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Robitza, W., Göring, S., Raake, A., Lindegren, D., Heikkilä, G., Gustafsson, J., List, P., Feiten, B., Wüstenhagen, U., Garcia, M.-N., Yamagishi, K. and Broom, S. (2018) 'HTTP adaptive streaming QoE estimation with ITU-T Rec. P.1203: open databases and software', in *Proceedings of the 9th ACM Multimedia Systems Conference (MMSys '18)*. Amsterdam: ACM, pp. 466–471. doi: 10.1145/3204949.3208124.
:::

::: {custom-style="PT Ref"}
Schultzberg, M., Ankargren, S. and Frånberg, M. (2024) 'Risk-aware product decisions in A/B tests with multiple metrics', *arXiv preprint*, arXiv:2402.11609. Available at: https://arxiv.org/abs/2402.11609 (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Seufert, M., Egger, S., Slanina, M., Zinner, T., Hoßfeld, T. and Tran-Gia, P. (2015) 'A survey on quality of experience of HTTP adaptive streaming', *IEEE Communications Surveys & Tutorials*, 17(1), pp. 469–492. doi: 10.1109/COMST.2014.2360940.
:::

::: {custom-style="PT Ref"}
Sodagar, I. (2011) 'The MPEG-DASH standard for multimedia streaming over the Internet', *IEEE MultiMedia*, 18(4), pp. 62–67. doi: 10.1109/MMUL.2011.71.
:::

::: {custom-style="PT Ref"}
Spiteri, K., Sitaraman, R. and Sparacio, D. (2018) 'From theory to practice: improving bitrate adaptation in the DASH reference player', in *Proceedings of the 9th ACM Multimedia Systems Conference (MMSys '18)*. Amsterdam: ACM, pp. 123–137. doi: 10.1145/3204949.3204953.
:::

::: {custom-style="PT Ref"}
Spiteri, K., Urgaonkar, R. and Sitaraman, R.K. (2016) 'BOLA: near-optimal bitrate adaptation for online videos', in *Proceedings of IEEE INFOCOM 2016*. San Francisco: IEEE, pp. 1–9. doi: 10.1109/INFOCOM.2016.7524428.
:::

::: {custom-style="PT Ref"}
Yan, F.Y., Ayers, H., Zhu, C., Fouladi, S., Hong, J., Zhang, K., Levis, P. and Winstein, K. (2020) 'Learning in situ: a randomized experiment in video streaming', in *Proceedings of the 17th USENIX Symposium on Networked Systems Design and Implementation (NSDI '20)*. Santa Clara: USENIX Association, pp. 495–511. Available at: https://www.usenix.org/conference/nsdi20/presentation/yan (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Yin, X., Jindal, A., Sekar, V. and Sinopoli, B. (2015) 'A control-theoretic approach for dynamic adaptive video streaming over HTTP', in *Proceedings of the ACM SIGCOMM 2015 Conference*. London: ACM, pp. 325–338. doi: 10.1145/2785956.2787486.
:::

::: {custom-style="PT Ref"}
Zhong, Z., Liu, M., Yang, L., Wang, Y., Xu, Y. and Hwang, J.-N. (2025) 'Video streaming with Kairos: an MPC-based ABR with streaming-aware throughput prediction', in *Proceedings of the 35th Workshop on Network and Operating System Support for Digital Audio and Video (NOSSDAV '25)*. Stellenbosch: ACM. doi: 10.1145/3712678.3721886.
:::

# References

::: {custom-style="PT Ref"}
Alomar, A., Hamadanian, P., Nasr-Esfahany, A., Agarwal, A., Alizadeh, M. and Shah, D. (2023) 'CausalSim: a causal framework for unbiased trace-driven simulation', in *Proceedings of the 20th USENIX Symposium on Networked Systems Design and Implementation (NSDI '23)*. Boston: USENIX Association, pp. 1115–1147. Available at: https://www.usenix.org/conference/nsdi23/presentation/alomar (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Bentaleb, A., Taani, B., Begen, A.C., Timmerer, C. and Zimmermann, R. (2019) 'A survey on bitrate adaptation schemes for streaming media over HTTP', *IEEE Communications Surveys & Tutorials*, 21(1), pp. 562–585. doi: 10.1109/COMST.2018.2862938.
:::

::: {custom-style="PT Ref"}
Cameron, A.C., Gelbach, J.B. and Miller, D.L. (2008) 'Bootstrap-based improvements for inference with clustered errors', *The Review of Economics and Statistics*, 90(3), pp. 414–427. doi: 10.1162/rest.90.3.414.
:::

::: {custom-style="PT Ref"}
Dash Industry Forum (n.d.) *dash.js: reference client implementation for the playback of MPEG-DASH via JavaScript*. Version 4.7.4. Available at: https://github.com/Dash-Industry-Forum/dash.js (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Dobrian, F., Sekar, V., Awan, A., Stoica, I., Joseph, D., Ganjam, A., Zhan, J. and Zhang, H. (2011) 'Understanding the impact of video quality on user engagement', in *Proceedings of the ACM SIGCOMM 2011 Conference*. Toronto: ACM, pp. 362–373. doi: 10.1145/2018436.2018478.
:::

::: {custom-style="PT Ref"}
Efron, B. and Tibshirani, R.J. (1993) *An introduction to the bootstrap*. New York: Chapman & Hall.
:::

::: {custom-style="PT Ref"}
Holm, S. (1979) 'A simple sequentially rejective multiple test procedure', *Scandinavian Journal of Statistics*, 6(2), pp. 65–70. Available at: https://www.jstor.org/stable/4615733 (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Huang, T., Zhou, C., Zhang, R.-X., Wu, C., Yao, X. and Sun, L. (2019) 'Comyco: quality-aware adaptive video streaming via imitation learning', in *Proceedings of the 27th ACM International Conference on Multimedia (MM '19)*. Nice: ACM, pp. 429–437. doi: 10.1145/3343031.3351014.
:::

::: {custom-style="PT Ref"}
Huang, T.-Y., Handigol, N., Heller, B., McKeown, N. and Johari, R. (2012) 'Confused, timid, and unstable: picking a video streaming rate is hard', in *Proceedings of the 2012 Internet Measurement Conference (IMC '12)*. Boston: ACM, pp. 225–238. doi: 10.1145/2398776.2398800.
:::

::: {custom-style="PT Ref"}
Huang, T.-Y., Johari, R., McKeown, N., Trunnell, M. and Watson, M. (2014) 'A buffer-based approach to rate adaptation: evidence from a large video streaming service', in *Proceedings of the ACM SIGCOMM 2014 Conference*. Chicago: ACM, pp. 187–198. doi: 10.1145/2619239.2626296.
:::

::: {custom-style="PT Ref"}
ITU-T (2017) *Recommendation P.1203. Parametric bitstream-based quality assessment of progressive download and adaptive audiovisual streaming services over reliable transport*. Geneva: International Telecommunication Union. Available at: https://www.itu.int/rec/T-REC-P.1203-201710-I/en (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Koenker, R. and Bassett, G. (1978) 'Regression quantiles', *Econometrica*, 46(1), pp. 33–50. doi: 10.2307/1913643.
:::

::: {custom-style="PT Ref"}
Krishnan, S.S. and Sitaraman, R.K. (2012) 'Video stream quality impacts viewer behavior: inferring causality using quasi-experimental designs', in *Proceedings of the 2012 Internet Measurement Conference (IMC '12)*. Boston: ACM, pp. 211–224. doi: 10.1145/2398776.2398799.
:::

::: {custom-style="PT Ref"}
Kuleshov, V., Fenner, N. and Ermon, S. (2018) 'Accurate uncertainties for deep learning using calibrated regression', in *Proceedings of the 35th International Conference on Machine Learning (ICML 2018)*. PMLR, 80, pp. 2796–2804. Available at: https://proceedings.mlr.press/v80/kuleshov18a.html (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Li, Z., Aaron, A., Katsavounidis, I., Moorthy, A. and Manohara, M. (2016) 'Toward a practical perceptual video quality metric', *Netflix Technology Blog*, 6 June. Available at: https://medium.com/netflix-techblog/toward-a-practical-perceptual-video-quality-metric-653f208b9652 (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Mao, H., Netravali, R. and Alizadeh, M. (2017) 'Neural adaptive video streaming with Pensieve', in *Proceedings of the ACM SIGCOMM 2017 Conference*. Los Angeles: ACM, pp. 197–210. doi: 10.1145/3098822.3098843.
:::

::: {custom-style="PT Ref"}
Medvetskyi, M., Beshley, M. and Pryslupskyi, A. (2021) 'Metod upravlinnia yakistiu spryiniattia posluh dlia prohramno-konfihurovanykh merezh, osnovanykh na namirakh' [A quality of experience management method for intent-based software-defined networks], *Infokomunikatsiini tekhnolohii ta elektronna inzheneriia* [Infocommunication Technologies and Electronic Engineering], 1(2), pp. 76–85. Available at: https://ena.lpnu.ua/handle/ntb/57485 (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Medvetskyi, M., Beshley, M. and Beshley, H. (2023) 'Polipshennia yakosti spryiniattia video v bezprovidnykh prohramno-konfihurovanykh merezhakh z vykorystanniam multypidkliuchennia' [Enhancing video quality in wireless software-defined networks using multi-connection], *Infokomunikatsiini tekhnolohii ta elektronna inzheneriia* [Infocommunication Technologies and Electronic Engineering], 3(2), pp. 1–11. doi: 10.23939/ictee2023.02.001.
:::

::: {custom-style="PT Ref"}
Netravali, R., Sivaraman, A., Das, S., Goyal, A., Winstein, K., Mickens, J. and Balakrishnan, H. (2015) 'Mahimahi: accurate record-and-replay for HTTP', in *Proceedings of the 2015 USENIX Annual Technical Conference (USENIX ATC '15)*. Santa Clara: USENIX Association, pp. 417–429. Available at: https://www.usenix.org/conference/atc15/technical-session/presentation/netravali (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Nosek, B.A., Ebersole, C.R., DeHaven, A.C. and Mellor, D.T. (2018) 'The preregistration revolution', *Proceedings of the National Academy of Sciences*, 115(11), pp. 2600–2606. doi: 10.1073/pnas.1708274114.
:::

::: {custom-style="PT Ref"}
Pelekh, P. (2024) 'Otsinka QoE na osnovi vymiriuvannia QoS dlia video realnoho chasu u bezprovidnykh merezhakh' [QoE estimation based on QoS measurement for real-time video in wireless networks], *Visnyk Khmelnytskoho natsionalnoho universytetu. Tekhnichni nauky* [Herald of Khmelnytskyi National University. Technical Sciences], 3(2)(337), pp. 237–245. doi: 10.31891/2307-5732-2024-337-3-35.
:::

::: {custom-style="PT Ref"}
Piaggio, G., Elbourne, D.R., Pocock, S.J., Evans, S.J.W. and Altman, D.G. (2012) 'Reporting of noninferiority and equivalence randomized trials: extension of the CONSORT 2010 statement', *JAMA*, 308(24), pp. 2594–2604. doi: 10.1001/jama.2012.87802.
:::

::: {custom-style="PT Ref"}
Recht, B., Roelofs, R., Schmidt, L. and Shankar, V. (2019) 'Do ImageNet classifiers generalize to ImageNet?', in *Proceedings of the 36th International Conference on Machine Learning (ICML 2019)*. PMLR, 97, pp. 5389–5400. Available at: https://proceedings.mlr.press/v97/recht19a.html (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Robitza, W., Göring, S., Raake, A., Lindegren, D., Heikkilä, G., Gustafsson, J., List, P., Feiten, B., Wüstenhagen, U., Garcia, M.-N., Yamagishi, K. and Broom, S. (2018) 'HTTP adaptive streaming QoE estimation with ITU-T Rec. P.1203: open databases and software', in *Proceedings of the 9th ACM Multimedia Systems Conference (MMSys '18)*. Amsterdam: ACM, pp. 466–471. doi: 10.1145/3204949.3208124.
:::

::: {custom-style="PT Ref"}
Schultzberg, M., Ankargren, S. and Frånberg, M. (2024) 'Risk-aware product decisions in A/B tests with multiple metrics', *arXiv preprint*, arXiv:2402.11609. Available at: https://arxiv.org/abs/2402.11609 (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Seufert, M., Egger, S., Slanina, M., Zinner, T., Hoßfeld, T. and Tran-Gia, P. (2015) 'A survey on quality of experience of HTTP adaptive streaming', *IEEE Communications Surveys & Tutorials*, 17(1), pp. 469–492. doi: 10.1109/COMST.2014.2360940.
:::

::: {custom-style="PT Ref"}
Sodagar, I. (2011) 'The MPEG-DASH standard for multimedia streaming over the Internet', *IEEE MultiMedia*, 18(4), pp. 62–67. doi: 10.1109/MMUL.2011.71.
:::

::: {custom-style="PT Ref"}
Spiteri, K., Sitaraman, R. and Sparacio, D. (2018) 'From theory to practice: improving bitrate adaptation in the DASH reference player', in *Proceedings of the 9th ACM Multimedia Systems Conference (MMSys '18)*. Amsterdam: ACM, pp. 123–137. doi: 10.1145/3204949.3204953.
:::

::: {custom-style="PT Ref"}
Spiteri, K., Urgaonkar, R. and Sitaraman, R.K. (2016) 'BOLA: near-optimal bitrate adaptation for online videos', in *Proceedings of IEEE INFOCOM 2016*. San Francisco: IEEE, pp. 1–9. doi: 10.1109/INFOCOM.2016.7524428.
:::

::: {custom-style="PT Ref"}
Yan, F.Y., Ayers, H., Zhu, C., Fouladi, S., Hong, J., Zhang, K., Levis, P. and Winstein, K. (2020) 'Learning in situ: a randomized experiment in video streaming', in *Proceedings of the 17th USENIX Symposium on Networked Systems Design and Implementation (NSDI '20)*. Santa Clara: USENIX Association, pp. 495–511. Available at: https://www.usenix.org/conference/nsdi20/presentation/yan (Accessed: 11 November 2026).
:::

::: {custom-style="PT Ref"}
Yin, X., Jindal, A., Sekar, V. and Sinopoli, B. (2015) 'A control-theoretic approach for dynamic adaptive video streaming over HTTP', in *Proceedings of the ACM SIGCOMM 2015 Conference*. London: ACM, pp. 325–338. doi: 10.1145/2785956.2787486.
:::

::: {custom-style="PT Ref"}
Zhong, Z., Liu, M., Yang, L., Wang, Y., Xu, Y. and Hwang, J.-N. (2025) 'Video streaming with Kairos: an MPC-based ABR with streaming-aware throughput prediction', in *Proceedings of the 35th Workshop on Network and Operating System Support for Digital Audio and Video (NOSSDAV '25)*. Stellenbosch: ACM. doi: 10.1145/3712678.3721886.
:::

::: {custom-style="PT Author"}
P. Makohon
:::

::: {custom-style="PT Affil"}
Lviv Polytechnic National University, [ПОТРІБНІ ДАНІ: department name in English], Lviv, Ukraine
:::

::: {custom-style="PT Title"}
VIDEO BITRATE CONTROL ON RISK-WEIGHTED QUANTILE SCENARIOS: A PRE-SPECIFIED EVALUATION IN A BROWSER
:::

::: {custom-style="PT Abstract"}
**Relevance.** Adaptive bitrate (ABR) algorithms are usually evaluated in simulators on the data they were tuned on, so their advantage in a real player is often unconfirmed. **Aim and method.** FC-ABR, a controller for the dash.js player, is proposed: receding-horizon control over risk-weighted quantile scenarios (P05, P20 and P50 with weights 0.5, 0.3 and 0.2) of a calibrated capacity forecast, with a player model and a start-up ramp rule. Under a decision rule fixed before the data were drawn, it was compared with two classical (ThroughputRule, BOLA) and two intelligent (Puffer RobustMPC, Puffer Fugu) algorithms with default settings on 6,000 unused windows of Puffer traces, in a Chromium browser (30,000 sessions) and a simulator. **Novelty.** Predictive control over quantile scenarios is improved; to the author's knowledge, a pre-specified protocol with a single unsealing is applied to ABR for the first time. **Main results.** FC-ABR won on all 10 primary hypotheses with Holm correction (minimum reliability margin 8.24 against a threshold of 2.81) and met all 12 non-inferiority checks. QoE is higher by 7.5–17.1% and mean VMAF by 0.64–4.03 points; at least one stall occurs in 13.7% of sessions against 29.3–46.3%. Against BOLA the stall count is shown only to be not worse; start-up is 0.07 s slower than with the dash.js rules and, in the worst 1% of sessions, 1.18 s longer than with ThroughputRule; no start-up advantage over RobustMPC and Fugu is claimed; for the natural network mix the gain over the dash.js rules is 0.7–1.1% of QoE; the non-inferiority margins were set after a preliminary experiment. **Practical value.** The controller plugs into dash.js without changing the player code; a decision takes 24 ms (median). The evidence comes from emulation with one video title, without viewers.
:::

::: {custom-style="PT Keywords"}
**Keywords:** adaptive video streaming, bitrate adaptation, DASH, quantile forecast, model predictive control, quality of experience, dash.js.
:::
