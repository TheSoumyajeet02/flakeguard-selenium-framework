from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Utilities.logger import get_logger
from Utilities.config_reader import get_config


from Pages.login_page import Login
from conftest import setup


def test_login(setup):
    driver = setup
    logger = get_logger(__name__)
    wait = WebDriverWait(driver, 15)
    wait.until(EC.visibility_of_element_located((By.XPATH,"//h2[text()='Login Page']")))
    logger.info("Login successful")
    wait.until(EC.visibility_of_element_located((By.ID,"username")))
    login_page = Login(driver,logger)
    login_page.login(get_config("username"),get_config("password"))
    wait.until(EC.visibility_of_element_located((By.XPATH,"//h2[contains(text(),'Secure Area')]")))
    assert "secure" in driver.current_url.lower()
    logger.info("Login successfull")