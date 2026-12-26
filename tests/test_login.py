from playwright.sync_api import Page, expect
from pages.page_login import LoginPage

def test_valid_login(login_page: LoginPage, page: Page):
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

def test_invalid_login(login_page: LoginPage):
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")
    login_page.assert_error_message("Sorry, this user has been locked out")