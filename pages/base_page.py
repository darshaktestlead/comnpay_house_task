from playwright.sync_api import Page

BASE_URL = "https://www.demoblaze.com/"

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def ensure_home(self):
        if "demoblaze.com" not in self.page.url:
            self.page.goto(BASE_URL, wait_until="domcontentloaded")

    def accept_alert(self, expected_text_substr: str | None = None, timeout: int = 5000):
        msg = {"text": None}
        def _handle(dialog):
            msg["text"] = dialog.message
            dialog.accept()
        self.page.once("dialog", _handle)
        self.page.wait_for_event("dialog", timeout=timeout)
        if expected_text_substr:
            assert expected_text_substr in (msg["text"] or ""), (
                f"Alert text didn’t contain {expected_text_substr!r}. Got: {msg['text']!r}"
            )
