from playwright.sync_api import expect

from pages.web.login_page import WebLoginPage


def test_web_valid_login(page):
    login = WebLoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")
    expect(login.title).to_have_text("Products")


def test_web_locked_user(page):
    login = WebLoginPage(page)
    login.open()
    login.login("locked_out_user", "secret_sauce")
    expect(login.error).to_contain_text("locked out")