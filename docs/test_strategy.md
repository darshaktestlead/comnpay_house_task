# Test Strategy — Demoblaze QA Automation (Companies House Technical Assessment)

**System under test:** https://www.demoblaze.com  
**Objective:** Deliver a focused, maintainable automation suite with **exactly five** high-value tests that demonstrate sound test design, reliability, and clear reasoning.

---

## 1) Goals

- Cover the **highest-risk, highest-value** flows with **up to five** automated tests (as required).
- Keep the framework **clean and scalable** (Page Object Model) while avoiding bloat.
- Produce **repeatable results** locally and in CI (deterministic waits, stable selectors).
- Communicate clearly: every test includes **scenario + rationale** (in docstrings and docs).

---

## 2) Scope

### In scope
- Category navigation (Phones, Laptops, Monitors)
- Product detail page
- Add to cart, remove from cart, cart total updates
- Checkout modal (happy-path)
- Negative login (invalid credentials)

### Out of scope (time-boxed exclusions)
- Real payment gateway validation
- Performance, security, visual regression
- Full accessibility audit
- Data seeding / API stubbing (no API exposed in demo)

---

## 3) Approach & Rationale

### Risk-based selection
- The **money path** (browse → cart → checkout) is business-critical; we automate it end-to-end.
- Add/remove + total calculation is **trust-critical**; one bug here breaks confidence.
- A **cheap smoke test** (categories render) provides fast feedback.
- A **negative auth** test improves breadth, catching basic modal/validation regressions.

### Maintainability (POM)
- Page Objects isolate selectors and flows:
  - `HomePage`: category navigation, open first product
  - `ProductPage`: add to cart (robust alert handling)
  - `CartPage`: open cart, delete, totals, place order
  - `LoginPage`: open modal, login, negative login
- Tests are tiny and readable; page logic lives in `pages/`.

### Stability & determinism
- Use Playwright **auto-waits** plus explicit `expect(...)` checks.
- Use `page.expect_event("dialog")` **before** clicking **Add to cart** to catch the JS alert reliably.
- Prefer **unique IDs** (e.g., `#cartur`) and **modal-scoped locators** to avoid ambiguity.
- Default timeout set to **20s** for demo environment variability.

---

## 4) Architecture

pages/
base_page.py # ensure_home, alert helper (if needed)
home_page.py # goto_category, open_first_product
product_page.py # add_to_cart (alert handled with expect_event)
cart_page.py # open, rows, total_value, delete_first, place_order
login_page.py # open, login, login_negative

tests/
pom/
test_e2e_pom.py # EXACTLY five tests (smoke + e2e), each with scenario & why


- `pytest.ini` is configured with `testpaths = tests/pom` so only the five tests are collected.
- `conftest.py` registers `--browser` and `--headed`, provides a `page` fixture, and small POM fixtures.

---

## 5) Detailed Coverage (the Five Tests)

| ID  | Type  | Name                        | Brief                                                                      |
|-----|-------|-----------------------------|----------------------------------------------------------------------------|
| T01 | Smoke | Categories render items     | Each main category lists ≥ 1 product                                       |
| T02 | E2E   | Add to cart                 | Product detail → cart handoff; names match                                 |
| T03 | E2E   | Remove updates total        | Delete cart row; total decreases or becomes 0                              |
| T04 | E2E   | Checkout success            | Happy-path purchase validates end-to-end money path                        |
| T05 | Smoke | Negative login              | Invalid credentials keep the modal visible (no silent success)             |

Each test in `tests/pom/test_e2e_pom.py` has a **docstring** explaining the scenario and why it’s automated.

---

## 6) Tooling & Why

- **Playwright (Python sync):**
  - Cross-browser (Chromium/Firefox/WebKit)
  - Strong auto-waits, `expect_event`, robust selectors (`get_by_role`, IDs, labels)
- **PyTest:**
  - Clean fixtures (`page`, POM fixtures), markers (`smoke`, `e2e`)
  - Simple CLI flags; easy to run in CI
- **POM:** lowers test code duplication, eases maintenance
- **Reporting:** `pytest-html` for one-file evidence; Allure optional

---

## 7) Data & Environment

- Environment: `https://www.demoblaze.com/`
- Data: synthetic; no PII
- Browser: Chromium default; switch with `--browser firefox|webkit`
- Headed/Headless: toggle with `--headed`

---

## 8) Quality Gates

- All five tests pass locally on Chromium.
- No flakiness after retries with realistic timeouts.
- Clear documentation: **test plan**, **strategy**, **test cases**, **issues**, **results**.

---

## 9) Flakiness Controls (Known Issues & Mitigations)

- **Async alert** after “Add to cart”: handled by `page.expect_event("dialog")` before clicking.
- **Cart total delay** after delete: `CartPage.delete_first()` waits for 0 rows before asserting totals.
- **Ambiguous role selector** for “Cart” vs “Add to cart”: use `#cartur` to open cart.

---

## 10) Execution

### Local
```bash
pytest -v --browser chromium --headed
pytest -v --html=report.html --self-contained-html
..