import pytest

from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

from test_data.checkout_test_data import (
    CHECKOUT_USER,
    CHECKOUT_PRODUCTS,
    VALID_CHECKOUT_DATA,
    INVALID_CHECKOUT_DATA
)


# Helper: Login, add products and open checkout
def open_checkout(page, login_as, products):

    # Login
    inventory_page = login_as(CHECKOUT_USER)

    # Add products to cart
    for product in products:

        inventory_page.add_product_to_cart(product)

    # Open cart
    inventory_page.open_cart()

    cart_page = CartPage(page)

    # Verify cart contains the requested products
    assert cart_page.get_cart_product_names() == products

    # Click checkout
    cart_page.click_checkout()

    return CheckoutPage(page)


# TEST 1: Verify checkout information page
def test_checkout_information_page(page, login_as):

    checkout_page = open_checkout(
        page,
        login_as,
        CHECKOUT_PRODUCTS
    )

    expect(page).to_have_url(
        "https://www.saucedemo.com/checkout-step-one.html"
    )

    expect(checkout_page.checkout_title).to_have_text(
        "Checkout: Your Information"
    )


# TEST 2: Verify required field validation using DDT
@pytest.mark.parametrize(
    "test_data",
    INVALID_CHECKOUT_DATA,
    ids=[
        "empty_first_name",
        "empty_last_name",
        "empty_postal_code"
    ]
)
def test_checkout_required_fields(
    page,
    login_as,
    test_data
):

    checkout_page = open_checkout(
        page,
        login_as,
        CHECKOUT_PRODUCTS
    )

    # Enter test data
    checkout_page.enter_customer_information(
        test_data["first_name"],
        test_data["last_name"],
        test_data["postal_code"]
    )

    # Click Continue
    checkout_page.click_continue()

    # Verify error message
    expect(checkout_page.error_message).to_have_text(
        test_data["expected_error"]
    )

    # Verify user remains on information page
    expect(page).to_have_url(
        "https://www.saucedemo.com/checkout-step-one.html"
    )


# TEST 3: Verify valid customer information using DDT
@pytest.mark.parametrize(
    "test_data",
    VALID_CHECKOUT_DATA,
    ids=[
        "customer_hansi",
        "customer_john",
        "customer_test_user"
    ]
)
def test_checkout_valid_information(
    page,
    login_as,
    test_data
):

    checkout_page = open_checkout(
        page,
        login_as,
        CHECKOUT_PRODUCTS
    )

    # Enter valid information
    checkout_page.enter_customer_information(
        test_data["first_name"],
        test_data["last_name"],
        test_data["postal_code"]
    )

    # Continue
    checkout_page.click_continue()

    # Verify checkout overview
    expect(page).to_have_url(
        "https://www.saucedemo.com/checkout-step-two.html"
    )

    expect(checkout_page.checkout_title).to_have_text(
        "Checkout: Overview"
    )


# TEST 4: Verify products in checkout overview
def test_checkout_overview_products(page, login_as):

    checkout_page = open_checkout(
        page,
        login_as,
        CHECKOUT_PRODUCTS
    )

    checkout_page.enter_customer_information(
        "Hansi",
        "Savindi",
        "80000"
    )

    checkout_page.click_continue()

    # Verify products
    assert checkout_page.get_overview_product_names() == (
        CHECKOUT_PRODUCTS
    )


# TEST 5: Verify checkout price calculation
def test_checkout_price_calculation(page, login_as):

    checkout_page = open_checkout(
        page,
        login_as,
        CHECKOUT_PRODUCTS
    )

    checkout_page.enter_customer_information(
        "Hansi",
        "Savindi",
        "80000"
    )

    checkout_page.click_continue()

    # Get prices
    subtotal = checkout_page.get_subtotal()

    tax = checkout_page.get_tax()

    total = checkout_page.get_total()

    # Verify total calculation
    assert round(subtotal + tax, 2) == total


# TEST 6: Complete the checkout
def test_complete_checkout(page, login_as):

    checkout_page = open_checkout(
        page,
        login_as,
        CHECKOUT_PRODUCTS
    )

    # Enter customer information
    checkout_page.enter_customer_information(
        "Hansi",
        "Savindi",
        "80000"
    )

    # Go to overview
    checkout_page.click_continue()

    # Verify overview
    expect(checkout_page.checkout_title).to_have_text(
        "Checkout: Overview"
    )

    # Finish order
    checkout_page.click_finish()

    # Verify successful order
    expect(page).to_have_url(
        "https://www.saucedemo.com/checkout-complete.html"
    )

    expect(checkout_page.complete_header).to_have_text(
        "Thank you for your order!"
    )

    expect(checkout_page.complete_text).to_contain_text(
        "Your order has been dispatched"
    )


# TEST 7: Verify Back Home button
def test_back_home_after_checkout(page, login_as):

    checkout_page = open_checkout(
        page,
        login_as,
        CHECKOUT_PRODUCTS
    )

    checkout_page.enter_customer_information(
        "Hansi",
        "Savindi",
        "80000"
    )

    checkout_page.click_continue()

    checkout_page.click_finish()

    # Click Back Home
    checkout_page.click_back_home()

    # Verify inventory page
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    expect(page.locator(".title")).to_have_text(
        "Products"
    )