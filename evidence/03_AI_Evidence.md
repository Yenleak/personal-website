# 03 · AI Evidence

**Student:** Yenglik Sailaukhan · Information Systems, SITE, KBTU  
**Course:** Software Engineering — TSIS #01 (personal website through a documented vibe-coding workflow)  
**Live site:** https://yenglik-sailaukhan.freedev.app · **Repository:** https://github.com/Yenleak/personal-website  
**Period:** 1–5 December 2026  
**Vibe-coding platform used:** **Bolt.new** (free plan, no subscription bought)

## How to read this document

- The brief asks for *exact prompts and complete responses for at least 6 meaningful exchanges, plus my evaluation*. This document contains **9 exchanges** covering planning, requirements, implementation, debugging, refactoring, testing, review and deployment.
- **Prompts** are copied exactly as I typed them (in Kazakh, with my original spelling). **Responses** are copied from the chat; where a long step-by-step list inside a response is shortened, the block is labelled **[shortened]**, and the complete, unedited text of every Claude response is in the chat export (Appendix B). Background tool activity (file edits, test runs, web searches) is summarised in one line in *italics* under each response; the produced files are in the repository.
- Where my prompt contained long passages from copyrighted works (two novel excerpts and a full poem by M. Makatayev), those passages are replaced by *[…omitted: copyrighted text…]* so that this document does not republish them. They are visible in the original chat export (Appendix B).
- Screenshots of Bolt.new are in Appendix A and in `evidence/screenshots/`.

## Tools and models

| Tool | Model | Used for |
|------|-------|----------|
| Claude (claude.ai, agent mode with file and browser-testing tools) | Claude Opus 5.5 | Planning, requirements, design documents, code review and fixes, translations, tests, deployment help |
| Bolt.new (free plan, Standard agent) | not shown in the Bolt interface | Generating the first version of the website |
| Claude sub-agent (independent reviewer, read-only) | Claude Opus 5.5 | Agentic code review (Task 07) |

## Summary of exchanges

| # | Date | Phase | Tool | What I asked | Outcome |
|---|------|-------|------|--------------|---------|
| 1 | 01.12 00:40 | Planning | Claude | Explain the whole assignment from the slide photos | Full task breakdown, list of missing slides |
| 2 | 01.12 00:46 | Planning | Claude | Which vibe-coding platform, what do I do now | Bolt.new chosen; questionnaire; accounts |
| 3 | 01.12 02:03 | Requirements & design | Claude | My answers → write T1–T3 and the Bolt prompt | Requirements, privacy, design docs, initial prompt |
| 4 | 01.12 02:15 | Implementation | Bolt.new | Exact initial prompt | First version of the site (then token limit) |
| 5 | 01.12 02:52 | Debugging | Claude | Here is the Bolt ZIP | 2 real bugs reproduced and fixed, clean-up, commits |
| 6 | 03.12 23:44 | Refactoring & content | Claude | Add books, songs, background, quote | "My world" section, original background, copyright decisions |
| 7 | 04.12 00:20 | Testing | Claude | Do Tasks 06 and 07, explain push | 19 automated tests, traceability table |
| 8 | 04.12 00:25 | Review (agentic) | Claude sub-agent | Independent code review prompt | 14 findings: 11 accepted, 1 corrected, 1 rejected |
| 9 | 04.12 12:15 | Deployment debugging | Claude | Why is the File Manager still empty? | Root cause (InfinityFree incident), workaround, backup plan |

## AI-use record

| # | Tool and date | Prompt summary | Output used | Problems found | Changes made | Verification sources |
|---|---------------|----------------|-------------|----------------|--------------|----------------------|
| 1 | Claude, 01.12 | Explain the assignment from 32 slide photos | Task breakdown and plan | Some slides missing (01/02 files, Agile) | Asked the teacher; later got the full brief PDF | Comparison with the slide photos and the full brief |
| 2 | Claude, 01.12 | Choose a platform, what to do first | Bolt.new choice, questionnaire | — | — | Bolt.new, Lovable, v0 pricing pages |
| 3 | Claude, 01.12 | Write T1–T3 and the Bolt prompt from my answers | docs/01–03, diagrams, initial prompt | UNT certificate is a document with scores | Excluded it; no login | My own answers; brief privacy rules; rendered Mermaid |
| 4 | Bolt.new, 01.12 | Exact initial prompt (10 223 characters) | First version: 11 files | Kazakh not restored; banner always visible; switcher hidden on phone; Bolt branding/packages; token limit | Kept unchanged in git, fixed in later commits | Bolt preview; headless Chrome reproduction |
| 5 | Claude, 01.12 | Clean and fix the Bolt ZIP | Fixed i18n.js/CSS, photos, translations, 9 commits | Header overflow in Kazakh at 1024 px | Menu below 1200 px | Screenshot at 5 widths; my Kazakh review |
| 6 | Claude, 03.12 | Add books, songs, plays, background, quote | "My world" section, SVG background | Covers, e-books, poem text, posters are copyrighted; 3 song titles unconfirmed | Original CSS covers, notes, search links | Web search of song listings; copyright terms (author death dates) |
| 7 | Claude, 04.12 | Do testing; explain push | tests/run_tests.py, traceability table | T01 failed for the last section (test logic) | Test corrected, reason documented | 19/19 automated tests; live-site screenshots |
| 8 | Claude sub-agent, 04.12 | Independent code review with full context | 11 accepted fixes | R-07 fix would pop up the skip link; R-14 fragile | R-07 corrected, R-14 rejected | Each finding reproduced in Chrome |
| 9 | Claude, 04.12 | Why the File Manager is empty | Steps + backup plan | InfinityFree incident for new accounts | Waited/tried steps, uploaded when it recovered | InfinityFree forum and status page; live site |

---

## Exchange 1 — Planning: understanding the assignment

**Tool / model:** Claude, Claude Opus 5.5 · **Date:** 1 December 2026, 00:40

**Exact prompt** (sent with 32 photos of the lecture slides):

> міне, енді бәрі толық. Маған тапсырманы тоолық түсіндіріп берші. Не істеуім керек басынан бастап. Суреттерді толық саралап шық

**Complete response:** **[shortened]**

> **TSIS #01: Software Engineering, тапсырманың толық түсіндірмесі**
>
> **1. Жалпы мағынасы.** Өзің туралы түпнұсқа жеке веб-сайт жасап, оны интернетке жариялауың керек. Сайтты vibe coding арқылы, яғни AI көмекшісімен жасайсың. Бірақ бағаланатын нәрсе тек сайт емес, бүкіл инженерлік процесс: талаптар → дизайн → код → тестілеу → AI шолуы → жариялау. Әр қадам құжатталып, бір-бірімен байланысты болуы керек («traceable engineering process»).
>
> **2. Негізгі ережелер.** Мазмұны (сайтта не болуы керек): ҚБТУ-дағы білімің және мамандығың; бұрынғы мектебің; қызығушылықтарың, жетістіктерің; өткен пәндерің; сабақтан тыс іс-шаралар; болашақ жоспарларың. Ақпарат шынайы болуы керек, бірақ тек жариялауға қарсы емес нәрселеріңді ғана бересің. Мыналарды жариялауға болмайды: жеке идентификаторлар (ЖСН, студенттік ID нөмірі т.б.), үй мекенжайы, телефон нөмірі, бағалар, құжаттар.
> Тілдер: міндетті — қазақ, орыс, ағылшын; сайт компьютерде де, телефонда да толық жұмыс істеуі керек. Қосымша тілдер (жапон, қытай, француз, түрік, итальян) құпталады, бірақ міндетті емес. Ана тілің қазақ та, орыс та болмаса, оның орнына өз ана тіліңді қолдана аласың.
> Хостинг және домен: InfinityFree тегін хостингі мен тегін субдоменін қолданасың (мысалы StudentID.freedev.app). Хост та, домен де сатып алма! Кез келген CSS фреймворкін қолдануға болады: Bootstrap, Tailwind, Bulma, Materialize.
> Vibe coding платформасы: кез келгенін қолдана аласың (Bolt.new, Lovable, v0, Replit, Windsurf т.б.). Жазылым сатып алма. Тегін токендерді үнемдеп, тиімді пайдалан.
> Авторизация (міндетті емес): логин жасасаң, ол нақты қауіпсіз болуы керек және threat model жазылуы керек. Нақты қол жеткізуді бақыламайтын «бет үшін ғана» логин парағына балл берілмейді. Жеке фото немесе құпия контент тек авторизацияланған бөлікте сақталады. Анимациялар құпталады.
> Академиялық адалдық: жеке орындайсың; әр талапқа, дизайн шешіміне, әр мәлімдемеге және кодтың әр жолына өзің жауап бересің; көшірме жасама — бірдей немесе өте ұқсас сайттардың екі авторы да курстан құлатылады.
> Дизайн үлгілері: lexfridman.com — қарапайым навигация, тақырыптарды топтастыру, жұмыстары мен қызығушылықтарына тікелей сілтемелер; mihaileric.com — қысқа әрі кәсіби «мен кіммін» блогы. Екеуі де минималистік, мәтінге негізделген сайттар.
>
> **3. Тапсырмалар қадам бойынша.**
> **T1. Талаптар базасы және Agile жоспар:** код генерацияламас бұрын аудитория, пайдаланушы мақсаттары, scope, шектеулер, тәуекелдер, exclusions анықта; кемінде 8 функционалдық және 6 функционалдық емес талап (responsiveness, usability, accessibility, privacy, security, performance, maintainability). ⚠️ Agile жоспар бөлігінің жалғасы суретте жоқ.
> **Task 02. Мазмұн, құпиялылық және этика:** үш тілге content inventory; әр фото, иконка, сертификат пен сыртқы элементтің көзі мен иесі; әр жеке мәліметті public / private / omitted деп жікте; басқа адам туралы ақпаратқа рұқсат ал; privacy және ethical risk assessment (oversharing, copyright, false claims, bias, account security); артық жеке деректі ашпайтын байланыс тәсілі.
> **Task 03. Бағдарламалық дизайн және UML:** sitemap; компьютер мен мобильді wireframe; PlantUML немесе Mermaid-пен 1 use-case/sequence және 1 component/class диаграммасы; архитектура, навигация, тіл ауыстыру механизмі, сақтау тәсілі; кемінде 2 дизайн шешімі мен trade-off; қайта қолданылған компоненттің лицензиясы.
> **Task 04. Vibe-coded іске асыру:** AI-мен бірінші нұсқа, дәл бастапқы промпт пен бірінші нәтижені сақта; семантикалық HTML, maintainable CSS, JS/PHP; мағыналы коммиттері бар репозиторий; README.md және AGENTS.md; генерацияланған файлдарды тексеріп, қолданылмайтын код, placeholder, ойдан шығарылған мәлімдемелер, құпия кілттер мен керексіз пакеттерді алып таста.
> **Task 05. Үш тілді тәжірибе:** беттің тілін дұрыс жариялап, UTF-8; қазақ әріптерін жарияланған сайтта тексер; аудармаларды өзің тексер.
> **Task 06. Тестілеу:** requirements traceability table; кемінде 12 тест (навигация, үш тілге ауысу, responsive layout, сілтемелер, формалар, accessibility, браузер үйлесімділігі, қателерді өңдеу, жарияланған сайт).
> **Task 07. AI workflow және agentic review:** кемінде 6 мағыналы AI алмасуды сақта; context engineering қолдан; AI агентінен кодты тексеруін сұрап, әр қорытындыны өзің тексер; кемінде 3 қабылданған, 1 түзетілген және 1 қабылданбаған ұсыныс.
> **Task 08. Жариялау:** InfinityFree аккаунты, тегін субдомен, File Manager/FTP, HTTPS; жарияланған URL-да әр тілді, навигацияны, файлдарды, форманы және мобильді көріністі тексер.
>
> **4. Тапсыру пакеті.** 03_AI_Evidence.pdf (кемінде 6 алмасудың дәл промпттары мен толық жауаптары және бағалау); 04_Demo.txt (HTTPS URL, соңғы коммит идентификаторы, логин болса ғана тест деректері, known limitations). Жеке аккаунттардың, хостингтің, email-дің парольдерін тапсырма. Нөмірлеу 03-тен басталғандықтан, 01_ және 02_ файлдары да бар болуы керек, бірақ олар түсірілмеген — мұғалімнен нақтылап ал.
>
> **5. Суреттерде жоқ бөліктер:** T1 (Agile жоспар), Task 06–08-дің «continues…» слайдтары, 01/02 файлдары, мерзім мен бағалау критерийлері.
>
> **6. Ұсынылатын орындау реті:** мазмұн жинау → T1 → Task 02 → Task 03 → репозиторий, README, AGENTS.md → Task 04 → Task 05 → Task 07 (сөйлесулерді сақтап отыр) → Task 08 → Task 06 → пакетті жинау. Маңызды кеңес: AI-мен сөйлесулеріңді басынан бастап сақтап отыр.
>
> Қай қадамнан бастағың келеді?

**My evaluation:** Very useful. It turned 32 blurry photos into one ordered plan and, importantly, told me which slides were *missing* (the 01_/02_ files, Agile and "continues…" slides) instead of inventing them. I checked the breakdown against the photos myself; it matched. I followed the suggested order.

---

## Exchange 2 — Planning: platform choice and first steps

**Tool / model:** Claude, Claude Opus 5.5 · **Date:** 1 December 2026, 00:46

**Exact prompt:**

> Маған енді сенің көмегің керек. 0-ден бастап маған бұл тапсырманы орындауға көмектес. Менен не керек. Жеке ақпараттарымды толық жібер десең жіберіп бере аламын, ал қалғандарын тоолық өзің орындашы. Вайб-кодингқа қай платформа жаөсы негізі? Қайсысынң токендері көбірек әрі дизайн жағынан да бұл тапсырманы 100 пайыз соңына дейін орындап алып шығуға қайсысы маған көмектесе алады. Мен қазір не істеуім керек

**Complete response:** **[shortened]**

> **Қай платформа жақсы?** Ұсынысым: **Bolt.new**. Себептері: мұғалім оны слайдта атап өтті, сондықтан қабылданбай қалу қаупі жоқ; тегін токен ең көп осында: тегін жоспарда күніне 300K токен, айына 1M токен беріледі; таза HTML/CSS/JS жасай алады — InfinityFree-ге тікелей жүктеуге дәл осы керек; жобаны GitHub-қа қосуға немесе ZIP етіп жүктеп алуға болады. Басқалары тегін жоспарда әлсіздеу: Lovable-да күніне 5 build кредиті ғана (айына 30-ға дейін), v0-де күнделікті 7 хабарлама лимиті бар және ол React/Next.js-ке бейімделген.
>
> **Жұмысты қалай бөлеміз.** Bolt.new-ді тек бірінші нұсқаны генерациялауға қолданасың (Task 04 мұны талап етеді), ал қалғанының бәрін мен жасаймын: құжаттар, талаптар, UML, промпттар, кодты жетілдіру, үш тілге аудару, тесттер. Біздің осы сөйлесуіміздің өзі де AI evidence болып есептеледі (құрал: Claude, модель: Claude Opus 5.5). Тек бір шарт: evidence-те нақты болған сөйлесулер ғана тұруы керек, ойдан құрастыруға болмайды. Мұғалім кез келген жолды сұрауы мүмкін, сондықтан мен жасаған нәрсені қысқаша түсіндіріп отырамын.
>
> | Мен жасаймын | Сен жасайсың |
> |---|---|
> | T1 талаптары, Agile жоспар | Жеке ақпаратыңды жіберу |
> | Content inventory, risk assessment | Аккаунттар ашу (GitHub, Bolt, InfinityFree) |
> | Sitemap, wireframe, Mermaid диаграммалар | Bolt-қа менің промптымды қойып, нәтижені сақтау |
> | Bolt.new үшін дайын промпт | Файлдарды InfinityFree-ге жүктеу |
> | Сайттың соңғы коды (3 тіл, responsive) | Қазақша аударманы бір қарап шығу |
> | README.md, AGENTS.md | Сайтты телефонда, браузерлерде ашып көру |
> | 12+ тест, traceability table, AI review | Тапсыру |
> | 03_AI_Evidence, 04_Demo.txt | |
>
> **Қазір не істеу керек. 1. Маған мына ақпаратты жібер:** аты-жөнің; ҚБТУ факультеті, мамандығы, курсы, түскен жылы; бітірген мектебің; ана тілің; өткен пәндерің (бағасыз); жетістіктерің; қызығушылықтарың; сабақтан тыс іс-шаралар; болашақ жоспарларың; жобаларың; байланыс тәсілі; ұнайтын түстер; фото қойғың келе ме. 🚫 Жіберме: ЖСН, студенттік ID, телефон, үй мекенжайы, бағалар, кез келген пароль.
> **2. Аккаунттар аш:** github.com, bolt.new (тегін жоспар, ештеңе сатып алма), infinityfree.com.
> **3. Мұғалімнен нақтылап ал:** мерзім, 01_ және 02_ файлдары, кесілген слайдтардың жалғасы.
>
> *(Background: 3 web searches for the current Bolt.new, Lovable and v0 free-plan limits.)*

**My evaluation:** Accepted. The platform choice was based on current free-plan limits (checked on the vendors' pages) and on the teacher naming Bolt.new. The warning not to send ID numbers, phone or grades matched the privacy rules. I liked that it said evidence must be real exchanges only.

---

## Exchange 3 — Requirements and design (T1–T3) and the initial prompt

**Tool / model:** Claude, Claude Opus 5.5 · **Date:** 1 December 2026, 02:03

**Exact prompt:**

> мамандык- Information Systems, почтам- y_sailaukhan@kbtu.kz, өлеңдерім қазір жанымда емес, алдағы уақытта тауып қосармыз, Сайтқа «Жұмыс тәжірибесі: сатушы-консультант» деп қос иа, 5- ол жобада біз барлығымыз бірге жасадық яғни мен бэк бөігіне фронт бөлігіне де ат салыстым. Но топта менің рольім тестинг энд анализинг болды. 6- иа ұнайды, ерекеш етіп жасай бер. Гит акк бар менде- Yenleak гит акк аты. БОЛД НЮҒА КІРДІМ. infinityfree.com ТІРКЕЛДІМ. дедлайн 06.12.2026. 01_, 02_ білген жоқпын қолымда тек саған жіберген фотолар гана бар ақпараттардан, басқа жоқ әлі

*(Context: in the previous message I had sent a Word file with my education, subjects by semester, achievements, interests, plans, colour palette and photos.)*

**Complete response:** **[shortened]**

> Sprint 0 бітті: T1, Task 02 және Task 03 құжаттары дайын, бәрі yenglik-site.zip ішінде. Құжаттар ағылшынша жазылды, өйткені слайдтар мен ҚБТУ ағылшын тілінде жұмыс істейді.
>
> **Не жасалды.** T1: аудитория, мақсаттар, scope, шектеулер, 8 тәуекел, ауқымға кірмейтін нәрселер; 14 функционалдық (8 керек) және 9 функционалдық емес (6 керек) талап, әрқайсысының қабылдау критерийі; Agile жоспар: user stories, 1–6 желтоқсанға бөлінген 4 спринт. Task 02: үш тілдегі content inventory, фотолар тізілімі, public/private/omitted жіктемесі, risk assessment, байланыс тәсілі. Task 03: архитектура, тіл ауыстыру механизмі, 4 дизайн шешімі мен trade-off, wireframe, түс палитрасы (контрасты AA деңгейінен өтеді). 3 Mermaid диаграммасы: sitemap, sequence, component. AGENTS.md, README.md, AI журналы. 6 фото кішірейтілді, метадеректері (GPS т.б.) өшірілді; ҰБТ сертификаты қосылмады.
>
> **Енді сен не істейсің.** 1. Осы чатты сақтап ал. 2. bolt.new-ді ашып, 01_bolt_initial_prompt.md файлының ішіндегінің бәрін бір хабарлама етіп жібер. 3. Промпт пен нәтиженің скриншотын ал. 4. Модель атауы көрінсе, жазып ал. 5. Жобаны ZIP етіп жүктеп ал да, маған жібер. Bolt-та өзің түзетуге тырыспа, токендерің бос кетеді.
>
> **Ескертулер.** Мектебіңнің ресми сайтын таба алмадым. Театрдың өз сайтын да таба алмадым, оның орнына Ticketon афиша бетін қойдым; LEP Club үшін Sxodim беті, BTS үшін ресми bts.ibighit.com. Helping Hands репозиторийі курстасыңдікі — сілтеме қоятыныңды оған айтып қой. Құжаттарды бір рет оқып шық.
>
> *(Background: 7 web searches to verify official links; wrote `docs/01–03`, `diagrams/*.mmd` (rendered and syntax-checked), `prompts/01_bolt_initial_prompt.md`, `AGENTS.md`, `README.md`; resized photos and removed EXIF; contrast ratios computed.)*

**My evaluation:** Accepted with my review. I read the requirements and checked every fact about me. Two decisions I agreed with: the UNT certificate photo was excluded (it is a document with scores) and no login was built (optional, and a fake login gets no credit). The documents were written *before* any code, as the brief requires.

---

## Exchange 4 — Implementation: first version in Bolt.new

**Tool / model:** Bolt.new, free plan, Standard agent (model name not shown in the interface) · **Date:** 1 December 2026, 02:15–02:24

**Exact prompt:** the full text of `prompts/01_bolt_initial_prompt.md` (10 223 characters, 118 lines), pasted as one message. Screenshots of the pasted prompt: Appendix A, figures A1–A8. The file in the repository is the exact text.

**Complete response (as shown by Bolt.new):**

> I'll build the full static site per your brief — plain HTML/CSS/JS, no frameworks, trilingual with Kazakh fallback. Let me set up a task list and start.
> *6 actions taken*
> package.json is now minimal (static dev server only). Now the main HTML file with built-in Kazakh fallback text.
> *todowrite*
> Now the main page with full Kazakh fallback content.
> *write_file*
> HTML is in place. Now the stylesheet.
> *2 actions taken*
> Now the three JavaScript files.
> *4 actions taken*
> Now the three translation files with identical key sets.
> *6 actions taken*
> Adding the missing image-placeholder style, then running verification.
> *edit*
> [X Streaming failed before any output: You've hit the free plan's token limit for this month.]
>
> Saved as **Version 1 — "Build static trilingual website", Dec 01 2:24 AM**. First usable output: Appendix A, figures A9–A10; exported ZIP committed unchanged as commit "feat: add first version generated by Bolt.new (unmodified)".

**My evaluation:** Partly successful. Bolt generated all 11 files with the structure, palette and three JSON dictionaries I asked for, and it followed "no framework". But it used the whole monthly free allowance (1M tokens) on this one prompt and stopped before its own verification. The preview already showed a problem: a yellow "translation file could not be loaded" banner (figure A10). I did not buy a subscription; the rest of the work continued with Claude.

---

## Exchange 5 — Debugging and clean-up of the Bolt output

**Tool / model:** Claude, Claude Opus 5.5 · **Date:** 1 December 2026, 02:52

**Exact prompt:** *(the exported ZIP `project-bolt-sb1-wc1awyxx.zip` attached, no extra text)*

**Complete response:** **[shortened]**

> Сайт дайын деуге болады: жұмыс істейді, үш тілде ауысады, фотоларың қосылды, Bolt-тың қателері түзетілді. Бүкіл жоба git тарихымен бірге yenglik-site-v2.zip архивінде. Сайттың компьютер мен телефондағы түрін preview_v2.png суретінен көре аласың.
>
> **Bolt кодында табылған және түзетілген қателер.** Тілдегі негізгі қате: РУС немесе ENG-ден кейін ҚАЗ-ды бассаң, мәтін орысша не ағылшынша қалып қоятын — қате қайталанып, скриншоты evidence-ке сақталды. Сары жолақ («Тіл файлын жүктеу мүмкін болмады») қате болмаса да үнемі көрініп тұрған — Bolt превьюінде көргенің осы еді. Телефонда тіл батырмалары мәзірдің ішінде жасырылып қалған, ал талап бойынша олар үнемі көрініп тұруы керек. Bolt өз логотипі мен керексіз пакеттерді қосып қойған — алынып тасталды. Қазақша және орысша мәтіндердегі қателер түзетілді («армандаимын», «Габит», «одной из лучших игроком»). Барлығы 9 мағыналы коммит жасалды, Task 04 құжаты (тексеру және debugging журналы) жазылды.
>
> Тексеру нәтижесі: 320, 375, 768, 1024 және 1440 px экрандарда көлденең айналдыру жоқ, консольде қате жоқ. Тіл ауыстыру мен форманың тексеруі автоматты түрде сыналды.
>
> **Сенен не керек.** 1. Сайтты қарап шық (Task 05). 2. GitHub Desktop арқылы жүкте: File → Add local repository → Publish repository, «Keep this code private» белгісін алып таста. Коммиттер сенің атыңмен жазылған, әрқайсысының соңында «Co-Authored-By: Claude» деген жол бар — бұл AI-дың қатысқанын ашық көрсетеді.
>
> *(Background: unpacked the ZIP; reproduced the bugs in headless Chrome on the unmodified Bolt build — after РУС → ҚАЗ the heading stayed "Образование" and the banner had `display:flex` in every state; root causes: `kk.json` never loaded, and CSS `display:flex` overriding the `hidden` attribute; rewrote `js/i18n.js`, fixed CSS, removed `package.json`, `.bolt/`, Bolt `og:image` tags; measured header height at 320–520 px and fixed wrapping; details in `docs/04_implementation_log.md`.)*

**My evaluation:** Accepted after checking. I could see both bugs myself in the Bolt preview (yellow banner; pressing ҚАЗ after РУС did not bring Kazakh back), and the before/after screenshot is in `evidence/bug_bolt_kk_not_restored.png`. I reviewed the Kazakh corrections myself as a native speaker. Lesson: generated code that "looks finished" still had a bug in the main requirement (three languages).

---

## Exchange 6 — Refactoring and new content ("My world")

**Tool / model:** Claude, Claude Opus 5.5 · **Date:** 3 December 2026, 23:44

**Exact prompt** (sent with 3 reference pictures I liked for the background):

> кітаптар- Өлгендер қайтып келмейді, Б Соқпақбаев, цитата- *[…omitted: copyrighted text…]* Ақбілек, Ж Аймауытов, цитата- «Адам тілегенін істеуге ерікті болса, тұрмысы осындай болар ма еді? Біреу ырысты, біреу сорлы болар ма еді? Адамда ерік жоқ. Адам лажсыз елінің тілегіне бағынады...» . Гауһар тас, Д Исабеков, цитата- *[…omitted: copyrighted text…]* осы кітаптарды суреттерімен яғни обложкасымен және толық электронды нұсқаларымен қосып қойсаң керемет болар еді. Әндер- Сәкен Майғазиев- Жүрегімнің ішіндегі жүрегім. Белучи- Көбелек. Жігіттер квартеті- Ерке қыз. Садраддин- Сағыныш, Ана. Абзал Утешов- Кездесіп қалайық. Қайрат Нұртас- Үнсіз жүрек. Ернар амандық- Мені күт. Әзірге осы әндер, әншілердің әндердің аттарын дұрыстап официально берілгендерімен жаз иа. K-дорамалар- Мышь, Потомки солнце, когда жизнь приносить тебе мандарины. Спектакльдер- Қызыл орамалды шынарым, Қоштасқым келмейді, Еңлік-Кебек. (тоже әдемі фотоларымен сал иа афишадагы фотоларымен) Сүйікті дәйексөз: "Арманға жету бір бақыт. Арманның жолында жүрген мың бақыт" : Алдамуратов Жомарт (осы пәннен юеретін преподымыздың айтқан сөзі) ең қатты ұнайтын өлең: М Мақатаев Өз - өзіңді жақсы көр... *[…omitted: full text of the poem (copyrighted)…]* міне осы деректерді әдемілеееп, қатесіз қосшы, және сайтымның артында фоновый фото тұрсыншы әдемі, цветовой палитраға келетіндей. Примерно фотоларды жібердімғо соларды қоя отырып үйлестіріп қойшы пряям эстетичный болып тұратындай. Және тағы идея ана ұнайды деген өлеңімді басты бетке де как то әдемііі шрифтпен қосаң болады или басты бетке емес но әйтеуір бәрі эстетичноо көрінсіншіі әр детальі ерекше болып

**Complete response:** **[shortened]**

> Бәрі қосылды. Жаңа көрінісін preview_v3.png суретінен көре аласың.
>
> **Не қосылды.** Фон: лаванда төбелер, гүлді алқап және күн шығуы; мәтін анық оқылуы үшін үстіне жұқа ақшыл қабат; әр бөлім атауының қасына кішкентай лилия әшекейі. Басты беттегі дәйексөз әдемі қиғаш шрифтпен: «Арманға жету — бір бақыт. Арманның жолында жүрген — мың бақыт». «Менің әлемім» атты жаңа бөлім (үш тілде, мәзірде): 3 кітап, әрқайсысына өзім жасаған түрлі-түсті мұқаба, «Ақбілектің» дәйексөзі толық; 8 ән, әрқайсысының қасында «Тыңдау» батырмасы (YouTube-тан іздейді); ең сүйікті өлеңің, top-3 K-дорама және 3 спектакль (сахна шымылдығы стилінде). Task 02 және Task 03 құжаттары жаңартылды, коммит жасалды.
>
> **Неге кейбірін басқаша жасадым.** Кітаптардың нақты мұқабалары мен театр афишасының фотолары баспалар мен театрдың меншігі, сондықтан олардың орнына өзім түпнұсқа дизайн жасадым. Соқпақбаев пен Исабековтың кітаптары әлі авторлық құқықпен қорғалған, сол себепті олардың толық электронды нұсқасын да, ұзын үзінділерін де сайтқа салмадым; оның орнына әр кітапқа сенің ойыңды бір сөйлеммен жаздым. Ал Жүсіпбек Аймауытов 1931 жылы қайтыс болған, сондықтан «Ақбілек» бүгінде қоғамдық игілік — оның дәйексөзі толық тұр. Мұқағалидың өлеңінің мәтінін де, әндердің сөздерін де жазбадым, себебі олар да қорғалған; тек атауы, авторы, сенің пікірің және оқуға/тыңдауға сілтеме бар. Сен жіберген фон суреттерінің авторлары белгісіз, ал біреуі белгілі мультфильм кейіпкеріне ұқсас, сондықтан солардың стилінде жаңа сурет салдым. Мұғалім Task 02-де copyright-ты бөлек тексереді, сондықтан бұл шешімдердің бәрі құжатқа жазылды.
>
> **Сенен керек 3 нәрсе.** 1. Ұстазың: дәйексөзде «ұстазымның сөзі» деп тұр; Жомарт Алдамұратов келісім берсе, есімін қосамын (Task 02 талабы). 2. Үш ән (Сәкен Майғазиев, Белучи, Қайрат Нұртас) атауын интернеттен растай алмадым; Мұқағалидың өлеңінің авторлығын да тексеріп ал. Жігіттер, Sadraddin, Абзал Утешов пен Ернар Амандықтың әндері расталды. 3. Мәтіндерді оқып шық.
>
> **Жаңартуды қалай саласың.** Хостинг: htdocs → Upload & Unzip → htdocs_upload_v2.zip. GitHub: github_update.zip ішіндегінің бәрін yenglik-site папкаңа көшір → GitHub Desktop → Summary → Commit to main → Push origin.
>
> *(Background: 7 web searches to verify song titles and artists; drew `assets/bg-landscape.svg` (35 KB) in SVG; added `#world` section and translations; screenshots at 1440 and 390 px; updated `docs/02` and `docs/03`.)*

**My evaluation:** Partly accepted, partly changed my mind. I wanted real book covers, full e-books, poster photos and the full poem. The AI explained that this would copy other people's work, and that Task 02 checks copyright. I agreed: the original CSS covers and the background drawn in SVG look good and are mine. One thing I still had to do myself: check three song titles it could not confirm, and ask my teacher before showing his name.

---

## Exchange 7 — Testing (Task 06)

**Tool / model:** Claude, Claude Opus 5.5 · **Date:** 4 December 2026, 00:20

**Exact prompt:**

> иа сен орындай бер, маған қалай пуш жасауды түсіндір

**Complete response** (two messages: instructions first, then the result):

> **GitHub-қа push жасау (5 минут).** 1. github_update.zip → «Извлечь в github_update\» → Ctrl + A → Ctrl + C → yenglik-site папкасына Ctrl + V → «Заменить». 2. GitHub Desktop → Changes → Summary: `feat: add "My world" section, quote and background illustration` → Commit to main → Push origin → коммиттер саны 10 болғанын тексер. Changes тізімі бос болса: Repository → Show in Explorer. Мен осы уақытта Task 06 мен Task 07-ні бастадым.
>
> Task 06 пен Task 07 дайын. Барлық өзгеріс github_update_v2.zip және htdocs_upload_v3.zip архивтерінде.
> **Task 06: тестілеу ✅** 19 автоматты тест жазылды (тапсырма 12 талап етеді), 19-ы да өтті: навигация, үш тілге ауысу, 5 экран өлшеміндегі көрініс, сілтемелер, форма, accessibility, қателерді өңдеу, құпиялылық және жылдамдық. Traceability кестесінде әр қабылдау критерийі нақты бір тестке байланыстырылды. Жарияланған сайтқа қатысты 4 тест пен 3 қолмен тексеру сайт хостингке шыққан соң толтырылады.
> **Task 07: AI agentic review ✅** Кодты бөлек AI агенті тексерді: ол кодты жазбаған, тек оқи алатын көшірмені алды және талаптар мен ережелер толық берілді. Агент 14 мәселе тапты. Әр мәселені браузерде өзім қайталап, растадым — мысалы, i18n.js жүктелмесе бүкіл сайт жасырынып қалатыны расталды, менің тесттерім мұны байқамаған еді. Нәтиже: 11 қабылданды, 1 түзетілді, 1 қабылданбады. CSP қосылды, қате хабарламасы үш тілде шығады, форма жазылған мәтінді өшірмейді. Репозиторийде қазір 13 коммит.
>
> *(Background: wrote `tests/run_tests.py` (headless Chrome, 5 viewports × 3 languages), first run 16/17 — T01 failed because the last section cannot scroll to the top; the test was corrected, then 17/17; after review fixes 19/19; generated `docs/06_test_report.md` with the traceability table.)*

**My evaluation:** **[shortened]** Accepted. The tests are repeatable (`python3 tests/run_tests.py`), and one test was honestly reported as failing first (T01) and then the *test* (not the site) was corrected with a reason. The live-site checks were done later by me on the real URL and phone (Appendix A, D2/D3/M2).

---

## Exchange 8 — Agentic code review (Task 07)

**Tool / model:** Claude sub-agent (general-purpose, independent context, read-only snapshot), Claude Opus 5.5 · **Date:** 4 December 2026, 00:25

**Exact prompt** — see `docs/07_ai_review.md` §2 (context engineering: repository map, constraints, path to requirements with FR/NFR IDs, privacy rules, required output format, read-only snapshot).

**Complete response** — 14 findings (R-01 … R-14) plus a "checked and fine" list; stored in `evidence/07_review_agent_report.md`.

**My evaluation:** Every finding was reproduced before changing code (`docs/07_ai_review.md` §3). **11 accepted** (e.g. R-01: one failed script hid the whole page — confirmed with a `TypeError`; R-06: white text on light book covers had contrast 1.5:1), **1 corrected** (R-07: keep reduced-motion fix, but focus the header link instead of the skip link, which would pop up on screen), **1 rejected** (R-14: reading the email address from the first `mailto:` link is more fragile than the duplication it removes). The reviewer found real problems my tests missed, but not all of its fixes were good — that is why verification matters.

---

## Exchange 9 — Deployment debugging (Task 08)

**Tool / model:** Claude, Claude Opus 5.5 · **Date:** 4 December 2026, 12:15

**Exact prompt** (with a screenshot of the empty File Manager):

> неге әлі шығып тұрған жоок

**Complete response:**

> Бұл сенің қатең емес, InfinityFree-дің ақауы әлі түзелмеген. Форумды қарап шықтым, сенің жағдайың нақты сипатталған: Control Panel істемей тұрғанда жаңа аккаунттарға FTP мен File Manager автоматты түрде қосылмайды. Сенің аккаунтың дәл сол ақау кезінде ашылды. Сондықтан File Manager бос көрінеді, ал FTP «530» қатесін береді. Қазір басқа қолданушыларда да осындай мәселе бар.
>
> **Қазір байқап көретін 2 нәрсе.** 1. Control Panel-ді бір рет ашу: көп қолданушыға Client Area → Hosting Account → Control Panel арқылы панельді бір рет ашу көмектескен, бұл FTP-ді қайта іске қосады; сосын бір минут күтіп, File Manager-ді қайта ашу керек. 2. Хостинг паролін жаңарту: оны Control Panel ішінен емес, Client Area → Hosting Account → Account Settings → Hosting Account Password → Update Password арқылы өзгерту керек, сосын 15–30 минут күту керек.
>
> **Сақтандыру жоспары.** Скриншоттар: File Manager-дің бос беті, FileZilla-дағы «530» қатесі, «Control Panel unreachable» хабарламасы — 04_Demo.txt-тегі «known limitations» бөліміне дәлел. Резерв мекенжай: GitHub Pages (Settings → Pages → main / root). Мұғалім InfinityFree-ді талап етеді, сондықтан негізгі мақсатымыз әлі сол; 5 желтоқсан кешіне дейін түзелмесе, GitHub Pages мекенжайын тапсырып, ақауды скриншоттармен көрсетеміз.
>
> *(Background: 1 web search of the InfinityFree status page and support forum.)*

**My evaluation:** Accepted. After I tried the suggested steps, the File Manager started showing `htdocs` a few minutes later; I used **Upload & Unzip**, and the site went live at https://yenglik-sailaukhan.freedev.app. The screenshots of the outage are kept as evidence. Earlier the AI had also stopped me from running a FileZilla installer that Windows SmartScreen blocked and that can include bundled offers, and suggested the plain ZIP version instead — a good security habit.

---

## Overall evaluation

- **What worked:** writing requirements and design *before* generating code; giving every AI tool full context (requirements IDs, constraints, file structure) instead of vague prompts; keeping the first Bolt output unchanged in git so every later fix is traceable; verifying each AI claim (bugs reproduced in a browser, links and song titles searched, contrast measured).
- **Where the AI was wrong or limited:** Bolt.new's first version had two functional bugs in the main requirement and ran out of free tokens; the review agent proposed one harmful and one fragile fix; the AI could not confirm three song titles and correctly said so instead of guessing.
- **What I decided myself:** what personal data to publish (no date of birth, no UNT certificate, no teacher name without permission), the visual style, the final Kazakh wording, and accepting or rejecting each review finding.
- **Responsibility:** I reviewed the requirements, content and translations and I am responsible for every claim and line of code in the submission. Commits that the AI prepared carry a `Co-Authored-By: Claude` line so AI assistance is visible in the history.

---

## Appendix A — Screenshots

Files in `evidence/screenshots/` (also embedded below in the PDF version).
