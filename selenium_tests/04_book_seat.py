from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# --- SETUP ---
options = webdriver.ChromeOptions()
options.binary_location = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"  # check Brave path
driver = webdriver.Chrome(options=options)

try:
    # --- LOGIN ---
    driver.get("http://127.0.0.1:8000/login/")
    driver.maximize_window()

    driver.find_element(By.NAME, "username").send_keys("ram")      # change if needed
    driver.find_element(By.NAME, "password").send_keys("1234")     # change if needed
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(2)

    # --- SEARCH BUS ---
    driver.get("http://127.0.0.1:8000/bookings/search/")
    driver.find_element(By.NAME, "source").send_keys("Chennai")
    driver.find_element(By.NAME, "destination").send_keys("Sivakasi")
    driver.find_element(By.NAME, "travel_date").send_keys("21-07-2025")  # must be YYYY-MM-DD
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(10)  # wait so you can see search results

    # --- SELECT BUS ---
    driver.find_element(By.LINK_TEXT, "Book Now").click()
    time.sleep(2)

    # --- SELECT SEAT ---
    # Clicks the first available (not disabled) seat button
    seat_button = driver.find_element(By.CSS_SELECTOR, "form button:not([disabled])")
    seat_button.click()

    # --- Wait for confirmation page ---
    time.sleep(10)  # leave time to capture screenshot

finally:
    driver.quit()
