from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.edge.webdriver import WebDriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementNotVisibleException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys


import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

wait = WebDriverWait(driver,25,ignored_exceptions=[ElementNotVisibleException,NoSuchElementException,TimeoutException])

driver.get("http://192.168.110.13/servicedesk/frontend/web/index.php?r=user%2Fsecurity%2Flogin")
driver.maximize_window()
time.sleep(2)

driver.find_element(By.XPATH,"//span[@class='select2-selection__arrow']").click()
time.sleep(2)
#Login page
driver.find_element(By.XPATH,"//input[@class='select2-search__field']").send_keys("haseeb.ahmed@ztech.com.pk")
driver.find_element(By.XPATH,"//input[@class='select2-search__field']").send_keys(Keys.ENTER)
driver.find_element(By.XPATH,"//input[@type = 'password']").send_keys("123456")
driver.find_element(By.XPATH,"//button[@type='submit']").click()
time.sleep(7)

#Logout
driver.find_element(By.XPATH,"(//a[@class='dropdown-toggle'])[2]").click()
driver.find_element(By.XPATH,"//button[@class='btn btn-default btn-flat']").click()
time.sleep(2)
