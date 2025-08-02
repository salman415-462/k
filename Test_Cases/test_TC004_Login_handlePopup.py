from selenium.webdriver.common.by import By
import time

from sympy.stats import given

from Pages import registrationPage


from Base import InitiateDriver
from Library import configReader
import logging

# Basic config
logging.basicConfig(
    level=logging.INFO,  # or DEBUG, WARNING, etc.
    format='%(asctime)s - %(levelname)s - %(message)s',
)



def test_loginHandlePopup():
    logging.info("Launching browser...")
    driver=InitiateDriver.Start()
    logging.info("Successfully launched browser...")
    driver.find_element(By.XPATH, configReader.readElementData("Element","Login1")).click()
    logging.info("Clicking Login button...")
    register=registrationPage.RegistrationPage(driver)
    register.Ulogin("salman")
    logging.info("Entered Username")
    register.Plogin("mszboy1083@gmail.com")
    logging.info("Entered Password")
    driver.find_element(By.XPATH, configReader.readElementData("Element","LoginButton")).click()
    logging.info("Logining in...")
    driver.find_element(By.XPATH, configReader.readElementData("Element","MyAccount")).click()
    logging.info("Clicked My Account on Navbar")
    driver.find_element(By.XPATH, configReader.readElementData("Element","Update")).click()
    logging.info("Clicked on Update from the list")
    time.sleep(5)
    mainwin=""
    win = driver.window_handles
    for handle in win:
        driver.switch_to.window(handle)
        if driver.current_url=="https://www.thetestingworld.com/testings/manage_customer.php":
            driver.find_element(By.XPATH, configReader.readElementData("Element", "Download")).click()
            logging.info("Download Started")
            time.sleep(7)
            logging.info("Download Complete")
            driver.close()
        elif driver.current_url=="https://www.thetestingworld.com/testings/dashboard.php":
            mainwin = handle
            logging.info("Returned on main window")
    driver.switch_to.window(mainwin)
    print(driver.current_url)




