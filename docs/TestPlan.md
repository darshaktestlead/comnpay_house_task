# Test Plan — Demoblaze (Companies House Technical Assessment)

**System under test (SUT):** https://www.demoblaze.com  
**Objective:** Validate the critical e-commerce user journeys with **up to 5** high-value automated tests.  
**Focus:** Quality over quantity — show sound judgement, solid engineering, and clear communication.

---

## 1. Scope

### In scope
- Category navigation (Phones, Laptops, Monitors).
- Product detail view.
- Add to cart, remove from cart, cart total update.
- Checkout (happy-path purchase via modal).
- Login modal (negative flow).

### Out of scope (time-boxed exclusions)
- Real payments and third-party integrations.
- Performance, security, visual regression.
- Full accessibility audit (basic affordances only).
- Complex data seeding / API stubbing.

---

## 2. Approach (Why this design)

- **Risk-based:** Prioritize the “money path” (browse → cart → checkout) and cart integrity.
- **Fast feedback:** Add a small smoke layer (category listing, negative login) to catch regressions early.
- **Maintainable automation:** Page Object Model (POM) + stable selectors + explicit waits.
- **Deterministic:** Centralized alert handling and modal-scoped locators to reduce flakes.
- **CI-ready:** Flags for browser/headed mode; simple to run on any agent.

---

## 3. Test Types and Coverage (5 cases)

| ID  | Type   | Name                               | Purpose                                                                 |
|-----|--------|------------------------------------|-------------------------------------------------------------------------|
| T01 | Smoke  | Categories render items            | Quick signal that catalog & category filtering works                    |
| T02 | E2E    | Add to cart                        | Product detail → cart handoff validates item identity                   |
| T03 | E2E    | Remove updates total               | Cart integrity (row removal & total recalculation)                      |
| T04 | E2E    | Checkout success                   | Happy-path purchase (critical user journey)                             |
| T05 | Smoke  | Negative login                     | Cheap guard for auth modal behaviour & error handling                   |

---

## 4. Environments & Data

- **Env:** Public demo at `https://www.demoblaze.com/`.
- **Browsers:** Chromium primary; Firefox/WebKit optional with `--browser`.
- **Data:** Synthetic inputs (Name, Country, City, Card, Month, Year). No PII.
- **State:** Tests are self-contained; cart state built per test.

---

## 5. Entry / Exit Criteria

**Entry**  
- Site reachable; categories render at least one product.

**Exit**  
- All 5 automated tests pass locally (Chromium) and are reproducible.
- No critical defects open against the tested flows

---

## 6. Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| “Add to cart” uses async JS alert | Race/flakiness | Use `page.expect_event("dialog")` around the click |
| Cart total updates async | False negatives | Wait for rows / totals; assert after DOM settles |
| Ambiguous role locators | Wrong element | Use unique ids (`#cartur`) or scope to modals |
| Demo site slowness | Timeouts | Higher default timeout (20s), targeted waits |

---

## 7. Tooling & Rationale

- **Playwright (Python sync):** reliable auto-waits, cross-browser, easy alert handling.
- **PyTest:** fixtures, markers (`smoke`, `e2e`), simple CLI, parallel options.
- **POM:** isolates locators and flows; adds maintainability as tests scale.
- **Reporting:** `pytest-html` (one-file artifact); Allure optional.

---

## 8. Deliverables

- Source (`pages/`, `tests/pom/`) with 5 tests.
- This plan, detailed test cases, issues log, results.
- Optional: HTML report (`report.html`).

---

## 9. Effort & Time Management (illustrative)

- Day 1: Exploratory + plan + POM skeleton.
- Day 2: Implement tests + stabilize waits/selectors.
- Day 3: Docs + polish + reports..