import time
import pytest
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from appium.options.android import UiAutomator2Options
from selenium.webdriver import ActionChains
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.common.actions.action_builder import ActionBuilder

options = UiAutomator2Options()
options.set_capability("platformName", "Android")
options.set_capability("deviceName", "RZ8R30NS19M")
options.set_capability("automationName", "UiAutomator2")
options.set_capability("app", "/home/saurabh-pandey/Downloads/Mobile Testing/app/app/Android/Android-NativeDemoApp-0.4.0.apk")
options.set_capability("appActivity", "com.wdiodemoapp.MainActivity")
options.set_capability("platformVersion", "12")

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
driver.implicitly_wait(4)


driver.find_element(By.XPATH,"//android.widget.TextView[@text='Swipe']").click()

# try:
#     driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,
#                     'new UiScrollable(new UiSelector().scrollable(true)).setAsHorizontalList().scrollIntoView(new UiSelector().text("COMPATIBLE"))')

# except Exception as e:
#     print("Error occurred while scrolling:", e)
    



