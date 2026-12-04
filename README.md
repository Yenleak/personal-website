# Yenglik Sailaukhan — Personal Website

Trilingual (Қазақша / Русский / English) personal website built for **Software Engineering, TSIS #01** at KBTU through a documented vibe-coding workflow.

- **Live site:** https://yenglik-sailaukhan.freedev.app (InfinityFree, HTTPS)
- **Author:** Yenglik Sailaukhan · Information Systems, SITE, KBTU · [GitHub @Yenleak](https://github.com/Yenleak)

## Features
- Sections: about, education (with completed subjects by semester), life journey photo timeline, achievements, experience, interests, future plans, contact
- Language switcher ҚАЗ / РУС / ENG, remembered in the browser and shareable via `?lang=`
- Responsive mobile-first layout, accessible navigation, gentle animations (disabled for reduced motion)
- Contact form with validation that opens the visitor's email app (no data stored)
- No frameworks, trackers, cookies or external fonts

## Tech stack
HTML5 · CSS3 (custom properties) · vanilla JavaScript · JSON content files · Apache `.htaccess` on InfinityFree.
First version generated with **Bolt.new** from `prompts/01_bolt_initial_prompt.md`, then reviewed and refined with **Claude**.

## Run locally
```bash
git clone https://github.com/Yenleak/<repo-name>.git
cd <repo-name>
python3 -m http.server 8000
# open http://localhost:8000
```

## Project structure
See [`AGENTS.md`](AGENTS.md) for the full repository map, commands and conventions.

## Documentation
| Task | Document |
|------|----------|
| T1 Requirements & Agile plan | [`docs/01_requirements_and_agile_plan.md`](docs/01_requirements_and_agile_plan.md) |
| Task 02 Content, privacy & ethics | [`docs/02_content_privacy_ethics.md`](docs/02_content_privacy_ethics.md) |
| Task 03 Design & UML | [`docs/03_design_and_uml.md`](docs/03_design_and_uml.md), [`diagrams/`](diagrams/) |
| Task 04 Implementation | [`prompts/01_bolt_initial_prompt.md`](prompts/01_bolt_initial_prompt.md), [`docs/04_implementation_log.md`](docs/04_implementation_log.md) |
| Task 06 Testing | [`docs/06_test_report.md`](docs/06_test_report.md), [`tests/run_tests.py`](tests/run_tests.py) |
| Task 08 Launch & reflection | [`docs/08_launch_and_reflection.md`](docs/08_launch_and_reflection.md) |
| Task 07 AI review | [`docs/07_ai_review.md`](docs/07_ai_review.md), [`evidence/`](evidence/) |

## Licence
Code: MIT. Photos in `assets/img/` © Yenglik Sailaukhan, all rights reserved; not covered by the MIT licence.
