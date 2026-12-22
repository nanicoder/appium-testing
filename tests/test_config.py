"""Unit tests for environment-based configuration."""

import pytest

from appium_framework.config import AppiumConfig


def test_android_capabilities_from_environment(monkeypatch):
    monkeypatch.setenv("APPIUM_PLATFORM", "android")
    monkeypatch.setenv("ANDROID_APP_PACKAGE", "com.example.app")
    monkeypatch.setenv("ANDROID_APP_ACTIVITY", ".MainActivity")
    monkeypatch.setenv("APPIUM_DEVICE_NAME", "test-device")

    config = AppiumConfig.from_env()

    assert config.server_url == "http://127.0.0.1:4723"
    assert config.capabilities() == {
        "platformName": "Android",
        "appium:automationName": "UiAutomator2",
        "appium:deviceName": "test-device",
        "appium:appPackage": "com.example.app",
        "appium:appActivity": ".MainActivity",
    }


def test_ios_capabilities_from_environment(monkeypatch):
    monkeypatch.setenv("APPIUM_PLATFORM", "iOS")
    monkeypatch.setenv("IOS_BUNDLE_ID", "com.example.app")

    config = AppiumConfig.from_env()

    assert config.capabilities() == {
        "platformName": "iOS",
        "appium:automationName": "XCUITest",
        "appium:bundleId": "com.example.app",
    }


def test_android_requires_app_or_package_and_activity(monkeypatch):
    monkeypatch.setenv("APPIUM_PLATFORM", "Android")
    monkeypatch.delenv("APPIUM_APP", raising=False)
    monkeypatch.delenv("ANDROID_APP_PACKAGE", raising=False)
    monkeypatch.delenv("ANDROID_APP_ACTIVITY", raising=False)

    with pytest.raises(ValueError, match="ANDROID_APP_PACKAGE"):
        AppiumConfig.from_env()


def test_rejects_unsupported_platform(monkeypatch):
    monkeypatch.setenv("APPIUM_PLATFORM", "Windows")

    with pytest.raises(ValueError, match="APPIUM_PLATFORM"):
        AppiumConfig.from_env()
