from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service = Service(r"E:\Development\practice\Pyhton\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service)

# Apply implicit wait (10 seconds)
driver.implicitly_wait(10)

driver.get("https://www.saucedemo.com/")

# Selenium will wait automatically if element not found
driver.find_element(By.ID, "user-name").send_keys("standard_user")

driver.quit()



# Explicit Wait (IMPORTANT)

# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# service = Service(r"E:\Development\practice\Pyhton\chromedriver-win64\chromedriver.exe")
# driver = webdriver.Chrome(service=service)

# driver.get("https://www.saucedemo.com/")

# wait = WebDriverWait(driver, 10)

# # Wait until element is visible
# username = wait.until(EC.visibility_of_element_located((By.ID, "user-name")))
# username.send_keys("standard_user")

# driver.quit()