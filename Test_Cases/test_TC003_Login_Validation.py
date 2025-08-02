from selenium.webdriver import Firefox
from selenium.webdriver.common.by import By
from Base import InitiateDriver
from Library import configReader
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec


def test_login_validation():
    driver = InitiateDriver.Start()
    wait = WebDriverWait(driver, 10)

    # Proper way to pass a tuple (By.XPATH, value)
    login_xpath = configReader.readElementData("Element", "Login")

    wait.until(ec.element_to_be_clickable((By.XPATH, login_xpath))).click()

    # This line might be redundant now unless needed again
    # driver.find_element(By.XPATH, login_xpath).click()
