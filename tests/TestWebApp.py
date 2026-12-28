from appium import webdriver 
from appium.options.android import UiAutomator2Options 
from appium.webdriver.common.appiumby import AppiumBy
import time

desired_capabilities = {
    "platformName": "Android",
    "deviceName": "Medium Phone API 37.0",
    "browserName": "Chrome",
    "automationName": "UiAutomator2",
}

options = UiAutomator2Options().load_capabilities(desired_capabilities)
driver = webdriver.Remote("http://localhost:4723", options=options)
driver.implicitly_wait(10)

driver.get("https://www.google.com")
driver.find_element(AppiumBy.XPATH, "//*[@name='q']").send_keys("Hello Appium")
print(driver.title)
time.sleep(5)
driver.quit()
