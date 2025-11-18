from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Login page of Sauce Demo.

    Provides helpers to open the login page, submit credentials, and
    retrieve potential error messages.
    """

    URL_PATH = "/"

    # Locators
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    ERROR_MSG = (By.CSS_SELECTOR, "h3[data-test='error']")

    def open_login(self, base_url):
        """Open the login page using the given `base_url`."""
        self.open(base_url + self.URL_PATH)

    def login(self, username, password):
        """Fill in credentials and click the Login button.

        Args:
            username: Username to enter.
            password: Password to enter.
        """
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)

    def get_error(self):
        """Return the error message text shown after a failed login."""
        return self.get_text(self.ERROR_MSG)
