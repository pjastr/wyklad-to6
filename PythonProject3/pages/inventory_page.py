from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage
from pages.components.header import Header


class InventoryPage(BasePage):
    """Products listing page after successful login.

    Provides utilities to check page load, read product list with prices,
    add items to the cart, and set the sort order.
    """

    URL_PATH = "/inventory.html"

    # Locators
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, "button.btn_inventory")
    SORT_SELECT = (By.CLASS_NAME, "product_sort_container")

    def header(self):
        """Return the shared header component for this page."""
        return Header(self.driver)

    def is_loaded(self):
        """Return True when inventory URL is loaded (waits for URL fragment)."""
        return self.wait_url_contains("inventory.html")

    def products(self):
        """Return a list of tuples `(name, price)` for all visible products."""
        items = self.find_all(self.INVENTORY_ITEMS)
        results = []
        for item in items:
            name = item.find_element(*self.ITEM_NAME).text.strip()
            price_text = item.find_element(*self.ITEM_PRICE).text.strip().replace("$", "")
            price = float(price_text)
            results.append((name, price))
        return results

    def add_to_cart_by_name(self, name):
        """Click the Add to Cart button for the product with the given `name`.

        Raises:
            AssertionError: If the product cannot be found on the page.
        """
        items = self.find_all(self.INVENTORY_ITEMS)
        for item in items:
            if item.find_element(*self.ITEM_NAME).text.strip() == name:
                item.find_element(*self.ADD_TO_CART_BTN).click()
                return
        raise AssertionError(f"Product not found: {name}")

    def set_sort(self, value):
        """Set products sort by select `value` (one of: `az`, `za`, `lohi`, `hilo`)."""
        select = Select(self.find(self.SORT_SELECT))
        select.select_by_value(value)
        # values: az, za, lohi, hilo
