from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from Base import InitiateDriver
from Library import configReader
import time
import pytest
import openpyxl
from DataGenerator import DataGen

@pytest.mark.parametrize("username,password",DataGen.dataGenerator())
def test_validateRegistration(username,password):

    driver=InitiateDriver.Start()
    driver.find_element(By.NAME,configReader.readElementData('Element','Name')).send_keys(username)
    driver.find_element(By.NAME, configReader.readElementData('Element','Email')).send_keys(password)
    time.sleep(1)
    driver=InitiateDriver.Close()





