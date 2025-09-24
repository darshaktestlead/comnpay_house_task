
from .base_page import BasePage

class ProductPage(BasePage):
    def add_to_cart(self, expected_alert="Product added"):
        # Use expect_event so the listener is attached BEFORE the click
        btn = self.page.get_by_role("link", name="Add to cart", exact=True)
        btn.wait_for()

        with self.page.expect_event("dialog", timeout=15000) as di:
            btn.click()
        dialog = di.value

        if expected_alert:
            assert expected_alert in dialog.message, f"Alert text: {dialog.message!r}"
        dialog.accept()
