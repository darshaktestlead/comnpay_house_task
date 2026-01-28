# Test Results

**Date:** <fill in>  
**Environment:** Windows 11, Python 3.13, Playwright 1.55, Chromium (headed)  
**Command:** `pytest -v --browser chromium --headed --html=report.html --self-contained-html`

## Summary
- **Total tests:** 5
- **Passed:** 5
- **Failed:** 0
- **Skipped:** 0
- **Duration:** <fill in>

## Per-test outcome
| ID  | Name                         | Status   | Notes 
|-----|------------------------------|          |
| T01 | Categories render items      | PASS     | All three categories returned ≥1 product |
| T02 | Add to cart                  | PASS     | Product name matched between detail & cart |
| T03 | Remove updates total         | PASS     | Row count reached 0; total did not increase |
| T04 | Checkout success             | PASS     | Success dialog visible and acknowledged |
| T05 | Negative login               | PASS     | Modal remained visible with invalid creds |

## Artifacts
- **HTML report:** `report.html` (self-contained)
- **Logs/trace:** not required for the task; can be enabled if requested.

## Notes
- No critical defects observed in the targeted paths.
- All mitigations for known timing issues are in code (see `issues.md`).
..