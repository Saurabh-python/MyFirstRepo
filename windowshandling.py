from selenium import webdriver
import time
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains


chrome_options = Options()
chrome_options.add_argument("--incognito")
driver = webdriver.Chrome(options=chrome_options)
driver.maximize_window()
time.sleep(5)
driver.implicitly_wait(10)
driver.get("https://rahulshettyacademy.com/loginpagePractise/")
driver.find_element(By.LINK_TEXT,"Free Access to InterviewQues/ResumeAssistance/Material").click()

handles= driver.window_handles ##list of indexes of windows opened while automation
driver.switch_to.window(handles[1])
email= driver.find_element(By.XPATH,"//a[text()='mentor@rahulshettyacademy.com']").text
driver.close()


driver.switch_to.window(handles[0])
driver.find_element(By.ID,"username").send_keys(email)
driver.find_element(By.ID,"password").send_keys('learning')
driver.find_element(By.XPATH,"//span[@class='text-white termsText']").click()
driver.find_element(By.XPATH,"//input[@value='Sign In']").click()

ExplicitWait= WebDriverWait(driver,10)
ExplicitWait.until(EC.visibility_of_element_located((By.XPATH,"//div[@class='alert alert-danger col-md-12']")))
Catcherr= driver.find_element(By.XPATH,"//div[@class='alert alert-danger col-md-12']").text
print(Catcherr)

assert Catcherr!='Incorrect username/password.'
time.sleep(3)