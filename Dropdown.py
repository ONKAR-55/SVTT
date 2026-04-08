from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

service = Service(r"E:\Development\practice\Pyhton\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service)

# ------------------ DROPDOWN ------------------
driver.get("https://the-internet.herokuapp.com/dropdown")
time.sleep(2)

dropdown = Select(driver.find_element(By.ID, "dropdown"))

# Select by visible text
dropdown.select_by_visible_text("Option 1")
time.sleep(2)

# Select by value
dropdown.select_by_value("2")
time.sleep(2)

# ------------------ CHECKBOX ------------------
driver.get("https://the-internet.herokuapp.com/checkboxes")
time.sleep(2)

checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox']")

# Click first checkbox
checkboxes[0].click()
time.sleep(1)

# Click second checkbox
checkboxes[1].click()
time.sleep(2)

driver.quit()