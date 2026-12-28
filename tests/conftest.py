import json
import os
from pathlib import Path
from selenium import webdriver

import pytest
from pytest_bdd import given

from dotenv import load_dotenv

from core.driver_factory import create_driver

from pages.menu_page import MenuPage

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(os.path.join(ROOT, ".env"))


def pytest_addoption(parser):
    parser.addoption("--platform", default="android", choices=["android", "ios"])


# @pytest.fixture
# def users():
#     return json.loads((ROOT / "data" / "users.json").read_text())

def env(name):
    value = os.getenv(name)
    if not value:
        pytest.fail(f"Set {name} in .env")
    return value


def account(user_key, password_key):
    return {"username": env(user_key), "password": env(password_key)}


@pytest.fixture
def users():
    return {
        "standard": account("standard", "standard_password"),
        "locked": account("locked", "locked_password"),
        "web_standard": account("standard_user", "standard_user_password"),
        "web_locked": account("locked_out_user", "locked_out_user_password"),
        "web_visual_user": account("visual_user", "visual_user_password"),
    }

@pytest.fixture
def driver(request):
    driver = create_driver(request.config.getoption("--platform"))
    yield driver
    report = getattr(request.node, "rep_call", None)
    if report and report.failed:
        folder = ROOT / "reports" / "screenshots"
        folder.mkdir(parents=True, exist_ok=True)
        driver.save_screenshot(str(folder / f"{request.node.name}.png"))
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)

@given("I am on the login screen")
def on_login_screen(driver):
    MenuPage(driver).go_to_login()

@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    ci = bool(os.getenv("CI"))
    return {**browser_type_launch_args, "headless": ci, "slow_mo": 0 if ci else 1000}

@pytest.fixture
def web_driver():
    options = webdriver.ChromeOptions()
    options.add_experimental_option(
        "prefs", {"profile.password_manager_leak_detection": False}
    )
    if os.getenv("CI"):
        options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()