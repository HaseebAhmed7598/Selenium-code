from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.edge.webdriver import WebDriver
from selenium.webdriver.common.by import By


from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import time

# Create a ChromeOptions instance
# chrome_options = webdriver.ChromeOptions()

# You can add additional options if needed, e.g., headless mode
# chrome_options.add_argument('--headless')

# Use ChromeDriverManager to automatically download and install the ChromeDriver executable
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver1: WebDriver = webdriver.Edge(service=Service(EdgeChromiumDriverManager().install()))

# Create a WebDriver instance with the specified options
# driver = webdriver.Chrome(executable_path=chromedriver_path, options=chrome_options)


    # Navigate to a website
driver1.get('http://newtest.zh.com:8000/OA_HTML/AppsLocalLogin.jsp?requestUrl=http%3A%2F%2Fnewtest.zh.com%3A8000%2FOA_HTML%2FOA.jsp%3Fpage%3D%2Foracle%2Fapps%2Ffnd%2Fframework%2Fnavigate%2Fwebui%2FNewHomePG%26homePage%3DY%26OAPB%3DFWK_HOMEPAGE_BRAND%26transactionid%3D1211953074%26oapc%3D2%26oas%3DRrVrPzLRfrg0iUwOPJk8yA..&cancelUrl=http%3A%2F%2Fnewtest.zh.com%3A8000%2FOA_HTML%2FAppsLogin&langCode=US#dummyAnchor1')
driver1.find_element(By.XPATH,"(//input)[1]").send_keys("IT-Haseeb")
driver1.find_element(By.XPATH,"(//input)[2]").send_keys("12345")
driver1.find_element(By.XPATH, "(//button)[1]").click()
time.sleep(5)

    # driver.get('https://www.google.com/')
time.sleep(5)

    # Perform actions, locate elements, etc.

# finally:
    # Close the browser window
    # driver1.quit()