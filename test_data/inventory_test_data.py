# Expected products in the original Inventory order

EXPECTED_PRODUCT_NAMES = [

    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Bolt T-Shirt",
    "Sauce Labs Fleece Jacket",
    "Sauce Labs Onesie",
    "Test.allTheThings() T-Shirt (Red)"

]


# Expected product prices in the original Inventory order

EXPECTED_PRODUCT_PRICES = [

    29.99,
    9.99,
    15.99,
    49.99,
    7.99,
    15.99

]


# Sorting test data

INVENTORY_SORT_TEST_CASES = [

    {
        "test_id": "sort_name_az",
        "sort_option": "az",
        "sort_type": "name",
        "reverse": False
    },

    {
        "test_id": "sort_name_za",
        "sort_option": "za",
        "sort_type": "name",
        "reverse": True
    },

    {
        "test_id": "sort_price_low_high",
        "sort_option": "lohi",
        "sort_type": "price",
        "reverse": False
    },

    {
        "test_id": "sort_price_high_low",
        "sort_option": "hilo",
        "sort_type": "price",
        "reverse": True
    }

]