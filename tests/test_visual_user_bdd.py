from pytest_bdd import given, parsers, scenarios, then, when

from pages.web.selenium_web_login_page import SeleniumLoginPage

scenarios("../features/visual_user.feature")


@given("I am on the Sauce Demo login page", target_fixture="login_page")
def login_page(web_driver):
    page = SeleniumLoginPage(web_driver)
    page.open_browser()
    return page


@when("I log in as the visual user")
def log_in(login_page, users):
    login_page.login_user(username=users["web_visual_user"]["username"], password=users["web_visual_user"]["password"])


@when(parsers.parse('I log in as the visual user with password "{password}"'))
def log_in_with_password(login_page, users, password):
    login_page.login_user(username=users["web_visual_user"]["username"], password=password)


@when(parsers.parse("I add the {item_name} to the cart"))
def add_backpack(login_page, item_name):
    login_page.add_item_to_cart(item_name)


@then(parsers.parse('the page title should be "{title}"'))
def check_title(login_page, title):
    assert login_page.text_of(login_page.TITLE) == title


@then(parsers.parse('I should see a login error containing "{message}"'))
def check_error(login_page, message):
    assert message in login_page.text_of(login_page.ERROR)


@then(parsers.parse("the cart should show {count:d} item"))
def check_cart(login_page, count):
    assert login_page.get_cart_item_count() == count