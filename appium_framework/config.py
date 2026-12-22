"""Environment-based Appium session configuration."""

from dataclasses import dataclass
import os
from pathlib import Path
from typing import Optional


@dataclass(frozen=True)
class AppiumConfig:
    platform: str
    server_url: str
    device_name: Optional[str]
    platform_version: Optional[str]
    udid: Optional[str]
    app_path: Optional[str]
    android_app_package: Optional[str]
    android_app_activity: Optional[str]
    ios_bundle_id: Optional[str]

    @classmethod
    def from_env(cls) -> "AppiumConfig":
        platform = os.getenv("APPIUM_PLATFORM", "Android").strip().lower()
        if platform not in {"android", "ios"}:
            raise ValueError("APPIUM_PLATFORM must be either 'Android' or 'iOS'.")

        config = cls(
            platform="Android" if platform == "android" else "iOS",
            server_url=os.getenv("APPIUM_SERVER_URL", "http://127.0.0.1:4723"),
            device_name=os.getenv("APPIUM_DEVICE_NAME"),
            platform_version=os.getenv("APPIUM_PLATFORM_VERSION"),
            udid=os.getenv("APPIUM_UDID"),
            app_path=os.getenv("APPIUM_APP"),
            android_app_package=os.getenv("ANDROID_APP_PACKAGE"),
            android_app_activity=os.getenv("ANDROID_APP_ACTIVITY"),
            ios_bundle_id=os.getenv("IOS_BUNDLE_ID"),
        )
        config.validate_app_target()
        return config

    def validate_app_target(self) -> None:
        if self.app_path:
            return

        if self.platform == "Android":
            if not self.android_app_package or not self.android_app_activity:
                raise ValueError(
                    "Configure APPIUM_APP or both ANDROID_APP_PACKAGE and "
                    "ANDROID_APP_ACTIVITY for Android."
                )
        elif not self.ios_bundle_id:
            raise ValueError(
                "Configure APPIUM_APP or IOS_BUNDLE_ID for iOS."
            )

    def capabilities(self) -> dict[str, str]:
        capabilities = {
            "platformName": self.platform,
            "appium:automationName": (
                "UiAutomator2" if self.platform == "Android" else "XCUITest"
            ),
        }
        optional_caps = {
            "appium:deviceName": self.device_name,
            "appium:platformVersion": self.platform_version,
            "appium:udid": self.udid,
            "appium:app": (
                str(Path(self.app_path).expanduser()) if self.app_path else None
            ),
            "appium:appPackage": self.android_app_package
            if self.platform == "Android"
            else None,
            "appium:appActivity": self.android_app_activity
            if self.platform == "Android"
            else None,
            "appium:bundleId": self.ios_bundle_id
            if self.platform == "iOS"
            else None,
        }
        capabilities.update(
            {key: value for key, value in optional_caps.items() if value}
        )
        return capabilities
