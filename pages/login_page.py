class LoginPage:

    def __init__(self, page):
        self.page = page 

        # Login page element 
        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")

        self.error_message = page.locator("[data-test='error']")


    def open_login_page(self):
        self.page.goto("https://www.saucedemo.com/")

    def enter_username(self, username):
        self.username_input.fill(username)

    def enter_password(self, password):
        self.password_input.fill(password)

    def click_login_button(self):
        self.login_button.click()

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

    def login_with_enter_key(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.password_input.press("Enter")
  


