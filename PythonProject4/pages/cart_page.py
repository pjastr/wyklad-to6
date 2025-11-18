"""Cart page object."""

from __future__ import annotations

from typing import List, Tuple

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement

from pages.base_page import BasePage, Locator
from pages.components.header import Header


class CartPage(BasePage):
    """Shopping cart page with selected items.

    Provides helpers to verify page load, list items, remove a specific
    item by name, and navigate back to the product listing.
    """

    URL_PATH: str = "/cart.html"

    # Locators
    CART_ITEMS: Locator = (By.CLASS_NAME, "cart_item")
    ITEM_NAME: Locator = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICE: Locator = (By.CLASS_NAME, "inventory_item_price")
    REMOVE_BTN: Locator = (By.CSS_SELECTOR, "button.cart_button")
    CONTINUE_SHOPPING_BTN: Locator = (By.ID, "continue-shopping")

    def header(self) -> Header:
        """Return the shared header component for this page."""
        return Header(self.driver)

    def is_loaded(self) -> bool:
        """Return True when cart URL is loaded (waits for URL fragment)."""
        return self.wait_url_contains("cart.html")

    def items(self) -> List[Tuple[str, float]]:
        """Return a list of tuples `(name, price)` for all items in the cart."""
        rows: List[WebElement] = self.find_all(self.CART_ITEMS)
        data: List[Tuple[str, float]] = []
        for row in rows:
            name = row.find_element(*self.ITEM_NAME).text.strip()
            price_text = row.find_element(*self.ITEM_PRICE).text.strip().replace("$", "")
            data.append((name, float(price_text)))
        return data

    def remove_by_name(self, name: str) -> None:
        """Remove an item from the cart by its product `name`.

        Raises:
            AssertionError: If the item cannot be found in the cart.
        """
        rows: List[WebElement] = self.find_all(self.CART_ITEMS)
        for row in rows:
            if row.find_element(*self.ITEM_NAME).text.strip() == name:
                row.find_element(*self.REMOVE_BTN).click()
                return
        raise AssertionError(f"Item not found in cart: {name}")

    def continue_shopping(self) -> None:
        """Click the Continue Shopping button to go back to the inventory page."""
        self.click(self.CONTINUE_SHOPPING_BTN)
