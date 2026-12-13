# Citizen Portal Accessibility & Architecture Baseline

This repository contains my accessibility audit of a public service website along with a clean, working full-stack project starter built to fix the issues found during the audit.

## Project Structure

```text
citizen-portal-a11y-monorepo/
├── .gitignore
├── README.md
├── client/
│   ├── index.html                  # Accessible HTML5 form with skip link, focus rings, and ARIA live region
│   └── src/
│       └── app.js                  # Handles form submission via fetch() to the backend API
├── server/
│   ├── requirements.txt            # Uses Python 3 built-in modules (no extra pip packages needed)
│   └── src/
│       └── app.py                  # Lightweight HTTP JSON API + SQLite database
├── docs/
│   ├── AUDIT_REPORT.md             # Write-up of the 5 accessibility & architecture issues
│   ├── accessibility-audit.csv     # Completed audit spreadsheet
│   └── screenshots/
│       ├── lighthouse-baseline-audit.png
│       └── keyboard-pass-verification.png
└── test/
    └── test_feedback_slice.py      # Automated tests for API validation and HTML accessibility tags
```

## Directory Boundaries

- **`client/`**: Holds only frontend markup, styles, and browser JavaScript. It talks to the backend over HTTP (`POST /api/feedback`) and never touches the database directly.
- **`server/`**: Runs the backend API (`GET /api/health` and `POST /api/feedback`), validates user input, and saves records into SQLite (`feedback.db`).
- **`docs/`**: Keeps the audit CSV, markdown report, and screenshots separate from application code.
- **`test/`**: Contains unit and integration tests so we can verify changes without mixing test scripts into `client/` or `server/`.

## How to Run Locally

Make sure **Python 3.10+** is installed on your machine.

1. **Start the backend server** (runs on `http://127.0.0.1:5000`):
   ```bash
   python server/src/app.py
   ```

2. **Start the frontend** in a second terminal (runs on `http://127.0.0.1:3000`):
   ```bash
   python -m http.server 3000 --directory client
   ```
   Open `http://127.0.0.1:3000` in your browser and press `Tab` to test keyboard navigation.

3. **Run the tests**:
   ```bash
   python test/test_feedback_slice.py
   ```

## First Vertical Feature Slice

To prove all folders work together end-to-end, I built an **Accessible Issue / Feedback Form** as the first vertical slice:

1. **Frontend (`client/index.html` + `client/src/app.js`)**: Provides a keyboard-friendly form with a skip link, visible `:focus-visible` outlines, proper `<label>` elements, and a live status message (`aria-live="polite"`) for screen readers.
2. **Backend (`server/src/app.py`)**: Accepts JSON at `POST /api/feedback`, rejects empty submissions (`400 Bad Request`), and saves valid entries into SQLite (`201 Created`).
3. **Tests (`test/test_feedback_slice.py`)**: Checks that empty requests are blocked, valid requests are stored in SQLite, and `client/index.html` keeps its accessibility landmarks.
