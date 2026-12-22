import pytest

from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.fixture
def login_as(page):

    def _login(user):

        login_page = LoginPage(page)

        login_page.open_login_page()

        login_page.login(
            user["username"],
            user["password"]
        )

                # Verify successful login

        expect(page).to_have_url( "https://www.saucedemo.com/inventory.html")

        expect(page.locator(".title")).to_have_text("Products")


        return InventoryPage(page)

    return _login

