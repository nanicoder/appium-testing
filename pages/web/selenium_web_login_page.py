from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class SeleniumLoginPage(BasePage):
    URL = "https://www.saucedemo.com/"
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")

    def open(self):
        self.driver.get(self.URL)

    def login(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.tap(self.LOGIN_BUTTON)

    def text_of(self, locator):
        return self.find(locator).text