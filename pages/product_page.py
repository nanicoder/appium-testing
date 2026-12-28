from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage, by_id


class ProductPage(BasePage):
    ADD_TO_CART = by_id("Add To Cart button")
    CART_BADGE = by_id("cart badge")

    # the button can be below the visible screen, so scroll to it first
    SCROLL_TO_ADD = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiScrollable(new UiSelector().scrollable(true))'
        '.scrollIntoView(new UiSelector().description("Add To Cart button"))',
    )

    def add_to_cart(self):
        self.find(self.SCROLL_TO_ADD)
        self.tap(self.ADD_TO_CART)

    def cart_count(self):
        badge = self.find(self.CART_BADGE)
        number = self.wait.until(
            lambda _: badge.find_elements(AppiumBy.CLASS_NAME, "android.widget.TextView")
        )
        return number[0].text