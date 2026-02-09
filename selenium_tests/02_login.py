from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# --- SETUP ---
options = webdriver.ChromeOptions()
options.binary_location = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"  # adjust path if needed
driver = webdriver.Chrome(options=options)

try:
    # Open the login page
    driver.get("http://127.0.0.1:8000/login/")
    driver.maximize_window()

    # Fill in login form
    driver.find_element(By.NAME, "username").send_keys("selenium_user1")  
    driver.find_element(By.NAME, "password").send_keys("S3curePass!")  

    # Submit the form
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # Wait 10 seconds so you can take screenshot
    time.sleep(10)

finally:
    driver.quit()
