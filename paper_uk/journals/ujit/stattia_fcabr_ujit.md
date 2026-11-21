::: {custom-style="Txt"}
Рубрика: 2. КОМП'ЮТЕРНІ НАУКИ
:::

::: {custom-style="Txt"}
Correspondence author: П. Макогон [ПОТРІБНІ ДАНІ: e-mail]
:::

::: {custom-style="_UDK"}
УДК 004.738.5:004.85
:::

::: {custom-style="_UDK-en"}
П. Макогон
:::

::: {custom-style="Txt_t"}
Національний університет «Львівська політехніка», м. Львів, Україна
:::

::: {custom-style="Zag_2"}
Керування бітрейтом відео на зважених за ризиком квантильних сценаріях: попередньо зафіксована перевірка в браузері
:::

::: {custom-style="Txt_p"}
**Актуальність.** Алгоритми адаптивного керування бітрейтом (adaptive bitrate, ABR) потокового відео зазвичай оцінюють у симуляторах на даних, на яких їх налаштовано. **Мета і метод.** Мета – розробити контролер ABR для програвача DASH dash.js і перевірити його перевагу за наперед зафіксованим протоколом на невикористаних даних. Запропоновано контролер FC-ABR (Forecast-Calibrated ABR), у якому поєднано калібрований квантильний прогноз пропускної здатності, планування з рухомим горизонтом на трьох квантильних сценаріях з вагами 0,5; 0,3; 0,2, модель програвача dash.js 4.7.4 і правило розгону на початку сеансу. Порівняння з двома класичними алгоритмами (ThroughputRule, BOLA) і двома інтелектуальними (RobustMPC, Fugu) виконано на 6000 вікнах мережевих трас Puffer за 10 місяців 2025–2026 рр., не використаних під час розроблення; кожне вікно відтворено всіма алгоритмами в браузері Chromium через емулятор мережі (30 000 сеансів) і в симуляторі. **Новизна.** Удосконалено прогнозне керування на квантильних сценаріях; уперше, наскільки відомо автору, у задачі ABR єдиний для симулятора і браузера критерій зафіксовано до отримання даних, а результат розпечатано один раз і підтверджено незалежним перерахунком. **Основні результати.** У браузері FC-ABR виграв за всіма 10 первинними гіпотезами з поправкою Холма (найменший запас надійності 8,24 за порогу 2,81; у симуляторі 11,42 за порогу 4) і виконав усі 12 перевірок неменшовартісності. Якість сприйняття (QoE) за моделлю Інь вища на 7,5; 9,5; 17,1 і 12,3 %, середня якість зображення за метрикою VMAF – на 2,82; 4,03; 2,60 і 0,64 бала. Хоча б одну зупинку мають 13,7 % сеансів проти 29,3; 29,3; 44,2 і 46,3 %. **Практичне значення.** Контролер підключається до dash.js як власне правило без зміни коду програвача; рішення в типовому випадку ухвалюється за 24 мс. Межі результату: проти BOLA за зупинками показано лише «не гірше»; запуск на 0,07 с повільніший, ніж у правил dash.js, а в найгіршому 1 % сеансів на 1,18 с довший, ніж у ThroughputRule; перевага за запуском над RobustMPC і Fugu не стверджується; доставлений бітрейт на 0,5 % нижчий, ніж у Fugu, обсяг даних на 0,8 % більший, ніж у BOLA; за природної суміші мереж (4 % повільних замість 50 % у вибірці) перевага над правилами dash.js становить 0,7–1,1 % QoE; межі неменшовартісності встановлено після попереднього експерименту; результати отримано в емуляції з одним відеорядом, без глядачів.
:::

::: {custom-style="Txt_p"}
***Ключові слова:*** адаптивна потокова передача, DASH, dash.js, якість сприйняття, прогноз пропускної здатності, прогнозне управління (MPC), неменшовартісність.
:::

# Вступ / Introduction

Потокове відео – один з основних видів трафіку мереж доступу [1]; за протоколом DASH [2] кожен сегмент закодовано з кількома бітрейтами («щаблями»), і програвач обирає щабель перед кожним сегментом. Вищий бітрейт покращує зображення, проте збільшує ризик зупинки відтворення, а часті перемикання погіршують якість сприйняття (quality of experience, QoE) [1; 3]; зростання частки часу зупинок лише на 1 % помітно скорочує час перегляду [4; 5]. Крім того, виграш, отриманий у трасовому симуляторі, у реальній системі може зникати [6; 7], а порівнюють часто на даних, на яких ухвалювали проєктні рішення. Потрібен контролер, який вбудовується в стандартний програвач dash.js [8] і перевагу якого перевірено за наперед зафіксованим критерієм на нових даних.

*Об'єкт дослідження* – процес адаптивного вибору бітрейту відео в програвачі DASH. *Предмет дослідження* – прогнозне керування бітрейтом на квантильному прогнозі пропускної здатності та методика його попередньо зафіксованої перевірки.

*Мета роботи* – розробити контролер адаптивного керування бітрейтом для програвача dash.js і перевірити його перевагу над чотирма поширеними алгоритмами за попередньо зафіксованим протоколом на невикористаних даних у симуляторі та в реальному браузері.

Для досягнення мети визначено завдання: 1) побудувати контролер на квантильному прогнозі та прогнозному керуванні на зважених за ризиком сценаріях із моделлю програвача; 2) створити стенд, у якому ті самі мережеві вікна відтворюються в симуляторі та в браузері всіма алгоритмами; 3) до отримання даних зафіксувати гіпотези, межі, правило рішення та обробку збоїв; 4) виконати одноразову перевірку і подати результати повністю, разом із втратами.

# Аналіз останніх досліджень та публікацій / Analysis of Recent Research and Publications

Алгоритми ABR спираються на оцінку пропускної здатності (ThroughputRule програвача dash.js [9]), на рівень буфера без прогнозу каналу (BBA [10], BOLA [11]), на прогнозне керування із запасом на похибку прогнозу (MPC і RobustMPC [12]) або на навчання (Pensieve [13], Comyco [14]) [1; 3]. Найближчі до цієї роботи Fugu [6], перевірений з глядачами на платформі Puffer, і Kairos [15] (MPC з квантильним прогнозом). Українські публікації [16–18] стосуються керування й оцінювання QoE в мережах, але не алгоритмів ABR для DASH. Методологічно робота спирається на попередню реєстрацію [19], перевірку на невикористаних даних [20], поправку Холма [21], бутстреп з кластеризацією [22; 23] і неменшовартісність [24], яку в онлайн-експериментах застосовують до «захисних» показників [25]. Авторові не відомі публікації, у яких перевагу алгоритму ABR над кількома алгоритмами водночас за QoE, зупинками і якістю зображення перевірено за критерієм, зафіксованим до отримання даних.

# Матеріали та методи дослідження / Materials and Methods

**Крок 1. Контролер FC-ABR.** Після завантаження сегмента $k-1$ контролер обирає щабель $r_k \in \{1,\dots,8\}$ і режим швидкого перемикання програвача. Перцептрон 28–256–256–180 за 28 ознаками (останні завантаження, час обігу пакета, статистики сеансу) дає 15 квантилів логарифма середньої пропускної здатності для 12 горизонтів від 1 до 48 с. Мережу навчено на квантильній функції втрат [27], квантилі відкалібровано за методом [28]. Для сценаріїв $C^{(j)}$ за квантилями $q_j \in \{0{,}05;\ 0{,}20;\ 0{,}50\}$ модель програвача dash.js 4.7.4 відтворює завантаження і показ на 7 сегментів уперед, а цінність плану

$$J^{(j)}(r_k) = \sum_{i \in \mathcal{P}} v_i - \mu\,T^{(j)}_{\mathrm{stall}} - \kappa \sum_{i}|\Delta_i| - \beta\,W + \gamma\,b_{\mathrm{end}}, \qquad (1)$$

де $v_i$ – VMAF показаного сегмента; $T^{(j)}_{\mathrm{stall}}$ – час зупинки і запуску, с; $\mu = 40$ балів за секунду; $\Delta_i$ – зміна SSIM між сусідніми сегментами, дБ; $\kappa = 9{,}7$ бала за дБ; $W$ – обсяг даних з ціною $\beta$; $b_{\mathrm{end}}$ – буфер наприкінці горизонту з цінністю $\gamma$. Обирається

$$r_k^{*} = \arg\max_{r_k} \sum_{j=1}^{3} w_j\, J^{(j)}(r_k), \qquad w = (0{,}5;\ 0{,}3;\ 0{,}2). \qquad (2)$$

Порівняно з [12] бітрейт замінено на VMAF, як у [14]. Правило розгону перевіряється на рішенні для $k = 2$: $g_1 > 1{,}5\,R_{\max}$ або ($\hat C > 3\,R_{\max}$ і $g_1 \ge 6000$), де $g_1$ – швидкість завантаження сегмента 1, кбіт/с; $R_{\max} = 5902$ кбіт/с; $\hat C$ – прогноз після двох завантажень. Якщо умова виконується, то до $k = 8$, доки програвач на стартовому щаблі, ваги стають $(0{,}2;\ 0{,}3;\ 0{,}5)$. Перевірку за першим завантаженням замінено на перевірку за другим, бо в браузері швидкість першого завантаження занижена, що узгоджується зі спостереженнями про повільний старт TCP [10; 29].

**Крок 2. Алгоритми порівняння.** Два класичні алгоритми – правила dash.js 4.7.4 з типовими налаштуваннями – наперед не планують: ThroughputRule [9] обирає найвищий щабель, бітрейт якого не перевищує усередненої швидкості останніх завантажень, зменшеної на коефіцієнт запасу; BOLA [11] без прогнозу каналу обирає тим вищий щабель, чим повніший буфер. Два інтелектуальні алгоритми (код Puffer [6], типові параметри, ціль SSIM), як і FC-ABR, планують на кілька сегментів наперед за моделлю програвача: RobustMPC [12] – на горизонті до 10 сегментів за песимістичною оцінкою (гармонічне середнє пропускної здатності п'яти останніх сегментів, зменшене на найбільшу недавню відносну похибку прогнозу); Fugu [6] поєднує нейронну мережу з прогнозним керуванням: на горизонті до 5 сегментів максимізує сподівання цінності за розподілом часу передавання сегмента, який дає мережа 62–64–64–21 за історією 8 останніх сегментів і статистиками TCP (у стенді на вході – час завантаження; модель bbr-20220115-1 без перенавчання). FC-ABR натомість усереднює три квантильні сценарії з вагою 0,5 для песимістичного.

**Крок 3. Стенд.** Ті самі вікна трас відтворюються в симуляторі і в браузері, де незмінений dash.js завантажує сегменти з локального HTTP-сервера через емулятор мережі mahimahi [26] (без випадкових втрат і фонового трафіку). ThroughputRule і BOLA працюють у програвачі, FC-ABR, RobustMPC і Fugu – у сервісі рішень, до якого правило звертається синхронним запитом. Налаштування буфера однакові, порядок алгоритмів у вікні випадковий, кожен сеанс – у новому профілі браузера після 20 с прогріву каналу (табл. 1).

::: {custom-style="Tab_z"}
Табл. 1. Середовище і версії (дані для відтворення) / Table 1. Environment and versions (reproducibility data)
:::

| Параметр | Значення |
|---|---|
| Мережа | mahimahi, коміт f1346c3; стала затримка (половина медіанного RTT вікна); черга drop-tail 0,5 с; TCP BBR |
| Браузер | Chrome for Testing 141.0.7390.37, headless; програвач dash.js 4.7.4, буфер 12 с (30 с на верхньому щаблі) |
| Відеоряд | Tears of Steel, H.264; 8 щаблів 145–6000 кбіт/с; сегменти 2 с; сеанс 100 с; ffmpeg N-128352-gec887b13a8; VMAF vmaf_v0.6.1 |
| Алгоритми | dash.js 4.7.4; код Puffer, коміт 7694567, модель Fugu bbr-20220115-1 |
| Аналіз | Python 3, PyTorch 2.14.1, NumPy 2.5.3, SciPy 1.18.1, pandas 3.0.5, itu-p1203 1.11.0; бутстреп, B = 10 000, початкове значення 19050 |
| Вузли | хмарні контейнери Linux x86_64, 4 сеанси на контейнер; [ПОТРІБНІ ДАНІ: модель процесора, кількість ядер і обсяг пам'яті вузлів] |

**Крок 4. Дані.** Траси Puffer [6] нарізано на вікна по 240 с. Контролер розроблено на вікнах 2022–2024 рр.; жереб із ще не прочитаних даних 2025–2026 рр. виконано один раз: 10 місяців по 300 повільних і 300 нормальних вікон, разом 6000 вікон із 5139 записів і 30 000 сеансів у браузері. Повільні мережі представлено з надлишком (50 % проти 4,0 % у природній суміші), тому результати перераховано і на природну суміш.

**Крок 5. Метрики.** Первинна метрика – QoE за лінійною моделлю Інь [12]:

$$\mathrm{QoE} = \frac{1}{N}\left(\sum_{k=1}^{N} R_k - \lambda \sum_{k=1}^{N-1} | R_{k+1} - R_k| - \mu_r\,T_{\mathrm{reb}} - \mu_s\,T_{\mathrm{start}}\right), \qquad (3)$$

де $R_k$ – бітрейт сегмента $k$, кбіт/с; $T_{\mathrm{reb}}$ і $T_{\mathrm{start}}$ – тривалість зупинок і час запуску, с; $\lambda = 1$; $\mu_r = \mu_s = 3000$. Додатково подано частку часу зупинок, VMAF [30] (середнє і 5-й перцентиль) та ITU-T P.1203 [31; 32].

**Крок 6. Протокол перевірки.** Перевагу на вікні беруть як парну різницю зі знаком «краще для FC-ABR»; запас надійності $h$ – це відношення середньої переваги до її бутстреп-похибки [22] з кластеризацією за записами [23]. Десять тестів переваги скориговано поправкою Холма [21]; 12 перевірок неменшовартісності [24] мають межі 0,25 с для запуску, 0,05 зупинки на сеанс і 1,0 бала для 5-го перцентиля VMAF. Протокол зафіксовано в git-репозиторії до жеребу; критерій виконано, якщо всі 10 гіпотез відхилено із запасом не менше 2,81 у браузері і 4 у симуляторі та виконано всі 12 перевірок. Межі неменшовартісності встановлено після попереднього експерименту, коли його результати вже були відомі. Збої заповнено найгіршим значенням для FC-ABR і найкращим для алгоритму порівняння. Критерій оцінено один раз.

# Результати дослідження / Research Results

У браузері FC-ABR виграв за всіма 10 первинними гіпотезами (табл. 2; найменший запас надійності 8,24 за порогу 2,81, у симуляторі 11,42 за порогу 4), а в обох середовищах виконано всі 12 перевірок неменшовартісності, тобто критерій виконано повністю.

::: {custom-style="Tab_z"}
Табл. 2. Первинні гіпотези (6000 вікон; $h$ – запас надійності) / Table 2. Primary hypotheses (6,000 windows; $h$ – reliability margin)
:::

| № | Порівняння | Показник | Перевага [95 % ДІ] | *h*, браузер | *h*, симулятор |
|---|---|---|---|---|---|
| P1 | ThroughputRule | QoE | +277,6 [262,3; 293,0] | 35,53 | 36,44 |
| P2 | ThroughputRule | частка зупинок | +0,00198 [0,00151; 0,00245] | 8,24 | 11,42 |
| P3 | ThroughputRule | VMAF, середнє | +2,82 [2,68; 2,96] | 39,52 | 38,74 |
| P4 | BOLA | QoE | +344,4 [327,0; 362,3] | 38,67 | 39,29 |
| P5 | BOLA | VMAF, середнє | +4,03 [3,84; 4,21] | 43,16 | 48,79 |
| P6 | RobustMPC | QoE | +576,8 [562,1; 592,1] | 75,33 | 69,68 |
| P7 | RobustMPC | частка зупинок | +0,01804 [0,01707; 0,01902] | 36,34 | 36,02 |
| P8 | RobustMPC | VMAF, середнє | +2,60 [2,48; 2,74] | 39,28 | 41,45 |
| P9 | Fugu | QoE | +433,1 [415,8; 450,5] | 49,19 | 14,87 |
| P10 | Fugu | частка зупинок | +0,03313 [0,03172; 0,03458] | 45,80 | 42,04 |

QoE у FC-ABR вища на 7,5 % (проти ThroughputRule), 9,5 % (BOLA), 17,1 % (RobustMPC) і 12,3 % (Fugu); середній VMAF – на 2,82; 4,03; 2,60 і 0,64 бала. У повільних мережах QoE FC-ABR 2268 од. проти 1728; 1612; 1401 і 1547. На всій вибірці хоча б одну зупинку мають 13,7 % сеансів проти 29,3; 29,3; 44,2 і 46,3 %; зупинок менше на 36 %, ніж у ThroughputRule, на 71 %, ніж у RobustMPC, і на 85 %, ніж у Fugu. Перемикань менше на 55–70 %, повторних завантажень сегментів 1,12 на сеанс проти 6,6–13,8. Рішення ухвалюється за 24 мс у типовому випадку і не більше ніж за 74 мс у 99 % рішень.

Втрати такі. Проти BOLA за кількістю зупинок показано лише «не гірше» (0,513 проти 0,626 на сеанс, різниця +0,113 [0,056; 0,166]), частка і тривалість зупинок значуще не відрізняються. Запуск FC-ABR на 0,068 с повільніший, ніж у ThroughputRule (1,267 проти 1,199 с), і на 0,066 с – ніж у BOLA (у межах 0,25 с); у найгіршому 1 % сеансів він довший на 1,18 с, ніж у ThroughputRule. Перевага за запуском над RobustMPC і Fugu не стверджується: їхній запуск у браузері подовжує перше рішення сервісу (артефакт стенда), а в симуляторі різниця дорівнює 0,000 с; через цей артефакт перевага за QoE над ними в браузері дещо завищена (+8 і +11 од. із 580 і 439). Доставлений бітрейт на 20 кбіт/с (0,5 %) нижчий, ніж у Fugu, обсяг даних на 0,52 МБ (0,8 %) більший, ніж у BOLA. Водночас 5-й перцентиль VMAF не гірший, ніж у Fugu (+0,90 [0,72; 1,08]), а оцінка ITU-T P.1203 вища, ніж у ThroughputRule (4,040 проти 3,752).

За природної суміші (4 % повільних) перевага над ThroughputRule і BOLA за QoE становить 35,8 і 57,3 од. (0,7 і 1,1 %), над RobustMPC і Fugu – 309 і 168 од.; 5-й перцентиль VMAF проти Fugu за природної суміші гірший на 0,35 бала (у межах 1,0). Знак ефекту в браузері й симуляторі збігається в 89 із 92 пар «показник – алгоритм». Перевірки чутливості (найменший запас 8,11–9,83) і незалежний перерахунок із сирих журналів результат підтвердили.

# Обговорення результатів дослідження / Discussion of the Research Results

Проти ThroughputRule і BOLA перевагу за QoE дають вищий бітрейт і менше перемикань, проти RobustMPC і Fugu – також менше зупинок. Тобто FC-ABR дає стабільніше зображення; цей висновок частково залежить від метрики, що штрафує перемикання, проте середній VMAF (без штрафу за перемикання) у нього вищий проти всіх чотирьох алгоритмів. Обмеження: це емуляція з одним відеорядом, однією популяцією мереж і одним браузером, без глядачів; параметри FC-ABR обрано на даних розробки; алгоритми порівняння працювали з типовими налаштуваннями випущених версій, а FC-ABR налаштовано на цьому стенді; перевагу над попередньою версією контролера не підтверджено.

*Наукова новизна отриманих результатів дослідження.* Удосконалено прогнозне керування на квантильних сценаріях: калібрований квантильний прогноз, зважене за ризиком планування і модель програвача dash.js поєднано в контролері FC-ABR з правилом розгону за другим завантаженням. Наскільки відомо автору, уперше в задачі ABR застосовано попередньо зафіксований протокол з одноразовим розпечатуванням невикористаних даних і єдиним критерієм для симулятора і браузера; набула розвитку схема «перевага плюс неменшовартісність» [25].

*Практична значущість результатів дослідження.* Контролер підключається до dash.js 4.7.4 як власне правило ABR без зміни коду програвача.

# Висновок / Conclusions

Мети досягнуто: контролер FC-ABR за наперед зафіксованим критерієм переміг ThroughputRule, BOLA, RobustMPC і Fugu за всіма 10 первинними гіпотезами і за всіма 12 перевірками неменшовартісності. Виграш найбільший у повільних мережах: менше зупинок і перемикань за вищої якості зображення. Межі результату – лише «не гірше» за зупинками проти BOLA, дещо повільніший запуск, ніж у правил dash.js, і перевага над ними 0,7–1,1 % QoE за природної суміші мереж. Подальші дослідження: зовнішня реєстрація протоколу, ширший набір алгоритмів і відеорядів, випробування з глядачами.

# Фінансування

[ПОТРІБНІ ДАНІ: джерело фінансування або «Дослідження не мало зовнішнього фінансування»].

# Внесок авторів

Автор підтверджує, що самостійно виконав усі етапи дослідження та підготовки рукопису.

# Конфлікт інтересів

Автор заявляє про відсутність конфлікту інтересів.

# Використання ШІ

Під час підготовки рукопису використано генеративний штучний інтелект: [ПОТРІБНІ ДАНІ: назва інструмента і для чого його використано]; автор перевірив текст і відповідає за його зміст.

# Доступність даних

Протокол, маніфести хешів, код контролера і стенда, журнали сеансів, файли результатів і скрипти аналізу та рисунків: [ПОТРІБНІ ДАНІ: URL публічного архіву і DOI Zenodo]. Траси Puffer доступні на сайті проєкту [6].

# References

1. Bentaleb, A., Taani, B., Begen, A. C., Timmerer, C., & Zimmermann, R. (2019). A survey on bitrate adaptation schemes for streaming media over HTTP. *IEEE Communications Surveys & Tutorials, 21*(1), 562–585. https://doi.org/10.1109/COMST.2018.2862938
2. Sodagar, I. (2011). The MPEG-DASH standard for multimedia streaming over the Internet. *IEEE MultiMedia, 18*(4), 62–67. https://doi.org/10.1109/MMUL.2011.71
3. Seufert, M., Egger, S., Slanina, M., Zinner, T., Hoßfeld, T., & Tran-Gia, P. (2015). A survey on quality of experience of HTTP adaptive streaming. *IEEE Communications Surveys & Tutorials, 17*(1), 469–492. https://doi.org/10.1109/COMST.2014.2360940
4. Dobrian, F., Sekar, V., Awan, A., Stoica, I., Joseph, D., Ganjam, A., Zhan, J., & Zhang, H. (2011). Understanding the impact of video quality on user engagement. In *Proceedings of the ACM SIGCOMM 2011 Conference* (pp. 362–373). ACM. https://doi.org/10.1145/2018436.2018478
5. Krishnan, S. S., & Sitaraman, R. K. (2012). Video stream quality impacts viewer behavior: Inferring causality using quasi-experimental designs. In *Proceedings of the 2012 Internet Measurement Conference* (pp. 211–224). ACM. https://doi.org/10.1145/2398776.2398799
6. Yan, F. Y., Ayers, H., Zhu, C., Fouladi, S., Hong, J., Zhang, K., Levis, P., & Winstein, K. (2020). Learning in situ: A randomized experiment in video streaming. In *17th USENIX Symposium on Networked Systems Design and Implementation (NSDI 20)* (pp. 495–511). USENIX Association. https://www.usenix.org/conference/nsdi20/presentation/yan
7. Alomar, A., Hamadanian, P., Nasr-Esfahany, A., Agarwal, A., Alizadeh, M., & Shah, D. (2023). CausalSim: A causal framework for unbiased trace-driven simulation. In *20th USENIX Symposium on Networked Systems Design and Implementation (NSDI 23)* (pp. 1115–1147). USENIX Association. https://www.usenix.org/conference/nsdi23/presentation/alomar
8. Dash Industry Forum. (n.d.). *dash.js: Reference client implementation for the playback of MPEG-DASH via JavaScript* (Version 4.7.4) [Computer software]. https://github.com/Dash-Industry-Forum/dash.js
9. Spiteri, K., Sitaraman, R., & Sparacio, D. (2018). From theory to practice: Improving bitrate adaptation in the DASH reference player. In *Proceedings of the 9th ACM Multimedia Systems Conference* (pp. 123–137). ACM. https://doi.org/10.1145/3204949.3204953
10. Huang, T.-Y., Johari, R., McKeown, N., Trunnell, M., & Watson, M. (2014). A buffer-based approach to rate adaptation: Evidence from a large video streaming service. In *Proceedings of the 2014 ACM Conference on SIGCOMM* (pp. 187–198). ACM. https://doi.org/10.1145/2619239.2626296
11. Spiteri, K., Urgaonkar, R., & Sitaraman, R. K. (2016). BOLA: Near-optimal bitrate adaptation for online videos. In *IEEE INFOCOM 2016 – The 35th Annual IEEE International Conference on Computer Communications* (pp. 1–9). IEEE. https://doi.org/10.1109/INFOCOM.2016.7524428
12. Yin, X., Jindal, A., Sekar, V., & Sinopoli, B. (2015). A control-theoretic approach for dynamic adaptive video streaming over HTTP. In *Proceedings of the 2015 ACM Conference on Special Interest Group on Data Communication* (pp. 325–338). ACM. https://doi.org/10.1145/2785956.2787486
13. Mao, H., Netravali, R., & Alizadeh, M. (2017). Neural adaptive video streaming with Pensieve. In *Proceedings of the Conference of the ACM Special Interest Group on Data Communication* (pp. 197–210). ACM. https://doi.org/10.1145/3098822.3098843
14. Huang, T., Zhou, C., Zhang, R.-X., Wu, C., Yao, X., & Sun, L. (2019). Comyco: Quality-aware adaptive video streaming via imitation learning. In *Proceedings of the 27th ACM International Conference on Multimedia* (pp. 429–437). ACM. https://doi.org/10.1145/3343031.3351014
15. Zhong, Z., Liu, M., Yang, L., Wang, Y., Xu, Y., & Hwang, J.-N. (2025). Video streaming with Kairos: An MPC-based ABR with streaming-aware throughput prediction. In *Proceedings of the 35th Workshop on Network and Operating System Support for Digital Audio and Video*. ACM. https://doi.org/10.1145/3712678.3721886
16. Medvetskyi, M., Beshley, M., & Pryslupskyi, A. (2021). Metod upravlinnia yakistiu spryiniattia posluh dlia prohramno-konfihurovanykh merezh, osnovanykh na namirakh [A quality of experience management method for intent-based software-defined networks]. *Infocommunication Technologies and Electronic Engineering, 1*(1), 76–85. https://ena.lpnu.ua/handle/ntb/57485
17. Medvetskyi, M., Beshley, M., & Beshley, H. (2023). Polipshennia yakosti spryiniattia video v bezprovidnykh prohramno-konfihurovanykh merezhakh z vykorystanniam multypidkliuchennia [Enhancing video quality in wireless software-defined networks using multi-connection]. *Infocommunication Technologies and Electronic Engineering, 3*(2), 1–11. https://doi.org/10.23939/ictee2023.02.001
18. Pelekh, P. (2024). Otsinka QoE na osnovi vymiriuvannia QoS dlia video realnoho chasu u bezprovidnykh merezhakh [QoE estimation based on QoS measurement for real-time video in wireless networks]. *Herald of Khmelnytskyi National University. Technical Sciences, 3*(2)(337), 237–245. https://doi.org/10.31891/2307-5732-2024-337-3-35
19. Nosek, B. A., Ebersole, C. R., DeHaven, A. C., & Mellor, D. T. (2018). The preregistration revolution. *Proceedings of the National Academy of Sciences, 115*(11), 2600–2606. https://doi.org/10.1073/pnas.1708274114
20. Recht, B., Roelofs, R., Schmidt, L., & Shankar, V. (2019). Do ImageNet classifiers generalize to ImageNet? In *Proceedings of the 36th International Conference on Machine Learning* (PMLR Vol. 97, pp. 5389–5400). https://proceedings.mlr.press/v97/recht19a.html
21. Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics, 6*(2), 65–70. https://www.jstor.org/stable/4615733
22. Efron, B., & Tibshirani, R. J. (1993). *An introduction to the bootstrap*. Chapman & Hall.
23. Cameron, A. C., Gelbach, J. B., & Miller, D. L. (2008). Bootstrap-based improvements for inference with clustered errors. *The Review of Economics and Statistics, 90*(3), 414–427. https://doi.org/10.1162/rest.90.3.414
24. Piaggio, G., Elbourne, D. R., Pocock, S. J., Evans, S. J. W., & Altman, D. G. (2012). Reporting of noninferiority and equivalence randomized trials: Extension of the CONSORT 2010 statement. *JAMA, 308*(24), 2594–2604. https://doi.org/10.1001/jama.2012.87802
25. Schultzberg, M., Ankargren, S., & Frånberg, M. (2024). *Risk-aware product decisions in A/B tests with multiple metrics*. arXiv. https://arxiv.org/abs/2402.11609
26. Netravali, R., Sivaraman, A., Das, S., Goyal, A., Winstein, K., Mickens, J., & Balakrishnan, H. (2015). Mahimahi: Accurate record-and-replay for HTTP. In *2015 USENIX Annual Technical Conference (USENIX ATC 15)* (pp. 417–429). USENIX Association. https://www.usenix.org/conference/atc15/technical-session/presentation/netravali
27. Koenker, R., & Bassett, G., Jr. (1978). Regression quantiles. *Econometrica, 46*(1), 33–50. https://doi.org/10.2307/1913643
28. Kuleshov, V., Fenner, N., & Ermon, S. (2018). Accurate uncertainties for deep learning using calibrated regression. In *Proceedings of the 35th International Conference on Machine Learning* (PMLR Vol. 80, pp. 2796–2804). https://proceedings.mlr.press/v80/kuleshov18a.html
29. Huang, T.-Y., Handigol, N., Heller, B., McKeown, N., & Johari, R. (2012). Confused, timid, and unstable: Picking a video streaming rate is hard. In *Proceedings of the 2012 Internet Measurement Conference* (pp. 225–238). ACM. https://doi.org/10.1145/2398776.2398800
30. Li, Z., Aaron, A., Katsavounidis, I., Moorthy, A., & Manohara, M. (2016, June 6). *Toward a practical perceptual video quality metric*. Netflix Technology Blog. https://medium.com/netflix-techblog/toward-a-practical-perceptual-video-quality-metric-653f208b9652
31. International Telecommunication Union. (2017). *Parametric bitstream-based quality assessment of progressive download and adaptive audiovisual streaming services over reliable transport* (ITU-T Recommendation P.1203). https://www.itu.int/rec/T-REC-P.1203-201710-I/en
32. Robitza, W., Göring, S., Raake, A., Lindegren, D., Heikkilä, G., Gustafsson, J., List, P., Feiten, B., Wüstenhagen, U., Garcia, M.-N., Yamagishi, K., & Broom, S. (2018). HTTP adaptive streaming QoE estimation with ITU-T Rec. P.1203: Open databases and software. In *Proceedings of the 9th ACM Multimedia Systems Conference* (pp. 466–471). ACM. https://doi.org/10.1145/3204949.3208124

::: {custom-style="_UDK-en"}
P. Makohon
:::

::: {custom-style="Txt_t"}
Lviv Polytechnic National University, Lviv, Ukraine
:::

::: {custom-style="Zag_4"}
VIDEO BITRATE CONTROL ON RISK-WEIGHTED QUANTILE SCENARIOS: A PRE-SPECIFIED EVALUATION IN A BROWSER
:::

::: {custom-style="Txt_p"}
**Relevance.** Adaptive bitrate (ABR) algorithms for video streaming are usually evaluated in simulators on the data they were tuned on. **Aim and method.** The aim is to develop an ABR controller for the DASH player dash.js and to test its advantage under a pre-specified protocol on unused data. The paper proposes FC-ABR (Forecast-Calibrated ABR), which combines a calibrated quantile forecast of network capacity, receding-horizon planning over three quantile scenarios with weights 0.5, 0.3 and 0.2, a model of the dash.js 4.7.4 player and a start-up ramp rule. FC-ABR was compared with two classical algorithms (ThroughputRule, BOLA) and two intelligent ones (RobustMPC, Fugu) on 6,000 windows of Puffer network traces from 10 months of 2025–2026 that were not used in development; each window was played by all algorithms in a Chromium browser over a network emulator (30,000 sessions) and in a simulator. **Novelty.** Model predictive control over quantile scenarios is improved; to the author's knowledge, this is the first ABR study in which one decision rule for both the simulator and the browser was fixed before the data were drawn, with the result unsealed once and confirmed by an independent recomputation. **Main results.** In the browser FC-ABR won on all 10 primary hypotheses with Holm correction (minimum reliability margin 8.24 against a threshold of 2.81; 11.42 against 4 in the simulator) and met all 12 non-inferiority checks. Quality of experience (QoE) by the Yin model is higher by 7.5, 9.5, 17.1 and 12.3%, and mean picture quality by the VMAF metric by 2.82, 4.03, 2.60 and 0.64 points. At least one stall occurs in 13.7% of sessions against 29.3, 29.3, 44.2 and 46.3%. **Practical value.** The controller plugs into dash.js as a custom rule without changing the player code; a decision typically takes 24 ms. Limits of the result: against BOLA the stall count is shown only to be not worse; start-up is 0.07 s slower than with the dash.js rules and, in the worst 1% of sessions, 1.18 s longer than with ThroughputRule; no start-up advantage over RobustMPC and Fugu is claimed; delivered bitrate is 0.5% lower than with Fugu and data volume 0.8% higher than with BOLA; re-weighted to the natural network mix (4% slow instead of 50% in the sample), the gain over the dash.js rules is 0.7–1.1% of QoE; the non-inferiority margins were set after a preliminary experiment; the evidence comes from emulation with one video title, without viewers.
:::

::: {custom-style="Txt_p"}
***Keywords:*** adaptive streaming, DASH, dash.js, quality of experience, throughput prediction, MPC, non-inferiority testing.
:::

::: {custom-style="Txt_w"}
**Дослівний україномовний варіант англомовної анотації (для редакції).** **Актуальність.** Алгоритми адаптивного керування бітрейтом (adaptive bitrate, ABR) потокового відео зазвичай оцінюють у симуляторах на даних, на яких їх налаштовано. **Мета і метод.** Мета – розробити контролер ABR для програвача DASH dash.js і перевірити його перевагу за наперед зафіксованим протоколом на невикористаних даних. Запропоновано контролер FC-ABR (Forecast-Calibrated ABR), у якому поєднано калібрований квантильний прогноз пропускної здатності, планування з рухомим горизонтом на трьох квантильних сценаріях з вагами 0,5; 0,3; 0,2, модель програвача dash.js 4.7.4 і правило розгону на початку сеансу. Порівняння з двома класичними алгоритмами (ThroughputRule, BOLA) і двома інтелектуальними (RobustMPC, Fugu) виконано на 6000 вікнах мережевих трас Puffer за 10 місяців 2025–2026 рр., не використаних під час розроблення; кожне вікно відтворено всіма алгоритмами в браузері Chromium через емулятор мережі (30 000 сеансів) і в симуляторі. **Новизна.** Удосконалено прогнозне керування на квантильних сценаріях; уперше, наскільки відомо автору, у задачі ABR єдиний для симулятора і браузера критерій зафіксовано до отримання даних, а результат розпечатано один раз і підтверджено незалежним перерахунком. **Основні результати.** У браузері FC-ABR виграв за всіма 10 первинними гіпотезами з поправкою Холма (найменший запас надійності 8,24 за порогу 2,81; у симуляторі 11,42 за порогу 4) і виконав усі 12 перевірок неменшовартісності. Якість сприйняття (QoE) за моделлю Інь вища на 7,5; 9,5; 17,1 і 12,3 %, середня якість зображення за метрикою VMAF – на 2,82; 4,03; 2,60 і 0,64 бала. Хоча б одну зупинку мають 13,7 % сеансів проти 29,3; 29,3; 44,2 і 46,3 %. **Практичне значення.** Контролер підключається до dash.js як власне правило без зміни коду програвача; рішення в типовому випадку ухвалюється за 24 мс. Межі результату: проти BOLA за зупинками показано лише «не гірше»; запуск на 0,07 с повільніший, ніж у правил dash.js, а в найгіршому 1 % сеансів на 1,18 с довший, ніж у ThroughputRule; перевага за запуском над RobustMPC і Fugu не стверджується; доставлений бітрейт на 0,5 % нижчий, ніж у Fugu, обсяг даних на 0,8 % більший, ніж у BOLA; за природної суміші мереж (4 % повільних замість 50 % у вибірці) перевага над правилами dash.js становить 0,7–1,1 % QoE; межі неменшовартісності встановлено після попереднього експерименту; результати отримано в емуляції з одним відеорядом, без глядачів.
:::

::: {custom-style="Txt_w"}
**Інформація про авторів:**
:::

::: {custom-style="Txt_w"}
**Макогон [ПОТРІБНІ ДАНІ: ім'я та по батькові повністю]**, [ПОТРІБНІ ДАНІ: науковий ступінь, вчене звання / посада], кафедра [ПОТРІБНІ ДАНІ: назва кафедри]. Email: [ПОТРІБНІ ДАНІ: e-mail]; https://orcid.org/[ПОТРІБНІ ДАНІ: ORCID]
:::

::: {custom-style="Txt_w"}
**Цитування за ДСТУ:** Макогон П. Керування бітрейтом відео на зважених за ризиком квантильних сценаріях: попередньо зафіксована перевірка в браузері. *Український журнал інформаційних технологій*. Рік, т. X, № X. С. XX–XX.
:::

::: {custom-style="Txt_w"}
**Citation APA:** Makohon, P. (Year). Video bitrate control on risk-weighted quantile scenarios: A pre-specified evaluation in a browser. *Ukrainian Journal of Information Technology, X*(X), XX–XX. https://doi.org/10.23939/ujitXXXX.XX.XX
:::
