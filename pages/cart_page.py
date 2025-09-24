import re
from playwright.sync_api import expect
from .base_page import BasePage

class CartPage(BasePage):
    def open(self):
        self.page.locator("#cartur").click()
        self.page.wait_for_url(re.compile(r"cart\.html"))
        self.page.locator("#tbodyid").wait_for()

    def rows(self):
        return self.page.locator("#tbodyid tr")

    def total_value(self) -> int:
        txt = self.page.locator("#totalp").inner_text() or "0"
        return int("".join(ch for ch in txt if ch.isdigit()) or "0")

    def delete_first(self, timeout: int = 15000):
        r = self.rows()
        r.first.wait_for()
        r.nth(0).locator("a", has_text="Delete").click()
        # give the table time to update
        expect(r).to_have_count(0, timeout=timeout)

    def place_order(self, name="Test User", country="UK", city="London",
                    card="4242424242424242", month="12", year="2030"):
        self.page.get_by_role("button", name="Place Order").click()
        modal = self.page.locator("#orderModal")
        expect(modal).to_be_visible()

        modal.locator("#name").fill(name)
        modal.locator("#country").fill(country)
        modal.locator("#city").fill(city)
        modal.locator("#card").fill(card)
        modal.locator("#month").fill(month)
        modal.locator("#year").fill(year)

        modal.get_by_role("button", name="Purchase").click()
        success = self.page.locator(".sweet-alert")
        expect(success).to_be_visible()
        expect(success.get_by_text("Thank you for your purchase!")).to_be_visible()
        self.page.get_by_role("button", name="OK").click()
