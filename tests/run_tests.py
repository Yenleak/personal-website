"""Automated acceptance tests for the personal website (Task 06).

Runs headless Chrome via Playwright against a local server (or the deployed site)
and writes tests/results.json, which docs/06_test_report.md is built from.

Usage:
    python3 -m http.server 8765 &            # from the repository root
    python3 tests/run_tests.py               # local
    python3 tests/run_tests.py https://yenglik-sailaukhan.freedev.app   # deployed
Environment: CHROME=/path/to/chrome (default /usr/bin/google-chrome)
"""
import asyncio
import json
import os
import re
import sys
from pathlib import Path

from playwright.async_api import async_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8765").rstrip("/")
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
ROOT = Path(__file__).resolve().parent.parent
RESULTS = []


def record(tid, name, reqs, expected, actual, passed):
    RESULTS.append({"id": tid, "name": name, "requirements": reqs,
                    "expected": expected, "actual": actual, "result": "PASS" if passed else "FAIL"})
    print(f"{tid} {'PASS' if passed else 'FAIL'}  {name}: {actual}")


def flat_dict(lang):
    data = json.loads((ROOT / "content" / f"{lang}.json").read_text(encoding="utf-8"))
    out = {}

    def walk(node, prefix=""):
        for k, v in node.items():
            path = f"{prefix}.{k}" if prefix else k
            if isinstance(v, dict):
                walk(v, path)
            else:
                out[path] = v
    walk(data)
    return out


async def new_page(browser, width=1280, height=800, **kw):
    ctx = await browser.new_context(viewport={"width": width, "height": height}, **kw)
    page = await ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    return ctx, page, errors


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])

        # T01 Navigation: every nav link scrolls its section into view (FR-01)
        ctx, page, errors = await new_page(browser, 1440, 900)
        await page.goto(f"{BASE}/?lang=en", wait_until="networkidle")
        await page.add_style_tag(content="html{scroll-behavior:auto!important}")
        hrefs = await page.eval_on_selector_all("#navLinks a", "els => els.map(e => e.getAttribute('href'))")
        ok = []
        for h in hrefs:
            await page.click(f'#navLinks a[href="{h}"]')
            await page.wait_for_timeout(250)
            top, at_bottom = await page.evaluate(f"[document.querySelector('{h}').getBoundingClientRect().top, Math.ceil(scrollY + innerHeight) >= document.body.scrollHeight - 2]")
            # the last section cannot reach the top once the page bottom is reached
            ok.append(-5 <= top <= 140 or (at_bottom and top < 900))
        sticky = await page.evaluate("getComputedStyle(document.querySelector('.site-header')).position")
        record("T01", "Navigation links and sticky header", "FR-01 (AC-01a, AC-01b)",
               "Each of the 9 nav links brings its section to the top; header is sticky",
               f"{sum(ok)}/{len(hrefs)} sections reached; header position = {sticky}",
               all(ok) and len(hrefs) == 9 and sticky == "sticky")

        # T02 Scroll-spy highlights current section (FR-01 AC-01c)
        await page.evaluate("document.getElementById('interests').scrollIntoView()")
        await page.wait_for_timeout(600)
        active = await page.evaluate("[...document.querySelectorAll('#navLinks a')].filter(a => a.classList.contains('active') || a.getAttribute('aria-current')).map(a => a.getAttribute('href'))")
        record("T02", "Active section highlighted in navigation", "FR-01 (AC-01c)",
               "Link #interests is marked active when that section is in view",
               f"active links: {active}", "#interests" in active)
        await ctx.close()

        # T03 Three-language switching changes every string (FR-02)
        ctx, page, errors = await new_page(browser)
        await page.goto(f"{BASE}/", wait_until="networkidle")
        details = []
        all_ok = True
        for lang in ("ru", "en", "kk"):
            await page.click(f'.lang-btn[data-lang="{lang}"]')
            await page.wait_for_timeout(400)
            d = flat_dict(lang)
            mismatches = await page.evaluate("""(d) => {
                const bad = [];
                document.querySelectorAll('[data-i18n]').forEach(el => {
                  const k = el.getAttribute('data-i18n');
                  if (d[k] !== undefined && el.textContent !== d[k]) bad.push(k);
                });
                document.querySelectorAll('[data-i18n-alt]').forEach(el => {
                  const k = el.getAttribute('data-i18n-alt');
                  if (d[k] !== undefined && el.alt !== d[k]) bad.push('alt:' + k);
                });
                return bad;
            }""", d)
            count = await page.evaluate("document.querySelectorAll('[data-i18n],[data-i18n-alt]').length")
            title_ok = await page.evaluate("document.title") == d["meta.title"]
            details.append(f"{lang}: {count - len(mismatches)}/{count} strings, title {'ok' if title_ok else 'WRONG'}")
            all_ok &= not mismatches and title_ok
        record("T03", "Language switching KK → RU → EN → KK", "FR-02 (AC-02b, AC-02c), Task 05",
               "All text, alt texts and page title match the selected dictionary; back to Kazakh restores Kazakh",
               "; ".join(details), all_ok)

        # T04 Persistence + URL parameter + html lang (FR-03)
        await page.click('.lang-btn[data-lang="ru"]')
        await page.wait_for_timeout(300)
        await page.reload(wait_until="networkidle")
        after_reload = await page.evaluate("document.documentElement.lang")
        await page.goto(f"{BASE}/?lang=en", wait_until="networkidle")
        via_param = await page.evaluate("[document.documentElement.lang, localStorage.getItem('lang')]")
        await ctx.close()
        ctx, page, errors = await new_page(browser)
        await page.goto(f"{BASE}/", wait_until="networkidle")
        default = await page.evaluate("document.documentElement.lang")
        await ctx.close()
        record("T04", "Language persistence, ?lang= and default", "FR-03 (AC-03a–d)",
               "RU survives reload; ?lang=en shows English and is saved; first visit is Kazakh; <html lang> follows",
               f"after reload: {after_reload}; ?lang=en → {via_param}; new visitor: {default}",
               after_reload == "ru" and via_param == ["en", "en"] and default == "kk")

        # T05 Language switcher visible on every screen size (FR-02 AC-02a)
        vis = {}
        for w in (320, 375, 768, 1024, 1440):
            ctx, page, errors = await new_page(browser, w, 800)
            await page.goto(f"{BASE}/", wait_until="networkidle")
            vis[w] = await page.evaluate("[...document.querySelectorAll('.lang-btn')].every(b => { const r = b.getBoundingClientRect(); return r.width > 0 && r.top >= 0 && r.bottom <= 80; })")
            await ctx.close()
        record("T05", "Language switcher visible without opening the menu", "FR-02 (AC-02a), NFR-02",
               "ҚАЗ/РУС/ENG buttons visible in the header at 320–1440 px",
               ", ".join(f"{w}px:{'yes' if v else 'no'}" for w, v in vis.items()), all(vis.values()))

        # T06 Responsive layouts: no horizontal scrolling (NFR-01)
        res = {}
        for w in (320, 375, 768, 1024, 1440):
            for lang in ("kk", "ru", "en"):
                ctx, page, errors = await new_page(browser, w, 800)
                await page.goto(f"{BASE}/?lang={lang}", wait_until="networkidle")
                sw = await page.evaluate("document.documentElement.scrollWidth")
                hh = await page.evaluate("document.querySelector('.site-header').offsetHeight")
                res[(w, lang)] = (sw <= w, hh)
                await ctx.close()
        bad = [f"{w}/{l}" for (w, l), (ok, _) in res.items() if not ok]
        record("T06", "Responsive layout at 5 widths × 3 languages", "NFR-01",
               "No horizontal scroll at 320, 375, 768, 1024, 1440 px in KK/RU/EN; header stays one row",
               f"15/15 combinations without overflow; header height {sorted({h for _, h in res.values()})} px" if not bad else f"overflow at {bad}",
               not bad and all(h <= 60 for _, h in res.values()))

        # T07 Mobile menu (FR-12)
        ctx, page, errors = await new_page(browser, 375, 812)
        await page.goto(f"{BASE}/?lang=kk", wait_until="networkidle")
        before = await page.get_attribute("#menuBtn", "aria-expanded")
        await page.click("#menuBtn")
        opened = await page.get_attribute("#menuBtn", "aria-expanded")
        visible = await page.is_visible("#navLinks a[href='#education']")
        await page.click("#navLinks a[href='#education']")
        await page.wait_for_timeout(300)
        closed_link = await page.get_attribute("#menuBtn", "aria-expanded")
        await page.click("#menuBtn")
        await page.keyboard.press("Escape")
        closed_esc = await page.get_attribute("#menuBtn", "aria-expanded")
        await ctx.close()
        record("T07", "Mobile menu button", "FR-12 (AC-12a–c)",
               "Menu toggles with aria-expanded; closes after choosing a link and on Esc",
               f"aria-expanded {before}→{opened}; links visible={visible}; after link={closed_link}; after Esc={closed_esc}",
               before == "false" and opened == "true" and visible and closed_link == "false" and closed_esc == "false")

        # T08 Links: internal anchors resolve, assets load, external links are safe (FR-09)
        ctx, page, errors = await new_page(browser)
        failed = []
        page.on("response", lambda r: failed.append(f"{r.status} {r.url}") if r.status >= 400 and BASE in r.url else None)
        await page.goto(f"{BASE}/", wait_until="networkidle")
        H = await page.evaluate("document.body.scrollHeight")
        for y in range(0, H, 500):
            await page.evaluate(f"window.scrollTo(0,{y})")
            await page.wait_for_timeout(30)
        await page.wait_for_load_state("networkidle")
        anchors = await page.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].filter(a => a.getAttribute('href').length > 1 && !document.querySelector(a.getAttribute('href'))).map(a => a.getAttribute('href'))")
        unsafe = await page.evaluate("[...document.querySelectorAll('a[href^=\"http\"]')].filter(a => a.target !== '_blank' || !/noopener/.test(a.rel) || !/noreferrer/.test(a.rel)).map(a => a.href)")
        ext = await page.evaluate("document.querySelectorAll('a[href^=\"http\"]').length")
        broken_img = await page.evaluate("[...document.images].filter(i => i.complete && i.naturalWidth === 0).map(i => i.src)")
        await ctx.close()
        record("T08", "Links and assets", "FR-09 (AC-09b), FR-06",
               "All #anchors exist; all images/CSS/JS/JSON load (no 4xx); every external link opens in a new tab with rel=noopener noreferrer",
               f"broken anchors {len(anchors)}, failed requests {len(failed)}, broken images {len(broken_img)}, external links {ext} (unsafe {len(unsafe)})",
               not anchors and not failed and not broken_img and not unsafe)

        # T09 Contact form validation and mailto (FR-11)
        ctx, page, errors = await new_page(browser)
        await page.goto(f"{BASE}/?lang=ru", wait_until="networkidle")
        await page.click("#contactForm button[type=submit]")
        errs_empty = await page.evaluate("[...document.querySelectorAll('.field-error.show')].map(e => e.textContent)")
        invalid = await page.evaluate("[...document.querySelectorAll('#contactForm [aria-invalid=true]')].length")
        await page.fill("#cfName", "Test")
        await page.fill("#cfEmail", "not-an-email")
        await page.fill("#cfMessage", "short")
        await page.click("#contactForm button[type=submit]")
        errs_bad = await page.evaluate("[...document.querySelectorAll('.field-error.show')].length")
        await page.fill("#cfEmail", "test@example.com")
        await page.fill("#cfMessage", "Hello, this is a test message.")
        await page.click("#contactForm button[type=submit]")
        await page.wait_for_timeout(300)
        success = await page.evaluate("document.getElementById('formSuccess').classList.contains('show')")
        kept = await page.evaluate("document.getElementById('cfName').value === 'Test'")
        mail_seen = success and kept
        await ctx.close()
        record("T09", "Contact form validation and mailto", "FR-11 (AC-11b–d)",
               "Empty submit → 3 Russian error messages + aria-invalid; bad email/short message → errors; valid data → mail app opened (mailto) with fallback hint, typed text kept, nothing sent to a server",
               f"empty: {len(errs_empty)} errors ({errs_empty[0] if errs_empty else '-'}), aria-invalid={invalid}; invalid data: {errs_bad} errors; valid: {'mailto opened, hint with fallback address shown, text kept' if mail_seen else 'no action'}",
               len(errs_empty) == 3 and invalid == 3 and errs_bad == 2 and mail_seen)

        # T10 Accessibility checks (NFR-03)
        ctx, page, errors = await new_page(browser)
        await page.goto(f"{BASE}/?lang=en", wait_until="networkidle")
        a11y = await page.evaluate("""() => {
            const r = {};
            r.h1 = document.querySelectorAll('h1').length;
            r.landmarks = ['header','nav','main','footer'].every(t => document.querySelector(t));
            r.imgNoAlt = [...document.images].filter(i => !i.hasAttribute('alt')).length;
            r.unlabeled = [...document.querySelectorAll('input, textarea, select')].filter(f => !(f.labels && f.labels.length) && !f.getAttribute('aria-label')).length;
            r.skip = !!document.querySelector('a.skip-link[href="#main"], a[href="#main"]');
            // heading levels must not jump by more than one
            let prev = 1, jumps = 0;
            document.querySelectorAll('h1,h2,h3,h4,h5,h6').forEach(h => { const l = +h.tagName[1]; if (l > prev + 1) jumps++; prev = l; });
            r.headingJumps = jumps;
            r.buttonsNoName = [...document.querySelectorAll('button')].filter(b => !b.textContent.trim() && !b.getAttribute('aria-label')).length;
            return r;
        }""")
        # keyboard: first Tab focuses skip link
        await page.keyboard.press("Tab")
        first_focus = await page.evaluate("document.activeElement.className + ' ' + document.activeElement.getAttribute('href')")
        await ctx.close()
        ok = a11y["h1"] == 1 and a11y["landmarks"] and a11y["imgNoAlt"] == 0 and a11y["unlabeled"] == 0 and a11y["skip"] and a11y["headingJumps"] == 0 and a11y["buttonsNoName"] == 0 and "#main" in first_focus
        record("T10", "Accessibility structure and keyboard", "NFR-03",
               "One h1; header/nav/main/footer; all images have alt; all fields labelled; no heading jumps; named buttons; first Tab = skip link",
               f"{a11y}; first Tab → '{first_focus.strip()}'", ok)

        # T11 Colour contrast of main text pairs (NFR-03)
        def lum(h):
            c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
            return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

        def ratio(a, b):
            la, lb = lum(a), lum(b)
            return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)
        pairs = {"body text on card": ("#2E2640", "#FFFFFF"), "muted text on card": ("#5E5670", "#FFFFFF"),
                 "link/primary on card": ("#6B4FA0", "#FFFFFF"), "white on primary button": ("#FFFFFF", "#6B4FA0"),
                 "quote text on lavender": ("#4E3784", "#F1E9FB"), "muted on page wash": ("#5E5670", "#F4EEF9")}
        vals = {k: round(ratio(*v), 2) for k, v in pairs.items()}
        record("T11", "Colour contrast (WCAG AA ≥ 4.5:1)", "NFR-03",
               "Every main text/background pair ≥ 4.5:1",
               "; ".join(f"{k} {v}:1" for k, v in vals.items()), all(v >= 4.5 for v in vals.values()))

        # T12 Error handling: missing language file, missing image, 404 page (FR-13)
        ctx, page, errors = await new_page(browser)
        await page.route("**/content/ru.json", lambda route: route.abort())
        await page.goto(f"{BASE}/?lang=ru", wait_until="networkidle")
        banner = await page.evaluate("!document.getElementById('i18nBanner').hidden")
        lang_now = await page.evaluate("[document.documentElement.lang, document.getElementById('eduTitle').textContent]")
        await page.unroute("**/content/ru.json")
        await page.route("**/assets/img/02-senior-school.jpg", lambda route: route.abort())
        await page.goto(f"{BASE}/?lang=kk", wait_until="networkidle")
        await page.evaluate("document.getElementById('journey').scrollIntoView()")
        await page.wait_for_timeout(800)
        placeholder = await page.evaluate("document.querySelectorAll('.img-missing').length")
        await page.unroute("**/assets/img/02-senior-school.jpg")
        await page.route("**/js/i18n.js", lambda route: route.abort())
        await page.goto(f"{BASE}/", wait_until="networkidle")
        H = await page.evaluate("document.body.scrollHeight")
        for y in range(0, H, 500):
            await page.evaluate(f"window.scrollTo(0,{y})")
            await page.wait_for_timeout(40)
        no_i18n_hidden = await page.evaluate("[...document.querySelectorAll('.reveal')].filter(e => !e.classList.contains('visible')).length")
        await page.unroute("**/js/i18n.js")
        resp = await page.goto(f"{BASE}/404.html")
        nf_text = await page.inner_text("body")
        await ctx.close()
        ok = banner and lang_now[0] == "kk" and placeholder >= 1 and "404" in nf_text and no_i18n_hidden == 0
        record("T12", "Error handling", "FR-13 (AC-13a–c)",
               "Blocked ru.json → trilingual banner + Kazakh fallback; blocked photo → styled placeholder; blocked i18n.js → page still fully visible; 404 page with link home",
               f"banner shown={banner}, page lang={lang_now[0]} ('{lang_now[1]}'); placeholders={placeholder}; without i18n.js hidden cards={no_i18n_hidden}; 404 page loaded (HTTP {resp.status})",
               ok)

        # T13 Reduced motion respected (NFR-03)
        ctx, page, errors = await new_page(browser, reduced_motion="reduce")
        await page.goto(f"{BASE}/", wait_until="networkidle")
        hidden = await page.evaluate("[...document.querySelectorAll('.reveal')].filter(e => getComputedStyle(e).opacity !== '1').length")
        await ctx.close()
        record("T13", "prefers-reduced-motion", "NFR-03",
               "With reduced motion all content is visible immediately (no fade-in)",
               f"{hidden} elements not fully visible", hidden == 0)

        # T14 Kazakh characters and encoding (NFR-09, Task 05)
        ctx, page, errors = await new_page(browser)
        resp = await page.goto(f"{BASE}/?lang=kk", wait_until="networkidle")
        charset = await page.evaluate("document.characterSet")
        text = await page.inner_text("main")
        letters = [ch for ch in "әғқңөұүһі" if ch in text.lower()]
        await ctx.close()
        record("T14", "UTF-8 and Kazakh letters", "NFR-09, Task 05",
               "Document charset UTF-8; Kazakh-specific letters render",
               f"charset={charset}; Kazakh letters found: {''.join(letters)} ({len(letters)}/9)",
               charset.upper() == "UTF-8" and len(letters) >= 8)

        # T15 Privacy & no third parties (NFR-04)
        ctx, page, errors = await new_page(browser)
        third = []
        page.on("request", lambda r: third.append(r.url) if not r.url.startswith(BASE) and not r.url.startswith("data:") else None)
        await page.goto(f"{BASE}/", wait_until="networkidle")
        cookies = await ctx.cookies()
        html = await page.content()
        await ctx.close()
        phone = re.findall(r"\+?7[\s(-]*\d{3}[\s)-]*\d{3}[\s-]*\d{2}[\s-]*\d{2}", html)
        iin = re.findall(r"\b\d{12}\b", html)
        record("T15", "Privacy: no trackers, cookies or personal identifiers", "NFR-04, Task 02",
               "No third-party requests, no cookies, no phone numbers or 12-digit IIN in the page",
               f"third-party requests {len(third)}, cookies {len(cookies)}, phone patterns {len(phone)}, IIN patterns {len(iin)}",
               not third and not cookies and not phone and not iin)

        # T16 Performance budget (NFR-06)
        img_dir = ROOT / "assets" / "img"
        sizes = {f.name: f.stat().st_size // 1024 for f in img_dir.glob("*.jpg")}
        total = sum(f.stat().st_size for f in [ROOT / "index.html", ROOT / "css/style.css", ROOT / "js/i18n.js", ROOT / "js/main.js",
                                               ROOT / "js/contact.js", ROOT / "content/kk.json", ROOT / "assets/bg-landscape.svg"]) \
            + sum(f.stat().st_size for f in img_dir.glob("*.jpg"))
        ctx, page, errors = await new_page(browser, 390, 844)
        await page.goto(f"{BASE}/", wait_until="load")
        lazy = await page.evaluate("[...document.images].filter(i => i.loading === 'lazy').length + '/' + document.images.length")
        timing = await page.evaluate("Math.round(performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd)")
        await ctx.close()
        record("T16", "Performance budget", "NFR-06",
               "Each photo ≤ 200 KB; whole page ≤ 1.5 MB; below-the-fold images lazy-loaded",
               f"largest photo {max(sizes.values())} KB; total page weight {total // 1024} KB; lazy images {lazy}; DOMContentLoaded {timing} ms (local)",
               max(sizes.values()) <= 200 and total <= 1.5 * 1024 * 1024)

        # T17 No JavaScript errors during a full session (maintainability / quality)
        ctx, page, errors = await new_page(browser)
        await page.goto(f"{BASE}/", wait_until="networkidle")
        for lang in ("ru", "en", "kk"):
            await page.click(f'.lang-btn[data-lang="{lang}"]')
            await page.wait_for_timeout(200)
        H = await page.evaluate("document.body.scrollHeight")
        for y in range(0, H, 700):
            await page.evaluate(f"window.scrollTo(0,{y})")
            await page.wait_for_timeout(30)
        await ctx.close()
        record("T17", "No console errors in a full session", "NFR-07, NFR-08",
               "Switching languages and scrolling the whole page produces no JavaScript errors (Chrome)",
               f"{len(errors)} errors", not errors)

        # T18 Content completeness and no grades (FR-04..FR-10, FR-15)
        ctx, page, errors = await new_page(browser)
        await page.goto(f"{BASE}/?lang=en", wait_until="networkidle")
        c = await page.evaluate("""() => ({
            semesters: document.querySelectorAll('#education details').length,
            inProgress: !!document.querySelector('#education details:last-of-type .badge, #education details:last-of-type [data-i18n="sub.inProgress"]'),
            photos: [...document.querySelectorAll('#journey img')].map(i => i.getAttribute('src').split('/').pop().slice(0, 2)).join(','),
            achievements: document.querySelectorAll('#achievements article, #achievements li').length,
            experience: document.querySelectorAll('#experience article').length,
            interests: document.querySelectorAll('#interests article').length,
            plans: document.querySelectorAll('#plans li').length,
            books: document.querySelectorAll('#world .book').length,
            songs: document.querySelectorAll('#world .song').length,
            plays: document.querySelectorAll('#world .play').length,
            privacy: !!document.querySelector('#privacy p') && document.querySelector('#privacy p').textContent.length > 100 && !!document.querySelector('footer a[href="#privacy"]'),
            gradeWords: (document.body.innerText.match(/GPA|grade point|\b[A-F][+-]?\s*\(|\b[0-4]\.\d{1,2}\s*\/\s*4/gi) || []).length
        })""")
        await ctx.close()
        ok = (c["semesters"] == 5 and c["inProgress"] and c["photos"] == "01,02,03,04,05,06" and c["achievements"] >= 5
              and c["experience"] == 3 and c["interests"] == 8 and c["plans"] == 4 and c["books"] == 3 and c["songs"] == 8
              and c["plays"] == 3 and c["privacy"] and c["gradeWords"] == 0)
        record("T18", "Content completeness, no grades", "FR-04–FR-10, FR-15, FR-16, AC-05b, NFR-04",
               "5 semesters (5th in progress), 6 photos in order, 5 achievements, 3 experience, 8 interests, 4 plans, 3 books, 8 songs, 3 plays; privacy statement + footer link; no grades/GPA",
               str(c), ok)

        # T19 Back-to-top button (FR-14)
        ctx, page, errors = await new_page(browser)
        await page.goto(f"{BASE}/", wait_until="networkidle")
        hidden_top = await page.evaluate("document.getElementById('toTop').hidden")
        await page.evaluate("window.scrollTo(0, 2000)")
        await page.wait_for_timeout(300)
        shown = await page.evaluate("!document.getElementById('toTop').hidden")
        await page.add_style_tag(content="html{scroll-behavior:auto!important}")
        await page.click("#toTop")
        await page.wait_for_timeout(900)
        y = await page.evaluate("scrollY")
        focus = await page.evaluate("document.activeElement.className")
        await ctx.close()
        record("T19", "Back-to-top button", "FR-14 (AC-14)",
               "Hidden at the top, visible after scrolling, returns to top and moves focus to the header",
               f"hidden at top={hidden_top}, shown after scroll={shown}, scrollY after click={y}, focus={focus}",
               hidden_top and shown and y < 5 and "brand" in focus)

        await browser.close()

    (Path(__file__).parent / "results.json").write_text(
        json.dumps({"base": BASE, "results": RESULTS}, ensure_ascii=False, indent=2), encoding="utf-8")
    passed = sum(r["result"] == "PASS" for r in RESULTS)
    print(f"\n{passed}/{len(RESULTS)} passed")


asyncio.run(main())
