from selenium import webdriver
import time
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


chrome_options = Options()
chrome_options.add_argument("--incognito")
driver = webdriver.Chrome(options=chrome_options)
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()
driver.find_element(By.XPATH, "//input[@class='search-keyword']").send_keys("ber")
time.sleep(2)
driver.find_elements(By.XPATH,"//div[@class='products']/div")

time.sleep(2)
#Validate the item name
expectedList=['Cucumber - 1 Kg','Raspberry - 1/4 Kg','Strawberry - 1/4 Kg']
actualList=[]

prodinfo=driver.find_elements(By.XPATH,"//h4[@class='product-name']")
for product in prodinfo:
    actualList.append(product.text)

assert expectedList==actualList
print(expectedList)
print(actualList)
####

buttons=driver.find_elements(By.XPATH,"//button[text()='ADD TO CART']")
for button in buttons:
    button.click()

driver.find_element(By.XPATH,"//img[@alt='Cart']").click()
driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()
driver.find_element(By.XPATH,"//input[@class='promoCode']").send_keys('rahulshettyacademy')
driver.find_element(By.XPATH,"//button[text()='Apply']").click()

ExplicitWait = WebDriverWait(driver,10)
ExplicitWait.until(EC.presence_of_element_located((By.XPATH,"//span[@class='promoInfo']")))

#Code to validate the coupon
total_amount = driver.find_element(By.XPATH,"//span[@class='totAmt']").text
discounted_amount = driver.find_element(By.XPATH,"//span[@class='discountAmt']").text
assert total_amount > discounted_amount
####










time.sleep(3)





