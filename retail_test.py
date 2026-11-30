from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By
from getpass import getpass

username = input("Enter username: ")
password = getpass("Enter password: ")

driver = webdriver.Chrome()

driver.get("http://127.0.0.1:5000/login")

driver.find_element(By.NAME, "username").send_keys(username)
driver.find_element(By.NAME, "user_pwd").send_keys(password)
driver.find_element(By.TAG_NAME, "button").click()
sleep(2)

if driver.current_url == "http://127.0.0.1:5000/":
    print("Test 29: PASS - Login successful")
else:
    print("Test 29: FAIL - Login unsuccessful")

driver.quit()

driver = webdriver.Chrome()

driver.get("http://127.0.0.1:5000/login")

driver.find_element(By.NAME, "username").send_keys(username)
driver.find_element(By.NAME, "user_pwd").send_keys("wrongpassword")
driver.find_element(By.TAG_NAME, "button").click()
sleep(2)

if "Invalid username or password." in driver.page_source:
    print("Test-30: PASS - Invalid login rejected")
else:
    print("Test-30: FAIL - Invalid login not rejected")

driver.quit()

driver = webdriver.Chrome()

driver.get("http://127.0.0.1:5000/login")

driver.find_element(By.NAME, "username").send_keys(username)
driver.find_element(By.NAME, "user_pwd").send_keys(password)
driver.find_element(By.TAG_NAME, "button").click()
sleep(2)

driver.find_element(By.LINK_TEXT, "Product Management").click()

if "Retail Product Inventory" in driver.page_source:
    print("Test-31: PASS - Product inventory displayed")
else:
    print("Test-31: FAIL - Product inventory not displayed")

driver.quit()