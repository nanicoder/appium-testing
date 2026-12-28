from pages.base_page import BasePage, by_id
from appium.webdriver.common.appiumby import AppiumBy


class LoginPage(BasePage):
    USERNAME = by_id("Username input field")
    PASSWORD = by_id("Password input field")
    LOGIN_BUTTON = by_id("Login button")
    ERROR = by_id("generic-error-message")

    def error_message(self):
        box = self.find(self.ERROR)
        is_ios = self.driver.capabilities["platformName"].lower() == "ios"
        child = "XCUIElementTypeStaticText" if is_ios else "android.widget.TextView"
        return box.find_element(AppiumBy.CLASS_NAME, child).text

    def login(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.tap(self.LOGIN_BUTTON)