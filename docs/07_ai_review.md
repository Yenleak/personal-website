# Task 07. AI Workflow and Agentic Review

**Project:** Personal website of Yenglik Sailaukhan
**Date:** 4 December 2026

## 1. AI workflow overview

| # | Phase | Tool | Model | What the AI did | Evidence |
|---|-------|------|-------|-----------------|----------|
| 1 | Planning | Claude (claude.ai) | Claude Opus 5.5 | Explained the assignment slides, proposed the plan and the platform (Bolt.new) | Chat export, `evidence/ai_exchange_log.md` |
| 2 | Requirements & design | Claude | Claude Opus 5.5 | Drafted T1–T3 documents from my personal information; I corrected facts and privacy choices | `docs/01–03`, chat export |
| 3 | Implementation | Bolt.new (Standard agent) | not shown in the UI | Generated the first version from `prompts/01_bolt_initial_prompt.md` | commit `ab4f904`, Bolt screenshots |
| 4 | Debugging | Claude | Claude Opus 5.5 | Reproduced the "Kazakh not restored" bug and the always-visible banner in headless Chrome, then fixed them | `docs/04_implementation_log.md`, `evidence/bug_bolt_kk_not_restored.png` |
| 5 | Refactoring & content | Claude | Claude Opus 5.5 | Translation fixes, "My world" section, original background; copyright decisions | commits `767d780`, `47a61e6` |
| 6 | Testing | Claude | Claude Opus 5.5 | Wrote `tests/run_tests.py` (19 automated tests) and the traceability table | `docs/06_test_report.md` |
| 7 | Review (agentic) | Claude sub-agent (general-purpose, independent context) | Claude Opus 5.5 | Read-only code review against requirements, security, accessibility, maintainability | this document, `evidence/07_review_agent_report.md` |

**Context engineering:** the reviewer did not get a vague "check my code". It received the repository map, the project constraints (no build step, InfinityFree, three languages, WCAG AA), the path to the requirements with FR/NFR IDs, the privacy rules, a required output format (ID, category, severity, file/line, snippet, fix), and a read-only snapshot of the repository so it could not change files.

## 2. Review prompt (exact)

> You are an independent senior code reviewer. Review a small static personal website for a university Software Engineering assignment. You did NOT write this code. Do NOT modify any files; only read and report.
>
> **Repository (snapshot, read-only):** /home/claude/review_snapshot
>
> Repository map: index.html — single page, semantic sections (#about, #education, #journey, #achievements, #experience, #interests, #world, #plans, #contact), Kazakh fallback text, data-i18n keys; 404.html — trilingual not-found page; .htaccess — HTTPS redirect (InfinityFree hosting, Apache), security headers, UTF-8, ErrorDocument; css/style.css — design tokens, mobile-first layout, background illustration; js/i18n.js — language detection (?lang → localStorage → 'kk'), fetch content/{kk,ru,en}.json, apply via textContent, error banner; js/main.js — mobile menu, scroll-spy, reveal animations, back-to-top, image fallback; js/contact.js — contact form validation and mailto: builder (no server); content/{kk,ru,en}.json — all translatable text; assets/ — photos, favicon.svg, bg-landscape.svg; AGENTS.md — conventions and acceptance criteria; docs/01_requirements_and_agile_plan.md — requirements FR-01..FR-14, NFR-01..NFR-09 with acceptance criteria (READ THIS FIRST); docs/02_content_privacy_ethics.md — privacy rules (no phone, address, IDs, grades, documents).
>
> **Constraints:** Plain HTML/CSS/vanilla JS, no build step, no frameworks, no external scripts/fonts/CDNs, hosted on InfinityFree (Apache, free plan). Must support Kazakh, Russian, English; WCAG 2.1 AA basics; privacy (no personal identifiers); security basics.
>
> **What to review:** 1. The requirements and acceptance criteria in docs/01 (FR/NFR IDs). 2. Security (XSS, unsafe DOM APIs, link safety, headers, mailto injection, secrets). 3. Accessibility (semantics, headings order, labels, alt text, keyboard, focus, ARIA correctness, contrast, reduced motion). 4. Maintainability (dead code, duplication, naming, comments, consistency with AGENTS.md). 5. Privacy (any personal data that violates docs/02).
>
> **Output format:** Return a numbered list of findings, most important first. For each finding give: ID (R-01, R-02, ...), Category, Severity, File and line number(s), What is wrong (concrete, with the code snippet), Suggested fix (concrete code change). Give between 8 and 15 findings. Be specific and only report things you actually see in the files; quote the exact code. Do not report style preferences without a concrete impact.

The complete response (14 findings plus a "checked and fine" list) is stored in `evidence/07_review_agent_report.md` (problem and fix texts as returned; a few multi-line code blocks are condensed to one line).

## 3. Verification of every important finding

Each finding was checked before changing code. Reproductions used headless Chrome (Playwright) on a local server.

| ID | Severity (agent) | Finding (short) | How I verified it | Verification result | Decision |
|----|------------------|-----------------|-------------------|---------------------|----------|
| R-01 | High | If `i18n.js` fails, `window.YS.i18n.init()` throws and every `.reveal` element stays invisible; menu dead | Blocked `js/i18n.js` in the browser | **Confirmed:** `TypeError: Cannot read properties of undefined (reading 'i18n')`; reveal/menu never initialised | **Accepted** |
| R-02 | Medium | Error banner shown in Kazakh to RU/EN visitors; fallback overwrites saved language | Blocked `content/ru.json`, chose РУС | **Confirmed:** banner text Kazakh only; `localStorage.lang` became `kk` | **Accepted** |
| R-03 | Medium | Permanent `aria-describedby` makes screen readers read hidden error text | Checked HTML and accessible-description rules (hidden content referenced by ID is still used) | **Confirmed** in code (`aria-describedby="errName"` always present) | **Accepted** |
| R-04 | Medium | Form shows "email app opens" and clears the text even if no mail app exists; LF instead of CRLF; no maxlength | Read `contact.js`; RFC 6068 uses `%0D%0A` for line breaks | **Confirmed** | **Accepted** |
| R-05 | Medium | `data-i18n-href` lets a JSON value set any URL (e.g. `javascript:`) | Read `applyDict()` | **Confirmed** | **Accepted** |
| R-06 | Medium | White text on light end of book-cover gradients | Calculated contrast | **Confirmed:** 1.51–1.70 : 1 (needs 4.5 : 1) | **Accepted** |
| R-07 | Low-Med | Back-to-top ignores reduced motion; focus left at bottom | Read `main.js`; explicit `behavior:'smooth'` overrides CSS | **Confirmed**, but the proposed focus target was wrong (see §4) | **Corrected** |
| R-08 | Low-Med | Hero photo/quote/card wait for JS reveal → slower LCP | Read HTML/CSS | **Confirmed** | **Accepted** |
| R-09 | Low | Headers missing on redirects/404; no CSP | Injected the proposed CSP header in the browser | **Confirmed:** 1 CSP violation (the inline `<script>`), as the agent predicted; after moving it to `js/boot.js`: 0 violations | **Accepted** |
| R-10 | Low | Kazakh fallback BTS link (en.wikipedia) differs from kk.json (ru.wikipedia) | Compared files | **Confirmed** | **Accepted** |
| R-11 | Low | AGENTS.md says `window.I18N`, code uses `window.YS`; dead selector `.lang-btn`; dead CSS line | Read files | **Confirmed** | **Accepted** |
| R-12 | Low | New `#world` section has no requirement ID; breakpoints in docs out of date | Compared docs/01 with code | **Confirmed** | **Accepted** (FR-15 added, NFR-01 updated) |
| R-13 | Low | Failed image removes alt text; no hero placeholder style | Read `main.js`/CSS | **Confirmed** | **Accepted** |
| R-14 | Low | Contact address duplicated in HTML and JS; read it from the DOM | Considered impact | Duplication is real, but the fix is worse (see §5) | **Rejected** |

Summary: **11 accepted** (≥ 3 required), **1 corrected** (R-07), **1 rejected** (R-14); R-04 accepted as proposed.

## 4. Accepted suggestions (examples with evidence)

**R-01 — one failed script must not blank the page.**
Before: `window.YS.i18n.init(); initMenu(); …` inside one handler. After: every feature starts in its own `try/catch`, i18n is optional, and `initReveal` shows everything if `IntersectionObserver` is missing. Evidence: new check inside **T12** blocks `i18n.js` and asserts 0 hidden cards → PASS.

**R-02 — understandable error banner, no lost preference.**
The banner is now static trilingual text (`role="alert"`), and `render(DEFAULT_LANG, false)` shows Kazakh without saving it or rewriting the URL. Evidence: after blocking `ru.json`, banner shows all three languages and `localStorage.lang` stays `en`.

**R-06 — readable book covers.**
A dark gradient scrim behind the title/author (alpha ≥ 0.7 wherever text sits) and author size 0.75 rem. Recalculated contrast of white text over the lightest gradient colour with the scrim: ≥ 8.5 : 1 (was 1.5 : 1).

**R-09 — Content-Security-Policy.**
`.htaccess` now sends CSP `default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; …` with `Header always set`. The inline script was moved to `js/boot.js`. Evidence: 0 CSP violations in the browser console; T17 (no console errors) PASS.

## 5. Corrected suggestion

**R-07 — back-to-top and focus.** The agent proposed:

```js
window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
document.querySelector('.skip-link').focus({ preventScroll: true });
```

The reduced-motion part is right and was kept. Focusing the **skip link** is not: the skip link is visually hidden until focused, so it would suddenly pop up at the top of the page after every click, and pressing Enter on it would jump the visitor back down to `#main`. I changed the target to the **brand link**, the first real link in the header:

```js
var brand = document.querySelector('.brand');
if (brand) brand.focus({ preventScroll: true });
```

Evidence: **T19** clicks the button and asserts `scrollY = 0` and `document.activeElement` = `.brand` → PASS.

## 6. Rejected suggestion

**R-14 — read the contact address from the DOM.** The agent suggested
`var TO = (document.querySelector('a[href^="mailto:"]') || {}).href.replace('mailto:', '')`.

Rejected because:
1. It couples the form logic to whichever `mailto:` link happens to be first in the page; adding any other mailto link (e.g. in the footer) would silently change where the form sends mail.
2. If the link is missing, `({}).href` is `undefined` and `.replace` throws, breaking the form — a new failure mode for a cosmetic gain.
3. The duplication is only two occurrences in a one-page site and is easy to find with search. Instead it is documented in AGENTS.md ("Contact address appears in `index.html` and `js/contact.js`: change both together").

## 7. Result after the review

- All accepted changes are in one commit: `fix: apply verified findings of the agentic code review (Task 07)`.
- Automated test suite after the fixes: **19/19 PASS** (`docs/06_test_report.md`).
- Lesson: the AI reviewer found real defects that my own tests missed (R-01, R-02, R-06), but one of its fixes would have introduced a new usability problem (R-07) and one would have added fragility (R-14), so every suggestion had to be verified before applying.
