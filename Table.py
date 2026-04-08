from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

service = Service(r"E:\Development\practice\Pyhton\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://the-internet.herokuapp.com/tables")
time.sleep(2)

# Locate table
table = driver.find_element(By.ID, "table1")

# Get all rows
rows = table.find_elements(By.TAG_NAME, "tr")

# Loop through rows
for i, row in enumerate(rows):
    cols = row.find_elements(By.TAG_NAME, "td")
    
    # Skip header row
    if cols:
        data = [col.text for col in cols]
        print(f"Row {i}: {data}")

driver.quit()