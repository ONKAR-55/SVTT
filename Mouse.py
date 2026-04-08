from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

service = Service(r"E:\Development\practice\Pyhton\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://the-internet.herokuapp.com/context_menu")
time.sleep(2)

actions = ActionChains(driver)

# ----------- Right Click -----------
element = driver.find_element(By.ID, "hot-spot")
actions.context_click(element).perform()
time.sleep(2)

# Handle alert after right click
alert = driver.switch_to.alert
alert.accept()

# ----------- Double Click Example -----------
driver.get("https://demoqa.com/buttons")
time.sleep(2)

double_btn = driver.find_element(By.ID, "doubleClickBtn")
actions.double_click(double_btn).perform()
time.sleep(2)

driver.quit()