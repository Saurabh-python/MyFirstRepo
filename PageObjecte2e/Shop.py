from selenium.webdriver.common.by import By

class Shop():
    def __init__(self,driver):
         self.driver = driver
         self.checkout_btn = (By.XPATH,"//a[@class='nav-link btn btn-primary']")
         self.product_list = (By.XPATH,"//div[@class='card h-100']")
        
    
    def product_card(self,product_name):
        
        productList= self.driver.find_elements(*self.product_list)
        for mobile in productList:
            searchedtext= mobile.find_element(By.XPATH,"div/h4/a").text
        if searchedtext == product_name:
            mobile.find_element(By.XPATH,"div/button").click()
    
    
    def checkout(self):
        self.driver.find_element(*self.checkout_btn).click()
         