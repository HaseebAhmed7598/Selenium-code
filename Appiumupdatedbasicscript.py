# import time
#
# import selenium
# import appium
# from selenium import webdriver
# from appium import webdriver
# from appium.options.android import UiAutomator2Options
# from appium.webdriver.common.appiumby import By
# #
# desired_caps = {
#     "platformName": "Android",
#     "appium:platformVersion": "11.0",
#     "appium:deviceName": "Pixel 4",
#     "appium:appPackage": "com.example.ziauddin_food_ordering",
#     "appium:appActivity": "com.example.ziauddin_food_ordering.MainActivity",
#     "appium:automationName": "UiAutomator2",
#     "app": "C:\\Users\\Admin\\Desktop\\Task\\Foodlounge\\Mobile App\\ziauddin-food-ordering-08012026-1155AM.apk",
#     # 'noReset': True # Do not reset app state between sessions (optional)
# }
#
#
# # Start Appium session
# driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', desired_caps)
#
#
# time.sleep(5)
# print("Current Activity:", driver.current_activity)
#
# driver.quit()


from appium import webdriver
from appium.options.android import UiAutomator2Options

options = UiAutomator2Options()
options.platform_name = "Android"
options.device_name = "Android Device"

driver = webdriver.Remote(
    "http://127.0.0.1:4723/wd/hub",
    options=options
)

print("CONNECTED SUCCESSFULLY")
driver.quit()