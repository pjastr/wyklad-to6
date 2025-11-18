import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.mark.regression
def test_sorting_changes_product_order(driver, base_url):
    # Login
    lp = LoginPage(driver)
    lp.open_login(base_url)
    lp.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    assert inventory.is_loaded()

    # Capture default order (usually 'az')
    default_products = inventory.products()

    # Sort high to low price and assert order differs
    inventory.set_sort("hilo")
    hilo_products = inventory.products()
    assert hilo_products != default_products, "Sorting should change product order"

    # Ensure prices are descending
    prices = [price for _, price in hilo_products]
    assert prices == sorted(prices, reverse=True)
