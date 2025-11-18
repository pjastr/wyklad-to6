from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.components.header import Header


class CartPage(BasePage):
    """Shopping cart page with selected items."""

    URL_PATH = "/cart.html"

    # Locators
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    REMOVE_BTN = (By.CSS_SELECTOR, "button.cart_button")
    CONTINUE_SHOPPING_BTN = (By.ID, "continue-shopping")

    def header(self):
        return Header(self.driver)

    def is_loaded(self):
        return self.wait_url_contains("cart.html")

    def items(self):
        rows = self.find_all(self.CART_ITEMS)
        data = []
        for row in rows:
            name = row.find_element(*self.ITEM_NAME).text.strip()
            price_text = row.find_element(*self.ITEM_PRICE).text.strip().replace("$", "")
            data.append((name, float(price_text)))
        return data

    def remove_by_name(self, name):
        rows = self.find_all(self.CART_ITEMS)
        for row in rows:
            if row.find_element(*self.ITEM_NAME).text.strip() == name:
                row.find_element(*self.REMOVE_BTN).click()
                return
        raise AssertionError(f"Item not found in cart: {name}")

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_BTN)
