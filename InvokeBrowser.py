import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

#Using downloaded chrome driver
# service_obj = Service("C:/Users/HP/OneDrive/Desktop/Learning/Selenium_Python/Drivers/Chrome/chromedriver.exe")
# driver = webdriver.Chrome(service=service_obj)

#Using without downloading chrome driver
driver = webdriver.Chrome()
#driver = webdriver.Firefox()
# driver = webdriver.Edge()
driver.get("https://rahulshettyacademy.com/")
driver.maximize_window()
print(driver.current_url)
print(driver.title)



time.sleep(2)


