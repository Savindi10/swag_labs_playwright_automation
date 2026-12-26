import pytest

from playwright.sync_api import expect

from test_data.logout_test_data import LOGOUT_USERS


@pytest.mark.parametrize(
    "user",
    LOGOUT_USERS,
    ids=["standard_user_logout"]
)
def test_successful_logout(page, login_as, user):

    # Login
    inventory_page = login_as(user)

    # Verify inventory page
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    # Open menu
    inventory_page.open_menu()

    # Logout
    inventory_page.logout()

    # Verify successful logout
    expect(page).to_have_url(
        "https://www.saucedemo.com/"
    )

    # Verify login form is displayed
    expect(page.locator('[data-test="username"]')).to_be_visible()

    expect(page.locator('[data-test="password"]')).to_be_visible()

    expect(
        page.locator('[data-test="login-button"]')
    ).to_be_visible()