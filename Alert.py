from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

service = Service(r"E:\Development\practice\Pyhton\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://the-internet.herokuapp.com/javascript_alerts")
time.sleep(2)

# ----------- Simple Alert (OK) -----------
driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()
time.sleep(2)

alert = driver.switch_to.alert
print("Alert Text:", alert.text)
alert.accept()   # Click OK
time.sleep(2)

# ----------- Confirmation Alert (Cancel) -----------
driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()
time.sleep(2)

alert = driver.switch_to.alert
alert.dismiss()  # Click Cancel
time.sleep(2)

# ----------- Prompt Alert (Enter Text) -----------
driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']").click()
time.sleep(2)

alert = driver.switch_to.alert
alert.send_keys("Hello Selenium")
alert.accept()
time.sleep(2)

driver.quit()