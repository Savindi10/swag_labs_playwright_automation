# Cart test user
CART_USERS = {
    "username": "standard_user",
    "password": "secret_sauce"
}


# Products available in SauceDemo
PRODUCT_BACKPACK = "Sauce Labs Backpack"

PRODUCT_BIKE_LIGHT = "Sauce Labs Bike Light"

PRODUCT_BOLT_TSHIRT = "Sauce Labs Bolt T-Shirt"

PRODUCT_FLEECE_JACKET = "Sauce Labs Fleece Jacket"

PRODUCT_ONESIE = "Sauce Labs Onesie"

PRODUCT_RED_TSHIRT = "Test.allTheThings() T-Shirt (Red)"


# Test data for adding products to cart
ADD_CART_TEST_DATA = [

    {
        "products": [PRODUCT_BACKPACK],
        "expected_count": 1
    },

    {
        "products": [
            PRODUCT_BACKPACK,
            PRODUCT_BIKE_LIGHT
        ],
        "expected_count": 2
    },

    {
        "products": [
            PRODUCT_BACKPACK,
            PRODUCT_BIKE_LIGHT,
            PRODUCT_BOLT_TSHIRT
        ],
        "expected_count": 3
    },

    {
        "products": [
            PRODUCT_BACKPACK,
            PRODUCT_BIKE_LIGHT,
            PRODUCT_BOLT_TSHIRT,
            PRODUCT_FLEECE_JACKET,
            PRODUCT_ONESIE,
            PRODUCT_RED_TSHIRT
        ],
        "expected_count": 6
    }

]


# Test data for removing products
REMOVE_CART_TEST_DATA = [

    {
        "products": [
            PRODUCT_BACKPACK,
            PRODUCT_BIKE_LIGHT
        ],
        "remove_product": PRODUCT_BACKPACK,
        "expected_remaining": [PRODUCT_BIKE_LIGHT]
    },

    {
        "products": [
            PRODUCT_BACKPACK,
            PRODUCT_BIKE_LIGHT,
            PRODUCT_BOLT_TSHIRT
        ],
        "remove_product": PRODUCT_BIKE_LIGHT,
        "expected_remaining": [
            PRODUCT_BACKPACK,
            PRODUCT_BOLT_TSHIRT
        ]
    }

]
