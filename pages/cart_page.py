class CartPage:

    def __init__(self, page):

        self.page = page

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

    # Get number of products in cart
    def get_cart_product_count(self):

        return self.cart_items.count()

    # Get product names in cart
    def get_cart_product_names(self):

        return self.product_names.all_text_contents()

    # Remove a specific product from cart
    def remove_product(self, product_name):

        cart_item = self.cart_items.filter(
            has=self.page.locator(
                ".inventory_item_name",
                has_text=product_name
            )
        )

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
