from selenium.webdriver.common.by import By

class LoginPage:
    # 1. Locators: We define these at the top so if the UI changes, 
    # we only fix them here.
    USERNAME_FIELD = (By.ID, "user-name")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    # 2. Constructor (__init__): 
    # This initializes the driver so this class can control the browser.
    def __init__(self, driver):
        self.driver = driver

    # 3. Page Actions: These are the "verbs" (what you do on the page).
    
    def enter_username(self, username):
        # We find the element using the variable defined above
        self.driver.find_element(*self.USERNAME_FIELD).send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(*self.PASSWORD_FIELD).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    # Pro Tip: You can combine actions into a logical workflow
    def do_login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()