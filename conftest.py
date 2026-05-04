import pytest
from selenium import webdriver
from Utilities.logger import get_logger
from Utilities.config_reader import get_config
from datetime import datetime

# def pytest_addoption(parser):
#     if hasattr(parser, "_browser_added"):
#         return
#     parser._browser_added = True
#     parser.addoption("--browser", action="store", default="chrome")

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("setup")

        if driver:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_name = f"screenshots/{item.name}_{timestamp}.png"
            driver.save_screenshot(file_name)

@pytest.fixture
def setup():
    logger = get_logger(__name__)

    browser = get_config("browser").lower()

    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "edge":
        driver = webdriver.Edge()
    else:
        raise Exception(f"Browser '{browser}' is not supported")

    logger.info("Browser launched successfully")

    driver.get(get_config("base_url"))
    logger.info("Website navigation successful")

    yield driver
    driver.quit()




