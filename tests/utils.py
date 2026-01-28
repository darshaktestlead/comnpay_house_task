from playwright.sync_api import expect

def open_first_product_from_home(page):
    """
    Robustly open the first product detail page:
    - Click the card *title link* (not the whole card)
    - Wait for prod.html to load
    - Wait for detail title and 'Add to cart' to be visible
    """
    # Wait for product cards on home
    first_link = page.locator("#tbodyid .card-title a").first
    first_link.wait_for()  # link exists
    first_link_text = first_link.inner_text().strip()

    # Click the link to navigate to product detail
    first_link.click()

    # Ensure we actually navigated to product detail..
    import re
    page.wait_for_url(re.compile(r"prod\.html"))
    # Wait for detail title and Add to cart link
    page.locator("#tbodyid .name, .name").first.wait_for()
    page.get_by_role("link", name="Add to cart", exact=True).wait_for()

    return first_link_text

def add_current_product_to_cart_via_button(page):
    """
    Click 'Add to cart' and accept the JS alert.
    Assumes we are already on the product detail page.
    """
    from .conftest import expect_alert_and_accept
    btn = page.get_by_role("link", name="Add to cart", exact=True)
    btn.wait_for(state="visible")
    btn.click()
    expect_alert_and_accept(page, expected_text_substr="Product added")
