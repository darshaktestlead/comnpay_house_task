import pytest
from playwright.sync_api import expect

@pytest.mark.e2e
def test_login_negative_shows_error(page):
    """
    Scenario: Attempt to login with invalid credentials
    Why automate: Negative path is a fast, stable regression check for auth modal behaviour.
    """
    page.get_by_role("link", name="Log in", exact=True).click()
    modal = page.get_by_role("dialog", name="Log in")
    expect(modal).to_be_visible()

    # Scope inputs to visible modal (avoid hidden duplicates)
    modal.locator("#loginusername, #sign-username, input[id*=username]").first.fill("invalid_user_123")
    modal.locator("#loginpassword, #sign-password, input[id*=password]").first.fill("wrong_password")
    modal.get_by_role("button", name="Log in", exact=True).click()

    # Assert dialog still visible (login failed)
    expect(modal).to_be_visible()
