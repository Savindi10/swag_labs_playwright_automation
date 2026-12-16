import pytest

from playwright.sync_api import expect 

from pages.login_page import LoginPage 
from test_data.login_test_data import LOGIN_TEST_CASES
from test_data.users import STANDARD_USER


@pytest.mark.parametrize(
    "test_case",
    LOGIN_TEST_CASES,
    ids=[case["test_id"] for case in LOGIN_TEST_CASES]
)

def test_login_scenarioes(page, test_case):

    login_page = LoginPage(page)

    login_page.open_login_page()

    login_page.login(
        test_case["username"],
        test_case["password"])

    if test_case["expected"] == "success":

        expect(page).to_have_url(
            "https://www.saucedemo.com/inventory.html")

        expect(page.locator(".title")).to_have_text("Products")

    # Verify locked-out user
    elif test_case["expected"] == "locked_out":

        expect(login_page.error_message).to_contain_text(
            test_case["expected_error"])

    # Verify other login errors
    elif test_case["expected"] == "error":

        expect(login_page.error_message).to_be_visible()

        expect(login_page.error_message).to_contain_text(
            test_case["expected_error"] )


def test_login_with_enter_key(page):

    login_page = LoginPage(page)

    login_page.open_login_page()

    login_page.login_with_enter_key(
        STANDARD_USER["username"],
        STANDARD_USER["password"]
    )

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html" )

    expect(page.locator(".title")).to_have_text("Products")

