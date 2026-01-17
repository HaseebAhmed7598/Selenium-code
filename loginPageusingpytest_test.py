# import selenium
# from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementNotVisibleException
# from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# from webdriver_manager.chrome import ChromeDriverManager
import time
import allure

from conftest import driver

#
#
#
#
#driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
wait = WebDriverWait(driver,25,ignored_exceptions=[ElementNotVisibleException,NoSuchElementException,TimeoutException])
#
# driver.get("http://192.168.110.13/servicedesk/frontend/web/index.php?r=user%2Fsecurity%2Flogin")
# driver.maximize_window()
# time.sleep(2)

@allure.title("Verify login page for servicedesk")
@allure.description("This  is for thr description of the login scenario ")
def test_login(driver):


    driver.get("http://192.168.110.13/servicedesk/frontend/web/index.php?r=user%2Fsecurity%2Flogin")
    driver.maximize_window()
    time.sleep(2)
    driver.implicitly_wait(30)
    wait = WebDriverWait(driver,25,ignored_exceptions=[ElementNotVisibleException,NoSuchElementException,TimeoutException])

    element = wait.until(EC.presence_of_element_located((By.XPATH, "(//span[@class['select2-selection__placeholder']])[6]")))
    element.click()

    # driver.find_element(By.XPATH,"//input[@class='select2-search__field']").click()
    driver.find_element(By.XPATH, "//input[@class='select2-search__field']").send_keys("haseeb.ahmed@ztech.com.pk")
    driver.find_element(By.XPATH, "//input[@class='select2-search__field']").send_keys(Keys.ENTER)
    driver.find_element(By.XPATH, "//input[@type = 'password']").send_keys("123456")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    time.sleep(7)

    # assert "Sign in" in driver.title


def test_logout(driver):
    element = wait.until(
        EC.presence_of_element_located((By.XPATH, "(//a[@class='dropdown-toggle'])[2]")))
    element.click()

    # driver.find_element(By.XPATH, "(//a[@class='dropdown-toggle'])[2]").click()
    driver.find_element(By.XPATH, "//button[@class='btn btn-default btn-flat']").click()