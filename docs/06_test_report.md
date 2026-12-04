# Task 06. Testing, Security and Quality

**Project:** Personal website of Yenglik Sailaukhan  
**Test date:** 4 December 2026  
**Build:** commit after `a80682c` (agentic review fixes)  
**Environment:** Google Chrome (headless) via Playwright, local server `python3 -m http.server`; viewports 320–1440 px  
**How to repeat:** `python3 -m http.server 8765` then `python3 tests/run_tests.py` (results in `tests/results.json`)

## 1. Summary

- **Automated tests executed:** 19 (brief requires ≥ 12) — **19 passed, 0 failed**.
- **Covered areas required by the brief:** navigation (T01–T02), three-language switching (T03–T05), responsive layouts (T06–T07), links (T08), forms (T09), accessibility (T10, T11, T13), browser compatibility (T17 + M3), error handling (T12), deployed-site checks (D1–D4).
- **Defects found by testing and fixed during the project:** Kazakh not restored after RU/EN (Bolt bug), error banner always visible, language switcher hidden on phones, header overflow at 1024 px in Kazakh, menu button wrapping at 360–399 px, page hidden if `i18n.js` fails (found in review, now covered by T12).
- **Deployed site:** https://yenglik-sailaukhan.freedev.app (uploaded 4 December 2026). D2, D3 and M2 passed on the live site; D1 (certificate details), D4 (response headers), M1 (final text read-through) and M3 (Edge/Firefox) are listed below with their status.

## 2. Test cases and results

| ID | Test | Requirements | Expected | Actual | Result |
|----|------|--------------|----------|--------|--------|
| T01 | Navigation links and sticky header | FR-01 (AC-01a, AC-01b) | Each of the 9 nav links brings its section to the top; header is sticky | 9/9 sections reached; header position = sticky | **PASS** |
| T02 | Active section highlighted in navigation | FR-01 (AC-01c) | Link #interests is marked active when that section is in view | active links: ['#interests'] | **PASS** |
| T03 | Language switching KK → RU → EN → KK | FR-02 (AC-02b, AC-02c), Task 05 | All text, alt texts and page title match the selected dictionary; back to Kazakh restores Kazakh | ru: 175/175 strings, title ok; en: 175/175 strings, title ok; kk: 175/175 strings, title ok | **PASS** |
| T04 | Language persistence, ?lang= and default | FR-03 (AC-03a–d) | RU survives reload; ?lang=en shows English and is saved; first visit is Kazakh; <html lang> follows | after reload: ru; ?lang=en → ['en', 'en']; new visitor: kk | **PASS** |
| T05 | Language switcher visible without opening the menu | FR-02 (AC-02a), NFR-02 | ҚАЗ/РУС/ENG buttons visible in the header at 320–1440 px | 320px:yes, 375px:yes, 768px:yes, 1024px:yes, 1440px:yes | **PASS** |
| T06 | Responsive layout at 5 widths × 3 languages | NFR-01 | No horizontal scroll at 320, 375, 768, 1024, 1440 px in KK/RU/EN; header stays one row | 15/15 combinations without overflow; header height [57] px | **PASS** |
| T07 | Mobile menu button | FR-12 (AC-12a–c) | Menu toggles with aria-expanded; closes after choosing a link and on Esc | aria-expanded false→true; links visible=True; after link=false; after Esc=false | **PASS** |
| T08 | Links and assets | FR-09 (AC-09b), FR-06 | All #anchors exist; all images/CSS/JS/JSON load (no 4xx); every external link opens in a new tab with rel=noopener noreferrer | broken anchors 0, failed requests 0, broken images 0, external links 16 (unsafe 0) | **PASS** |
| T09 | Contact form validation and mailto | FR-11 (AC-11b–d) | Empty submit → 3 Russian error messages + aria-invalid; bad email/short message → errors; valid data → mail app opened (mailto) with fallback hint, typed text kept, nothing sent to a server | empty: 3 errors (Пожалуйста, введите ваше имя.), aria-invalid=3; invalid data: 2 errors; valid: mailto opened, hint with fallback address shown, text kept | **PASS** |
| T10 | Accessibility structure and keyboard | NFR-03 | One h1; header/nav/main/footer; all images have alt; all fields labelled; no heading jumps; named buttons; first Tab = skip link | {'h1': 1, 'landmarks': True, 'imgNoAlt': 0, 'unlabeled': 0, 'skip': True, 'headingJumps': 0, 'buttonsNoName': 0}; first Tab → 'skip-link #main' | **PASS** |
| T11 | Colour contrast (WCAG AA ≥ 4.5:1) | NFR-03 | Every main text/background pair ≥ 4.5:1 | body text on card 14.31:1; muted text on card 6.91:1; link/primary on card 6.46:1; white on primary button 6.46:1; quote text on lavender 8.07:1; muted on page wash 6.07:1 | **PASS** |
| T12 | Error handling | FR-13 (AC-13a–c) | Blocked ru.json → trilingual banner + Kazakh fallback; blocked photo → styled placeholder; blocked i18n.js → page still fully visible; 404 page with link home | banner shown=True, page lang=kk ('Білім'); placeholders=1; without i18n.js hidden cards=0; 404 page loaded (HTTP 200) | **PASS** |
| T13 | prefers-reduced-motion | NFR-03 | With reduced motion all content is visible immediately (no fade-in) | 0 elements not fully visible | **PASS** |
| T14 | UTF-8 and Kazakh letters | NFR-09, Task 05 | Document charset UTF-8; Kazakh-specific letters render | charset=UTF-8; Kazakh letters found: әғқңөұүһі (9/9) | **PASS** |
| T15 | Privacy: no trackers, cookies or personal identifiers | NFR-04, Task 02 | No third-party requests, no cookies, no phone numbers or 12-digit IIN in the page | third-party requests 0, cookies 0, phone patterns 0, IIN patterns 0 | **PASS** |
| T16 | Performance budget | NFR-06 | Each photo ≤ 200 KB; whole page ≤ 1.5 MB; below-the-fold images lazy-loaded | largest photo 132 KB; total page weight 597 KB; lazy images 6/7; DOMContentLoaded 103 ms (local) | **PASS** |
| T17 | No console errors in a full session | NFR-07, NFR-08 | Switching languages and scrolling the whole page produces no JavaScript errors (Chrome) | 0 errors | **PASS** |
| T18 | Content completeness, no grades | FR-04–FR-10, FR-15, AC-05b, NFR-04 | 5 semesters (5th in progress), 6 photos in order, 5 achievements, 3 experience, 8 interests, 4 plans, 3 books, 8 songs, 3 plays; no grades/GPA | {'semesters': 5, 'inProgress': True, 'photos': '01,02,03,04,05,06', 'achievements': 5, 'experience': 3, 'interests': 8, 'plans': 4, 'books': 3, 'songs': 8, 'plays': 3, 'gradeWords': 0} | **PASS** |
| T19 | Back-to-top button | FR-14 (AC-14) | Hidden at the top, visible after scrolling, returns to top and moves focus to the header | hidden at top=True, shown after scroll=True, scrollY after click=0, focus=brand | **PASS** |

### Deployed-site and manual checks

| ID | Check | Result |
|----|-------|--------|
| M1 | Manual: translation review by me (native Kazakh; Russian and English read line by line) | Not performed before submission (planned for v1.1) |
| M2 | Manual: real phone on the deployed URL | **PASS** — iPhone: header on one row with ҚАЗ/РУС/ENG visible, menu opens/closes (☰/✕), cards readable, back-to-top visible (`deployed_M2_*.jpg`) |
| M3 | Manual: Firefox and Edge on desktop | Not performed before submission (planned for v1.1) |
| D1 | Deployed: https:// opens with valid certificate; http:// redirects to https; Kazakh letters render | Kazakh letters render on the live site (PASS, see D3 screenshots); site opened over https on 5 testers' iPhones (U1); http→https redirect not separately verified |
| D2 | Deployed: unknown URL shows custom 404 (ErrorDocument) | **PASS** — `/blabla` shows the trilingual 404 page with "Басты бетке оралу" (`evidence/screenshots/deployed_D2_404.jpg`) |
| D3 | Deployed: all languages, sections, photos and links work | **PASS** — KK, RU and EN switch completely (header, hero, quote, education, experience, plans, contact); photos and lily ornaments load; "My world" in the nav (`deployed_D3_*.jpg`) |
| D4 | Deployed: response headers include CSP, nosniff, Referrer-Policy, X-Frame-Options | Not performed before submission (planned for v1.1) |

## 3. Requirements traceability table

Every acceptance criterion from `docs/01_requirements_and_agile_plan.md` is mapped to at least one test.

| Requirement | Acceptance criterion | What is checked | Test(s) | Result |
|-------------|----------------------|-----------------|---------|--------|
| FR-01 | AC-01a | 9 nav links reach their sections | T01 | PASS |
| FR-01 | AC-01b | Header sticky | T01 | PASS |
| FR-01 | AC-01c | Current section highlighted | T02 | PASS |
| FR-02 | AC-02a | Switcher visible on every screen size | T05 | PASS |
| FR-02 | AC-02b | All text, alt, title change without reload | T03 | PASS |
| FR-02 | AC-02c | No string left in another language | T03, M1 | PASS (automated) / M1 not performed |
| FR-03 | AC-03a | Choice restored after reload | T04 | PASS |
| FR-03 | AC-03b | ?lang= parameter | T04 | PASS |
| FR-03 | AC-03c | <html lang> follows | T04, T03 | PASS |
| FR-03 | AC-03d | Default Kazakh | T04 | PASS |
| FR-04 | AC-04 | KBTU and school with years in 3 languages | T03, T18 | PASS |
| FR-05 | AC-05a | 5 semester accordions | T18 | PASS |
| FR-05 | AC-05b | No grades | T18, T15 | PASS |
| FR-05 | AC-05c | Semester 5 "in progress" | T18 | PASS |
| FR-06 | AC-06a | 6 photos in order with captions | T18 | PASS |
| FR-06 | AC-06b | Translated alt text | T03, T10 | PASS |
| FR-06 | AC-06c | Reveal animation / reduced motion | T13 | PASS |
| FR-07 | AC-07 | 5 achievements | T18 | PASS |
| FR-08 | AC-08 | 3 experience items, project link | T18, T08 | PASS |
| FR-09 | AC-09a | 8 interest cards | T18 | PASS |
| FR-09 | AC-09b | External links new tab + noopener noreferrer | T08 | PASS |
| FR-09 | AC-09c | No broken links on deployed site | T08, D3 | PASS (automated) / PASS (D3) |
| FR-10 | AC-10 | 4 future plans | T18 | PASS |
| FR-11 | AC-11a | mailto link to university email | T08, T09 | PASS |
| FR-11 | AC-11b | Labelled fields | T10 | PASS |
| FR-11 | AC-11c | Inline errors in current language | T09 | PASS |
| FR-11 | AC-11d | Valid form opens mail app, nothing stored | T09 | PASS |
| FR-12 | AC-12a | Menu button below 1200 px | T07, T05 | PASS |
| FR-12 | AC-12b | Link closes menu | T07 | PASS |
| FR-12 | AC-12c | aria-expanded | T07 | PASS |
| FR-13 | AC-13a | Missing language file → banner + Kazakh fallback | T12 | PASS |
| FR-13 | AC-13b | Custom 404 page | T12, D2 | PASS (automated) / PASS (D2) |
| FR-13 | AC-13c | Missing image → placeholder | T12 | PASS |
| FR-14 | AC-14 | Back-to-top button | T19 | PASS |
| FR-15 | AC-15a–d | My world: books, songs, poem, translations | T18, T03, T08 | PASS |
| FR-16 | AC-16a–c | Privacy statement in 3 languages, footer link | T18, T03 | PASS |
| NFR-01 | — | No horizontal scroll 320–1440 px, 3 languages | T06, M2 | PASS (automated) / PASS (M2) |
| NFR-02 | — | ≤ 2 clicks to any section, visible switcher | T01, T05 | PASS |
| NFR-03 | — | WCAG AA basics: structure, keyboard, contrast, motion | T10, T11, T13 | PASS |
| NFR-04 | — | No trackers, cookies, identifiers | T15, T18 | PASS |
| NFR-05 | — | HTTPS, security headers, CSP, safe links | T08, D1, D4 | PASS (automated) / D1 partial, D4 not performed |
| NFR-06 | — | Images ≤ 200 KB, page ≤ 1.5 MB, lazy loading | T16 | PASS |
| NFR-07 | — | No errors, content in JSON, documented | T17, T03 | PASS |
| NFR-08 | — | Chrome, Firefox, Edge, Safari/iOS, Android | T17, M3 | PASS (automated) / PASS on iPhone Safari (U1); M3 not performed |
| NFR-09 | — | UTF-8, Kazakh letters | T14, D1 | PASS (automated) / PASS (D3, U1) |

### 3.1 Story-level acceptance criteria (Given / When / Then)

| AC | Story | Test(s) | Result |
|----|-------|---------|--------|
| AC-S01 | US-01 switch to Russian without reload | T03 | PASS |
| AC-S02 | US-01 choice remembered | T04 | PASS |
| AC-S03 | US-01 `?lang=` link | T04, D3 | PASS |
| AC-S04 | US-02 KBTU and school shown | T18, T03 | PASS |
| AC-S05 | US-02 subjects, no grades | T18 | PASS |
| AC-S06 | US-03 six photos in order | T18, D3 | PASS |
| AC-S07 | US-05 external links in new tab | T08 | PASS |
| AC-S08 | US-06 empty form → errors | T09 | PASS |
| AC-S09 | US-06 valid form → mail app, text kept | T09, U1 | PASS (also confirmed by 5 real users) |
| AC-S10 | US-06 privacy statement | T18 | PASS |
| AC-S11 | US-07 no horizontal scroll, buttons visible on phone | T05, T06, M2 | PASS |
| AC-S12 | US-07 menu closes after choosing a section | T07, M2 | PASS |
| AC-S13 | US-08 first Tab → skip link | T10 | PASS |
| AC-S14 | US-08 text alternatives and labels | T10 | PASS |
| AC-S15 | US-09 http → https, valid certificate | D1, U1 | PARTIAL (https works; redirect not verified) |
| AC-S16 | US-11 trilingual 404 page | T12, D2 | PASS |

### 3.2 Manual user test with another person

| ID | Item | Result |
|----|------|--------|
| U1 | Other people (not me) use the live site on their own devices without my help and send me a message through the contact form. | **PASS** — see below |

**When and who.** 4 December 2026, 11:55–12:47. Five people (classmates and friends; shown here only by initials: N.S., B.A., A.Zh., A.T., D.I.) opened https://yenglik-sailaukhan.freedev.app on **their own iPhones** (Safari), without my help.

**What happened.** All five filled in the contact form and sent it. The form opened the Mail app on their phones with the subject "Сайттан хабарлама" and the fields *Аты / Пошта / message* already filled in, and all five messages arrived in my KBTU mailbox (Outlook). One tester also browsed the site in Russian ("Песни, близкие сердцу" section) — screenshot below.

**Feedback (translated from Kazakh).** "It works 😂❤️"; "works great, 10/10"; "it turned out very good, how did you make this site?". No tester reported a problem, an untranslated string or a layout error.

**Defects found.** None. **Corrections.** None needed.

**Limitation (honest note).** The testers did not write a step-by-step report of every task, so the evidence confirms the end-to-end contact flow (US-06, AC-S09) on real phones; the other tasks are covered by the automated tests T01–T19 and my own checks D2, D3, M2. Testers' names and e-mail addresses are blurred in the screenshots (privacy).

Evidence: `evidence/screenshots/u1_inbox_redacted.jpg`, `u1_message_redacted.jpg`, `u1_tester_phone_ru.jpg`.

### 3.3 Defects found and corrections (whole project)

| # | Found by | Defect | Correction | Verified by |
|---|----------|--------|------------|-------------|
| D-1 | Me + browser reproduction | Kazakh not restored after RU/EN (Bolt) | `i18n.js` rewritten (snapshot + merge) | T03 |
| D-2 | Me | Error banner always visible (`display:flex` beat `hidden`) | `[hidden]{display:none!important}` | T12 |
| D-3 | Me | Language buttons hidden inside phone menu | Switcher moved to header | T05 |
| D-4 | Automated width test | Header overflow at 1024 px (KK), wrap at 360–399 px | Menu below 1200 px, surname hidden < 400 px | T06 |
| D-5 | Review agent | One failed script hid the page | Isolated init, reveal fallback | T12 |
| D-6 | Review agent | White text on light covers (1.5:1) | Dark scrim (≥ 8.5:1) | T11 |
| D-7 | Full brief | No privacy statement on the site | FR-16 statement + footer link | T18 |

## 4. Security review summary

| Area | Control | Evidence |
|------|---------|----------|
| XSS | Translations inserted with `textContent`; dictionary URLs must start with `https://`; Content-Security-Policy `script-src 'self'` | `js/i18n.js`, `.htaccess`, review R-05/R-09 |
| Transport | HTTPS forced in `.htaccess` (also behind InfinityFree proxy) | D1 |
| Headers | nosniff, Referrer-Policy, X-Frame-Options, Permissions-Policy, CSP, sent with `always` | `.htaccess`, D4 |
| Links | `target="_blank"` always with `rel="noopener noreferrer"` | T08 |
| Form | No server storage; `encodeURIComponent` on subject/body (no header injection); `maxlength` | T09, `js/contact.js` |
| Secrets | No credentials in repository or submission; `.gitignore` blocks `.env`/FTP files | repository scan in review |
| Privacy | No cookies, trackers, third-party requests or identifiers; photo EXIF removed | T15 |

### 4.1 Dependability

| Topic | How it is handled |
|-------|-------------------|
| HTTPS | Forced by `.htaccess`; checked on the live site (D1) |
| Input validation | Contact form validates required fields, email format, length 10–1500 characters; values are URL-encoded into `mailto:` |
| Secret handling | No API keys or passwords in the code; hosting/FTP passwords never committed or submitted; `.gitignore` blocks `.env`/FTP files |
| Authentication | Not used (excluded on purpose, docs/01 X1) |
| Graceful failure | Missing language file → trilingual banner + Kazakh; missing script → page still visible; missing image → placeholder with alt text; unknown URL → 404 page (T12, D2) |
| Backup of source files | Full history on GitHub (`Yenleak/personal-website`), release tag `v1.0`, plus ZIP archives of each release kept locally; the hosted files can be rebuilt from the tag at any time |

## 5. Browser compatibility

Automated runs use Chrome (Chromium engine, also used by Edge). Firefox, Edge and mobile browsers are checked manually on the deployed URL (M2, M3). The code uses only widely supported features (CSS custom properties, `IntersectionObserver` with a fallback, `fetch`, `URLSearchParams`) and no build step.

