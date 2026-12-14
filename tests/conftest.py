"""
Shared PyTest fixtures and hooks.

- `driver` fixture: creates a fresh browser session per UI test and quits it after.
- `pytest_runtest_makereport` hook: automatically captures a screenshot
  whenever a UI test fails, and saves it under /screenshots.
"""

import pytest

from utils.driver_factory import get_driver
from utils.screenshot_helper import capture_screenshot
from utils.logger import get_logger

logger = get_logger(__name__)


def pytest_addoption(parser):
    """Register CLI options for cross-browser and headless execution."""
    parser.addoption(
        "--browser",
        action="store",
        default=None,
        help="Browser to run UI tests against: chrome, firefox, or edge",
    )
    parser.addoption(
        "--headless",
        action="store",
        default=None,
        help="Run browser in headless mode: true or false",
    )
    parser.addoption(
        "--slow-mo",
        action="store",
        type=float,
        default=0.0,
        help="Seconds to pause between UI actions for visible demos (e.g. 0.8)",
    )


@pytest.fixture
def driver(request):
    """Provides a fresh WebDriver instance for each UI test, then tears it down."""
    browser = request.config.getoption("--browser")
    headless_opt = request.config.getoption("--headless")
    headless = None if headless_opt is None else headless_opt.lower() == "true"

    from config import config
    config.SLOW_MO = request.config.getoption("--slow-mo")

    logger.info("---- Starting new browser session ----")
    driver_instance = get_driver(browser=browser, headless=headless)
    yield driver_instance

    try:
        browser_logs = driver_instance.get_log("browser")
        severe_errors = [entry for entry in browser_logs if entry.get("level") == "SEVERE"]
        for err in severe_errors:
            logger.warning(f"Browser console SEVERE error: {err.get('message')}")
    except Exception:
        pass  # Not all browsers (e.g. Firefox) support get_log("browser")

    logger.info("---- Closing browser session ----")
    driver_instance.quit()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """
    Hook that runs after each test phase (setup/call/teardown).
    If the 'call' phase failed and the test used the `driver` fixture,
    a screenshot is captured and attached to the pytest-html report.
    """
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver_instance = item.funcargs.get("driver")
        if driver_instance is not None:
            screenshot_path = capture_screenshot(driver_instance, item.name)
            if screenshot_path:
                logger.error(f"Test failed: {item.name}. Screenshot: {screenshot_path}")
                pytest_html = item.config.pluginmanager.getplugin("html")
                if pytest_html is not None:
                    extras = getattr(report, "extras", [])
                    extras.append(pytest_html.extras.image(screenshot_path))
                    report.extras = extras
