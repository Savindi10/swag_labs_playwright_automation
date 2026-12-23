class CartPage:

    def __init__(self, page):

        self.page = page

        # Cart locators
        self.cart_items = page.locator(".cart_item")

        self.product_names = page.locator(
            ".cart_item .inventory_item_name"
        )

        self.remove_buttons = page.get_by_role(
            "button",
            name="Remove"
        )

        self.checkout_button = page.locator(
            '[data-test="checkout"]'
        )

        self.continue_shopping_button = page.locator(
            '[data-test="continue-shopping"]'
        )

        self.cart_title = page.locator(".title")

    # Get cart title
    def get_cart_title(self):

        return self.cart_title.inner_text()

    # Get number of products
    def get_cart_product_count(self):

        return self.cart_items.count()

    # Get product names
    def get_cart_product_names(self):

        return self.product_names.all_text_contents()

    # Check whether cart is empty
    def is_cart_empty(self):

        return self.get_cart_product_count() == 0

    # Find a specific product
    def get_cart_product(self, product_name):

        return self.cart_items.filter(
            has=self.page.get_by_text(
                product_name,
                exact=True
            )
        )

    # Remove all products
    def remove_all_products(self):

        while self.get_cart_product_count() > 0:

            self.remove_buttons.first.click()

    # Remove a specific product
    def remove_product(self, product_name):

        cart_item = self.get_cart_product(product_name)

        cart_item.get_by_role(
            "button",
            name="Remove"
        ).click()

    # Click checkout
    def click_checkout(self):

        self.checkout_button.click()

    # Continue shopping
    def continue_shopping(self):

        self.continue_shopping_button.click()