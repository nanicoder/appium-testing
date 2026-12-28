from playwright.sync_api import expect

from pages.web.login_page import WebLoginPage


def test_web_valid_login(page, users):
    login = WebLoginPage(page)
    login.open()
    login.login(**users["web_standard"])
    expect(login.title).to_have_text("Products")


def test_web_locked_user(page, users):
    login = WebLoginPage(page)
    login.open()
    login.login(**users["web_locked"])
    expect(login.error).to_contain_text("locked out")