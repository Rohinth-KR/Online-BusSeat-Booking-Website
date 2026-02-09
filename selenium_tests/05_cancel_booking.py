# 05_cancel_booking.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

BRAVE_PATH = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
CHROMEDRIVER_PATH = r"D:\chromeext\chromedriver-win64\chromedriver.exe"
BASE_URL = "http://127.0.0.1:8000"

def start_driver():
    options = Options()
    options.binary_location = BRAVE_PATH
    # options.add_argument("--headless=new")
    service = Service(CHROMEDRIVER_PATH)
    return webdriver.Chrome(service=service, options=options)

def test_cancel_booking(username="ram", password="1234"):
    driver = start_driver()
    wait = WebDriverWait(driver, 12)
    try:
        # --- LOGIN ---
        driver.get(BASE_URL + "/login/")
        wait.until(EC.presence_of_element_located((By.NAME, "username")))
        driver.find_element(By.NAME, "username").send_keys(username)
        driver.find_element(By.NAME, "password").send_keys(password)
        driver.find_element(By.CSS_SELECTOR, "form button").click()
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "h2")))

        # --- OPEN BOOKING HISTORY ---
        driver.get(BASE_URL + "/bookings/history/")
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "table")))

        # --- CANCEL BOOKING ---
        cancel_buttons = driver.find_elements(By.XPATH, "//button[contains(., 'Cancel')]")
        if cancel_buttons:
            cancel_buttons[0].click()
            print("Cancel test: PASS (clicked cancel)")

            # Wait extra time to observe updated page
            time.sleep(10)  # <-- increased wait here
        else:
            print("Cancel test: SKIPPED (no cancel button found)")

    except Exception as e:
        print("Cancel test: FAIL", e)
    finally:
        driver.quit()

if __name__ == "__main__":
    test_cancel_booking()
