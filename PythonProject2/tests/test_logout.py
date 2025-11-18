import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.components.header import Header


@pytest.mark.regression
def test_logout_returns_to_login(driver, base_url):
    # Login
    login = LoginPage(driver)
    login.open_login(base_url)
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    assert inventory.is_loaded()

    # Logout via header menu
    header = inventory.header()
    header.logout()

    # After logout, login form should be visible again (by URL or username field)
    assert driver.current_url.startswith(base_url + "/"), "Should be back on login URL"
