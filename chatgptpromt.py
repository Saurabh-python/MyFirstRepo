from selenium import webdriver
import time
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

chrome_options = Options()
chrome_options.add_argument("--incognito")
driver = webdriver.Chrome(options=chrome_options)
driver.maximize_window()

driver.get("https://chatgpt.com/?model=auto")
driver.implicitly_wait(5)
prompt = driver.find_element(By.ID,"prompt-textarea")
prompt.send_keys("Selenium grid kya hota hai")
prompt.send_keys(Keys.ENTER)
time.sleep(5)


