from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

service = Service(r"E:\Development\practice\Pyhton\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://www.saucedemo.com/")
time.sleep(2)

# Fill Username
driver.find_element(By.ID, "user-name").send_keys("standard_user")

# Fill Password
driver.find_element(By.ID, "password").send_keys("secret_sauce")

# Submit Form (Click Login Button)
driver.find_element(By.ID, "login-button").click()

time.sleep(3)

# Verify login success
title = driver.find_element(By.CLASS_NAME, "title").text
print("Login Successful - Page Title:", title)

driver.quit()