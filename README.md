# Agrichain Playwright Automation

Python + Playwright + pytest, using the Page Object Model (POM).

## Framework Overview

This project combines a browser automation test suite with a standalone
Python implementation of the longest-substring problem.

- **pytest** discovers and runs tests, applies markers, and creates the HTML report.
- **Playwright** launches a real browser and interacts with web pages.
- **Page Object Model** keeps locators and page actions in reusable page classes.
- **JSON test data** separates test input and expected output from test logic.
- **pytest fixtures** manage browser, context, and page lifecycle.

## Project File Guide

| Path | Purpose |
| --- | --- |
| `README.md` | Setup instructions, run commands, and project documentation. |
| `requirements.txt` | Python dependencies: Playwright, pytest, and pytest-html. |
| `pytest.ini` | pytest configuration. Adds the project root to `PYTHONPATH`, defines markers, and generates `reports/report.html`. |
| `config/settings.py` | Runtime configuration for `BASE_URL`, browser type, headless mode, slow-motion delay, and default timeout. Values can be overridden with environment variables. |
| `tests/conftest.py` | pytest fixtures and hooks. Starts one browser for the test session, creates an isolated page per test, closes resources, and captures screenshots for failed tests. |
| `tests/test_longest_substring_ui.py` | UI regression test for the longest-substring workflow. Loads test data, opens the input page, submits the string, and validates the result page. |
| `test_data/substring_data.json` | Test input and expected output used by the UI test. |
| `pages/base_page.py` | Shared base page class that opens paths relative to `BASE_URL` and provides common page behavior. |
| `pages/home_page.py` | Page object for `/qa/input`. Defines input, submit, login, and register locators and actions for entering and submitting a string. |
| `pages/result_page.py` | Page object for `/qa/result`. Defines output and back-button locators and the action to return home. |
| `Problem_1/Largest_Substring.py` | Standalone sliding-window implementation that calculates the length of the longest substring without repeating characters. It accepts input from the command line. |
| `reports/` | Generated test artifacts. `report.html` contains the pytest report, and `screenshots/` contains screenshots from failed tests. |

## Setup

```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate
pip install -r requirements.txt
playwright install
```

## Run the UI Tests

```bash
pytest                          # Chromium, headless
HEADLESS=false pytest           # watch it run
BROWSER=firefox pytest
BROWSER=webkit pytest
```

Environment variables are also available for the browser configuration:

| Variable | Default | Accepted values |
| --- | --- | --- |
| `BASE_URL` | `https://agrichain.com` | The application base URL |
| `BROWSER` | `chromium` | `chromium`, `firefox`, `webkit` |
| `HEADLESS` | `true` | `true`, `false` |
| `SLOW_MO` | `0` | Delay in milliseconds |

## Run the Algorithm

```bash
python Problem_1/Largest_Substring.py
```

Example input:

```text
abcabcbb
```

Example output:

```text
Length of the longest substring without repeating characters: 3
```

## Reports

- HTML report: `reports/report.html`
- Failure screenshots: `reports/screenshots/`
