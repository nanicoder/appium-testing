from pages.base_page import BasePage, by_id


class MenuPage(BasePage):
    MENU_BUTTON = {"android": by_id("open menu"), "ios": by_id("tab bar option menu")}
    LOGIN_ITEM = {"android": by_id("menu item log in"), "ios": by_id("tab bar option log in")}

    def go_to_login(self):
        platform = self.driver.capabilities["platformName"].lower()
        self.tap(self.MENU_BUTTON[platform])
        self.tap(self.LOGIN_ITEM[platform])