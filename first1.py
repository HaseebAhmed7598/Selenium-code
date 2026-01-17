from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.edge.webdriver import WebDriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementNotVisibleException
from selenium.webdriver.support.ui import WebDriverWait



import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

wait = WebDriverWait(driver,25,ignored_exceptions=[ElementNotVisibleException,NoSuchElementException,TimeoutException])

driver.get("http://ums-qa.dzuh.edu.pk/")
driver.maximize_window()

#login
driver.find_element(By.NAME,"UserName").send_keys("Ayesha")
driver.find_element(By.NAME,"Password").send_keys("Admin@123?")
driver.find_element(By.XPATH,"(//select[@class='form-control select2'])[1]").click()
driver.find_element(By.XPATH,"//button[@id='btnSubmit']").click()
# driver.implicitly_wait(30)

driver.execute_script( "argument [0].clcik();", *args)

#Left Navigation
# element = WebDriverWait(driver,10).until(
#     EC.presence_of_element_located((By.CLASS_NAME, '.navbar-brand'))
# )

# element.click()

#
# try:
#     wait = WebDriverWait(driver, 50)
#     element = wait.until(EC.presence_of_element_located((By.CLASS_NAME,"a.bars")))
#     element.click()
#
# except TimeoutException:
#     print("Timed out waiting for the element to be clickabel")
#
# except NoSuchElementException:
#     print("Elemnet Not found on the page")
#
# try:
#     element = WebDriverWait(driver, 30).until(
#         # EC.element_to_be_clickable((By.XPATH, "//a[@class='bars']")))
#         EC.visibility_of_element_located((By.XPATH, "//a[@class='bars']")))
#
#     # )
#     element.click()
#
# except TimeoutException:
#     print("Timeout: Element not found within the specified time.")



# ele = wait.until(ec.presence_of_element_located((By.XPATH,"//a[@class='bars']")))
# ele.click()

e1 = driver.find_element(By.XPATH,"//a[@class='bars']")
driver.execute_script("arguments[0].click();", e1)


# element = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, '.navbar-brand')))
# element.click()

# driver.find_element(By.XPATH,"//a[@class='bars']").click()
# driver.find_element(By.CSS_SELECTOR,".bars")
driver.implicitly_wait(30)
print("Successfull 1")


driver.find_element(By.XPATH,"(//i[@class='zmdi zmdi-assignment'])[1]").click()
#driver.find_element(By.XPATH,"//span[normalize-space()='Address Types']s").click()
driver.find_element(By.XPATH, "(//span[normalize-space()='Address Types'])[1]").click()
driver.implicitly_wait(10)


time.sleep(10)

driver.close()

