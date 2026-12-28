from pathlib import Path

import yaml
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions

ROOT = Path(__file__).resolve().parent.parent
OPTIONS = {"android": UiAutomator2Options, "ios": XCUITestOptions}


def create_driver(platform="android"):
    config = yaml.safe_load((ROOT / "config" / "config.yaml").read_text())
    caps = config[platform]
    caps["appium:app"] = str(ROOT / caps["appium:app"])
    options = OPTIONS[platform]().load_capabilities(caps)
    return webdriver.Remote(config["server_url"], options=options)