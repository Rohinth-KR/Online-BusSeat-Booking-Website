# 01_register.py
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
    # Uncomment next line to run headless (no browser window)
    # options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    service = Service(CHROMEDRIVER_PATH)
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    return driver

def test_register():
    driver = start_driver()
    wait = WebDriverWait(driver, 10)
    try:
        driver.get(BASE_URL + "/register/")
        # Wait fields
        wait.until(EC.presence_of_element_located((By.NAME, "username")))
        # Fill form (use unique username each run if DB persists)
        driver.find_element(By.NAME, "username").send_keys("selenium_user1")
        driver.find_element(By.NAME, "email").send_keys("selenium_user1@example.com")
        driver.find_element(By.NAME, "password").send_keys("S3curePass!")
        # click submit (first button in form)
        driver.find_element(By.CSS_SELECTOR, "form button").click()
        # wait for either login or dashboard presence
        time.sleep(10)
        # Check if redirected to login or dashboard by testing for common elements
        page = driver.page_source
        assert ("Login" in page) or ("Welcome" in page) or ("Dashboard" in page), "Register: expected login/dashboard"
        print("Register test: PASS")
    except Exception as e:
        print("Register test: FAIL", e)
    finally:
        driver.quit()

if __name__ == "__main__":
    test_register()
