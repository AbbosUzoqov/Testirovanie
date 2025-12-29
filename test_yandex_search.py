from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.get('http://ya.ru')

time.sleep(2)


searchText = driver.find_element(By.ID, value="text")
searchText.send_keys("Студент программирует")
time.sleep(5)

searchText.send_keys(Keys.RETURN)
time.sleep(10)

driver.quit()