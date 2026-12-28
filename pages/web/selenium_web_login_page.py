from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class SeleniumLoginPage(BasePage):
    URL = "https://www.saucedemo.com/"
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "[data-test='add-to-cart']")
    CART_COUNT = (By.CSS_SELECTOR, ".shopping_cart_badge")
    ITEM_NAME = (By.CSS_SELECTOR, "[data-test='inventory_item_name']")

    def open_browser(self):
        self.driver.get(self.URL)

    def login_user(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.tap(self.LOGIN_BUTTON)

    def text_of(self, locator):
        return self.find(locator).text

    def add_item(self, item_name):
        self.tap(self.ADD_TO_CART_BUTTON)
        return self.text_of(self.ADD_TO_CART_BUTTON)

    def get_cart_item_count(self):
        badges = self.driver.find_elements(*self.CART_COUNT)
        return int(badges[0].text) if badges else 0

    def add_item_to_cart(self, name, timeout=10):
        wait = WebDriverWait(self.driver, timeout)
        items = wait.until(
            EC.visibility_of_all_elements_located((By.CSS_SELECTOR, ".inventory_item"))
        )

        for item in items:
            title = item.find_element(By.CSS_SELECTOR, ".inventory_item_name").text.strip()
            if title == name:
                button = item.find_element(By.CSS_SELECTOR, "button")
                if button.text.strip().lower() == "add to cart":
                    wait.until(EC.element_to_be_clickable(button)).click()
                return

        raise NoSuchElementException(f"Item not found: {name}")
    