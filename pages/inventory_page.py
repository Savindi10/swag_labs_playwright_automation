class InventoryPage:

    def __init__(self, page):

        self.page = page 

        #inventory page locators
        self.page_title = page.locator(".title")

        self.product_items = page.locator(".inventory_item")

        self.product_names = page.locator(".inventory_item_name")

        self.product_prices = page.locator(".inventory_item_price")

        self.product_descriptions = page.locator(".inventory_item_desc")

        self.product_images = page.locator( ".inventory_item_img img")

        # Sorting dropdown
        self.sort_dropdown = page.locator('[data-test="product-sort-container"]')

        # Shopping cart
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')

        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')

        # Menu and logout locators
        self.menu_button = self.page.locator("#react-burger-menu-btn")

        self.logout_link = self.page.locator( '[data-test="logout-sidebar-link"]')

    # Get page title
    def get_page_title(self):

        return self.page_title.inner_text()

    # Get number of products
    def get_product_count(self):

        return self.product_items.count()

    # Get product names
    def get_product_names(self):

        return self.product_names.all_text_contents()

    # Get product prices
    def get_product_prices(self):

        prices = self.product_prices.all_text_contents()

        return [
            float(price.replace("$", ""))
            for price in prices
        ]

    # Get product descriptions
    def get_product_descriptions(self):

        return self.product_descriptions.all_text_contents()

    # Select sorting option
    def select_sort_option(self, option):

        self.sort_dropdown.select_option(option)

    # Check whether product images loaded
    def get_product_image_statuses(self):

     images = self.page.locator("img.inventory_item_img")

     self.page.wait_for_function("""
        () => {
            const images = document.querySelectorAll(
                "img.inventory_item_img"
            );

            return images.length === 6 &&
                   Array.from(images).every(img => img.complete);
        }
    """)

     return images.evaluate_all("""
        images => images.map(
            image => image.complete && image.naturalWidth > 0
        )
    """)
    
    # Find a product card
    def get_product_card(self, product_name):

        return self.product_items.filter(
            has=self.page.get_by_text(
                product_name,
                exact=True
            )
        )


    # Add product to cart
    def add_product_to_cart(self, product_name):

        product = self.get_product_card(product_name)

        product.get_by_role(
            "button",
            name="Add to cart"
        ).click()

    # Remove product from cart
    def remove_product_from_cart(self, product_name):

        product = self.get_product_card(product_name)

        product.get_by_role(
            "button",
            name="Remove"
        ).click()

    # Open shopping cart
    def open_cart(self):

        self.cart_link.click()

    # Open individual product
    def open_product(self, product_name):

        self.get_product_card(product_name).locator(
            ".inventory_item_name"
        ).click()

    # Open menu
    def open_menu(self):
         self.menu_button.click()


    # Logout
    def logout(self):
        self.logout_link.click()


