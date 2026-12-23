CHECKOUT_USER = {
    "username": "standard_user",
    "password": "secret_sauce"
}


CHECKOUT_PRODUCTS = [
    "Sauce Labs Backpack"
]


VALID_CHECKOUT_DATA = [
    {
        "first_name": "Hansi",
        "last_name": "Savindi",
        "postal_code": "80000"
    },
    {
        "first_name": "John",
        "last_name": "Smith",
        "postal_code": "10000"
    },
    {
        "first_name": "Test",
        "last_name": "User",
        "postal_code": "20000"
    }
]


INVALID_CHECKOUT_DATA = [
    {
        "first_name": "",
        "last_name": "Savindi",
        "postal_code": "80000",
        "expected_error": "Error: First Name is required"
    },
    {
        "first_name": "Hansi",
        "last_name": "",
        "postal_code": "80000",
        "expected_error": "Error: Last Name is required"
    },
    {
        "first_name": "Hansi",
        "last_name": "Savindi",
        "postal_code": "",
        "expected_error": "Error: Postal Code is required"
    }
]