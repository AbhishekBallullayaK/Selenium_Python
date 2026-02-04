#Using downloaded chrome driver
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service_obj = Service("C:/Users/HP/OneDrive/Desktop/Learning/Selenium_Python/Drivers/Chrome/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.get("https://rahulshettyacademy.com/client/")
driver.maximize_window()

driver.find_element(By.LINK_TEXT, "Forgot password?").click()
driver.find_element(By.XPATH, "//form/div[1]/input").send_keys("ab1234@gmail.com")
driver.find_element(By.CSS_SELECTOR, "form div:nth-child(2) input").send_keys("Pass@1234")
driver.find_element(By.CSS_SELECTOR, "form div:nth-child(3) input").send_keys("Pass@1234")
driver.find_element(By.XPATH, "//button[text()='Save New Password']").click()

time.sleep(2)



