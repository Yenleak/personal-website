# Task 03. Software Design and UML

**Project:** Personal website of Yenglik Sailaukhan
**Version:** 1.0, 1 December 2026

Editable diagram sources (Mermaid) are in `/diagrams`:

| Diagram | Type required by the brief | Source | Rendered |
|---------|---------------------------|--------|----------|
| Sitemap | Sitemap | `diagrams/sitemap.mmd` | `diagrams/sitemap.png` |
| Language switching | **Sequence diagram** | `diagrams/sequence_language_switch.mmd` | `diagrams/sequence_language_switch.png` |
| Front-end components | **Component / class diagram** | `diagrams/component_diagram.mmd` | `diagrams/component_diagram.png` |

---

## 1. Architecture

A **static, single-page website** with no build step:

```
Browser ──HTTPS──► InfinityFree (Apache)
                    ├── .htaccess        HTTPS redirect, security headers, 404, UTF-8
                    ├── index.html       semantic structure + Kazakh fallback text
                    ├── 404.html         trilingual error page
                    ├── css/style.css    design tokens + mobile-first layout
                    ├── js/i18n.js       language loading and switching
                    ├── js/main.js       menu, scroll-spy, reveal animations, back-to-top, image fallback
                    ├── js/contact.js    form validation + mailto builder
                    ├── content/{kk,ru,en}.json   all translatable text
                    └── assets/img/*.jpg six optimised photos (EXIF removed)
```

- **Presentation** (HTML + CSS) is separated from **content** (JSON dictionaries) and **behaviour** (three small JS modules).
- No server-side code is required, so the same files run locally (`python -m http.server`) and on InfinityFree.
- No external scripts, fonts or trackers are loaded.

## 2. Page and component structure

| Section (anchor) | Components | Requirement |
|------------------|-----------|-------------|
| Header | Skip link, name/logo, nav links, language switcher (KZ/RU/EN), menu button (mobile) | FR-01, FR-02, FR-12 |
| `#about` | Hero: current photo, name (h1), tagline, short intro, "Contact me" button | G1 |
| `#education` | Two cards (KBTU, school) + accordion of 5 semesters with subject lists | FR-04, FR-05 |
| `#journey` | Vertical timeline (horizontal on desktop) of 6 photo cards with year + caption | FR-06 |
| `#achievements` | List of 5 achievement cards with small icons | FR-07 |
| `#experience` | 3 experience cards (mentor, Helping Hands, sales consultant) | FR-08 |
| `#interests` | Grid of 8 interest cards; some with an external link | FR-09 |
| `#world` | "My world": 3 books (CSS covers, *Akbilek* excerpt), 8 songs with search links, favourite poem, top-3 K-dramas, 3 plays | FR-09 (extension) |
| `#plans` | 4 short plan items | FR-10 |
| `#contact` | Email link, GitHub link, contact form with inline validation | FR-11 |
| Footer | © 2026 Yenglik Sailaukhan, back-to-top button | FR-14 |

## 3. Navigation

- One page with anchored sections, like the minimal reference sites studied (lexfridman.com: simple top navigation and topic grouping; mihaileric.com: a concise identity block that links to work and interests).
- Sticky header; **scroll-spy** highlights the current section (IntersectionObserver).
- **Below 1200 px:** nav collapses behind a menu button; the language switcher always stays visible in the header (`aria-expanded`, `aria-controls`); tapping a link closes the menu.
- Keyboard: skip-link to `<main>`, logical tab order, visible `:focus-visible` outline, `Esc` closes the mobile menu.

## 4. Language-switching mechanism

1. Every translatable element carries a key: `<h2 data-i18n="nav.education">Білім</h2>`. Attributes use `data-i18n-alt`, `data-i18n-aria`, `data-i18n-placeholder`.
2. `index.html` contains the **Kazakh text as built-in fallback**, so the page is readable even if JavaScript or the JSON fails.
3. On load, `i18n.js` picks the language in this order: `?lang=` URL parameter → `localStorage("lang")` → default `kk`.
4. It fetches `content/<lang>.json`, sets each element's `textContent` (never `innerHTML`, preventing script injection), updates `alt`/`aria-label`/`placeholder`, `<title>`, `<meta name="description">` and `<html lang>`.
5. The chosen language is saved to `localStorage` and reflected in the URL with `history.replaceState`, so a link like `/?lang=en` can be shared.
6. On fetch failure a small banner explains the problem and the Kazakh fallback stays visible (FR-13).

See the sequence diagram `diagrams/sequence_language_switch.mmd`.

## 5. Storage approach

| Data | Where it is stored | Why |
|------|-------------------|-----|
| Site text (3 languages) | Static JSON files on the server | Content separate from presentation; editable without touching HTML |
| Photos | Static JPEG files, ≤ 200 KB each | Fast loading; EXIF stripped |
| Visitor's language choice | Visitor's own browser `localStorage` (key `lang`) | Remembers preference without cookies or server |
| Contact form messages | **Not stored.** Form builds a `mailto:` link opened in the visitor's mail app | No personal data kept on the server |

No database is used.

## 6. Design decisions and trade-offs

### D1. Plain HTML/CSS/JavaScript instead of React/Vite (or a CSS framework)

| | Plain HTML/CSS/JS (chosen) | React + Vite / Tailwind build |
|---|---|---|
| Hosting fit | Upload files directly to InfinityFree | Needs a build step; output must be rebuilt for every change |
| Size / speed | Very small, no runtime library | Larger bundle |
| Maintainability | Easy for one person to read; no dependencies to update | Components are reusable, but tooling adds complexity |
| Originality | Fully custom design | Framework defaults can make sites look alike (risk R6) |

**Trade-off accepted:** more hand-written CSS and no component reuse system. For a one-page site this is cheaper than maintaining a toolchain.

### D2. JSON dictionaries + `data-i18n` keys instead of three separate HTML files

| | One HTML + JSON per language (chosen) | `index-kk.html`, `index-ru.html`, `index-en.html` |
|---|---|---|
| Duplication | Layout written once | Layout copied three times; easy to get out of sync |
| Switching | Instant, no reload, preference remembered | Full page reload; separate URLs |
| SEO / no-JS | Only Kazakh text is in the HTML (fallback) | Each language indexable without JS |
| Requires server | `fetch` needs http(s) (not `file://`) | Works from disk |

**Trade-off accepted:** weaker SEO for RU/EN and a dependency on JavaScript; mitigated by the Kazakh fallback and the `?lang=` URL.

### D3. `mailto:` contact form instead of PHP `mail()` or a third-party form service

- **Chosen:** client-side validation, then open the visitor's email client with a pre-filled message.
- **Pros:** no visitor data stored or sent to third parties; works on InfinityFree free plan (which restricts outgoing mail); no API keys or secrets.
- **Cons:** visitor needs a configured email app; message is not sent "silently". The email address is shown as a fallback for visitors without a mail app.

### D4. No authentication

All content I publish is public by choice, so no restricted area is needed. Building a login would only add risk (password storage, sessions) and a cosmetic login earns no credit.

## 7. Visual design

**Style:** balanced, not ultra-minimal and not crowded; soft "spring" palette based on light lavender, as I requested.

| Token | Colour | Use |
|-------|--------|-----|
| `--bg` | `#FBF8FE` | Page background (very light lavender) |
| `--surface` | `#FFFFFF` | Cards |
| `--lavender-100` | `#F1E9FB` | Section bands, chips |
| `--lavender-300` | `#D9C6F2` | Borders, timeline line |
| `--primary` | `#6B4FA0` | Links, buttons, active nav (contrast ≥ 4.5:1 on white) |
| `--blossom` | `#F4C6D3` | Spring pink accents |
| `--sage` | `#CFE3C1` | Spring green accents |
| `--sky` | `#B7CCE0` | Dusty blue accents |
| `--text` | `#2E2640` | Body text |
| `--muted` | `#5E5670` | Secondary text |

Typography: system font stack (`system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif`) with good Cyrillic and Kazakh support; serif accent for headings (`Georgia, "Times New Roman", serif`).
Background: an original SVG illustration (`assets/bg-landscape.svg`, 35 KB): lavender hills and a flower field at sunrise, fixed behind the content under a light wash so text keeps ≥ 4.5:1 contrast; cards are 90 % white. Lily ornaments (inline SVG) mark section titles. Hero shows a favourite quote in serif italic.
Animations: gentle fade/slide-in of cards on scroll, hover lift on cards; disabled when `prefers-reduced-motion: reduce`.

## 8. Low-fidelity wireframes

### Desktop (≥ 1024 px)

```
┌──────────────────────────────────────────────────────────────────────┐
│ Yenglik S.   About Education Journey Achiev. Exper. Interests Plans  │
│                                              Contact   [KZ][RU][EN]  │
├──────────────────────────────────────────────────────────────────────┤
│  ┌─────────┐   YENGLIK SAILAUKHAN  (h1)                              │
│  │  photo  │   Information Systems student · KBTU                    │
│  │  (now)  │   Short intro paragraph ..............................  │
│  └─────────┘   [ Contact me ]  [ GitHub ]                            │
├──────────────────────────────────────────────────────────────────────┤
│  EDUCATION                                                            │
│  ┌──────────── KBTU ─────────────┐ ┌──────────── School ──────────┐  │
│  │ SITE · Information Systems    │ │ N. Omirzakov school          │  │
│  │ 2024 – now · 3rd year · grant │ │ Karatogan · 2013–2024        │  │
│  └───────────────────────────────┘ └──────────────────────────────┘  │
│  ▸ Semester 1   ▸ Semester 2   ▸ Semester 3   ▸ Semester 4   ▸ Sem 5 │
├──────────────────────────────────────────────────────────────────────┤
│  LIFE JOURNEY                                                         │
│  [img]──────[img]──────[img]──────[img]──────[img]──────[img]        │
│  2013       2022       2024       2024       2025       2026         │
├──────────────────────────────────────────────────────────────────────┤
│  ACHIEVEMENTS (2–3 column cards)     EXPERIENCE (3 cards)             │
├──────────────────────────────────────────────────────────────────────┤
│  INTERESTS  [card][card][card][card]                                  │
│             [card][card][card][card]                                  │
├──────────────────────────────────────────────────────────────────────┤
│  PLANS  ①  ②  ③  ④                                                    │
├──────────────────────────────────────────────────────────────────────┤
│  CONTACT   ✉ y_sailaukhan@kbtu.kz  · GitHub     ┌── Form ─────────┐  │
│                                                 │ Name  [       ] │  │
│                                                 │ Email [       ] │  │
│                                                 │ Msg   [       ] │  │
│                                                 │      [ Send ]   │  │
│                                                 └─────────────────┘  │
├──────────────────────────────────────────────────────────────────────┤
│  © 2026 Yenglik Sailaukhan                               [ ↑ top ]   │
└──────────────────────────────────────────────────────────────────────┘
```

### Mobile (< 768 px)

```
┌────────────────────────┐
│ Yenglik S.  [KZ RU EN] │
│                  [☰]   │
├────────────────────────┤
│      ┌────────┐        │
│      │ photo  │        │
│      └────────┘        │
│  YENGLIK SAILAUKHAN    │
│  IS student · KBTU     │
│  Intro text .......    │
│  [ Contact me ]        │
├────────────────────────┤
│ EDUCATION              │
│ ┌ KBTU ──────────────┐ │
│ └────────────────────┘ │
│ ┌ School ────────────┐ │
│ └────────────────────┘ │
│ ▸ Semester 1           │
│ ▸ Semester 2 ...       │
├────────────────────────┤
│ JOURNEY (vertical)     │
│ ● 2013 [img] caption   │
│ │                      │
│ ● 2022 [img] caption   │
│ │  ...                 │
├────────────────────────┤
│ ACHIEVEMENTS (1 col)   │
│ EXPERIENCE   (1 col)   │
│ INTERESTS    (2 col)   │
│ PLANS        (1 col)   │
│ CONTACT + form         │
├────────────────────────┤
│ © 2026      [ ↑ ]      │
└────────────────────────┘

Menu open (☰ tapped):
┌────────────────────────┐
│ Yenglik S.  [KZ RU EN] │
│                  [✕]   │
│  About                 │
│  Education             │
│  Journey               │
│  Achievements          │
│  Experience            │
│  Interests             │
│  Plans                 │
│  Contact               │
└────────────────────────┘
```

## 9. Reuse and licensing

| Component | Origin | Licence | Notes |
|-----------|--------|---------|-------|
| HTML/CSS/JS code | Generated with Bolt.new from my prompt, then reviewed, edited and owned by me | Original project code (MIT licence for the repository) | All generated code was inspected (Task 04) |
| Icons, lily ornaments, background illustration | Inline SVG / `assets/bg-landscape.svg`, drawn for this project | Original | No icon library or stock images |
| Fonts | System fonts | Provided by the OS | No web-font download |
| Photos | My own | All rights reserved, © Yenglik Sailaukhan | Not covered by the MIT licence |
| External sites | Linked only | — | No content copied |

If any third-party library is introduced later, it must be added to this table with its name, version, source URL and licence before it is committed.
