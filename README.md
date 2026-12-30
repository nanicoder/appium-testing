# Test Automation Practice Framework (Python)

A pytest project covering mobile, web and API testing with the Page Object Model.
Built as a hands-on practice framework against public demo apps and APIs.

## What's covered

| Area | Tools | Target |
|---|---|---|
| Mobile (Android) | Appium, UiAutomator2 | Sauce Labs My Demo App (React Native) |
| Web | Selenium, Playwright | saucedemo.com |
| REST API | requests | JSONPlaceholder |
| GraphQL | requests | Countries API |
| BDD | pytest-bdd (Gherkin) | Login, cart and visual user scenarios |
| Keyword-driven | Robot Framework, AppiumLibrary | Mobile login |
| CI | GitHub Actions | Web login tests (Selenium and Playwright) |

iOS capabilities are configured but not yet verified: the demo app's simulator
build is Intel-only and does not run on Apple Silicon simulators.

## Project layout

    config/     Appium server URL and device capabilities
    core/       Appium driver factory
    pages/      Page objects (mobile screens; web/ for browser pages)
    features/   Gherkin feature files
    tests/      pytest tests, step definitions and fixtures (conftest.py)
    robot/      Robot Framework suite and resource file
    data/       Sample test data

## Setup

Requires Python 3.13 or newer. Web tests need Google Chrome.

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
```

### Test accounts

Create a `.env` file in the project root. It is ignored by Git. Both demo apps
show their passwords on their login screens.

```
standard=bob@example.com
standard_password=
locked=alice@example.com
locked_password=
standard_user=standard_user
standard_user_password=
locked_out_user=locked_out_user
locked_out_user_password=
visual_user=visual_user
visual_user_password=
```

All ten values are required by the `users` fixture.

### Mobile setup

1. Install Node.js, the Android SDK and an emulator.
2. Run `npm install`, then `npx appium driver list --installed` and check that
   `uiautomator2` is listed.
3. Download the Android APK from
   [My Demo App v1.3.0](https://github.com/saucelabs/my-demo-app-rn/releases/tag/v1.3.0)
   into `apps/`.
4. In `config/config.yaml`, set `appium:deviceName` and `appium:app` to match
   your emulator and APK file name.
5. Start the emulator, then run `npx appium`.

## Running tests

```bash
# API (no browser or device needed)
pytest tests/test_api.py tests/test_graphql.py

# Web
pytest tests/test_selenium_web_login.py tests/test_web_login.py
pytest tests/test_visual_user.py

# Mobile (Appium and emulator running)
pytest tests/test_login.py tests/test_cart.py --platform android

# BDD
pytest tests/test_login_bdd.py tests/test_cart_bdd.py --platform android
pytest tests/test_visual_user_bdd.py

# Robot Framework
robot -d reports/robot robot/
```

The HTML report is written to `reports/report.html`. Failed mobile tests save a
screenshot in `reports/screenshots/`.

## Continuous integration

`.github/workflows/web-tests.yml` runs the Selenium and Playwright login tests on
pushes to `main` and on pull requests. Add these repository secrets:
`STANDARD_PASSWORD`, `LOCKED_PASSWORD`, `STANDARD_USER_PASSWORD`,
`LOCKED_OUT_USER_PASSWORD`, `VISUAL_USER_PASSWORD`.

## Roadmap

- Android tests in CI on an emulator
- iOS run with an Apple Silicon compatible app
- Page objects for the web inventory and cart pages