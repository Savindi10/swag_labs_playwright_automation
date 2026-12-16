from playwright.sync_api import expect 

from pages.login_page import LoginPage 
#from test_data.users import STANDARD_USER
#from test_data.users import LOCKED_OUT_USER

from test_data.users import (
    STANDARD_USER,
    LOCKED_OUT_USER
)

def test_valid_login(page):

    #create login page object 
    login_page = LoginPage(page)

    #open SauceDemo 
    login_page.open_login_page()

    #login with valid credentials
    login_page.login (
        STANDARD_USER["username"],
        STANDARD_USER["password"]
    )

    #verify login 
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    expect(page.locator(".title")).to_have_text("Products")

#  ******************* Locked_out User login test ***********************
def test_locked_out_user_login(page):

    login_page = LoginPage(page)

    login_page.open_login_page()

    login_page.login (
        
        LOCKED_OUT_USER["username"],
        LOCKED_OUT_USER["password"]
    )

    # Verify user remains on login page
    expect(page).to_have_url("https://www.saucedemo.com/")

    #Verify error message
    expect(page.locator("[data-test='error']")).to_have_text("Epic sadface: Sorry, this user has been locked out.")

    # ************************** Login with Enter key test *****************************

def test_login_with_enter_key(page):

    login_page = LoginPage(page)

    login_page.open_login_page()

    login_page.login_with_enter_key(
        STANDARD_USER["username"],
        STANDARD_USER["password"]
    )

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    
    expect(page.locator(".title")).to_have_text("Products")


