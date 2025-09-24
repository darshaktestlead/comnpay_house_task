# Issues & Observations (with impact and mitigation)

## I01 — Add-to-cart alert is async
- **Symptoms:** Clicking “Add to cart” triggers a JavaScript alert that can appear slightly later or very quickly.
- **Risk:** If a test attaches the handler late, it can miss the alert → timeout.
- **Mitigation:** Use `page.expect_event("dialog")` **before** clicking the button in `ProductPage.add_to_cart()`.

## I02 — Cart total momentarily inconsistent
- **Symptoms:** Immediately after deletion, `#totalp` can still show the previous value while the row disappears.
- **Risk:** Reading total too early can cause false failures.
- **Mitigation:** Use `CartPage.delete_first()` which waits for the table to reach expected row count, then assert total.

## I03 — Ambiguous “Cart” link vs “Add to cart”
- **Symptoms:** `get_by_role("link", name="Cart")` can match multiple anchors depending on context.
- **Risk:** Wrong element interaction.
- **Mitigation:** Use `#cartur` (unique id) for cart navigation and role-scoped selectors for buttons inside modals.

### Adjustments to Approach
- Prefer unique ids and modal-scoped locators.
- Centralize alert handling.
- Slightly higher default timeout (20s) to accommodate demo environment variance.

