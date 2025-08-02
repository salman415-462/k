from Library import configReader
from selenium.webdriver.common.by import By


class RegistrationPage:
    def __init__(self, obj):
        global driver
        driver = obj

    def Ulogin(self,username):
        driver.find_element(By.NAME, configReader.readElementData("Element", "LoginUser")).send_keys(username)
    def Plogin(self,password):
        driver.find_element(By.NAME, configReader.readElementData("Element", "LoginPassword")).send_keys(password)