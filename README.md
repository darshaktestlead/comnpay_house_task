
# Demoblaze QA Automation Framework (5-Test Submission)

This repository contains a focused, maintainable automation suite for the public demo site **https://www.demoblaze.com/**.  
By design, it runs **exactly five** high-value tests (as required by the brief), using a **Page Object Model (POM)** and Playwright + PyTest.

---

## Why only five tests?

The brief states **“Develop up to 5 well-designed automated test cases”** and values **quality over quantity**.  
This project intentionally collects **only the five** most valuable scenarios (see below). Legacy or exploratory tests are excluded from collection.

---

## Test Coverage (5 tests)

| ID  | Type  | Name                        | What it validates                                                        |
|-----|-------|-----------------------------|--------------------------------------------------------------------------|
| T01 | Smoke | Categories render items     | Each main category (Phones/Laptops/Monitors) lists ≥ 1 product           |
| T02 | E2E   | Add to cart                 | Product detail → cart handoff; same product name appears in cart         |
| T03 | E2E   | Remove updates total        | Deleting a cart row updates the total correctly                          |
| T04 | E2E   | Checkout success            | Happy-path purchase via order modal, success confirmation visible        |
| T05 | Smoke | Negative login              | Invalid credentials leave the login modal visible                        |

Each test contains a short docstring describing the **scenario** and **rationale**.

---

## Tech Stack & Rationale

- **Playwright (Python sync):** cross-browser, reliable waits, dialog handling, role/label selectors.
- **PyTest:** clean fixtures, markers (`smoke`, `e2e`), straightforward CLI and reporting.
- **Page Object Model:** clear separation of tests and page flows/locators → maintainability.
- **Reporting:** `pytest-html` self-contained report for easy sharing.

---

## Project Structure


company_house_task/
│
├─ pages/ # POM layer
│ ├─ base_page.py
│ ├─ home_page.py
│ ├─ product_page.py
│ ├─ cart_page.py
│ └─ login_page.py
│
├─ tests/
│ └─ pom/ # ONLY these are collected (see pytest.ini)
│ └─ test_e2e_pom.py # the 5 tests (smoke + e2e)
│
├─ docs/ # Documentation aligned with the brief
│ ├─ test_plan.md
│ ├─ test_strategy.md
│ ├─ test_cases.md
│ ├─ issues.md
│ └─ test_results.md
│
├─ tests/conftest.py # browser/page fixtures + POM fixtures + CLI flags
├─ pytest.ini # testpaths = tests/pom → only 5 tests collected
├─ requirements.txt
└─ README.md



## Quick Start

### 1) Create a virtual environment
```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate

### 2) Install dependencies
pip install -r requirements.txt
python -m playwright install

### 3) Run the five tests
# Chromium, headed
pytest -v --browser chromium --headed

# with HTML report
pytest -v --html=report.html --self-contained-html