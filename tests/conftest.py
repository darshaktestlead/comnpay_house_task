import os
import pytest
from playwright.sync_api import sync_playwright

# -------- CLI flags & base_url --------
def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=os.getenv("BROWSER", "chromium"),
        help="chromium | firefox | webkit",
    )
    parser.addoption(
        "--headed",
        action="store_true",
        help="Run browsers with UI (headed mode)",
    )
    parser.addini(
        "base_url",
        "Base URL under test",
        default="https://www.demoblaze.com/",
    )

@pytest.fixture(scope="session")
def base_url(pytestconfig):
    return pytestconfig.getini("base_url")

# -------- Browser/Page fixtures --------
@pytest.fixture(scope="session")
def browser(pytestconfig):
    browser_name = (pytestconfig.getoption("--browser") or "chromium").lower()
    headed = bool(pytestconfig.getoption("--headed"))
    with sync_playwright() as p:
        if browser_name == "firefox":
            b = p.firefox.launch(headless=not headed)
        elif browser_name == "webkit":
            b = p.webkit.launch(headless=not headed)
        else:
            b = p.chromium.launch(headless=not headed)
        yield b
        b.close()

@pytest.fixture
def page(browser, base_url):
    ctx = browser.new_context()
    page = ctx.new_page()
    page.set_default_timeout(20000)
    page.goto(base_url, wait_until="domcontentloaded")
    yield page
    ctx.close()

# -------- Alert helper used by utils/pages --------
def expect_alert_and_accept(page, expected_text_substr: str | None = None, timeout: int = 5000):
    msg = {"text": None}
    def _handle(dialog):
        msg["text"] = dialog.message
        dialog.accept()
    page.once("dialog", _handle)
    page.wait_for_event("dialog", timeout=timeout)
    if expected_text_substr:
        assert expected_text_substr in (msg["text"] or "")

# -------- POM shortcuts --------
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.login_page import LoginPage

@pytest.fixture
def home(page): return HomePage(page)

@pytest.fixture
def product(page): return ProductPage(page)

@pytest.fixture
def cart(page): return CartPage(page)

@pytest.fixture
def login(page): return LoginPage(page)
