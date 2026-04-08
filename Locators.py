from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

service = Service(r"E:\Development\practice\Pyhton\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://www.saucedemo.com/")
time.sleep(2)

# 1. Locate using ID
username = driver.find_element(By.ID, "user-name")
username.send_keys("standard_user")

# 2. Locate using NAME
password = driver.find_element(By.NAME, "password")
password.send_keys("secret_sauce")

# 3. Locate using CSS Selector
login_btn = driver.find_element(By.CSS_SELECTOR, "input[type='submit']")
login_btn.click()

time.sleep(3)

# 4. Locate using XPath (after login)
title = driver.find_element(By.XPATH, "//span[@class='title']")
print("Page Title:", title.text)

driver.quit()