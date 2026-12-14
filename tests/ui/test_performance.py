"""
Page load performance tests using the browser Navigation Timing API.
"""

import pytest

from config import config
from pages.login_page import LoginPage
from utils.performance_helper import measure_page_load

MAX_PAGE_LOAD_MS = 5000


@pytest.mark.ui
def test_login_page_load_performance(driver):
    """Verify the login page loads within the acceptable threshold."""
    login_page = LoginPage(driver)
    login_page.open(config.UI_BASE_URL)

    metrics = measure_page_load(driver)
    assert metrics["page_load_ms"] >= 0
    assert metrics["page_load_ms"] < MAX_PAGE_LOAD_MS, (
        f"Login page load took {metrics['page_load_ms']}ms (limit: {MAX_PAGE_LOAD_MS}ms)"
    )


@pytest.mark.ui
def test_inventory_page_load_performance(driver):
    """Verify the product inventory page loads within the acceptable threshold after login."""
    login_page = LoginPage(driver)
    login_page.open(config.UI_BASE_URL)
    login_page.login(config.VALID_USERNAME, config.VALID_PASSWORD)

    metrics = measure_page_load(driver)
    assert metrics["dom_interactive_ms"] >= 0
    assert metrics["page_load_ms"] < MAX_PAGE_LOAD_MS, (
        f"Inventory page load took {metrics['page_load_ms']}ms (limit: {MAX_PAGE_LOAD_MS}ms)"
    )
