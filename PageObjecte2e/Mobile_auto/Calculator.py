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
options.set_capability("appActivity", "Calculator")
options.set_capability("appPackage", "com.sec.android.app.popupcalculator")
options.set_capability("platformVersion", "12")

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
# Open the calculator app -System App
time.sleep(2)
driver.press_keycode(8)
driver.press_keycode(8) # press 1

driver.quit()