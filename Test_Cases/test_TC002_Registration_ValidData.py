from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from Base import InitiateDriver
from Library import configReader
import time


def test_validateRegistration2():
    driver=InitiateDriver.Start()
    driver.find_element(By.NAME, configReader.readElementData('Element','CPassword')).send_keys("123456789")
    time.sleep(1)
    driver=InitiateDriver.Close()






