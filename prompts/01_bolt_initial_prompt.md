Build the first version of my personal website. Read the whole brief before writing code.

## 1. Context
I am Yenglik Sailaukhan, a 3rd-year Information Systems student at KBTU (Kazakh-British Technical University), Almaty. This site is for a Software Engineering assignment. It will be hosted on InfinityFree free hosting (Apache + PHP, NO Node.js), uploaded by File Manager/FTP. Requirements were written before this prompt; requirement IDs are listed so code can be traced to them.

## 2. Hard technical constraints
- Plain static files only: semantic HTML5, one CSS file, vanilla JavaScript (ES2018+). NO React, NO Vue, NO Tailwind, NO CSS framework, NO build step, NO CDN, NO Google Fonts, NO analytics, NO external scripts. If the preview needs a dev server, use a minimal package.json with a static server as a devDependency only; the site must work by uploading the files as they are.
- UTF-8 everywhere (`<meta charset="UTF-8">`). Kazakh letters (Ә Ғ Қ Ң Ө Ұ Ү Һ І) must render.
- Insert translated text with `textContent` only (never `innerHTML` with dictionary data).
- Do NOT invent facts. Use only the content in section 6. No placeholder text like "Lorem ipsum".

## 3. File structure (create exactly this)
```
index.html
404.html
.htaccess
css/style.css
js/i18n.js
js/main.js
js/contact.js
content/kk.json
content/ru.json
content/en.json
assets/img/   (photos 01-primary-school.jpg … 06-now.jpg will be added by me)
```

## 4. Requirements to implement
- FR-01 Sticky header with nav links to sections: #about, #education, #journey, #achievements, #experience, #interests, #plans, #contact. Smooth scroll. Highlight the link of the section in view (IntersectionObserver).
- FR-02/03 Language switcher with three buttons "ҚАЗ", "РУС", "ENG", always visible in the header (also on mobile). Text is stored in content/{kk,ru,en}.json with IDENTICAL keys. Elements use `data-i18n="key.path"`; attributes use `data-i18n-alt`, `data-i18n-aria`, `data-i18n-placeholder`. Language priority: `?lang=` URL param → localStorage "lang" → default "kk". Update `<html lang>`, `<title>`, meta description, active button (`aria-pressed`), and URL via history.replaceState. index.html must contain the Kazakh text as built-in fallback.
- FR-04 Education: two cards (KBTU, school).
- FR-05 Completed subjects grouped by semesters 1–5 as accessible accordions (`<details><summary>` is fine). Semester 5 labelled "in progress". No grades anywhere.
- FR-06 "Life journey" timeline with 6 photos in chronological order, each with caption and translated alt text. Vertical on mobile, horizontal/zigzag on desktop. Cards fade/slide in on scroll.
- FR-07 Achievements cards. FR-08 Experience cards. FR-10 Plans.
- FR-09 Interests: grid of 8 cards; some have an external link. External links: `target="_blank" rel="noopener noreferrer"`.
- FR-11 Contact: mailto link, GitHub link, and a form (name, email, message) with visible labels. Validate on submit: required fields, valid email, message ≥ 10 chars; show inline error messages in the current language (`aria-describedby`, `aria-invalid`). If valid, build a `mailto:y_sailaukhan@kbtu.kz` URL with encoded subject and body and open it. Nothing is sent to any server.
- FR-12 Below 768px the nav collapses behind a menu button with `aria-expanded`/`aria-controls`; selecting a link or pressing Esc closes it.
- FR-13 If a JSON file fails to load, show a small dismissible banner and keep the Kazakh fallback text. If an image fails, show a soft gradient placeholder instead of a broken icon. 404.html: friendly trilingual page with a link home.
- FR-14 "Back to top" button after 600px of scroll.

## 5. Non-functional requirements
- Responsive, mobile-first; breakpoints 768px and 1024px; no horizontal scroll at 320px.
- Accessibility (WCAG 2.1 AA basics): header/nav/main/section/footer landmarks, one h1, skip-to-content link, keyboard navigation, visible :focus-visible, contrast ≥ 4.5:1, `prefers-reduced-motion` disables animations.
- Performance: images `loading="lazy"` (except hero), width/height attributes set to avoid layout shift.
- Security: .htaccess forces HTTPS, sets `AddDefaultCharset UTF-8`, `ErrorDocument 404 /404.html`, headers `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `X-Frame-Options: SAMEORIGIN`.
- Maintainability: colours as CSS custom properties; short comments; no unused code.

## 6. Design
Balanced style: not ultra-minimal, not crowded. Soft spring palette around light lavender:
--bg #FBF8FE; --surface #FFFFFF; --lavender-100 #F1E9FB; --lavender-300 #D9C6F2; --primary #6B4FA0; --blossom #F4C6D3; --sage #CFE3C1; --sky #B7CCE0; --text #2E2640; --muted #5E5670.
Headings: Georgia/serif; body: system-ui stack. Rounded cards (16px), soft shadows, gentle hover lift. Small decorative petal/blossom shapes in pure CSS or inline SVG are welcome, but keep it elegant. Use simple inline SVG icons drawn by you (no icon library).

## 7. Content (English). Put this in content/en.json. Create content/kk.json and content/ru.json with the SAME keys and translate carefully (I will review the Kazakh and Russian myself).

**Hero/About**
- Name: Yenglik Sailaukhan
- Tagline: Information Systems student at KBTU · future IT specialist and Kazakh media creator
- About: I am a 3rd-year student of Information Systems at the School of Information Technology and Engineering, KBTU. I grew up in Karatogan village in the Almaty region and entered KBTU in 2024 on a full state grant. I love Kazakh literature, write poetry, and dream of combining technology with creative work in my native language.
- Buttons: "Contact me" (→ #contact), "GitHub" (→ https://github.com/Yenleak)

**Education**
- KBTU, Kazakh-British Technical University, School of Information Technology and Engineering (SITE). Major: Information Systems. 2024 – present, 3rd year. Full 4-year state grant.
- Nurbapa Omirzakov Secondary School, Karatogan village, Raiymbek district, Almaty region. 2013 – 2024. Graduated with the "Altyn Belgi" golden medal.

**Completed subjects (code – name)**
- Semester 1: LAN1196 Foreign Language (English, Basic A2); INFT1101 Information and Communication Technologies; HUM1101 History of Kazakhstan; MAT1245 Calculus I; MATH1203 Linear Algebra for Engineers; CSCI1103 Programming Principles I
- Semester 2: CSCI1102 Discrete Structures; LAN1196 Foreign Language (English, Basic A2); MAT1246 Calculus II; HUM1141 Module of Socio-Political Knowledge (political science, sociology, cultural studies, psychology); CSCI1204 Programming Principles II
- Semester 3: CSCI2105 Algorithms and Data Structures; CSCI3115 Computer Systems Architecture; CSCI2104 Databases; LAN1119 Russian Language; STAT2201 Statistics; PHE108 Physical Education
- Semester 4: INFT3230 IT Audit; INFT2205 Web Development; INFT2102 IT Infrastructure and Computer Networks; CSCI2106 Object-Oriented Programming and Design; LAN1176 Professional Kazakh Language (C2); PHE108 Physical Education
- Semester 5 (in progress): LAN1159 Abai Studies; CSCI2208 Software Development Tools; INFT4111 Fundamentals of Cybersecurity; INFT3106 Business Fundamentals for Information Systems; INFT3107 Fundamentals of Information Systems; CSCI3252 Data Collection and Preparation

**Life journey (6 photos)**
1. 01-primary-school.jpg — "Primary school" — My first school years and my first book, the Alphabet ("Әліппе").
2. 02-senior-school.jpg — "Senior school" — Senior classes at my village school.
3. 03-graduation.jpg — "2024 · School graduation" — Saying goodbye to school in the mountains of my home region.
4. 04-golden-medal.jpg — "2024 · Altyn Belgi" — Graduating with the golden medal and winning a full state grant to KBTU.
5. 05-kbtu-first-year.jpg — "1st year at KBTU" — Successfully finishing all sessions of my first year.
6. 06-now.jpg — "Now" — 3rd-year Information Systems student.

**Achievements**
- 2nd place, Ybyrai Altynsarin Readings (republican level)
- 2nd place, Abai Readings
- 1st place, Mukagali Makatayev Readings (district level)
- "Altyn Belgi" golden medal for excellent studies (2024)
- Full 4-year state grant to KBTU (2024)

**Experience & activities**
- Mentor, History of Kazakhstan — KBTU. I guide first-year students in History of Kazakhstan, review and assess their work and give feedback.
- Team project "Helping Hands" — volunteer platform built with my team for the BIS course. My role: testing and analysis; I also contributed to both frontend and backend. Link: https://github.com/kunesbaykazyna/VolunteerPlatform
- Sales consultant (part-time) — retail boutiques. Customer service, consulting customers and keeping the sales floor in order.

**Interests (8 cards)**
- Literature: reading, Kazakh literature is my favourite.
- Poetry: I write poems and dedications and have a small collection of my own verses.
- Theatre: my favourite theatre in Almaty is the Gabit Musrepov Kazakh Theatre for Children and Youth. Link "Schedule": https://ticketon.kz/en/place/tyuz-im-g-musrepova
- Stand-up: I go to LEP Club, a Kazakh-language stand-up club in Almaty. Link "Events": https://sxodim.com/almaty/events/sobytiya-v-lep-club
- Korean culture & K-dramas: I have been watching K-dramas for more than 6 years (about 300 finished) and dream of visiting South Korea.
- BTS & ARMY: an ARMY (BTS fan) for 3–4 years. Links: "Official site" https://bts.ibighit.com/eng/ and "Who are BTS?" (en: https://en.wikipedia.org/wiki/BTS, ru: https://ru.wikipedia.org/wiki/BTS, kk: https://ru.wikipedia.org/wiki/BTS)
- Volleyball: I was one of the best players of my school volleyball team.
- Kazakh content & walks: I enjoy Kazakh-language YouTube content and long walks that calm my mind.

**Future plans**
- Work in IT in my field for at least 3–4 years and reach a strong professional level.
- Study for a master's degree abroad in a second field — my childhood dream.
- Work in Kazakh-language media and create more content in my native language.
- Travel and see the world.

**Contact**
- Email: y_sailaukhan@kbtu.kz · GitHub: https://github.com/Yenleak
- Form labels: Name, Email, Message, Send. Errors: "Please enter your name.", "Please enter a valid email address.", "Message must be at least 10 characters." Success note: "Your email app will open with the message ready to send."

**Footer:** © 2026 Yenglik Sailaukhan. Made with care in Almaty.

## 8. Output
Generate all files completely. At the end, list every file you created and anything you could not do.
