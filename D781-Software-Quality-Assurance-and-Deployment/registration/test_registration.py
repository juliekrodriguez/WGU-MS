#opens Chrome, fills out the signup form, clicks Register, and prints proof it ran.

#setting imports for selenium
from selenium import webdriver # lets me open/control chrome, nav webpages, close browser. without it selenium cant launch chrome
from selenium.webdriver.common.by import By # tells selenium hoe to find element on page. without it selenium wouldnt know how to locate fields/buttons
from datetime import date, datetime #Get today’s date -requires the current date in console output
import time #lets u pause the script for a few seconds, Pages have time to load & Selenium doesn’t click before elements exist

STUDENT_ID = "012413290"

#starting up chrome
driver = webdriver.Chrome() #sample use of my webdriver

# Open registration page
driver.get("http://127.0.0.1:8000") # where my server is
time.sleep(2) # sample use of time lib- Pause so pages can load

username = "testuser_" + datetime.now().strftime("%H%M%S")#Every run gets a new username -fix broken django pipe, Django never complains about duplicates now.


driver.find_element(By.ID, "username").send_keys(username)

#driver.find_element(By.ID, "username").send_keys("testuser123")
driver.find_element(By.ID, "email").send_keys("test@example.com")
driver.find_element(By.ID, "password1").send_keys("Password123")
driver.find_element(By.ID, "password2").send_keys("Password123")

input("SIGNUP page is ready. Take screenshot now, then press Enter to continue...")
driver.find_element(By.TAG_NAME, "button").click()


#print
print("Registration script completed")
print("Registered username:", username)
print("WGU Student ID:", STUDENT_ID)
print("Date:", date.today())

input("Press Enter after taking the Chrome screenshot")

driver.quit()