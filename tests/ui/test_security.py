"""
Security and session validation tests for the SauceDemo e-commerce site.
"""

import pytest

from config import config
from pages.login_page import LoginPage


@pytest.mark.ui
def test_unauthorized_access_to_inventory_redirects_to_login(driver):
    """Verify unauthenticated users cannot access the inventory page directly."""
    driver.get(f"{config.UI_BASE_URL}inventory.html")
    login_page = LoginPage(driver)

    assert login_page.is_error_displayed()
    assert "You can only access '/inventory.html' when you are logged in." in login_page.get_error_message()


@pytest.mark.ui
def test_unauthorized_access_to_cart_redirects_to_login(driver):
    """Verify unauthenticated users cannot access the cart page directly."""
    driver.get(f"{config.UI_BASE_URL}cart.html")
    login_page = LoginPage(driver)

    assert login_page.is_error_displayed()
    assert "You can only access '/cart.html' when you are logged in." in login_page.get_error_message()


@pytest.mark.ui
def test_xss_payload_in_login_is_safely_rejected(driver):
    """Verify script injection in login inputs is rejected without executing."""
    login_page = LoginPage(driver)
    login_page.open(config.UI_BASE_URL)
    login_page.login("<script>alert('xss')</script>", "password123")

    assert login_page.is_error_displayed()
    assert "inventory" not in driver.current_url
