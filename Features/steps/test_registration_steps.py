from selenium.webdriver.common.by import By
from behave import *
import time

from Pages import registrationPage
from Base import InitiateDriver
from Library import configReader
import logging
import environment
import os
print("📌 Behave is running from:", os.getcwd())



@given(u'I launch the browser and navigate to the site')
def step_impl(context):
    logging.info("Launching browser...")
    context.driver = environment.Start()
    logging.info("Successfully launched browser...")


@when(u'I click the login button')
def step_impl(context):
    context.driver.find_element(By.XPATH, configReader.readElementData("Element", "Login1")).click()
    logging.info("Clicking Login button...")


@when(u'I enter username "salman" and password "mszboy1083@gmail.com"')
def step_impl(context):
    logging.info("Clicking Login button...")
    register = registrationPage.RegistrationPage(context.driver)
    register.Ulogin("salman")
    logging.info("Entered Username")
    register.Plogin("mszboy1083@gmail.com")
    logging.info("Entered Password")


@when(u'I submit the login form')
def step_impl(context):
    context.driver.find_element(By.XPATH, configReader.readElementData("Element", "LoginButton")).click()
    logging.info("Logining in...")


@when(u'I navigate to My Account and click update')
def step_impl(context):
    context.driver.find_element(By.XPATH, configReader.readElementData("Element", "MyAccount")).click()
    logging.info("Clicked My Account on Navbar")
    context.driver.find_element(By.XPATH, configReader.readElementData("Element", "Update")).click()
    logging.info("Clicked on Update from the list")


@then(u'I switch to the popup window and download the file')
def step_impl(context):
    mainwin = ""
    win = context.driver.window_handles
    for handle in win:
        context.driver.switch_to.window(handle)
        if context.driver.current_url == "https://www.thetestingworld.com/testings/manage_customer.php":
            context.driver.find_element(By.XPATH, configReader.readElementData("Element", "Download")).click()
            logging.info("Download Started")
            time.sleep(7)
            logging.info("Download Complete")
            context.driver.close()
        elif context.driver.current_url == "https://www.thetestingworld.com/testings/dashboard.php":
            context.mainwin = handle
            logging.info("Returned on main window")



@then(u'I return to the main window')
def step_impl(context):
    context.driver.switch_to.window(context.mainwin)
    print(context.driver.current_url)
