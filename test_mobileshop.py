import json
from typing import Any
import pytest
from selenium import webdriver
import time
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.webdriver import WebDriver
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from PageObjecte2e.Login import LoginPage
from PageObjecte2e.Shop import Shop
from PageObjecte2e.FinalCheckout import FinalCheck
from PageObjecte2e.AddressandValidation import Address


test_data_path = '/home/saurabh-pandey/VS/PageObjecte2e/Test_Data/dataset.json'
with open(test_data_path) as f:
    test_data_obj = json.load(f)
    test_list = test_data_obj['data_key']


@pytest.mark.parametrize('data_value',test_list)



def test_mobshop(browserInstance,data_value):
    driver = browserInstance
   
    login_obj = LoginPage(driver)#driver getting send to Login File, driver coming from conftest.py
    login_obj.Login(data_value["username"],data_value["password"])
    
    shop_obj = Shop(driver)
    shop_obj.product_card(data_value["product"])
    shop_obj.checkout()
    
    final_checkout_obj = FinalCheck(driver)
    final_checkout_obj.CheckoutFinal()
    
    address_validation_obj = Address(driver)
    address_validation_obj.country_name_input(data_value["country"])
    address_validation_obj.validation()

    
    