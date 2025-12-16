import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
# from selenium.webdriver import Keys
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.parametrize("username, password, result",[
    ("standard_user", "secret_sauce", True),
    ("locked_out_user", "secret_sauce", False),
    ("problem_user", "secret_sauce", True),
    ("performance_glitch_user", "secret_sauce", True),
    ("error_user", "secret_sauce", True),
    ("visual_user", "secret_sauce", True),
])

def test_user(username, password, result):
    URL = "https://www.saucedemo.com/"
    s = Service(r'./chromedriver.exe')
    driver = webdriver.Chrome (service=s)
    driver.maximize_window()
    driver.get(URL)
    time.sleep(3)

    username_input = driver.find_element(By.ID, "user-name")
    username_input.send_keys(username)
    time.sleep(3)

    password_input = driver.find_element(By.ID, "password")
    password_input.send_keys(password)
    time.sleep(3)

    button = driver.find_element(By.ID, "login-button").click()
    time.sleep(3)

    actual_login = "inventory.html" in driver.current_url
    assert actual_login == result

    driver.quit()



