import re
import pytest
from playwright.sync_api import expect
from .utils import open_first_product_from_home, add_current_product_to_cart_via_button

@pytest.mark.e2e
def test_add_single_item_updates_cart(page):
    """
    Scenario: Add a single product to cart from product details page
    Why automate: Core e-commerce function; exercises alert handling & cart view.
    """
    open_first_product_from_home(page)

    # Wait until product detail loads and title is present (two selectors to be safe)
    page.locator("#tbodyid .name, .name").first.wait_for()
    product_title = page.locator("#tbodyid .name, .name").first.inner_text().strip()

    add_current_product_to_cart_via_button(page)

    # Use unambiguous Cart link
    page.locator("#cartur").click()
    expect(page).to_have_url(re.compile(r"cart\.html"))

    # Verify that product appears in cart table
    rows = page.locator("#tbodyid tr")
    rows.first.wait_for()
    assert product_title
    assert rows.nth(0).locator("td").nth(1).inner_text().strip() == product_title

@pytest.mark.e2e
def test_remove_item_updates_total(page):
    """
    Scenario: Remove an item from the cart and verify total updates..
    Why automate: Ensures cart integrity and user trust.
    """
    open_first_product_from_home(page)
    add_current_product_to_cart_via_button(page)

    page.locator("#cartur").click()
    expect(page).to_have_url(re.compile(r"cart\.html"))

    rows = page.locator("#tbodyid tr")
    rows.first.wait_for()
    total_before_text = page.locator("#totalp").inner_text() or "0"
    total_before = int("".join(ch for ch in total_before_text if ch.isdigit()) or "0")

    # Delete first row
    rows.nth(0).locator("a", has_text="Delete").click()

    # Wait for cart to update
    expect(rows).to_have_count(0)
    total_after_text = page.locator("#totalp").inner_text() or "0"
    total_after = int("".join(ch for ch in total_after_text if ch.isdigit()) or "0")
    assert total_after <= total_before
