"""Login checks for the public Sauce Demo practice shop."""
import os
import unittest
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright


SITE = "https://www.saucedemo.com/"
DEMO_PASSWORD = "secret_sauce"  # Published on the practice login page.


def allow_shop_only(route):
    url = urlsplit(route.request.url)
    if url.scheme == "https" and url.hostname == "www.saucedemo.com":
        route.continue_()
    else:
        route.abort()


class LoginTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        driver = sync_playwright().start()
        cls.addClassCleanup(driver.stop)
        options = {}
        if os.getenv("CHROMIUM_PATH"):
            options["executable_path"] = os.environ["CHROMIUM_PATH"]
        if os.getenv("HTTPS_PROXY"):
            options["proxy"] = {"server": os.environ["HTTPS_PROXY"]}
        cls.browser = driver.chromium.launch(**options)
        cls.addClassCleanup(cls.browser.close)

    def setUp(self):
        context = self.browser.new_context(service_workers="block")
        self.addCleanup(context.close)
        context.route("**/*", allow_shop_only)
        self.page = context.new_page()
        self.page.goto(SITE, wait_until="domcontentloaded", timeout=90000)

    def login(self, username, password):
        self.page.get_by_placeholder("Username").fill(username)
        self.page.get_by_placeholder("Password").fill(password)
        self.page.get_by_role("button", name="Login").click()

    def check_rejection(self, message):
        expect(self.page.locator('[data-test="error"]')).to_have_text(message)
        expect(self.page).to_have_url(SITE)
        expect(self.page.get_by_role("button", name="Login")).to_be_visible()
        expect(self.page.locator(".inventory_list")).to_have_count(0)

    def test_01_standard_user(self):
        self.login("standard_user", DEMO_PASSWORD)
        expect(self.page).to_have_url(SITE + "inventory.html")
        expect(self.page.get_by_text("Products", exact=True)).to_be_visible()
        expect(self.page.locator(".inventory_item").first).to_be_visible()

    def test_02_locked_out_user(self):
        self.login("locked_out_user", DEMO_PASSWORD)
        self.check_rejection("Epic sadface: Sorry, this user has been locked out.")

    def test_03_wrong_password(self):
        self.login("standard_user", "wrong_password")
        self.check_rejection(
            "Epic sadface: Username and password do not match any user in this service"
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
