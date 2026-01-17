from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import By
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time

options = UiAutomator2Options()
options.platform_name = "Android"
options.device_name = "Android Device"
options.automation_name = "UiAutomator2"

# 🔴 MUST be the APK file, not folder
options.app = r"C:\Users\Admin\Desktop\Task\Foodlounge\Mobile App\ziauddin-food-ordering-08012026-1155AM.apk"

options.no_reset = True

driver = webdriver.Remote(
    "http://127.0.0.1:4723/wd/hub",
    options=options
)

print("APP LAUNCHED SUCCESSFULLY")

time.sleep(5)

print("Package:", driver.current_package)
print("Activity:", driver.current_activity)
# driver.implicitly_wait(10)
wait = WebDriverWait(driver, 10)
s1 = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//android.widget.Button[@content-desc='NEXT']"))
).click()

s1.

# driver.find_element(By.XPATH,"//android.widget.Button[@index='1']").click()
# driver.find_element(AppiumBy.XPATH,"//android.widget.Button[@content-desc='NEXT']").click()
driver.implicitly_wait(10)
# driver.find_element("xpath", "//android.widget.Button[@content-desc='NEXT']").click()

time.sleep(5)
driver.quit()