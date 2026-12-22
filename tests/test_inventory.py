import pytest

from playwright.sync_api import expect

from pages.cart_page import CartPage

from test_data.users import (
    STANDARD_USER,
    PROBLEM_USER,
    PERFORMANCE_GLITCH_USER,
    ERROR_USER,
    VISUAL_USER
)

from test_data.inventory_test_data import (
    EXPECTED_PRODUCT_NAMES,
    EXPECTED_PRODUCT_PRICES,
    INVENTORY_SORT_TEST_CASES
)


# --------------------------------------------------
# TC_INV_001 - Inventory page loads for all users
# --------------------------------------------------

SUCCESSFUL_USERS = [

    STANDARD_USER,
    PROBLEM_USER,
    PERFORMANCE_GLITCH_USER,
    ERROR_USER,
    VISUAL_USER

]


@pytest.mark.parametrize(
    "user",
    SUCCESSFUL_USERS,
    ids=[
        "standard_user",
        "problem_user",
        "performance_glitch_user",
        "error_user",
        "visual_user"
    ]
)

def test_inventory_loads_for_users(login_as, user):

    inventory = login_as(user)

    expect(inventory.page_title).to_have_text("Products")

    expect(inventory.product_items).to_have_count(6)


# --------------------------------------------------
# TC_INV_002 - Verify product names
# --------------------------------------------------

def test_product_names_load_correctly(login_as):

    inventory = login_as(STANDARD_USER)

    actual_names = inventory.get_product_names()

    assert actual_names == EXPECTED_PRODUCT_NAMES


# --------------------------------------------------
# TC_INV_003 to TC_INV_006 - Sorting
# --------------------------------------------------

@pytest.mark.parametrize(
    "test_case",
    INVENTORY_SORT_TEST_CASES,
    ids=[
        case["test_id"]
        for case in INVENTORY_SORT_TEST_CASES
    ]
)

def test_inventory_sorting(login_as, test_case):

    inventory = login_as(STANDARD_USER)

    inventory.select_sort_option(
        test_case["sort_option"]
    )

    if test_case["sort_type"] == "name":

        expected_values = sorted(
            EXPECTED_PRODUCT_NAMES,
            reverse=test_case["reverse"]
        )

        actual_values = inventory.get_product_names()

    else:

        expected_values = sorted(
            EXPECTED_PRODUCT_PRICES,
            reverse=test_case["reverse"]
        )

        actual_values = inventory.get_product_prices()

    assert actual_values == expected_values


# --------------------------------------------------
# TC_INV_007 - Verify product prices
# --------------------------------------------------

def test_product_prices(login_as):

    inventory = login_as(STANDARD_USER)

    actual_prices = inventory.get_product_prices()

    assert actual_prices == EXPECTED_PRODUCT_PRICES


# --------------------------------------------------
# TC_INV_008 - Verify product images load
# --------------------------------------------------

def test_product_images_load(login_as):

    inventory = login_as(STANDARD_USER)

    image_statuses = inventory.get_product_image_statuses()

    assert len(image_statuses) == 6

    if not all(image_statuses):

        image_details = page.locator(
            "img.inventory_item_img"
        ).evaluate_all("""
            images => images.map(img => ({
                src: img.currentSrc || img.src,
                complete: img.complete,
                naturalWidth: img.naturalWidth
            }))
        """)


# --------------------------------------------------
# TC_INV_009 - Verify product descriptions
# --------------------------------------------------

def test_product_descriptions(login_as):

    inventory = login_as(STANDARD_USER)

    descriptions = inventory.get_product_descriptions()

    assert len(descriptions) == 6

    assert all(
        description.strip()
        for description in descriptions
    )


# --------------------------------------------------
# TC_INV_010 - Add products to cart
# --------------------------------------------------

def test_add_products_to_cart(page, login_as):

    inventory = login_as(STANDARD_USER)

    inventory.add_product_to_cart(
        "Sauce Labs Backpack"
    )

    inventory.add_product_to_cart(
        "Sauce Labs Bike Light"
    )

    expect(inventory.cart_badge).to_have_text("2")

    inventory.open_cart()

    cart = CartPage(page)

    actual_cart_products = cart.get_cart_product_names()

    expected_cart_products = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light"
    ]

    assert actual_cart_products == expected_cart_products


# --------------------------------------------------
# TC_INV_011 - Remove product from cart
# --------------------------------------------------

def test_remove_product_from_cart(page, login_as):

    inventory = login_as(STANDARD_USER)

    inventory.add_product_to_cart(
        "Sauce Labs Backpack"
    )

    inventory.open_cart()

    cart = CartPage(page)

    cart.remove_product(
        "Sauce Labs Backpack"
    )

    assert cart.get_cart_product_count() == 0

# --------------------------------------------------
# TC_INV_012 - Open individual product
# --------------------------------------------------

def test_open_individual_product(page, login_as):

    inventory = login_as(STANDARD_USER)

    inventory.open_product(
        "Sauce Labs Backpack"
    )

    expect(
        page.locator(".inventory_details_name")
    ).to_have_text("Sauce Labs Backpack")
