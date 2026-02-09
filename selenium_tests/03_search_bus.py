from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# --- SETUP ---
options = webdriver.ChromeOptions()
options.binary_location = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"  # check path
driver = webdriver.Chrome(options=options)

try:
    # Open login page first
    driver.get("http://127.0.0.1:8000/login/")
    driver.maximize_window()

    # --- LOGIN ---
    driver.find_element(By.NAME, "username").send_keys("ram")   
    driver.find_element(By.NAME, "password").send_keys("1234")  
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(3)

    # --- SEARCH BUS PAGE ---
    driver.get("http://127.0.0.1:8000/bookings/search/")

    # Fill source, destination, and travel date
    driver.find_element(By.NAME, "source").send_keys("Chennai")
    driver.find_element(By.NAME, "destination").send_keys("Sivakasi")
    driver.find_element(By.NAME, "travel_date").send_keys("21-07-2025")  

    # Submit search
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # Wait 10 seconds to take screenshot
    time.sleep(10)

finally:
    driver.quit()
