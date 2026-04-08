from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time

service = Service(r"E:\Development\practice\Pyhton\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service)

# 1. Open first website
driver.get("https://www.google.com")
print("Opened Google")
time.sleep(2)

# 2. Open another website
driver.get("https://www.wikipedia.org")
print("Opened Wikipedia")
time.sleep(2)

# 3. Go back
driver.back()
print("Navigated Back")
time.sleep(2)

# 4. Go forward
driver.forward()
print("Navigated Forward")
time.sleep(2)

# 5. Refresh page
driver.refresh()
print("Page Refreshed")
time.sleep(2)

# Close browser
driver.quit()