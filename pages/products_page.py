from pages.base_page import BasePage, by_id


class ProductsPage(BasePage):
    SCREEN = by_id("products screen")
    FIRST_PRODUCT = by_id("store item text")
    ADD_TO_CART_BUTTON = by_id("add to cart button")
    CART_BADGE = by_id("cart badge")
    PRODUCT_TITLE = by_id("product title")

    def is_loaded(self):
        return self.is_visible(self.SCREEN)

    def open_first_product(self):
        self.tap(self.FIRST_PRODUCT)
    
    def add_product_to_cart_by_title(self, title):
        for element in self.find_elements(self.PRODUCT_TITLE):
            if element.text == title:
                parent = element.find_element_by_xpath("..")
                add_to_cart_button = parent.find_element(self.ADD_TO_CART_BUTTON)
                add_to_cart_button.click()
                return True
        return False