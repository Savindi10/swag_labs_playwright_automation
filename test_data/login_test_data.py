from test_data.users import (
    STANDARD_USER,
    LOCKED_OUT_USER,
    PROBLEM_USER,
    PERFORMANCE_GLITCH_USER,
    ERROR_USER,
    VISUAL_USER
)


LOGIN_TEST_CASES = [

    # Successful login scenarios

    {
        "test_id": "valid_standard_user",
        "username": STANDARD_USER["username"],
        "password": STANDARD_USER["password"],
        "expected": "success"
    },

    {
        "test_id": "valid_problem_user",
        "username": PROBLEM_USER["username"],
        "password": PROBLEM_USER["password"],
        "expected": "success"
    },

    {
        "test_id": "valid_performance_glitch_user",
        "username": PERFORMANCE_GLITCH_USER["username"],
        "password": PERFORMANCE_GLITCH_USER["password"],
        "expected": "success"
    },

    {
        "test_id": "valid_error_user",
        "username": ERROR_USER["username"],
        "password": ERROR_USER["password"],
        "expected": "success"
    },

    {
        "test_id": "valid_visual_user",
        "username": VISUAL_USER["username"],
        "password": VISUAL_USER["password"],
        "expected": "success"
    },

    # Locked-out user

    {
        "test_id": "locked_out_user",
        "username": LOCKED_OUT_USER["username"],
        "password": LOCKED_OUT_USER["password"],
        "expected": "locked_out",
        "expected_error": "Sorry, this user has been locked out."
    },

    # Invalid username

    {
        "test_id": "invalid_username",
        "username": "invalid_user",
        "password": "secret_sauce",
        "expected": "error",
        "expected_error": "Username and password do not match"
    },

    # Invalid password

    {
        "test_id": "invalid_password",
        "username": STANDARD_USER["username"],
        "password": "wrong_password",
        "expected": "error",
        "expected_error": "Username and password do not match"
    },

    # Empty username

    {
        "test_id": "empty_username",
        "username": "",
        "password": "secret_sauce",
        "expected": "error",
        "expected_error": "Username is required"
    },

    # Empty password

    {
        "test_id": "empty_password",
        "username": STANDARD_USER["username"],
        "password": "",
        "expected": "error",
        "expected_error": "Password is required"
    },

    # Empty username and password

    {
        "test_id": "empty_username_and_password",
        "username": "",
        "password": "",
        "expected": "error",
        "expected_error": "Username is required"
    },

    # long user name and password 
    {
            "test_id": "long_username_and_password",
            "username": "fjdgndfgnisd;gjoipegnropfigwanruhgturiogo",
            "password": "ldsk.mfjgdripag''''''hgkdth;'lk,[ygtpyrjkrymnjk[ut]]",
            "expected": "error",
            "expected_error": "Epic sadface: Username and password do not match any user in this service"

    }

]

