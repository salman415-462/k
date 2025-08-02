
'''
from selenium.webdriver import Chrome
from selenium.webdriver import Firefox
from selenium.webdriver.chrome import webdriver
from selenium.webdriver.firefox import webdriver

from Library import configReader
from Library.configReader import readConfigData

def Start():
    global driver
    if  configReader.readConfigData('Details','Browser')==Chrome:
        driver = Chrome()
    elif configReader.readConfigData('Details','Browser')==Firefox:
        driver =Firefox()
    else:
        driver = Firefox()

    driver.get(configReader.readConfigData('Details','Application_URL'))
    driver.maximize_window()
    return driver


def Close():
    driver.close()'''