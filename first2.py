import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service



driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("http://dev.ziauddinhospital.com/company/frontend/web/index.php?r=user%2Fsecurity%2Flogin")
driver.maximize_window()

driver.find_element(By.XPATH, "//input[@id='login-form-login']").send_keys("ppl")
driver.find_element(By.XPATH,"//input[@id='login-form-password']").send_keys("123456")
driver.find_element(By.XPATH,"//button[normalize-space()='Sign in']").click()
driver.implicitly_wait(30)
driver.find_element(By.XPATH,"//a[@class = 'sidebar-toggle']").click()
driver.implicitly_wait(30)
driver.find_element(By.XPATH,"(//i[@class ='fa fa-book'])[1]").click()
driver.find_element(By.XPATH,"(//i[@class ='fa fa-book'])[2]").click()
driver.find_element(By.XPATH, "(//i[@class ='fa fa-book'])[3]").click()
driver.find_element(By.XPATH,"(//i[@class ='fa fa-book'])[4]").click()
driver.implicitly_wait(10)
driver.find_element(By.XPATH,"(//i[@class ='fa fa-book'])[5]").click()

time.sleep(5)
