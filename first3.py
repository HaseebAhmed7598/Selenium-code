import allure
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By




@allure.feature("Login Feature")
@allure.story("Valid Login Scenario")
def test_valid_login():
    with allure.step("Open browser"):
        driver = webdriver.Chrome()
        driver.maximize_window()

    with allure.step("Navigate to login page"):
        driver.get("https://example.com/login")

    with allure.step("Enter username and password"):
        # username = driver.find_element_by_id("username")

        username = driver.find_element(By.ID, "username")

        username.send_keys("your_username")
        # password = driver.find_element_by_id("password")
        password = driver.find_element(By.ID, "password")

        password.send_keys("your_password")

    with allure.step("Click login button"):
        # login_button = driver.find_element_by_id("login_button")

        login_button = driver.find_element(By.ID, "login_button")

        login_button.click()

    with allure.step("Verify login successful"):
        assert "Welcome" in driver.title

    with allure.step("Close browser"):
        driver.quit()