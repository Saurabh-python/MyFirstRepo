from select import select
from ssl import Options
from selenium import webdriver
import time
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


driver=webdriver.Chrome()
Options.add_argument("--incognito")

driver.get("https://webdriveruniversity.com/Dropdown-Checkboxes-RadioButtons/index.html")
time.sleep(5)
# checkboxes=driver.find_elements(By.XPATH,"//input[@value='option-3']")
checkboxes=driver.find_elements(By.XPATH,"//input[@value='option-1']")

time.sleep(5)

























# driver.get("https://www.saucedemo.com/")
# driver.maximize_window()

# #Use of Xpath for finding elements:
# driver.find_element(By.XPATH,"//input[@id='user-name']").send_keys("standard_user")
# driver.find_element(By.XPATH,"//input[@id='password']").send_keys("secret_sauce")
# driver.find_element(By.XPATH,"//input[@id='login-button']").click()

# #Handling static dropdown in selenium
# dropdown = Select(driver.find_element(By.XPATH,"//select[@class='product_sort_container']"))
# dropdown.select_by_index(1)
# time.sleep(2)
# dropdown.select_by_value('hilo')
# time.sleep(2)





 