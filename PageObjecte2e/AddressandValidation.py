from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Address():
    def __init__(self,driver):
        self.driver = driver
        self.country = (By.ID,"country")
        self.selected_country = (By.LINK_TEXT,"India")
        self.checkbox = (By.XPATH,"//div[@class='checkbox checkbox-primary']")
        self.purchase = (By.XPATH,"//input[@class='btn btn-success btn-lg']")
        self.validate = (By.XPATH,"//div[@class='alert alert-success alert-dismissible']")


    def country_name_input(self,input_name):
        self.driver.find_element(*self.country).send_keys(input_name)
        ex_wait=WebDriverWait(self.driver,10)
        ex_wait.until(EC.presence_of_element_located((self.selected_country)))
        self.driver.find_element(*self.selected_country).click()
        self.driver.find_element(*self.checkbox).click()
        self.driver.find_element(*self.purchase).click()
        
        
    def validation(self):
        
        success_text = self.driver.find_element(*self.validate).text
        assert "Success!" in success_text