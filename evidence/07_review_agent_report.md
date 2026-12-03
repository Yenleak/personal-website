# Agentic review — complete response (unchanged)

Tool: Claude sub-agent (general-purpose, independent context), model Claude Opus 5.5
Date: 4 December 2026
Prompt: see docs/07_ai_review.md §2

---
Code review of /home/claude/review_snapshot (read-only; I changed no files)

I read every file listed in the repository map. I also ran `scripts/check_i18n.py`, which reports that all three language files have the same keys. A separate script confirmed that every data-i18n* key in index.html exists in all three JSON files. The photos are under 200 KB each and contain no EXIF or GPS markers. I found no privacy violations against docs/02: no phone, address, ID, grades or documents. 14 findings follow, most important first.

1. **R-01 – requirements / accessibility – HIGH**
   - **Where:** js/main.js line 96; css/style.css lines 469–474; index.html line 8.
   - **Problem:** If `js/i18n.js` fails to load (404 after an incomplete FTP upload, a blocker, or a syntax error), `window.YS` is undefined. Then `window.YS.i18n.init();` throws a TypeError inside the DOMContentLoaded handler, so `initMenu()`, `initReveal()`, `initToTop()` and `initImageFallback()` never run. Because `<script>document.documentElement.classList.add("js");</script>` has already run, `.js .reveal { opacity: 0; transform: translateY(18px); }` hides every card, the hero photo, the timeline, the accordions and the plans list for good. The mobile menu also stops working. One failed request blanks most of the page, which breaks FR-13 (graceful errors) and FR-12. The same happens if `IntersectionObserver` throws.
   - **Fix:** wrap each init in try/catch and call `window.YS.i18n.init()` only if it exists; in `initReveal`, add `if (!('IntersectionObserver' in window)) { items.forEach(function (el) { el.classList.add('visible'); }); return; }`.

2. **R-02 – requirements (FR-13 AC-13a) / accessibility – MEDIUM**
   - **Where:** js/i18n.js lines 146–149; index.html lines 498–499; content/en.json line 255.
   - **Problem:** When ru.json or en.json fails, the code calls `render(DEFAULT_LANG); showBanner(true);`, so the banner is filled from the Kazakh dictionary. The visitor who chose RU/EN gets an error they probably cannot read. The `banner.text` strings in ru.json and en.json can never be shown, because they live in the very file that failed: they are dead content. `render(DEFAULT_LANG)` also writes `localStorage.lang = 'kk'` and rewrites `?lang=kk`, so a temporary network error permanently overwrites the visitor's choice (FR-03 AC-03a). The banner is a `role="status"` region that is un-hidden together with its content, which many screen readers do not announce.
   - **Fix:** Hard-code a trilingual banner in index.html, like 404.html does; remove its data-i18n; in the catch block apply the Kazakh text without persisting it (`render(DEFAULT_LANG, false)`); use `role="alert"`.

3. **R-03 – accessibility (NFR-03) – MEDIUM**
   - **Where:** index.html lines 474–485; css/style.css lines 394–400; js/contact.js lines 12–15.
   - **Problem:** Each input has a permanent `aria-describedby="errName"` (and errEmail, errMsg), but the error is only hidden with `.field-error { display: none; }`. Directly referenced hidden content is still read, so screen readers announce an error on first focus, before any error exists. The errors are not in a live region.
   - **Fix:** Add `aria-describedby` only while the error is shown (set/remove in `setFieldError`); remove the static attribute from the HTML.

4. **R-04 – requirements (FR-11 AC-11d) / usability – MEDIUM**
   - **Where:** js/contact.js lines 48–59.
   - **Problem:** The code shows success and clears the form immediately after `window.location.href = 'mailto:' …` (`success.classList.add('show'); form.reset();`). Nothing confirms a mail client opened; on machines without a mail handler nothing happens, yet the visitor sees the success text and loses the typed message. The body uses `'\n'`, but RFC 6068 requires CRLF (`%0D%0A`); no `maxlength` is set.
   - **Fix:** Do not call `form.reset()`; change the success text to a hint with the fallback address; join lines with `'\r\n'`; add `maxlength="1500"`.

5. **R-05 – security (NFR-05) – MEDIUM**
   - **Where:** js/i18n.js lines 12 and 98; index.html line 308.
   - **Problem:** `['data-i18n-href', 'href']` lets the JSON set any `href` through `el.setAttribute(pair[1], dict[key]);` with no check. A `javascript:` value in a content file (careless edit, tampered upload, compromised FTP account) would run on click.
   - **Fix:** `if (pair[1] === 'href' && !/^https:\/\//i.test(value)) return;` or remove `data-i18n-href`.

6. **R-06 – accessibility (NFR-03, contrast ≥ 4.5:1) – MEDIUM**
   - **Where:** css/style.css lines 621–641.
   - **Problem:** Book-cover titles and authors are white and sit at the light end of the gradients (`#E9B9D2`, `#B7CCE0`, `#F4C6D3`); white on `#F4C6D3` is about 1.5:1. The author line is about 10 px (`font-size: 0.62rem`). `aria-hidden` does not exempt it from contrast rules.
   - **Fix:** Darken the gradient end or add a dark scrim behind the text; raise the author size to at least 0.75rem.

7. **R-07 – accessibility (reduced motion, FR-06 AC-06c / NFR-03) – LOW-MEDIUM**
   - **Where:** js/main.js line 77; css/style.css lines 509–516.
   - **Problem:** `window.scrollTo({ top: 0, behavior: 'smooth' });` overrides the reduced-motion CSS; focus stays on the button after the scroll.
   - **Fix:** `var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches; window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); document.querySelector('.skip-link').focus({ preventScroll: true });`

8. **R-08 – requirements (NFR-06 performance) – LOW-MEDIUM**
   - **Where:** index.html lines 74–75, 80, 84.
   - **Problem:** The hero image (`fetchpriority="high"`) is inside `<figure class="hero-photo reveal">`, held at `opacity: 0` until JS and IntersectionObserver run, delaying LCP; same for `.hero-quote reveal` and `.about-card reveal`.
   - **Fix:** Remove `reveal` from the three hero elements.

9. **R-09 – security (NFR-05 headers) – LOW**
   - **Where:** .htaccess lines 17–22.
   - **Problem:** `Header set` uses the "onsuccess" table, so headers are omitted on the 301 redirect and the 404 response. No Content-Security-Policy.
   - **Fix:** `Header always set …` for all headers plus `Content-Security-Policy "default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; frame-ancestors 'self'; base-uri 'self'; form-action 'self'"`; the inline `<script>` in index.html must move to an external file or get a hash.

10. **R-10 – maintainability / requirements (FR-02 consistency) – LOW**
    - **Where:** index.html line 308 vs content/kk.json line 178.
    - **Problem:** HTML fallback `href="https://en.wikipedia.org/wiki/BTS"` but kk.json `"href2": "https://ru.wikipedia.org/wiki/BTS"`; a Kazakh visitor gets a different link depending on whether kk.json loaded.
    - **Fix:** Make the HTML `href` equal to kk.json; extend the sync/check script.

11. **R-11 – maintainability (AGENTS.md consistency, dead code) – LOW**
    - **Where:** js/i18n.js lines 170–171; js/main.js line 21; css/style.css line 698.
    - **Problem:** AGENTS.md says "no globals except a single `window.I18N` API" but code exposes `window.YS.i18n`; `panel.querySelectorAll('a, .lang-btn')` – `.lang-btn` matches nothing inside the panel; `.poem-card::after { background: inherit; background: url(…) }` has a dead first declaration.
    - **Fix:** Update AGENTS.md, use `panel.querySelectorAll('a')`, delete `background: inherit;`.

12. **R-12 – requirements (traceability FR-01 / NFR-01 / AGENTS.md) – LOW**
    - **Where:** index.html lines 56 and 326–447; css/style.css lines 478 and 519.
    - **Problem:** The ninth section `#world` has no requirement ID; CSS uses 399 px and 1200 px breakpoints while NFR-01/AGENTS.md list only 768/1024 px.
    - **Fix:** Add FR-15 "My world" with acceptance criteria and list all breakpoints.

13. **R-13 – accessibility (FR-13 AC-13c) – LOW**
    - **Where:** js/main.js lines 83–87.
    - **Problem:** On image error `photo.classList.add('img-missing'); img.remove();` removes the translated alt text; no `.hero-photo.img-missing` style exists.
    - **Fix:** `photo.setAttribute('role', 'img'); photo.setAttribute('aria-label', img.alt);` and add a hero placeholder rule.

14. **R-14 – maintainability – LOW**
    - **Where:** js/contact.js line 6; index.html line 468.
    - **Problem:** The contact address is duplicated: `var TO = 'y_sailaukhan@kbtu.kz';` and `<a class="text-link" href="mailto:y_sailaukhan@kbtu.kz">`.
    - **Fix:** `var TO = (document.querySelector('a[href^="mailto:"]') || {}).href.replace('mailto:', '')`, or a `data-to` attribute on the form.

**Checked and fine:** translations written with `textContent` only (no `innerHTML`/`eval`); every `target="_blank"` link has `rel="noopener noreferrer"`; mailto subject/body use `encodeURIComponent`; one `h1` and sensible heading order; images have translated `alt`, `width`/`height`, lazy loading for the timeline; skip link, `:focus-visible`, `aria-expanded`/`aria-controls`, Escape-to-close, `aria-pressed`, `<html lang>` updates and `?lang` → localStorage → `kk` detection are correct; no secrets; photos under 200 KB with no EXIF.

_Note: code blocks in the original fixes for R-01, R-02, R-05, R-06 and R-09 are summarised inline above with the same code; wording of problems and fixes is otherwise unchanged._
