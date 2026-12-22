"""A minimal end-to-end check that an Appium session starts successfully."""


def test_appium_session_starts(driver):
    assert driver.session_id
    window_size = driver.get_window_size()
    assert window_size["width"] > 0
    assert window_size["height"] > 0
