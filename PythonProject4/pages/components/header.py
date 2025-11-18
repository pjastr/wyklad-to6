"""Header component used by multiple pages."""

from __future__ import annotations

from typing import List

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement

from pages.base_page import BasePage, Locator


class Header(BasePage):
    """Header component present on inventory/cart pages (menu + cart badge).

    Contains actions for opening/closing the burger menu, logging out, and
    navigating to the cart, as well as reading the cart badge count.
    """

    # Locators
    MENU_BUTTON: Locator = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK: Locator = (By.ID, "logout_sidebar_link")
    CLOSE_MENU_BUTTON: Locator = (By.ID, "react-burger-cross-btn")
    CART_BADGE: Locator = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK: Locator = (By.CLASS_NAME, "shopping_cart_link")

    def open_menu(self) -> None:
        """Open the left-side burger menu."""
        self.click(self.MENU_BUTTON)

    def close_menu(self) -> None:
        """Close the left-side burger menu."""
        self.click(self.CLOSE_MENU_BUTTON)

    def logout(self) -> None:
        """Log out via the menu's logout link."""
        self.open_menu()
        self.click(self.LOGOUT_LINK)

    def go_to_cart(self) -> None:
        """Navigate to the shopping cart page using the header link."""
        self.click(self.CART_LINK)

    def cart_count(self) -> int:
        """Return the number displayed on the cart badge (0 if no badge)."""
        # Badge may not exist when 0 items; handle gracefully.
        badges: List[WebElement] = self.find_all(self.CART_BADGE)
        if not badges:
            return 0
        return int(badges[0].text)
