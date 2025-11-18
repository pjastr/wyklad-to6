"""Page object for the Sauce Demo login page."""

from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class LoginPage(BasePage):
    """Login page of Sauce Demo.

    Provides helpers to open the login page, submit credentials, and
    retrieve potential error messages.
    """

    URL_PATH: str = "/"

    # Locators
    USERNAME: Locator = (By.ID, "user-name")
    PASSWORD: Locator = (By.ID, "password")
    LOGIN_BTN: Locator = (By.ID, "login-button")
    ERROR_MSG: Locator = (By.CSS_SELECTOR, "h3[data-test='error']")

    def open_login(self, base_url: str) -> None:
        """Open the login page using the given `base_url`."""
        self.open(base_url + self.URL_PATH)

    def login(self, username: str, password: str) -> None:
        """Fill in credentials and click the Login button.

        Args:
            username: Username to enter.
            password: Password to enter.
        """
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)

    def get_error(self) -> str:
        """Return the error message text shown after a failed login."""
        return self.get_text(self.ERROR_MSG)
