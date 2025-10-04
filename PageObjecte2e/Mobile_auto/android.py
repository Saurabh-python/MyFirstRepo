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
driver.implicitly_wait(10)


driver.find_element(By.XPATH,'//android.widget.TextView[@text="Swipe"]').click()
screen_size = driver.get_window_size()
start_x = screen_size['width'] /2
start_y = screen_size['height'] * 0.8
end_x = screen_size['height'] * 0.2


actions=ActionChains(driver)
pointer = PointerInput("touch","finger")
action_builder = ActionBuilder(driver,mouse=pointer)




action_builder.pointer_action.move_to_location(start_x,start_y)
action_builder.pointer_action.pointer_down()
action_builder.pointer_action.move_to_location(start_x,end_x)
action_builder.pointer_action.pointer_up()

actions.w3c_actions = action_builder
actions.perform()

time.sleep(2)

















driver.quit()




















#00000000-0000-002f-ffff-ffff00000027    form element
#//android.widget.TextView[@text="Forms"]   form element xpath  
#//android.widget.EditText[@content-desc="text-input"]   text input xpath