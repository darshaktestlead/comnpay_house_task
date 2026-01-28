import pytest
from playwright.sync_api import expect
from .utils import open_first_product_from_home, add_current_product_to_cart_via_button

@pytest.mark.e2e
def test_place_order_success_flow(page):
    """
    Scenario: Add a product, open cart, place order successfully
    Why automate: End-to-end purchase path is the most critical user journey...
    """
    # Go to a product and add to cart
    open_first_product_from_home(page)
    add_current_product_to_cart_via_button(page)

    # Go to cart via unambiguous link
    page.locator("#cartur").click()
    expect(page.get_by_role("button", name="Place Order")).to_be_visible()

    # Open Place Order modal
    page.get_by_role("button", name="Place Order").click()

    # Scope everything to the order modal to avoid strict-mode conflicts
    order_modal = page.locator("#orderModal")
    expect(order_modal).to_be_visible()

    # Fill form using the known input IDs used by DemoBlaze
    order_modal.locator("#name").fill("Haripriya Goyani")
    order_modal.locator("#country").fill("UK")
    order_modal.locator("#city").fill("London")
    order_modal.locator("#card").fill("9007900790079007")
    order_modal.locator("#month").fill("12")
    order_modal.locator("#year").fill("2030")

    # Submit
    order_modal.get_by_role("button", name="Purchase").click()

    # Success is shown via SweetAlert dialog
    success = page.locator(".sweet-alert")
    expect(success).to_be_visible()
    expect(success.get_by_text("Thank you for your purchase!")).to_be_visible()

    # Close success dialog
    page.get_by_role("button", name="OK").click()
