import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

# Pytest options

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser: chrome or edge")
    parser.addoption("--headless", action="store_true", help="Run in headless mode")
    parser.addoption(
        "--base-url",
        action="store",
        default=os.environ.get("BASE_URL", "https://www.saucedemo.com"),
        help="Base URL of the app under test",
    )


@pytest.fixture(scope="session")
def base_url(pytestconfig):
    return str(pytestconfig.getoption("--base-url")).rstrip("/")


@pytest.fixture
def driver(pytestconfig):
    browser = str(pytestconfig.getoption("--browser")).lower()
    headless = bool(pytestconfig.getoption("--headless"))

    if browser == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        # Selenium Manager auto-resolves the driver
        driver = webdriver.Chrome(options=options)
    elif browser == "edge":
        options = EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        driver = webdriver.Edge(options=options)
    else:
        raise pytest.UsageError("Unsupported browser: %s" % browser)

    driver.implicitly_wait(0)
    yield driver
    driver.quit()
