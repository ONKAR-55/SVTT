from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Path to ChromeDriver
service = Service("E:/Development/practice/Pyhton/chromedriver-win64/chromedriver.exe")

# Initialize driver
driver = webdriver.Chrome(service=service)

# Open a website
driver.get("https://www.google.com")

# Print title to verify
print("Page Title:", driver.title)

# Close browser
driver.quit()