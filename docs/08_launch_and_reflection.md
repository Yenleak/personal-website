# Task 08. Deployment, Launch Evidence and Reflection

## 1. Launch record

| Item | Value |
|------|-------|
| Public URL (HTTPS) | https://yenglik-sailaukhan.freedev.app |
| Hosting | InfinityFree free plan, free subdomain `yenglik-sailaukhan.freedev.app`, account status Active |
| Upload method | InfinityFree File Manager → `/htdocs` → *Upload & Unzip* (FTP with FileZilla was prepared as an alternative) |
| Launch date | 4 December 2026 (first upload); final release uploaded 5 December 2026 |
| Release | Git tag **`v1.0`** on the final commit (GitHub → Releases); final commit identifier in `04_Demo.txt` |
| Repository | https://github.com/Yenleak/personal-website (public) |
| Uploaded files | `index.html`, `404.html`, `.htaccess`, `css/`, `js/`, `content/`, `assets/` (documentation, tests and evidence stay in the repository only) |

### Launch screenshots

| Screenshot | Shows |
|------------|-------|
| `evidence/screenshots/hosting_htdocs_uploaded.jpg` | Release files in `/htdocs` |
| `evidence/screenshots/deployed_D3_kk_education.jpg` | Live site in Kazakh |
| `evidence/screenshots/deployed_D3_ru_experience.jpg` | Live site in Russian |
| `evidence/screenshots/deployed_D3_en_hero.jpg`, `deployed_D3_en_plans_contact.jpg` | Live site in English |
| `evidence/screenshots/u1_inbox_redacted.jpg`, `u1_message_redacted.jpg` | User test U1: five messages sent through the live contact form (names blurred) |
| `evidence/screenshots/u1_tester_phone_ru.jpg` | User test U1: the site on a tester's iPhone, Russian |
| `evidence/screenshots/deployed_D2_404.jpg` | Custom 404 page on the server |
| `evidence/screenshots/deployed_M2_phone_*.jpg` | Live site on a phone (layout, menu, language buttons) |

### Post-deployment checks (hosted environment)

Every language, navigation path, asset, form and the mobile layout were checked on the public URL (see `docs/06_test_report.md`: D2, D3, M2 and the user test U1 passed; D1 partly, D4, M1 and M3 were not performed before submission and are listed as limitations).

### Hosting limitations

- **Incident during launch:** on 3–4 December the InfinityFree Control Panel was unreachable; for a newly created account the File Manager stayed empty and FTP returned `530 Login authentication failed`. It recovered on 4 December and the upload was done then (`evidence/screenshots/hosting_*.jpg`).
- **Browser check:** InfinityFree runs a JavaScript check on the first visit; a `?i=1` parameter may appear in the address. Automated tools without JavaScript cannot read the site.
- **No server-side mail** on the free plan → the contact form uses `mailto:`.
- New free subdomains can take time to propagate through DNS (InfinityFree states up to 72 hours).

## 2. Reflection (≈ 510 words)

When I wrote my first prompt, I thought the hardest part would be making the website look good. In the end the hardest and most useful part was everything around the code: deciding what to publish about myself, checking what the AI produced, and proving that the site really meets the requirements.

The biggest change from the first prompt to the launch was the order of work. I wrote the requirements, the privacy rules and the design before any code was generated, and I gave Bolt.new one long prompt with requirement IDs, a file structure, the colour palette and all my real content. Because of that the first version already had the right structure. But it was not finished. Bolt used all of my free monthly tokens on this one generation, and its output had two bugs in the most important requirement: after switching to Russian or English, the Kazakh button did not bring Kazakh back, and an error banner was always visible. On phones the language buttons were hidden in the menu. I only found these problems because I tested the site instead of trusting that it looked complete.

The second change was in content. I wanted to add real book covers, full e-books, theatre posters and the full text of my favourite poem. I learned that this would mean publishing other people's copyrighted work, so the site uses original CSS covers, a background illustration drawn for the project, and only titles, authors and my own notes, with one public-domain quote from *Akbilek*. I also decided not to publish my date of birth, my UNT certificate or my teacher's name without permission.

What I verified: every requirement has acceptance criteria and is mapped to a test. Nineteen automated tests run in Chrome on five screen widths and three languages. I checked the live site on my laptop and my phone, and five friends tested it on their own iPhones without my help: each of them sent me a message through the contact form, and none of them found a problem. An independent AI agent reviewed the code and reported fourteen issues. I reproduced each one before changing anything. Eleven were correct, one fix was wrong (it would have made the skip link pop up on screen), and one would have made the code more fragile, so I rejected it. This taught me that an AI reviewer is helpful, but its suggestions need the same checking as its code.

Remaining limitations: the contact form only opens the visitor's own email app; free hosting can be slow or unavailable, as happened during my launch when the File Manager and FTP did not work for a day; Russian and English depend on JavaScript; three song titles could not be confirmed online; and my own poems are not on the site yet.

The next improvement I want to make is a "Poems" section with my own verses, presented in all three languages. After that, I would add a small server-side contact form with spam protection, so visitors without an email app can also write to me. Overall, this project showed me that vibe coding is fast, but responsibility for every claim and every line stays with me.
