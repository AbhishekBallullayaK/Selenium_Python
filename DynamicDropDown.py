import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

service_obj = Service("C:/Users/HP/OneDrive/Desktop/Learning/Selenium_Python/Drivers/Chrome/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
driver.maximize_window()

driver.find_element(By.ID, "autosuggest").send_keys("Ind")
time.sleep(2)

countries = driver.find_elements(By.CSS_SELECTOR, "li[class='ui-menu-item'] a")
for country in countries:
    if country.text == "India":
        country.click()
        break

print(driver.find_element(By.ID, "autosuggest").get_attribute("value"))
countryValue = driver.find_element(By.ID, "autosuggest").get_attribute("value")
assert countryValue == "India"