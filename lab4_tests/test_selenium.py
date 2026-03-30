from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_selenium_login():
    driver = webdriver.Chrome()

    driver.get("http://localhost:3000")

    time.sleep(2)

    inputs = driver.find_elements(By.TAG_NAME, "input")
    inputs[0].send_keys("testuser")
    inputs[1].send_keys("123")

    driver.find_element(By.TAG_NAME, "button").click()

    time.sleep(3)

    assert "tasks" in driver.current_url

    driver.quit()