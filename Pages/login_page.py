from selenium.webdriver.common.by import By

class Login:

    def __init__(self,driver,logger):
        self.driver = driver
        self.logger = logger


    username = (By.ID,"username")
    password = (By.ID,"password")
    loginButton = (By.XPATH,"//button[@type='submit']")

    def login(self,userName,passWord):
        self.logger.info("Entering username")
        self.driver.find_element(*self.username).send_keys(userName)

        self.logger.info("Entering password")
        self.driver.find_element(*self.password).send_keys(passWord)

        self.logger.info("Clicking login button")
        self.driver.find_element(*self.loginButton).click()
        self.logger.info("Login button clicked successsfull")