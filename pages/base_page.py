import os
import time
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def by_id(value):
    """Accessibility id locator (works on Android and iOS)."""
    return (AppiumBy.ACCESSIBILITY_ID, value)


class BasePage:
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def pause(self):
        time.sleep(float(os.getenv("SLOWMO", "0")))

    def tap(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()
        self.pause()

    def type(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)
        self.pause()

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def tap(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def is_visible(self, locator):
        self.find(locator)
        return True