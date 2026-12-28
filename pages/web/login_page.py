import time

class WebLoginPage:
    URL = "https://www.saucedemo.com/"

    def __init__(self, page):
        self.page = page
        self.username = page.locator("[data-test='username']")
        self.password = page.locator("[data-test='password']")
        self.login_button = page.locator("[data-test='login-button']")
        self.error = page.locator("[data-test='error']")
        self.title = page.locator("[data-test='title']")

    def open(self):
        self.page.goto(self.URL)

    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
    
        self.login_button.click()

    def get_error(self):
        return self.error.text_content()

    def get_title(self):
        return self.title.text_content()