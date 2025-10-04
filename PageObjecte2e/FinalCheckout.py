from selenium.webdriver.common.by import By

class FinalCheck():
    def __init__(self,driver):
        self.driver = driver
        self.Checkoutbtn = (By.XPATH,"//button[@class='btn btn-success']")
        
    def CheckoutFinal(self):    
        self.driver.find_element(*self.Checkoutbtn).click()

