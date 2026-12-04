# T1. Requirements Baseline and Agile Plan

**Project:** Personal website of Yenglik Sailaukhan
**Course:** Software Engineering, TSIS #01 (KBTU)
**Author:** Yenglik Sailaukhan, 3rd-year student, Information Systems, SITE, KBTU
**Version:** 1.0 (baseline, written before any code was generated)
**Date:** 1 December 2026
**Deadline:** 6 December 2026

---

## 1. Problem statement

I need a small, original, trilingual (Kazakh / Russian / English) personal website that presents who I am as a student and as a person: my education at KBTU, my school background, the subjects I have completed, my achievements, activities, interests and future plans. The site must work on desktop and mobile, protect my privacy, and be published on free InfinityFree hosting over HTTPS.

## 2. Target audience

| # | Audience | What they need from the site |
|---|----------|------------------------------|
| A1 | **Course instructor / assessors** (primary) | Quickly verify that every required content area exists in all three languages, that the site works on mobile, and that the engineering process is traceable. |
| A2 | **Internship recruiters and IT employers** | A concise professional picture: university, major, completed subjects, team project, role (testing & analysis), and a way to contact me. |
| A3 | **KBTU students and my mentees** (History of Kazakhstan mentoring) | Who I am, what I study, how to reach me through the university email. |
| A4 | **Kazakh-language creative and media community** | My interest in literature, poetry, theatre, stand-up and Kazakh-language content, and my plan to work in Kazakh media. |

## 3. User goals

- **G1:** Understand who Yenglik is within 10 seconds of opening the site (name, university, major, one-line intro).
- **G2:** Read the whole site in the visitor's preferred language (KK, RU or EN) without seeing untranslated text.
- **G3:** See education history and completed subjects grouped clearly by semester.
- **G4:** See achievements and experience as concrete, truthful facts.
- **G5:** Explore personal interests with direct links to the related organizations.
- **G6:** Contact Yenglik in one or two clicks without her exposing a phone number or home address.

## 4. Scope

**In scope**

- One responsive single-page website with anchored sections: Home/About, Education, Life Journey (photo timeline), Achievements, Experience & Activities, Interests, Future Plans, Contact.
- Three interface languages: Kazakh (default), Russian, English.
- Six personal photos (one per life stage) with captions and alternative text in three languages.
- A contact section with university email, GitHub profile and a validated contact form that opens the visitor's email client.
- A custom 404 page.
- Deployment to an InfinityFree subdomain over HTTPS.
- Project documentation: README.md, AGENTS.md, requirements, content & privacy assessment, design and UML, test report, AI evidence.

## 5. Constraints

| ID | Constraint |
|----|-----------|
| C1 | **Zero budget.** No paid hosting, domain, or vibe-coding subscription. Only free tiers (Bolt.new free plan: 1M tokens/month, 300K/day). |
| C2 | **Hosting:** InfinityFree (Apache + PHP, static files, no Node.js runtime). The final release must be plain files uploadable via File Manager or FTP. |
| C3 | **Deadline:** 6 December 2026, about 5 working days. |
| C4 | **Individual work.** The design and text must be original; identical or very similar sites fail the course. |
| C5 | **Privacy rules from the brief:** no private identifiers, home address, phone number, grades or documents. |
| C6 | **Languages:** Kazakh, Russian and English are mandatory; UTF-8 encoding. |
| C7 | **Technology:** semantic HTML, maintainable CSS, JavaScript (PHP allowed but not needed). Any CSS framework allowed. |

## 6. Exclusions (out of scope)

| ID | Excluded item | Reason |
|----|---------------|--------|
| X1 | **Login / authentication** | Optional in the brief. All published content is public by my own choice, so no restricted area is needed. A cosmetic login would earn no credit and adds security risk. |
| X2 | Blog, CMS or admin panel | Not required; increases attack surface and time. |
| X3 | Database or server-side storage of visitor messages | Avoids storing personal data of visitors; InfinityFree free plan limits outgoing mail. |
| X4 | Analytics, trackers, cookies, third-party embeds (YouTube, Instagram widgets) | Privacy and performance. |
| X5 | Poems section | My poems are not with me right now; planned as a future enhancement. |
| X6 | Additional languages beyond KK/RU/EN | Encouraged but not required; time constraint. |
| X7 | Publishing my UNT certificate, transcripts, grades or any scanned document | Forbidden by the brief (C5). |

## 7. Risks

| ID | Risk | Probability | Impact | Mitigation |
|----|------|-------------|--------|-----------|
| R1 | Bolt.new free tokens run out during generation | Medium | High | Give Bolt one detailed, context-rich prompt; do later refinement with another AI assistant (Claude) and by hand. |
| R2 | InfinityFree outage or slow SSL certificate issuance | Medium | High | Deploy early (by 4–5 December); keep a ZIP of the release; test HTTPS a day before the deadline. |
| R3 | Poor or misleading machine translation, especially Kazakh | High | High | Kazakh is my native language: I review every Kazakh string myself; Russian reviewed line by line. |
| R4 | Accidental oversharing (e.g. GPS data in photo EXIF, full name with patronymic on a document) | Medium | High | Strip EXIF metadata from all photos; exclude the UNT certificate photo; classify every personal detail (see Task 02). |
| R5 | AI fabricates claims (inflated achievements, invented skills) | Medium | High | Every factual statement is checked against my own answers; content lives in JSON files I review. |
| R6 | Site looks similar to a classmate's site | Low | Very high | Original palette (spring lavender), my own photos, my own text and structure; no shared templates. |
| R7 | Layout breaks on small phones or Safari | Medium | Medium | Mobile-first CSS; test at 320/375/768/1280 px and in Chrome, Firefox, Edge, Safari (iOS). |
| R8 | Account compromise (GitHub, InfinityFree) | Low | High | Strong unique passwords, 2FA on GitHub, no credentials in the repository or in submissions. |

## 8. Functional requirements

Priority uses MoSCoW (M = Must, S = Should, C = Could).

| ID | Requirement | Priority | Acceptance criteria |
|----|-------------|----------|---------------------|
| **FR-01** | The site shall provide a header navigation bar with links to all sections (About, Education, Journey, Achievements, Experience, Interests, My world, Plans, Contact). | M | AC-01a: Clicking each of the 9 nav links scrolls smoothly to the matching section. AC-01b: The header stays visible (sticky) while scrolling. AC-01c: The link of the section currently in view is highlighted. |
| **FR-02** | The site shall let the visitor switch the interface language between Kazakh, Russian and English. | M | AC-02a: A KZ / RU / EN switcher is visible in the header on every screen size. AC-02b: Choosing a language changes all visible text, button labels, image alt texts and the page title without reloading. AC-02c: No string remains in another language after switching. |
| **FR-03** | The site shall remember and expose the chosen language. | M | AC-03a: After reload, the last chosen language is restored (localStorage). AC-03b: Opening `?lang=ru` (or `kk`, `en`) shows that language. AC-03c: The `<html lang>` attribute changes to `kk`, `ru` or `en`. AC-03d: Default language for first-time visitors is Kazakh. |
| **FR-04** | The Education section shall present KBTU (School of Information Technology and Engineering, Information Systems, 2024–present, 3rd year, full state grant) and secondary school (Nurbapa Omirzakov secondary school, Karatogan village, Raiymbek district, Almaty region, 2013–2024). | M | AC-04: Both institutions with years are visible in all three languages. |
| **FR-05** | The site shall list completed subjects grouped by semester (semesters 1–5) without grades. | M | AC-05a: Five semester groups are shown; each can be expanded/collapsed. AC-05b: No grade, GPA or score appears. AC-05c: Semester 5 is labelled "in progress". |
| **FR-06** | The site shall show a "Life Journey" timeline of six photos (early school, senior school, graduation, golden medal, first year at KBTU, now) with captions. | M | AC-06a: Six photos with captions appear in chronological order. AC-06b: Every photo has translated alt text. AC-06c: Photos fade/slide in on scroll unless the user prefers reduced motion. |
| **FR-07** | The site shall list achievements. | M | AC-07: Altynsarin readings (republican level, 2nd place), Abai readings (2nd place), Mukagali Makatayev readings (district level, 1st place), "Altyn Belgi" golden medal, full 4-year state grant to KBTU (2024) are shown. |
| **FR-08** | The site shall describe experience and extracurricular activities. | M | AC-08: Mentor in History of Kazakhstan at KBTU; team project "Helping Hands" volunteer platform with my role (testing & analysis; contributed to frontend and backend) and a link to its public repository; part-time work as a sales consultant. |
| **FR-09** | The site shall present interests as cards with links to related official or ticket pages. | S | AC-09a: Cards for literature & poetry, theatre (G. Musrepov theatre), stand-up (LEP Club), Korean culture & K-dramas, BTS / ARMY, volleyball, Kazakh YouTube content, walking. AC-09b: External links open in a new tab with `rel="noopener noreferrer"`. AC-09c: No broken links on the deployed site. |
| **FR-10** | The site shall present future plans. | M | AC-10: Plans for IT career (3–4 years), master's degree abroad in a second field, work in Kazakh-language media, travel. |
| **FR-11** | The Contact section shall offer a university email link, a GitHub link and a contact form. | M | AC-11a: `mailto:` link to y_sailaukhan@kbtu.kz works. AC-11b: Form has name, email and message fields with labels. AC-11c: Empty or invalid fields show an inline error message in the current language and the form is not sent. AC-11d: A valid form opens the visitor's email client with subject and body pre-filled; no data is stored on the server. |
| **FR-12** | On small screens the navigation shall collapse into a menu button. | M | AC-12a: Below 1200 px a "menu" button toggles the nav (Kazakh labels are long; the full bar needs ≥ 1200 px). AC-12b: Selecting a link closes the menu. AC-12c: The button exposes `aria-expanded`. |
| **FR-13** | The site shall handle errors gracefully. | S | AC-13a: If a language file fails to load, a visible message appears and the page falls back to the built-in Kazakh text. AC-13b: Unknown URLs show a custom 404 page with a link home. AC-13c: A missing image shows a styled placeholder instead of a broken icon. |
| **FR-14** | A "back to top" control shall appear after scrolling down. | C | AC-14: Button appears after 600 px of scroll and returns to top. |
| **FR-16** | The Contact section shall contain a short privacy statement in all three languages, linked from the footer (required website content, added 4 Dec 2026 after reading the full brief). | M | AC-16a: Statement explains: no cookies/analytics, form stores nothing, only the language choice is saved locally, no phone/address/grades/documents, photos not to be copied. AC-16b: Footer link "Privacy" jumps to it. AC-16c: Translated KK/RU/EN. |
| **FR-15** | A "My world" section shall present favourite books, songs, a poem, K-dramas and plays (added 3 Dec 2026 at my request, Sprint 2). | S | AC-15a: 3 books with original CSS covers and notes; only public-domain text is quoted. AC-15b: 8 songs with title, artist and a link that opens in a new tab. AC-15c: favourite poem shown by title/author/note only (no copyrighted text). AC-15d: all strings translated in KK/RU/EN. |

## 9. Non-functional requirements

| ID | Category | Requirement | Measurable acceptance criteria |
|----|----------|-------------|-------------------------------|
| **NFR-01** | Responsiveness | The layout adapts from small phones to large desktops. | No horizontal scrolling and readable text at 320, 375, 768, 1024, 1440 px widths; mobile-first CSS with breakpoints at 400 px (header), 768 px, 1024 px and 1200 px (full navigation bar). |
| **NFR-02** | Usability | Any section is reachable quickly and the language control is obvious. | Every section reachable in ≤ 2 clicks/taps; language switcher visible without opening a menu; consistent section order in all languages. |
| **NFR-03** | Accessibility | Meets WCAG 2.1 AA basics. | Semantic landmarks (`header`, `nav`, `main`, `section`, `footer`); one `h1`; alt text on all images; text contrast ≥ 4.5:1; full keyboard navigation with visible focus; "skip to content" link; `prefers-reduced-motion` respected; Lighthouse Accessibility ≥ 90. |
| **NFR-04** | Privacy | The site exposes no unnecessary personal data and does not track visitors. | No phone number, home address, ID numbers, grades or documents; photo EXIF metadata removed; no cookies, analytics or third-party scripts/fonts; form data never stored server-side. |
| **NFR-05** | Security | The site follows basic web security practice. | HTTPS enforced (HTTP→HTTPS redirect in `.htaccess`); headers `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `X-Frame-Options: SAMEORIGIN`; translations inserted with `textContent` (no `innerHTML` with external data); no secrets or credentials in the repository; external links use `rel="noopener noreferrer"`. |
| **NFR-06** | Performance | The page loads fast on mobile networks. | Each image ≤ 200 KB, served at ≤ 900 px width with `loading="lazy"` (except the first photo); total initial page weight ≤ 1.5 MB; Lighthouse Performance (mobile) ≥ 85. |
| **NFR-07** | Maintainability | Content and code are easy to change. | Text lives in `content/kk.json`, `ru.json`, `en.json` with identical keys; colours and spacing in CSS custom properties; no build step; README.md and AGENTS.md describe structure, commands and conventions; no unused files or packages. |
| **NFR-08** | Compatibility | Works in current browsers. | Latest two versions of Chrome, Firefox, Edge and Safari; Chrome on Android and Safari on iOS. |
| **NFR-09** | Internationalisation | Correct encoding and language metadata. | `<meta charset="UTF-8">`; Kazakh letters (Ә Ғ Қ Ң Ө Ұ Ү Һ І) render correctly on the deployed site; `lang` attribute matches the active language. |

## 10. Agile plan

### 10.1 Approach

A compressed Scrum-style plan: four short sprints (one or two days each) with a product backlog, a sprint goal, a daily self-check (what I did / what I will do / blockers), and a short review at the end of every sprint. Definition of Done for any story: implemented, works in all three languages, checked on mobile and desktop, committed with a meaningful message, and linked to a requirement ID.

### 10.2 Product backlog (user stories)

| ID | User story | Req. | Priority | Points |
|----|-----------|------|----------|--------|
| US-01 | As an assessor, I want to read the site in Kazakh, Russian or English so that I can check every language. | FR-02, FR-03, NFR-09 | M | 5 |
| US-02 | As a recruiter, I want to see Yenglik's university, major and subjects so that I understand her background. | FR-04, FR-05 | M | 3 |
| US-03 | As a visitor, I want a photo timeline so that I can see her path from school to university. | FR-06 | M | 3 |
| US-04 | As a visitor, I want to see achievements and experience as concrete facts. | FR-07, FR-08 | M | 2 |
| US-05 | As a visitor with shared interests, I want links to the theatre, stand-up club and BTS pages. | FR-09 | S | 2 |
| US-06 | As a recruiter, I want to contact her by email or form without needing her phone. | FR-11 | M | 3 |
| US-07 | As a mobile user, I want a compact menu and readable layout. | FR-12, NFR-01 | M | 3 |
| US-08 | As a keyboard or screen-reader user, I want accessible navigation and images. | NFR-03 | M | 3 |
| US-09 | As the site owner, I want the site served over HTTPS on InfinityFree. | NFR-05, Task 08 | M | 3 |
| US-10 | As the site owner, I want no personal data leaks or trackers. | NFR-04 | M | 2 |
| US-11 | As a visitor, I want helpful messages when something fails (404, missing file). | FR-13 | S | 2 |
| US-12 | As a maintainer, I want content separate from code and documented. | NFR-07 | M | 2 |

### 10.2.1 User stories with Given / When / Then acceptance criteria

Stable IDs: requirements `FR-xx`/`NFR-xx`, stories `US-xx`, story-level acceptance criteria `AC-Sxx` (the detailed checks inside each requirement are `AC-01a`, `AC-02b`, … in §8–9). Every `AC-Sxx` is mapped to a test in `docs/06_test_report.md`.

| Story | Acceptance criteria (Given / When / Then) | Traces to |
|-------|-------------------------------------------|-----------|
| **US-01** Read the site in my language | **AC-S01** Given a visitor on the page in Kazakh, when they press РУС, then every visible text, alt text and the page title change to Russian without a reload. **AC-S02** Given a visitor who chose ENG, when they reload or open the site later, then the site opens in English. **AC-S03** Given a link ending in `?lang=ru`, when it is opened, then the page is shown in Russian. | FR-02, FR-03 |
| **US-02** See university, major and subjects | **AC-S04** Given the Education section, when it is displayed, then KBTU (SITE, Information Systems, 2024–present) and the school (2013–2024) are shown. **AC-S05** Given the subject list, when the visitor opens a semester, then the subjects appear and no grade or GPA is shown anywhere. | FR-04, FR-05 |
| **US-03** Follow the life-journey timeline | **AC-S06** Given the Journey section, when the visitor scrolls to it, then six photos appear in chronological order with captions and translated alt text. | FR-06 |
| **US-05** Open links to interests | **AC-S07** Given an interest or song card with a link, when the visitor clicks it, then the external page opens in a new tab and the site stays open. | FR-09, FR-15 |
| **US-06** Contact without a phone number | **AC-S08** Given the contact form, when it is sent empty, then an error message in the current language is shown under each field and nothing is sent. **AC-S09** Given valid name, email and message, when Send is pressed, then the visitor's email app opens with a pre-filled message and the typed text stays in the form. **AC-S10** Given the Contact section, when the visitor reads it, then a privacy statement explains what is (not) collected. | FR-11, FR-16 |
| **US-07** Use the site on a phone | **AC-S11** Given a 320–430 px screen, when the page loads, then there is no horizontal scrolling and the language buttons are visible. **AC-S12** Given the menu button, when it is tapped and a section is chosen, then the menu closes and the section is shown. | NFR-01, FR-12, FR-02 |
| **US-08** Navigate with keyboard or screen reader | **AC-S13** Given a keyboard user, when they press Tab first, then the "skip to content" link gets visible focus. **AC-S14** Given a screen-reader user, when they reach any image or form field, then it has a text alternative or label. | NFR-03 |
| **US-09** Visit the site safely over HTTPS | **AC-S15** Given the public address, when it is opened with http://, then the browser ends on the https:// site with a valid certificate. | NFR-05, Task 08 |
| **US-11** Get help when something fails | **AC-S16** Given an unknown address on the site, when it is opened, then a trilingual 404 page with a link home is shown. | FR-13 |

### 10.2.2 Prioritised backlog

Priority order used for the iterations (MoSCoW, then dependency): US-01 → US-02 → US-07 → US-06 → US-03 → US-08 → US-09 → US-04 → US-11 → US-05 → US-12 → US-10, then FR-15 ("My world", added in iteration 2) and FR-16 (privacy statement, added in iteration 3).

### 10.3 Sprint plan

| Sprint | Dates | Goal | Stories / tasks | Deliverables |
|--------|-------|------|-----------------|--------------|
| **Sprint 0: Discover & Design** | 1 Dec | Requirements, content and design ready before code | Collect content; T1 requirements; Task 02 content inventory & privacy; Task 03 sitemap, wireframes, UML; write the initial Bolt.new prompt | `docs/01`, `docs/02`, `docs/03`, `diagrams/*.mmd`, `prompts/01_bolt_initial_prompt.md` |
| **Sprint 1: Build** | 2–3 Dec | Working trilingual site locally | Generate first version in Bolt.new (save prompt + first output); clean generated code; add real photos; complete KK/RU/EN content; mobile menu; contact form | Repository with meaningful commits, README.md, AGENTS.md |
| **Sprint 2: Verify** | 4 Dec | Quality and review | Run ≥ 12 tests; accessibility & Lighthouse; agentic AI code review (≥ 3 accepted, 1 corrected, 1 rejected); fix defects | `docs/06_test_report.md`, `docs/07_ai_review.md` |
| **Sprint 3: Launch** | 5 Dec | Live on HTTPS | InfinityFree account & subdomain, SSL, upload via File Manager/FTP; deployed-site checks in all languages; final commit | Public HTTPS URL, `04_Demo.txt` |
| **Buffer & Submit** | 6 Dec | Submission package | Assemble `03_AI_Evidence.pdf`, `04_Demo.txt` and other files; final check | Submission |

### 10.4 Iterations: what changed after each one

| Iteration | Dates | Delivered | What changed afterwards (and why) |
|-----------|-------|-----------|-----------------------------------|
| **1 — Requirements, design, first build** | 1 Dec | T1–T3 documents, Bolt.new first version, clean-up, photos, translations | Bolt's version failed AC-S01 (Kazakh not restored) and AC-S11 (language buttons hidden on phones) → `i18n.js` rewritten, switcher moved to header; menu breakpoint moved from 768 px to 1200 px because Kazakh labels overflowed at 1024 px (requirement AC-12a updated). |
| **2 — Content and quality** | 3–4 Dec | "My world" section (new FR-15), original background, 19 automated tests, agentic review | New content requested by me (books, songs, plays) → FR-15 added with copyright-safe criteria; review found 14 issues → 11 accepted, 1 corrected, 1 rejected; contact form now keeps the typed text (AC-11d changed). |
| **3 — Launch and full brief** | 4–5 Dec | Deployment to InfinityFree, deployed checks, user test with another person, release tag | Reading the complete brief added: privacy statement (FR-16), Given/When/Then stories (§10.2.1), user test, reflection; InfinityFree incident delayed upload by one day (recorded in known limitations). |

### 10.5 Teacher supervision checkpoints

| Checkpoint | Evidence prepared | Teacher feedback / what changed |
|------------|-------------------|--------------------------------|
| #01 Requirements approval | This document (scope, public/private content, stories, criteria, backlog) | Lecture briefing on 1 Dec only; no individual feedback recorded. |
| #02 Design approval | `docs/03` sitemap, wireframes, UML, architecture, multilingual plan | No individual feedback recorded. |
| #03 Prototype review | Bolt.new first version, repository structure, risks R1–R8 | No individual feedback recorded. |
| #04 Quality review | `docs/06` traceability and tests, `docs/07` agentic review | No individual feedback recorded. |
| #05 Launch review | Public URL, `docs/08` launch evidence and reflection, demonstration | At the demonstration. |

### 10.6 Definition of Done (project level)

All Must requirements pass their acceptance criteria on the deployed HTTPS site; no untranslated or placeholder text; no private data; documentation and AI evidence complete.
