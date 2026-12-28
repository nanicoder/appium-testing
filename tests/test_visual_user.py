import pytest

from pages.web.selenium_web_login_page import SeleniumLoginPage


@pytest.fixture
def login_page(web_driver):
    page = SeleniumLoginPage(web_driver)
    page.open_browser()
    return page


def login_as_visual_user(page, users):
    page.login_user(**users['web_visual_user'])


def test_visual_user_login(login_page, users):
    login_as_visual_user(login_page, users)
    assert login_page.text_of(login_page.TITLE) == "Products"


def test_visual_user_wrong_password(login_page, users):
    login_page.login_user(username=users['web_visual_user']['username'], password="wrong_password")
    assert "do not match" in login_page.text_of(login_page.ERROR)


def test_add_item_to_cart(login_page, users):
    login_as_visual_user(login_page, users)
    login_page.add_item_to_cart("Sauce Labs Backpack")
    assert login_page.get_cart_item_count() == 1