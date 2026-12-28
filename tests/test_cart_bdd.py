from pytest_bdd import given, parsers, scenarios, then, when

from pages.login_page import LoginPage
from pages.menu_page import MenuPage
from pages.product_page import ProductPage
from pages.products_page import ProductsPage
from tests.conftest import driver

scenarios('../features/cart.feature')

def test_add_to_cart(driver):
    ProductsPage(driver).open_first_product()

    product = ProductPage(driver)
    product.add_to_cart()

    assert product.cart_count() == "1"

@given("I am on the products screen")
def see_products(driver):
    assert ProductsPage(driver).is_loaded()

@when(parsers.parse("I open the first product"))
def I_open_the_first_product(driver):
    ProductsPage(driver).open_first_product()

@when(parsers.parse("I add the product to the cart"))
def I_add_the_product_to_the_cart(driver):
    ProductPage(driver).add_to_cart()

@then(parsers.parse("the cart count should be \"{count}\""))
def the_cart_count_should_be(driver, count):
    assert ProductPage(driver).cart_count() == count    