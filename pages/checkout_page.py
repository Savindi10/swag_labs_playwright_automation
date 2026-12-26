class CheckoutPage:

    def __init__(self, page):

        self.page = page

        # Checkout information locators
        self.first_name_input = page.locator(
            '[data-test="firstName"]'
        )

        self.last_name_input = page.locator(
            '[data-test="lastName"]'
        )

        self.postal_code_input = page.locator(
            '[data-test="postalCode"]'
        )

        self.continue_button = page.locator(
            '[data-test="continue"]'
        )

        # Error message locator
        self.error_message = page.locator(
            '[data-test="error"]'
        )

        # Checkout overview locators
        self.checkout_title = page.locator(".title")

        self.overview_products = page.locator(
            ".cart_item .inventory_item_name"
        )

        self.subtotal = page.locator(
            ".summary_subtotal_label"
        )

        self.tax = page.locator(
            ".summary_tax_label"
        )

        self.total = page.locator(
            ".summary_total_label"
        )

        self.finish_button = page.locator(
            '[data-test="finish"]'
        )

        # Checkout complete locators
        self.complete_header = page.locator(
            ".complete-header"
        )

        self.complete_text = page.locator(
            ".complete-text"
        )

        self.back_home_button = page.locator(
            '[data-test="back-to-products"]'
        )

        # Menu and logout locators
        self.menu_button = page.locator(
               "#react-burger-menu-btn"
        )

        self.logout_link = page.locator(
            '[data-test="logout-sidebar-link"]'
        )

    # Enter customer information
    def enter_customer_information(
        self,
        first_name,
        last_name,
        postal_code
    ):

        self.first_name_input.fill(first_name)

        self.last_name_input.fill(last_name)

        self.postal_code_input.fill(postal_code)

    # Click Continue
    def click_continue(self):

        self.continue_button.click()

    # Get error message
    def get_error_message(self):

        return self.error_message.inner_text()

    # Get checkout title
    def get_checkout_title(self):

        return self.checkout_title.inner_text()

    # Get products in overview
    def get_overview_product_names(self):

        return self.overview_products.all_text_contents()

    # Get subtotal
    def get_subtotal(self):

        return float(
            self.subtotal.inner_text().replace(
                "Item total: $", ""
            )
        )

    # Get tax
    def get_tax(self):

        return float(
            self.tax.inner_text().replace(
                "Tax: $", ""
            )
        )

    # Get total
    def get_total(self):

        return float(
            self.total.inner_text().replace(
                "Total: $", ""
            )
        )

    # Finish checkout
    def click_finish(self):

        self.finish_button.click()

    # Get order confirmation
    def get_complete_header(self):

        return self.complete_header.inner_text()

    # Get order confirmation message
    def get_complete_text(self):

        return self.complete_text.inner_text()

    # Return to inventory
    def click_back_home(self):

        self.back_home_button.click()

    # Open menu
    def open_menu(self):
        self.menu_button.click()

    # Logout
    def logout(self):
       self.logout_link.click()