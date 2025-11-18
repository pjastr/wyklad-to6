import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_login_success(driver, base_url):
    login = LoginPage(driver)
    login.open_login(base_url)
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    assert inventory.is_loaded(), "Inventory page should load after successful login"


@pytest.mark.regression
def test_login_invalid_credentials_shows_error(driver, base_url):
    login = LoginPage(driver)
    login.open_login(base_url)
    login.login("invalid", "invalid")

    error = login.get_error()
    assert "Username and password do not match" in error or "Epic sadface" in error
