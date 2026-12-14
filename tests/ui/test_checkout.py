"""
End-to-end checkout test.
Flow: Login -> Select Product -> Add to Cart -> Checkout -> Complete Order.
This is the single most important test in the suite because it validates
a full user journey rather than one isolated feature.
"""

import pytest

from config import config
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.logger import get_logger

logger = get_logger(__name__)


def test_end_to_end_checkout_flow(driver):
    logger.info("Starting end-to-end checkout flow test")

    # Step 1: Login
    login_page = LoginPage(driver).load()
    login_page.login(config.VALID_USERNAME, config.VALID_PASSWORD)

    product_page = ProductPage(driver)
    assert product_page.is_loaded(), "Login failed — inventory page did not load."

    # Step 2: Select product and add to cart
    product_name = product_page.get_all_product_names()[0]
    product_page.add_product_to_cart_by_name(product_name)
    assert product_page.get_cart_count() == 1, "Product was not added to cart."

    # Step 3: Go to cart and proceed to checkout
    product_page.go_to_cart()
    cart_page = CartPage(driver)
    assert product_name in cart_page.get_cart_item_names()
    cart_page.proceed_to_checkout()

    # Step 4: Fill checkout information
    checkout_page = CheckoutPage(driver)
    checkout_page.fill_checkout_information("John", "Doe", "560001")

    # Step 5: Finish order
    checkout_page.finish_order()
    assert checkout_page.is_order_complete(), "Order completion page was not shown."

    confirmation_text = checkout_page.get_confirmation_message()
    assert "Thank you for your order" in confirmation_text, (
        f"Unexpected confirmation message: {confirmation_text}"
    )

    logger.info("End-to-end checkout flow completed successfully")


def test_checkout_blocks_without_required_fields(driver):
    """Negative case: checkout should not proceed if required fields are empty."""
    login_page = LoginPage(driver).load()
    login_page.login(config.VALID_USERNAME, config.VALID_PASSWORD)

    product_page = ProductPage(driver)
    product_name = product_page.get_all_product_names()[0]
    product_page.add_product_to_cart_by_name(product_name)
    product_page.go_to_cart()

    cart_page = CartPage(driver)
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_checkout_information("", "", "")

    assert checkout_page.is_visible(checkout_page.ERROR_MESSAGE), (
        "Expected a validation error when required checkout fields are empty."
    )


@pytest.mark.ui
def test_checkout_price_tax_and_total_calculation(driver):
    """Verify subtotal, 8% tax, and grand total are calculated accurately."""
    login_page = LoginPage(driver)
    login_page.open(config.UI_BASE_URL)
    login_page.login(config.VALID_USERNAME, config.VALID_PASSWORD)

    product_page = ProductPage(driver)
    product_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    product_page.add_product_to_cart_by_name("Sauce Labs Bike Light")
    product_page.go_to_cart()

    cart_page = CartPage(driver)
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_checkout_information("Test", "User", "12345")

    summary = checkout_page.get_price_summary()
    expected_subtotal = 29.99 + 9.99
    expected_tax = round(expected_subtotal * 0.08, 2)
    expected_total = round(expected_subtotal + expected_tax, 2)

    assert summary["subtotal"] == pytest.approx(expected_subtotal, abs=0.01)
    assert summary["tax"] == pytest.approx(expected_tax, abs=0.01)
    assert summary["total"] == pytest.approx(expected_total, abs=0.01)


from utils.data_reader import read_excel_data

CHECKOUT_EXCEL_DATA = read_excel_data("data/checkout_data.xlsx", sheet_name="checkout")


@pytest.mark.ui
@pytest.mark.parametrize("customer", CHECKOUT_EXCEL_DATA)
def test_checkout_with_excel_data(driver, customer):
    """Verify end-to-end checkout using customer data loaded from Excel."""
    login_page = LoginPage(driver)
    login_page.open(config.UI_BASE_URL)
    login_page.login(config.VALID_USERNAME, config.VALID_PASSWORD)

    product_page = ProductPage(driver)
    product_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    product_page.go_to_cart()

    cart_page = CartPage(driver)
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_checkout_information(
        customer["first_name"], customer["last_name"], customer["postal_code"]
    )
    checkout_page.finish_order()

    assert checkout_page.is_order_complete()
