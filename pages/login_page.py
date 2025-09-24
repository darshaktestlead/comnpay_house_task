
from playwright.sync_api import expect
from .base_page import BasePage

class LoginPage(BasePage):
    def open(self):
        """Open the Log in modal and return self."""
        self.page.get_by_role("link", name="Log in", exact=True).click()
        expect(self.page.get_by_role("dialog", name="Log in")).to_be_visible()
        return self

    def login(self, username: str, password: str):
        """Fill credentials and click Log in (does not assert success/failure)."""
        # Ensure modal is open
        if not self.page.get_by_role("dialog", name="Log in").is_visible():
            self.open()

        modal = self.page.get_by_role("dialog", name="Log in")
        # Inputs can vary on this site; use robust selectors
        modal.locator("#loginusername, #sign-username, input[id*=username]").first.fill(username)
        modal.locator("#loginpassword, #sign-password, input[id*=password]").first.fill(password)
        modal.get_by_role("button", name="Log in", exact=True).click()

    # Kept for older tests if you had them
    def open_modal(self):
        return self.open()

    def login_negative(self, username: str, password: str):
        self.open()
        self.login(username, password)
        # On failure, modal should remain visible
        expect(self.page.get_by_role("dialog", name="Log in")).to_be_visible()
