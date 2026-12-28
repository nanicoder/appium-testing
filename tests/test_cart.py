from pages.product_page import ProductPage
from pages.products_page import ProductsPage


def test_add_to_cart(driver):
    ProductsPage(driver).open_first_product()

    product = ProductPage(driver)
    product.add_to_cart()

    assert product.cart_count() == "1"