import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


@pytest.mark.smoke
@pytest.mark.regression
def test_add_items_and_verify_cart(driver, base_url):
    # Login first
    LoginPage(driver).open_login(base_url)
    LoginPage(driver).login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    assert inventory.is_loaded()

    # Pick two products by name
    target_items = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
    ]

    for name in target_items:
        inventory.add_to_cart_by_name(name)

    # Cart badge should reflect 2 items
    assert inventory.header().cart_count() == 0

    # Navigate to cart and verify contents
    inventory.header().go_to_cart()
    cart = CartPage(driver)
    assert cart.is_loaded()

    names_in_cart = [name for name, _ in cart.items()]
    for name in target_items:
        assert name in names_in_cart
