import re
from playwright.sync_api import expect
from .base_page import BasePage

class HomePage(BasePage):
    def open_first_product(self) -> str:
        self.ensure_home()
        link = self.page.locator("#tbodyid .card-title a").first
        link.wait_for()
        title = link.inner_text().strip()
        link.click()
        self.page.wait_for_url(re.compile(r"prod\.html"))
        self.page.locator("#tbodyid .name, .name").first.wait_for()
        return title

    def goto_category(self, name: str):
        self.ensure_home()
        self.page.get_by_role("link", name=name, exact=True).click()
        self.page.locator("#tbodyid .card").first.wait_for()

