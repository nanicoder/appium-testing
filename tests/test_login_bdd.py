from pytest_bdd import given, parsers, scenarios, then, when

from pages.login_page import LoginPage
from pages.menu_page import MenuPage
from pages.products_page import ProductsPage

scenarios("../features/login.feature")

@when(parsers.parse('I log in as the "{user_type}" user'))
def log_in(driver, users, user_type):
    LoginPage(driver).login(**users[user_type])


@then("I should see the products screen")
def see_products(driver):
    assert ProductsPage(driver).is_loaded()


@then(parsers.parse('I should see an error message containing "{message}"'))
def see_error(driver, message):
    assert message in LoginPage(driver).error_message()