import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
import os





class TestElementalSelenium:

    def test_login_success(self, driver):
        driver.get("https://the-internet.herokuapp.com/login")

        username_field = driver.find_element(By.ID, "username")
        password_field = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

        username_field.send_keys("tomsmith")
        password_field.send_keys("SuperSecretPassword!")
        login_button.click()

        success_message = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".flash.success"))
        )

        assert "You logged into a secure area!" in success_message.text

    def test_login_failure(self, driver):
        driver.get("https://the-internet.herokuapp.com/login")

        username_field = driver.find_element(By.ID, "username")
        password_field = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

        username_field.send_keys("wronguser")
        password_field.send_keys("wrongpassword")
        login_button.click()

        error_message = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".flash.error"))
        )

        assert "Your username is invalid!" in error_message.text

    def test_checkboxes(self, driver):
        driver.get("https://the-internet.herokuapp.com/checkboxes")

        checkboxes = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")

        assert len(checkboxes) == 2

        if not checkboxes[0].is_selected():
            checkboxes[0].click()

        assert checkboxes[0].is_selected()

    def test_dropdown(self, driver):
        driver.get("https://the-internet.herokuapp.com/dropdown")

        from selenium.webdriver.support.select import Select
        dropdown = Select(driver.find_element(By.ID, "dropdown"))

        dropdown.select_by_visible_text("Option 1")

        assert dropdown.first_selected_option.text == "Option 1"

    def test_add_remove_elements(self, driver):
        driver.get("https://the-internet.herokuapp.com/add_remove_elements/")

        add_button = driver.find_element(By.CSS_SELECTOR, "button[onclick='addElement()']")

        add_button.click()
        add_button.click()
        add_button.click()

        delete_buttons = driver.find_elements(By.CLASS_NAME, "added-manually")

        assert len(delete_buttons) == 3

        delete_buttons[0].click()

        remaining_buttons = driver.find_elements(By.CLASS_NAME, "added-manually")
        assert len(remaining_buttons) == 2

    def test_dynamic_loading(self, driver):
        driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")

        start_button = driver.find_element(By.CSS_SELECTOR, "#start button")
        start_button.click()

        result_text = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "finish"))
        )

        assert result_text.text == "Hello World!"

    def test_hovers(self, driver):
        driver.get("https://the-internet.herokuapp.com/hovers")

        from selenium.webdriver.common.action_chains import ActionChains

        figures = driver.find_elements(By.CLASS_NAME, "figure")

        ActionChains(driver).move_to_element(figures[0]).perform()

        caption = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".figure:nth-child(3) .figcaption"))
        )

        assert caption.is_displayed()
        assert "name: user1" in caption.text

    def test_javascript_alerts(self, driver):
        driver.get("https://the-internet.herokuapp.com/javascript_alerts")

        js_alert_button = driver.find_element(By.CSS_SELECTOR, "button[onclick='jsAlert()']")
        js_alert_button.click()

        alert = WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert.accept()

        result = driver.find_element(By.ID, "result")
        assert result.text == "You successfully clicked an alert"



    def test_intentional_failure(self, driver, screenshot_dir):
        driver.get("https://the-internet.herokuapp.com/login")

        username_field = driver.find_element(By.ID, "username")
        password_field = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

        username_field.send_keys("tomsmith")
        password_field.send_keys("SuperSecretPassword!")
        login_button.click()

        success_message = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".flash.success"))
        )

        assert "This will fail intentionally" in success_message.text