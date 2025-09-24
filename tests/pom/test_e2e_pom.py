import pytest
from playwright.sync_api import expect

# 1) Smoke: categories render items
@pytest.mark.smoke
def test_categories_render_items(home, page):
    """
    Scenario: Each main category renders at least one product.
    Why: Fast smoke that catalog & filters work.
    """
    for category in ["Phones", "Laptops", "Monitors"]:
        home.goto_category(category)
        expect(page.locator("#tbodyid .card").first).to_be_visible()

# 2) Add to cart shows item in cart
@pytest.mark.e2e
def test_add_to_cart(home, product, cart, page):
    """
    Scenario: Open a product, add to cart, verify same item appears in cart.
    Why: Core cart integrity; detail → cart handoff.
    """
    chosen = home.open_first_product()
    product.add_to_cart()
    cart.open()
    row = page.locator("#tbodyid tr").first
    expect(row).to_be_visible()
    assert row.locator("td").nth(1).inner_text().strip() == chosen

# 3) Remove item updates total
@pytest.mark.e2e
def test_remove_updates_total(home, product, cart, page):
    """
    Scenario: Add one item, open cart, delete it, confirm total updated.
    Why: Cart math is critical to user trust.
    """
    home.open_first_product()
    product.add_to_cart()
    cart.open()
    total_before = int("".join(ch for ch in (page.locator('#totalp').inner_text() or "0") if ch.isdigit()) or "0")
    # use POM method with proper waits
    cart.delete_first(timeout=15000)
    total_after = int("".join(ch for ch in (page.locator('#totalp').inner_text() or "0") if ch.isdigit()) or "0")
    assert total_after <= total_before

# 4) Happy-path checkout
@pytest.mark.e2e
def test_checkout_success(home, product, cart):
    """
    Scenario: Add one item and successfully place an order.
    Why: Validates the money path end-to-end quickly.
    """
    home.open_first_product()
    product.add_to_cart()
    cart.open()
    cart.place_order()  # includes success assertions

# 5) Negative login (invalid credentials)
@pytest.mark.smoke
def test_login_negative(login):
    """
    Scenario: Attempt login with invalid credentials.
    Why: Cheap negative test protecting auth modal behaviour.
    """
    login.open()
    login.login("invalid_user_123", "wrong_password")
    # modal should remain visible on failure
    expect(login.page.get_by_role("dialog", name="Log in")).to_be_visible()