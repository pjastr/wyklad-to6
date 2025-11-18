import pytest
import pytest_html
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
import os


@pytest.fixture(scope="function")
def driver(request):
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)

    def finalizer():
        driver.quit()

    request.addfinalizer(finalizer)
    return driver


@pytest.fixture(scope="session")
def screenshot_dir():
    directory = "screenshots"
    if not os.path.exists(directory):
        os.makedirs(directory)
    return directory


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get('driver')
        screenshot_dir = item.funcargs.get('screenshot_dir')

        if driver and screenshot_dir:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_name = f"{item.name}_{timestamp}.png"
            screenshot_path = os.path.join(screenshot_dir, screenshot_name)
            driver.save_screenshot(screenshot_path)

            if not hasattr(report, 'extras'):
                report.extras = []

            report.extras.append(pytest_html.extras.image(screenshot_path))