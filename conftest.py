from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import pytest

def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", 
        action="store", 
        default="chrome", 
        help="Environment to run tests against"
    )

@pytest.fixture(scope='function')
def browserInstance(request):
    browsername = request.config.getoption("browser_name")
    if browsername=='chrome':
        chrome_options = Options()
        chrome_options.add_argument("--incognito")
        driver = webdriver.Chrome(options=chrome_options)
        driver.implicitly_wait(4)
    elif browsername == 'firefox':
        driver= webdriver.Firefox()
        
    driver.get("https://rahulshettyacademy.com/loginpagePractise/") 
    driver.maximize_window()
    yield driver
    driver.close()
    
    