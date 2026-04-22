from selenium import webdriver
from selenium.webdriver.common.by import By
from datetime import date
import time

STUDENT_ID = "012413290"

USERNAME = "testuser_141802"
PASSWORD = "Password123"
driver = webdriver.Chrome()

# Open login page
driver.get("http://127.0.0.1:8000/login/")
time.sleep(2)

# Fill login form (based on your login.html)
driver.find_element(By.ID, "username").send_keys(USERNAME)
driver.find_element(By.ID, "password").send_keys(PASSWORD)
driver.find_element(By.TAG_NAME, "button").click()
time.sleep(2)

# Verify login success (your Django view redirects to /home/ on success)
success = "/home" in driver.current_url

print("Login verification script completed")
print("Login outcome:", "SUCCESS" if success else "FAILURE")
print("WGU Student ID:", STUDENT_ID)
print("Date:", date.today())

input("Press Enter after taking the Chrome screenshot...")
driver.quit()