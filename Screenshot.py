from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time

service = Service(r"E:\Development\practice\Pyhton\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service)

# Open website
driver.get("https://www.google.com")
time.sleep(2)

# Capture screenshot
driver.save_screenshot("google_page.png")

print("Screenshot saved successfully")

driver.quit()