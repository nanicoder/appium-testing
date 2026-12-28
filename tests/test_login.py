from pages.login_page import LoginPage
import pytest
from pages.menu_page import MenuPage
from pages.products_page import ProductsPage

@pytest.mark.smoke
def test_valid_login(driver, users):
    MenuPage(driver).go_to_login()
    LoginPage(driver).login(**users["standard"])
    assert ProductsPage(driver).is_loaded()


def test_locked_out_user(driver, users):
    MenuPage(driver).go_to_login()
    login = LoginPage(driver)
    login.login(**users["locked"])
    assert "locked out" in login.error_message()