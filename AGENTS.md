# AGENTS.md

Instructions for AI coding agents (Bolt.new, Claude, etc.) and for human contributors working on this repository.

## Project scope
Personal trilingual (Kazakh / Russian / English) website of **Yenglik Sailaukhan**, Information Systems student at KBTU. One static page with sections: about, education, journey, achievements, experience, interests, plans, contact; plus `404.html`.
Full requirements: `docs/01_requirements_and_agile_plan.md` (FR-xx / NFR-xx IDs). Design: `docs/03_design_and_uml.md`.

**Out of scope:** login/authentication, databases, CMS, analytics, cookies, third-party scripts, fonts or CDNs, frameworks requiring a build step.

## Repository map
```
index.html              page structure; Kazakh fallback text; data-i18n keys
404.html                trilingual not-found page
.htaccess               HTTPS redirect, security headers, UTF-8, 404
css/style.css           design tokens (:root) + mobile-first styles
js/i18n.js              language detection, loading, switching
js/main.js              menu, scroll-spy, reveal animations, back-to-top, image fallback
js/contact.js           form validation + mailto
content/{kk,ru,en}.json all translatable text (identical keys)
assets/img/             6 photos, ≤ 200 KB each, EXIF removed
docs/                   requirements, privacy, design, tests, AI review
diagrams/               Mermaid sources (.mmd) and rendered PNGs
prompts/                exact prompts given to AI tools
evidence/               AI exchange log and screenshots
```

## Commands
```bash
# Run locally (fetch() needs http, not file://)
python3 -m http.server 8000      # then open http://localhost:8000/?lang=kk

# Validate JSON files have identical keys / copy Kazakh text into the HTML fallback
python3 scripts/check_i18n.py
python3 scripts/sync_fallback.py

# Run the 17 automated acceptance tests (needs Python Playwright + Chrome)
python3 tests/run_tests.py                                   # against http://localhost:8765
python3 tests/run_tests.py https://yenglik-sailaukhan.freedev.app

# Render diagrams (optional, needs @mermaid-js/mermaid-cli)
mmdc -i diagrams/sitemap.mmd -o diagrams/sitemap.png
```
Deployment: upload everything except `docs/`, `diagrams/`, `prompts/`, `evidence/`, `scripts/`, `tests/` to `htdocs/` on InfinityFree (File Manager or FTP).

## Conventions
- **HTML:** semantic elements, one `h1`, every image has `alt` (+ `data-i18n-alt`), `width`/`height` set, `loading="lazy"` except the hero photo.
- **i18n:** every visible string has a `data-i18n="section.key"` key present in all three JSON files. Insert with `textContent` only. Never hard-code RU/EN text in HTML.
- **CSS:** use custom properties from `:root`; mobile-first; breakpoints 400 px (header), 768 px, 1024 px, 1200 px (full nav bar); BEM-like class names (`card`, `card__title`, `timeline__item`); respect `prefers-reduced-motion`.
- **JS:** vanilla, `"use strict"`, no globals except `window.YS.i18n` (init, setLanguage, t, getLanguage); no dependencies; each feature in `main.js` starts inside its own try/catch.
- **Content rules:** only facts from `docs/02_content_privacy_ethics.md`; never add grades, phone numbers, addresses, IDs or documents; never invent achievements.
- **Links:** external links use `target="_blank" rel="noopener noreferrer"`.
- **Commits:** imperative, meaningful, with requirement IDs when relevant, e.g. `feat(i18n): persist language in localStorage (FR-03)`.
- **Secrets:** never commit passwords, FTP credentials or `.env` files.
- **Contact address** `y_sailaukhan@kbtu.kz` appears in `index.html` (link) and `js/contact.js` (`TO`): change both together.
- **Security:** `.htaccess` sends a Content-Security-Policy (`script-src 'self'`, `style-src 'self'`): no inline `<script>`, no `style=""` attributes, no third-party URLs.

## Acceptance criteria (summary)
- All FR/NFR acceptance criteria in `docs/01_requirements_and_agile_plan.md` pass on the deployed HTTPS site.
- Switching ҚАЗ/РУС/ENG changes every visible string, alt text and `<html lang>`; no untranslated text.
- No horizontal scroll at 320 px; layout correct at 375 / 768 / 1024 / 1440 px.
- Lighthouse (mobile): Accessibility ≥ 90, Performance ≥ 85.
- No console errors; no broken links or images; 404 page works.
