Swag Labs – Test Automation Framework
=====================================

Project Overview
----------------

This project is a web application test automation framework developed for [Swag Labs](https://www.saucedemo.com/) using **Python, Playwright, and Pytest**.

The framework automates key e-commerce workflows, including login, inventory management, shopping cart operations, checkout, and logout.

It follows the **Page Object Model (POM)** design pattern and uses **Data-Driven Testing (DDT)** to improve code reusability, maintainability, and test coverage.

Technologies Used
-----------------

-   Python

-   Playwright

-   Pytest

-   Pytest-HTML

-   Page Object Model (POM)

-   Data-Driven Testing (DDT)

-   Git and GitHub

Project Structure
-----------------

```
swag_labs_playwright/
│
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   └── test_logout.py
│
├── test_data/
│   ├── users.py
│   ├── login_test_data.py
│   ├── inventory_test_data.py
│   ├── cart_test_data.py
│   ├── checkout_test_data.py
│   └── logout_test_data.py
│
├── docs/
│   ├── Swag Labs Test Case.xlsx
│   ├── test_cases.xlsx
│   ├── test_plan.md
│   └── test_scenarios.md
│
├── reports/
│   └── final_report.html
│
├── screenshots/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```


Test Coverage
-------------

This project includes **51 automated test cases** covering the main functionalities of the SauceDemo application.

### 1\. Login Testing

-   Login with valid user accounts.

-   Login with invalid username and password.

-   Empty username and password validation.

-   Locked-out user validation.

-   Long username and password validation.

-   Login using the Enter key.

-   Login error message validation.

### 2\. Inventory Testing

-   Inventory page loading for different user accounts.

-   Product names validation.

-   Product prices validation.

-   Product images validation.

-   Product descriptions validation.

-   Product sorting:

    -   Name (A-Z)

    -   Name (Z-A)

    -   Price (Low to High)

    -   Price (High to Low)

-   Add and remove products from the inventory.

-   Open individual product details.

### 3\. Shopping Cart Testing

-   Open an empty shopping cart.

-   Add a single product to the cart.

-   Add multiple products (2, 3 and 6 products).

-   Remove individual products.

-   Remove all products from the cart.

-   Continue shopping.

-   Proceed to checkout.

### 4\. Checkout Testing

-   Checkout information page validation.

-   Required field validation:

    -   First name

    -   Last name

    -   Postal code

-   Valid customer information using multiple test datasets.

-   Checkout product overview.

-   Checkout price calculation.

-   Complete checkout process.

-   Return to the home page after checkout.

### 5\. Logout Testing

-   Successful logout.

-   Verify redirection to the login page.

Test Execution Summary
----------------------

| Metric | Result |
| --- | --- |
| Total collected tests | 51 |
| Browser | Chromium |
| Test framework | Pytest |
| Automation tool | Playwright |
| Test design | Page Object Model (POM) and Data-Driven Testing (DDT) |
| Execution result | 51 Passed |
| Failed tests | 0 |


Framework Design
----------------

### Page Object Model (POM)

Each application page has a separate page class containing its locators and interactions.

-   `LoginPage`

-   `InventoryPage`

-   `CartPage`

-   `CheckoutPage`

This separates application interactions from test logic and improves maintainability and reusability.

### Data-Driven Testing (DDT)

Test data is maintained separately from test scripts.

Pytest parametrization is used to execute multiple scenarios with different datasets, including login credentials, inventory sorting options, cart operations, and checkout information.

Installation and Setup
----------------------

### 1\. Clone the Repository

```
git clone https://github.com/Savindi10/swag_labs_playwright_automation.git
```

### 2\. Navigate to the Project

```
cd swag_labs_playwright_automation
```

### 3\. Create a Virtual Environment

```
python -m venv .venv
```

### 4\. Activate the Virtual Environment

**Windows:**

```
.venv\Scripts\activate
```

**Linux / WSL:**

```
source .venv/bin/activate
```

### 5\. Install Dependencies

```
pip install -r requirements.txt
```

### 6\. Install Playwright Browsers

```
playwright install
```

Running Tests
-------------

### Run All Tests

```
pytest -v
```

### Run Individual Test Modules

```
pytest tests/test_login.py -v
pytest tests/test_inventory.py -v
pytest tests/test_cart.py -v
pytest tests/test_checkout.py -v
pytest tests/test_logout.py -v
```

### Generate HTML Test Report

```
pytest -v --html=reports/final_report.html --self-contained-html
```

Test Execution Results
----------------------

**Latest Execution Summary**

| Metric | Result |
| --- | --- |
| Total Tests | 51 |
| Passed | 51 |
| Failed | 0 |
| Pass Rate | 100% |
| Browser | Chromium |
| Execution Time | 5 minutes 9 seconds |

**Execution Result:**

```
51 passed, 1 warning in 309.30s
```

Test Documentation
------------------

Additional testing documentation is available in the `docs/` directory:

-   Test Plan

-   Test Scenarios

-   Detailed Test Cases (Excel)

Skills Demonstrated
-------------------

-   Python-based test automation.

-   Playwright browser automation.

-   Pytest test execution and parametrization.

-   Page Object Model (POM).

-   Data-Driven Testing (DDT).

-   Functional and UI testing.

-   Test case design and test documentation.

-   Assertions and validation.

-   HTML test reporting.

-   Git and GitHub.

Author
------

**Hansi Savindi**

Junior QA Engineer | QA Automation

-   GitHub: <https://github.com/Savindi10>

-   LinkedIn: <https://www.linkedin.com/in/hansi-savindi/>