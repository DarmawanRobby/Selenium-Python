from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
import json

class rd():
    def open_browser():

        with open("config.json","r") as file:
            dataSet = json.load(file)
        driver = webdriver.Chrome()

        driver.get(dataSet.get('set',{}).get('app_url'))
        print("----Open Browser----")
        return driver
    
    def input_text(driver, locator, text, timeout=None, label=None ):
        wait = WebDriverWait(driver, timeout)
        element=wait.until(EC.presence_of_element_located((By.XPATH,locator)))
        element.clear()
        driver.find_element(By.XPATH,locator).send_keys(text)
        print("Input ::",label,"Succes")
    
    def click_dropdown_menu(driver, menu, sub_menu, label=None):
        driver.find_element(By.XPATH,"//a[contains(text(),'"+ menu + "')]").click()
        driver.find_element(By.XPATH,"//a[contains(text(),'"+ sub_menu + "')]").click()
        print(label,"Succes")
    
    def click_button(driver, button_name):
        driver.find_element(By.XPATH,"//button[contains(text(),'"+ button_name + "')]")
