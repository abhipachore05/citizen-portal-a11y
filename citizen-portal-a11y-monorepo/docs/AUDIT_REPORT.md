# Accessibility & Architecture Baseline Audit

**Audited by:** Abhijeet Sandip Pachore  
**Tools used:** Chrome DevTools Lighthouse + Manual Keyboard Pass (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Esc`)  
**Target:** Public-facing citizen service portal (reverse-engineered baseline)

---

## Summary of Findings

I ran a Lighthouse audit and a keyboard-only walkthrough on a public service website to see how well it works without a mouse and how the frontend talks to the backend. Below are the 5 main issues found, ranked by priority.

| ID | Area / Component | Rule / Category | Priority | What I Found (Evidence) | How to Fix It |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **WEB-001** | Top navbar dropdown | WCAG 2.1.1 Keyboard | **High** | Pressing `Tab` skips submenu links completely. The dropdown only opens on mouse `:hover` and does not respond to `Enter` or `Space`. | Use a `<button aria-expanded="false">` for the dropdown trigger and toggle visibility on click/keyboard events. |
| **WEB-002** | Header & focus outlines | WCAG 2.4.7 / 2.4.1 | **High** | CSS sets `outline: none` on links/buttons so focus is invisible, and there is no skip link before the 14 header links. | Add `<a href="#main-content" class="skip-link">Skip to main content</a>` and restore `:focus-visible` outlines. |
| **WEB-003** | Home page search bar | WCAG 3.3.2 Labels | **Medium** | Lighthouse reported an unlabeled form field because `<input type="search">` only had a `placeholder` attribute. | Add a proper `<label for="service-search">` element connected to the input. |
| **WEB-004** | Hero helper text | WCAG 1.4.3 Contrast | **Medium** | Lighthouse flagged `2.9:1` contrast (`#8c9ba5` text on `#ffffff`), failing the `4.5:1` AA requirement. | Darken the secondary text color to `#495057` (`8.1:1` contrast). |
| **WEB-005** | Inline HTML/JS code | Repo Architecture | **Low** | Inline `<script>` tags mix hardcoded API URLs, `fetch()` calls, and DOM edits inside HTML templates. | Move UI to `client/`, API + SQLite to `server/`, docs to `docs/`, and tests to `test/`. |

---

## Evidence Screenshots

- `docs/screenshots/lighthouse-baseline-audit.png` — Lighthouse score summary and failing contrast/label checks
- `docs/screenshots/keyboard-pass-verification.png` — Notes from the keyboard tab-order check and fixed focus state
