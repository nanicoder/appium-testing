import json
from pathlib import Path

import pytest

from core.driver_factory import create_driver

ROOT = Path(__file__).resolve().parent.parent


def pytest_addoption(parser):
    parser.addoption("--platform", default="android", choices=["android", "ios"])


@pytest.fixture
def users():
    return json.loads((ROOT / "data" / "users.json").read_text())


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