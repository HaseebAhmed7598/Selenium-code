import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import ElementNotVisibleException, NoSuchElementException, TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time





@pytest.fixture
def driver():
    # Setup WebDriver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()

    # Wait setup
    wait = WebDriverWait(driver, 25,
                         ignored_exceptions=[ElementNotVisibleException, NoSuchElementException, TimeoutException])

    yield driver  # Provide the WebDriver instance to the test

    # Teardown
    driver.quit()