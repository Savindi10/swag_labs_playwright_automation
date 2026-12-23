import pytest

from playwright.sync_api import expect

from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

from test_data.cart_test_data import (
    CART_USERS,
    ADD_CART_TEST_DATA,
    REMOVE_CART_TEST_DATA
)


# Helper: Login, add products and open cart
def open_cart_with_products(page, login_as, products):

    inventory_page = login_as(CART_USERS)

    print("\nProducts requested:", products)

    for product in products:

        inventory_page.add_product_to_cart(product)

        print(
            "Added:",
            product,
            "| Cart badge:",
            inventory_page.cart_badge.inner_text()
            if inventory_page.cart_badge.is_visible()
            else "No badge"
        )

    print(
        "Final cart badge:",
        inventory_page.cart_badge.inner_text()
        if inventory_page.cart_badge.is_visible()
        else "No badge"
    )

    inventory_page.open_cart()

    cart_page = CartPage(page)

    print(
        "Products displayed in cart:",
        cart_page.get_cart_product_names()
    )

    print(
        "Cart product count:",
        cart_page.get_cart_product_count()
    )

    return cart_page

# --------------------------------------------------
# TEST 1: Open empty cart
# --------------------------------------------------

def test_open_empty_cart(page, login_as):

    inventory_page = login_as(CART_USERS)

    inventory_page.open_cart()

    cart_page = CartPage(page)

    expect(cart_page.cart_title).to_have_text("Your Cart")

    assert cart_page.is_cart_empty()


# --------------------------------------------------
# TEST 2: Add products and verify cart
# DDT
# --------------------------------------------------

@pytest.mark.parametrize(
    "test_data",
    ADD_CART_TEST_DATA,
    ids=[
        "single_product",
        "two_products",
        "three_products",
        "six_products"
    ]
)

def test_add_products_to_cart(page, login_as, test_data):

    cart_page = open_cart_with_products(
        page,
        login_as,
        test_data["products"]
    )

    # Verify product count
    assert cart_page.get_cart_product_count() == test_data["expected_count"]

    # Verify product names
    assert cart_page.get_cart_product_names() == test_data["products"]


# --------------------------------------------------
# TEST 3: Remove a specific product
# DDT
# --------------------------------------------------

@pytest.mark.parametrize(
    "test_data",
    REMOVE_CART_TEST_DATA,
    ids=[
        "remove_backpack",
        "remove_bike_light"
    ]
)

def test_remove_product_from_cart(page, login_as, test_data):

    cart_page = open_cart_with_products(
        page,
        login_as,
        test_data["products"]
    )

    # Remove selected product
    cart_page.remove_product(
        test_data["remove_product"]
    )

    # Verify remaining products
    assert cart_page.get_cart_product_names() == test_data["expected_remaining"]

    # Verify remaining count
    assert cart_page.get_cart_product_count() == len(
        test_data["expected_remaining"]
    )


# --------------------------------------------------
# TEST 4: Remove all products
# --------------------------------------------------

def test_remove_all_products_from_cart(page, login_as):

    products = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Bolt T-Shirt"
    ]

    cart_page = open_cart_with_products(
        page,
        login_as,
        products
    )

    # Verify products were added
    expect(cart_page.cart_items).to_have_count(3)

    # Remove all products
    cart_page.remove_all_products()

    # Verify cart is empty
    expect(cart_page.cart_items).to_have_count(0)

    assert cart_page.is_cart_empty()



# --------------------------------------------------
# TEST 5: Continue shopping
# --------------------------------------------------

def test_continue_shopping(page, login_as):

    inventory_page = login_as(CART_USERS)

    inventory_page.add_product_to_cart(
        "Sauce Labs Backpack"
    )

    inventory_page.open_cart()

    cart_page = CartPage(page)

    cart_page.continue_shopping()

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )


# --------------------------------------------------
# TEST 6: Proceed to checkout
# --------------------------------------------------

def test_proceed_to_checkout(page, login_as):

    inventory_page = login_as(CART_USERS)

    inventory_page.add_product_to_cart(
        "Sauce Labs Backpack"
    )

    inventory_page.open_cart()

    cart_page = CartPage(page)

    cart_page.click_checkout()

    expect(page).to_have_url(
        "https://www.saucedemo.com/checkout-step-one.html"
    )
