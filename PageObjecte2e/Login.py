from selenium.webdriver.common.by import By

class LoginPage():
    def __init__(self,driver): #driver aaya hai test_mobileshop file,line18 
        self.driver = driver
        self.username = (By.ID,"username")
        self.password = (By.ID,"password")
        self.signin = (By.ID,"signInBtn")
    
    
    def Login(self,username,password):
        self.driver.find_element(*self.username).send_keys(username)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.signin).click()
        
        