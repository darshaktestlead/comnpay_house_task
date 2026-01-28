import pytest

@pytest.mark.smoke
def test_category_navigation_lists_items(page):
    """
    Scenario: Navigate through categories and verify that items render..
    Why automate: Ensures basic discoverability/navigation works.
    """
    for cat in ["Phones", "Laptops", "Monitors"]:
        page.get_by_role("link", name=cat, exact=True).click()
        grid_first = page.locator("#tbodyid .card").first
        grid_first.wait_for()  # wait until at least one card appears
        assert page.locator("#tbodyid .card").count() > 0
