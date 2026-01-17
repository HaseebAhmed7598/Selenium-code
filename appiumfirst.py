import appium
from appium import webdriver

# Set desired capabilities
desired_caps = {
    'platformName': 'Android',
    'deviceName': 'Pixel 4',
    "platformVersion": "11.0",
    'appPackage': 'com.example.ziauddin_food_ordering',
    'appActivity': 'com.example.ziauddin_food_ordering.MainActivity',
    'automationName': 'UiAutomator2',  # Use UiAutomator2 for Android
    'appium:app': 'C:/Users/Admin/Downloads/app-release (2).apk'
    # 'noReset': True  # Do not reset app state between sessions (optional)
}

# Start Appium session
driver = webdriver.Remote('http://localhost:4723/wd/hub', desired_caps)

# Perform actions on the app
# For example, print the current activity
print("Current activity:", driver.current_activity)

# Close the session
driver.quit()