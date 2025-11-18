from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Shared base for all Page Objects with common waits and helpers."""

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # Navigation
    def open(self, url):
        self.driver.get(url)

    # Waits
    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_all_visible(self, locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def wait_url_contains(self, fragment):
        return self.wait.until(EC.url_contains(fragment))

    # Interactions
    def click(self, locator):
        self.wait_clickable(locator).click()

    def type(self, locator, text, clear=True):
        el = self.wait_visible(locator)
        if clear:
            el.clear()
        el.send_keys(text)

    # Finders
    def find(self, locator):
        return self.driver.find_element(*locator)

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    # Getters
    def get_text(self, locator):
        return self.wait_visible(locator).text.strip()
