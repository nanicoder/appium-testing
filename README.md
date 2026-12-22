# Appium Python Framework

A small pytest-based Appium framework for Android and iOS. The driver fixture
creates one session per test and always quits it during teardown.

## Requirements

- Python 3.9+
- Appium Server 2.x running at the configured URL
- Android: an available emulator/device and UiAutomator2 driver
- iOS: macOS with Xcode, an available simulator/device, and the XCUITest driver

Install the Python dependencies from the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

## Configure a device and app

Set `APPIUM_PLATFORM` to `Android` (default) or `iOS`. The Appium endpoint
defaults to `http://127.0.0.1:4723`; override it with `APPIUM_SERVER_URL` when
needed. Use `APPIUM_DEVICE_NAME` and optionally `APPIUM_PLATFORM_VERSION` and
`APPIUM_UDID` to select a device.

For Android, provide either a local app file in `APPIUM_APP`, or both
`ANDROID_APP_PACKAGE` and `ANDROID_APP_ACTIVITY`. For iOS, provide either
`APPIUM_APP` or `IOS_BUNDLE_ID`. A local app path must be accessible to the
Appium server. No app, device, or machine-specific path is included in this
repository.

Example Android configuration:

```bash
export APPIUM_PLATFORM=Android
export APPIUM_DEVICE_NAME="Android Emulator"
export APPIUM_APP="/path/to/your-app.apk"
```

Example iOS configuration:

```bash
export APPIUM_PLATFORM=iOS
export APPIUM_DEVICE_NAME="iPhone Simulator"
export APPIUM_APP="/path/to/your-app.app"
```

Start Appium Server and the selected emulator/simulator before running the
device smoke test:

```bash
pytest tests/test_smoke.py
```

The smoke test verifies that a session starts and reports a non-empty screen
size. Configuration can be checked without a running Appium server or device:

```bash
pytest tests/test_config.py
```

## Add tests

Place tests under `tests/` and request the shared `driver` fixture:

```python
def test_example_screen_is_open(driver):
    assert driver.current_package == "your.android.package"
```

Use platform-specific Appium locators and assertions for your target app; this
starter intentionally does not assume app screens or accessibility identifiers.
