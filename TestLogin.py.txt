import pytest
import json
from selenium import webdriver
from LoginPage import LoginPage

# 1. The "Fixture" (Setup & Teardown)
# This code runs BEFORE and AFTER the test automatically.
@pytest.fixture
def driver():
    # Setup
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    yield driver  # This passes the driver to the test
    # Teardown
    driver.quit()

# 2. The Test Function
# Must start with "test_"
def test_valid_login(driver):
    # Load Data
    with open('data.json') as f:
        data = json.load(f)

    # Initialize Page Object
    login_page = LoginPage(driver)
    
    # Go to URL
    driver.get("https://www.saucedemo.com/")
    
    # Perform Action
    login_page.do_login(data['user'], data['password'])
    
    # 3. The Assertion
    # If this is True, test PASSES. If False, test FAILS.
    assert "inventory.html" in driver.current_url, "URL did not change to Inventory!"