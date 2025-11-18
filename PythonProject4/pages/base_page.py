"""Core Page Object base class and shared utilities.

This module defines the `BasePage` used by all concrete page objects and
components in the project. It provides explicit wait helpers, simple element
finders, and common interactions with robust waiting.

Type hints follow PEP 484 and aim to improve IDE assistance and readability.
"""

from __future__ import annotations

from typing import Iterable, List, Sequence, Tuple

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# A simple Selenium locator: pair of (strategy, value), e.g. ("id", "foo").
Locator = Tuple[str, str]


class BasePage:
    """Shared base for all Page Objects with common waits and helpers.

    This class wraps Selenium's `WebDriverWait` and provides small, readable
    helpers for locating and interacting with elements in a robust way.

    Attributes:
        driver: Selenium `WebDriver` instance used to drive the browser.
        wait: `WebDriverWait` configured with a default timeout.
    """

    def __init__(self, driver: WebDriver, timeout: int = 10) -> None:
        """Create a new base page helper.

        Args:
            driver: Selenium `WebDriver` instance.
            timeout: Default timeout (in seconds) for explicit waits.
        """
        self.driver: WebDriver = driver
        self.wait: WebDriverWait = WebDriverWait(driver, timeout)

    # Navigation
    def open(self, url: str) -> None:
        """Navigate the browser to the given URL."""
        self.driver.get(url)

    # Waits
    def wait_visible(self, locator: Locator) -> WebElement:
        """Wait until element located by `locator` is visible and return it."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator: Locator) -> WebElement:
        """Wait until element located by `locator` is clickable and return it."""
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_all_visible(self, locator: Locator) -> List[WebElement]:
        """Wait until all elements located by `locator` are visible and return them."""
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def wait_url_contains(self, fragment: str) -> bool:
        """Wait until the current URL contains the given `fragment`."""
        return bool(self.wait.until(EC.url_contains(fragment)))

    # Interactions
    def click(self, locator: Locator) -> None:
        """Click element located by `locator` after it becomes clickable."""
        self.wait_clickable(locator).click()

    def type(self, locator: Locator, text: str, clear: bool = True) -> None:
        """Type text into an element located by `locator`.

        Args:
            locator: Tuple `(By, value)` of the target element.
            text: Text to send to the element.
            clear: If True, clear the input before typing.
        """
        el = self.wait_visible(locator)
        if clear:
            el.clear()
        el.send_keys(text)

    # Finders
    def find(self, locator: Locator) -> WebElement:
        """Find the first element matching `locator` (no explicit wait)."""
        return self.driver.find_element(*locator)

    def find_all(self, locator: Locator) -> List[WebElement]:
        """Find all elements matching `locator` (no explicit wait)."""
        return self.driver.find_elements(*locator)

    # Getters
    def get_text(self, locator: Locator) -> str:
        """Return trimmed text of the element located by `locator`."""
        return self.wait_visible(locator).text.strip()
