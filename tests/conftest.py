"""Shared pytest fixtures for Appium tests."""

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions

from appium_framework.config import AppiumConfig


@pytest.fixture
def driver():
    config = AppiumConfig.from_env()
    options_type = (
        UiAutomator2Options if config.platform == "Android" else XCUITestOptions
    )
    options = options_type().load_capabilities(config.capabilities())
    session = webdriver.Remote(
        command_executor=config.server_url,
        options=options,
    )
    try:
        yield session
    finally:
        session.quit()
