from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage
from pages.components.header import Header


class InventoryPage(BasePage):
    """Products listing page after successful login."""

    URL_PATH = "/inventory.html"

    # Locators
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, "button.btn_inventory")
    SORT_SELECT = (By.CLASS_NAME, "product_sort_container")

    def header(self):
        return Header(self.driver)

    def is_loaded(self):
        return self.wait_url_contains("inventory.html")

    def products(self):
        items = self.find_all(self.INVENTORY_ITEMS)
        results = []
        for item in items:
            name = item.find_element(*self.ITEM_NAME).text.strip()
            price_text = item.find_element(*self.ITEM_PRICE).text.strip().replace("$", "")
            price = float(price_text)
            results.append((name, price))
        return results

    def add_to_cart_by_name(self, name):
        items = self.find_all(self.INVENTORY_ITEMS)
        for item in items:
            if item.find_element(*self.ITEM_NAME).text.strip() == name:
                item.find_element(*self.ADD_TO_CART_BTN).click()
                return
        raise AssertionError(f"Product not found: {name}")

    def set_sort(self, value):
        select = Select(self.find(self.SORT_SELECT))
        select.select_by_value(value)
        # values: az, za, lohi, hilo
