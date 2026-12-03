# Task 02. Content, Privacy and Ethics

**Project:** Personal website of Yenglik Sailaukhan
**Version:** 1.0, 1 December 2026

---

## 1. Content inventory (all three languages)

Status legend: ✅ ready · ✍️ draft, needs my review · ⏳ planned.
Full text for every item lives in `content/kk.json`, `content/ru.json`, `content/en.json` under the key shown. Kazakh is the source language (my native language); Russian and English are translated and reviewed by me.

| ID | Section | Item (JSON key) | Kazakh (KK) | Russian (RU) | English (EN) | Source |
|----|---------|-----------------|-------------|--------------|--------------|--------|
| C-01 | Header | Name `hero.name` | Еңлік Сайлаухан | Енлик Сайлаухан | Yenglik Sailaukhan | Me |
| C-02 | Header | Navigation labels `nav.*` | Мен туралы, Білім, Жолым, Жетістіктер, Тәжірибе, Қызығушылықтар, Жоспарлар, Байланыс | Обо мне, Образование, Мой путь, Достижения, Опыт, Интересы, Планы, Контакты | About, Education, Journey, Achievements, Experience, Interests, Plans, Contact | Me |
| C-03 | About | Tagline and short intro `hero.tagline`, `about.text` | ✍️ | ✍️ | ✍️ | My answers (questionnaire) |
| C-04 | Education | KBTU block `edu.kbtu.*` | ҚБТУ, Ақпараттық технологиялар және инженерия мектебі, «Ақпараттық жүйелер», 2024 – қазір, 3-курс, толық мемлекеттік грант | КБТУ, Школа информационных технологий и инженерии, «Информационные системы», 2024 – н.в., 3 курс, полный государственный грант | KBTU, School of Information Technology and Engineering, Information Systems, 2024 – present, 3rd year, full state grant | Me |
| C-05 | Education | School block `edu.school.*` | Нұрбапа Өмірзақов атындағы орта мектеп, Қаратоған ауылы, Райымбек ауданы, Алматы облысы, 2013–2024 | Средняя школа имени Нурбапы Омирзакова, с. Каратоган, Райымбекский район, Алматинская область, 2013–2024 | Nurbapa Omirzakov Secondary School, Karatogan village, Raiymbek district, Almaty region, 2013–2024 | Me |
| C-06 | Education | Completed subjects, semesters 1–5 `courses.s1…s5` (29 subjects, names only, no grades) | ✍️ translated | ✅ (original list is in Russian) | ✍️ translated | My KBTU subject list (screenshots) |
| C-07 | Journey | Six photo captions `journey.p1…p6` + alt texts | ✍️ | ✍️ | ✍️ | Me |
| C-08 | Achievements | 5 items `achievements.*` | ✍️ | ✍️ | ✍️ | Me |
| C-09 | Experience | Mentor, Helping Hands, sales consultant `experience.*` | ✍️ | ✍️ | ✍️ | Me |
| C-10 | Interests | 8 interest cards `interests.*` | ✍️ | ✍️ | ✍️ | Me |
| C-11 | Plans | Future plans `plans.*` | ✍️ | ✍️ | ✍️ | Me |
| C-12 | Contact | Labels, form labels, validation messages `contact.*`, `form.*` | ✍️ | ✍️ | ✍️ | Me |
| C-13 | Footer | Copyright line, "made with" note `footer.*` | ✍️ | ✍️ | ✍️ | Me |
| C-14 | 404 page | Message and link `notfound.*` (trilingual on one page) | ✍️ | ✍️ | ✍️ | Me |
| C-15 | Poems | One of my poems | ⏳ | ⏳ | ⏳ | Future enhancement (X5) |
| C-16 | Hero | Favourite quote `hero.quote`, `hero.quoteBy` | ✍️ | ✍️ | ✍️ | Words of my Software Engineering teacher (attributed as "my teacher"; name added only with his permission) |
| C-17 | My world | Books: titles, authors, my short notes `world.b1…b3` | ✍️ | ✍️ | ✍️ | Me |
| C-18 | My world | Excerpt from *Akbilek* `world.b1.quote` | ✅ original Kazakh | ✍️ translated | ✍️ translated | Zh. Aimauytov, 1927; author died 1931 → public domain in Kazakhstan (life + 70 years) |
| C-19 | My world | 8 favourite songs: title + artist + YouTube search link | ✅ | ✅ (proper names) | ✅ (proper names) | Me; titles checked against public listings |
| C-20 | My world | Favourite poem: title, author, my note `world.poem*` | ✍️ | ✍️ | ✍️ | Me (no poem text reproduced) |
| C-21 | My world | Top-3 K-dramas, 3 plays `world.d*`, `world.p*` | ✍️ | ✍️ | ✍️ | Me |

All rows marked ✍️ become ✅ only after I personally read the final string in that language on the deployed site (Task 05 rule: untranslated or misleading text counts as an incomplete requirement).

## 2. Asset register (photos, icons and external items)

| ID | Asset | File | Source / creator | Owner and rights | Permission | Notes |
|----|-------|------|------------------|------------------|-----------|-------|
| A-01 | Primary school photo | `assets/img/01-primary-school.jpg` | Family photo | Me (depicted); photo taken by a family member | Family consent ✅ | Resized, EXIF removed |
| A-02 | Senior school photo | `02-senior-school.jpg` | Selfie | Me | Own work ✅ | Resized, EXIF removed |
| A-03 | School graduation photo | `03-graduation.jpg` | Taken by family / friend | Me (depicted) | Consent of photographer ✅ | Only I am in the frame |
| A-04 | Golden medal ("Altyn Belgi") photo | `04-golden-medal.jpg` | Taken by family / friend | Me (depicted) | Consent ✅ | The certificate text is not readable |
| A-05 | First year at KBTU photo | `05-kbtu-first-year.jpg` | Selfie | Me | Own work ✅ | Passers-by in background are not identifiable |
| A-06 | Current photo | `06-now.jpg` | Selfie | Me | Own work ✅ | |
| A-07 | **UNT certificate scan** | not published | Official document | State testing centre / me | — | **Omitted:** it is a document with subject scores and my patronymic (brief forbids grades and documents) |
| A-08 | Icons | inline SVG in HTML | Drawn for this project | Me | Own work | No icon library used |
| A-09 | Fonts | system font stack | Operating system | — | — | No Google Fonts (avoids third-party requests that reveal visitor IPs) |
| A-10 | Link: KBTU | https://kbtu.edu.kz | KBTU | KBTU | Linking only | Official site |
| A-11 | Link: G. Musrepov theatre | https://ticketon.kz/en/place/tyuz-im-g-musrepova | Ticketon (ticket & schedule page) | Ticketon / theatre | Linking only | Venue schedule ("afisha") page |
| A-12 | Link: LEP Club | https://sxodim.com/almaty/events/sobytiya-v-lep-club | Sxodim (event listing) | Sxodim | Linking only | Event listing page |
| A-13 | Link: BTS official | https://bts.ibighit.com/eng/ | BIGHIT MUSIC | BIGHIT MUSIC / HYBE | Linking only | Official site; no BTS images are used on my site |
| A-14 | Link: BTS explained | Wikipedia (EN/RU/KK article) | Wikimedia | CC BY-SA | Linking only | Explains who BTS are for visitors who don't know |
| A-15 | Link: Helping Hands repository | https://github.com/kunesbaykazyna/VolunteerPlatform | Team repository (owner: teammate) | Team | Public repo; team agreed project can be shown ✅ (to confirm with teammate) | I describe only my own role |
| A-16 | Link: my GitHub | https://github.com/Yenleak | Me | Me | ✅ | |
| A-17 | Background illustration (lavender hills at sunrise) | `assets/bg-landscape.svg` | Drawn in SVG for this project (AI-assisted, Claude) | Me | Original | Replaces reference pictures I liked: those were third-party artworks with unknown authors, so they were **not** used |
| A-18 | Lily ornaments, book-cover designs, stage-curtain cards | inline SVG / CSS | Drawn for this project | Me | Original | Real book covers and theatre posters are publishers'/theatre's property, so **not** copied |
| A-19 | Song links | YouTube search URLs | YouTube | — | Linking only | No audio, lyrics or cover art copied |
| A-20 | Poem link | Search URL | — | — | Linking only | Poem by M. Makatayev (d. 1976) is under copyright: text **not** published |

No third-party photographs, logos or artwork (e.g. BTS photos, theatre posters, book covers) are copied onto the site; I only link to the official pages.

**Copyright decisions for "My world" (3 December 2026):**
- *Book covers and full e-book files:* not published. Covers belong to publishers; *Өлгендер қайтып келмейді* (B. Sokpakbayev, d. 1991) and *Гауһар тас* (D. Issabekov, living author) are under copyright, so hosting their full texts would be infringement. Original CSS "covers" are used instead.
- *Quotes:* only the *Akbilek* excerpt is published (public domain). For the two copyrighted books I wrote a one-sentence note in my own words instead of quoting.
- *Favourite poem:* title, author and my note only, with a search link; the text is not reproduced.
- *Song lyrics:* not published; title, artist and a search link only.

## 3. Classification of personal details

| Detail | Classification | Where / why |
|--------|---------------|-------------|
| First name and surname (Yenglik Sailaukhan) | **Public** | Needed to identify the site owner |
| Patronymic | **Omitted** | Not needed |
| University, school (SITE), major, year of study | **Public** | Required by the brief |
| Year of admission (2024), year of school graduation (2024) | **Public** | Context for the timeline |
| Secondary school name, village, district, region | **Public** | Required by the brief ("previous high school"); a school is a public institution, not a home address |
| Home address, home village street, dormitory | **Omitted** | Forbidden by the brief |
| Phone number | **Omitted** | Forbidden by the brief |
| Personal Gmail and social media accounts | **Private** | Not published; contact goes via the university email |
| University email (y_sailaukhan@kbtu.kz) | **Public** | Chosen contact method (institutional, not personal) |
| GitHub username (Yenleak) | **Public** | Professional profile |
| Student ID, IIN (ЖСН), passport data | **Omitted** | Private identifiers, forbidden |
| Subject names | **Public** | Required ("completed subjects"), without grades |
| Grades, GPA, transcripts, UNT subject scores, UNT certificate | **Omitted** | Forbidden ("grades or documents") |
| Achievements (readings competitions, golden medal, state grant) | **Public** | Required ("achievements") |
| Health information (the injury that made me stop volleyball) | **Omitted** | Sensitive health data; the site only says I played volleyball for the school team |
| Part-time jobs (sales consultant) | **Public**, without employer names | I chose to show work experience; shop names are not needed |
| Fandom and hobbies (BTS ARMY, K-dramas, theatre, stand-up) | **Public** | My choice; makes the site personal |
| Photos of myself (6) | **Public** | My choice; EXIF/GPS removed |
| Photos of other people | **Omitted** | No other identifiable person is shown; would need their permission |
| Teammates' names (Helping Hands) | **Omitted** | Not published without their consent; repository link only |
| My teacher's name (author of the hero quote) | **Omitted** until he agrees | Quote attributed as "my teacher"; another person's name needs permission |
| Exact date of birth | **Omitted** | Private identifier (helps identity theft); not needed |

## 4. Privacy and ethical risk assessment

| Risk | What could go wrong | Likelihood | Controls in this project | Residual risk |
|------|---------------------|-----------|--------------------------|---------------|
| **Oversharing** | Publishing details that allow someone to locate me (address, phone, daily routine), or hidden metadata such as GPS coordinates inside photos. | Medium | Personal-detail classification above; phone/address/IDs omitted; EXIF metadata stripped from every photo (re-encoded with Python Pillow); UNT certificate excluded; no live location, no schedules. | Low |
| **Copyright** | Copying images of BTS, theatre posters, logos, or text from other websites; reusing a classmate's or a template's design. | Medium | Only my own photos; icons drawn as inline SVG for this project; no CSS framework or template copied; external organizations are linked, not copied; any AI-generated code is reviewed and owned by me; reused components (if any) are listed with licences in the design document. | Low |
| **False claims** | AI tools tend to embellish: e.g. inventing "fluent in five languages", "winner of national olympiad", inflating competition levels. | High (with AI) | Every achievement is written exactly as I described it (e.g. "Abai readings, 2nd place" without inventing a level); content lives in JSON files that I review line by line; the AI review step explicitly checks for fabricated claims. | Low |
| **Bias in generated text** | Generated text may use stereotypes (gendered clichés, "girls who love K-pop" tone), overly promotional language, or make one language version more detailed than another. | Medium | Neutral, first-person factual tone; the same facts in all three languages; Kazakh version written/reviewed by me as a native speaker so it is not a weaker machine translation of English. | Low |
| **Account security** | Theft of GitHub, Bolt.new or InfinityFree accounts; leaking FTP passwords in the repository or in the submission. | Low | Unique strong passwords and 2FA on GitHub; FTP credentials never committed (`.gitignore` excludes any `*.env`/`ftp*` files); `04_Demo.txt` contains no passwords (no login exists on the site); HTTPS enforced. | Low |
| **Email harvesting / spam** | Bots scrape the published email. | Medium | Institutional email (not personal) is used; the address is also reachable through the form; accepted residual risk. | Medium (accepted) |
| **Visitor privacy** | Collecting visitors' data without consent. | Low | No cookies, analytics, trackers or external fonts; the form does not send data to any server: it only opens the visitor's own email client. Only the chosen language is stored in the visitor's own browser (localStorage). | Very low |

## 5. Contact method

**Chosen method:** the university email `y_sailaukhan@kbtu.kz` (shown as a `mailto:` link) plus a contact form that validates the input and opens the visitor's email client with a pre-filled message. GitHub profile is linked for professional contact.

**Why this is safe:** it is an institutional address, not a personal phone or private account; no visitor message is stored on InfinityFree; no phone number or address is ever displayed.
