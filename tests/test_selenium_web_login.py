import time

from pages.web.selenium_web_login_page import SeleniumLoginPage

def open(self):
    self.driver.get(self.URL)
    self.pause()


def test_valid_login(web_driver, users):
    page = SeleniumLoginPage(web_driver)
    page.open_browser()
    page.login_user(**users['web_standard'])
    assert page.text_of(page.TITLE) == "Products"


def test_locked_user(web_driver, users):
    page = SeleniumLoginPage(web_driver)
    page.open_browser()
    page.login_user(**users['web_locked'])
    assert "locked out" in page.text_of(page.ERROR)