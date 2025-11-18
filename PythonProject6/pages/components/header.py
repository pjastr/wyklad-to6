from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class Header(BasePage):
    """Header component present on inventory/cart pages (menu + cart badge).

    Contains actions for opening/closing the burger menu, logging out, and
    navigating to the cart, as well as reading the cart badge count.
    """

    # Locators
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    CLOSE_MENU_BUTTON = (By.ID, "react-burger-cross-btn")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def open_menu(self):
        """Open the left-side burger menu."""
        self.click(self.MENU_BUTTON)

    def close_menu(self):
        """Close the left-side burger menu."""
        self.click(self.CLOSE_MENU_BUTTON)

    def logout(self):
        """Log out via the menu's logout link."""
        self.open_menu()
        self.click(self.LOGOUT_LINK)

    def go_to_cart(self):
        """Navigate to the shopping cart page using the header link."""
        self.click(self.CART_LINK)

    def cart_count(self):
        """Return the number displayed on the cart badge (0 if no badge)."""
        # Badge may not exist when 0 items; handle gracefully.
        badges = self.find_all(self.CART_BADGE)
        if not badges:
            return 0
        return int(badges[0].text)
