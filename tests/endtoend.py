from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Edge()
driver.get("https://rahulshettyacademy.com/angularpractice/shop")
driver.maximize_window()
wait = WebDriverWait(driver, 10)

product_list = ["iphone X", "Samsung Note 8"]
product_titles = driver.find_elements(By.XPATH, "//h4[@class='card-title']/a")
i = 1
for product_title in product_titles:
    # print(product_title.text)
    if product_title.text in product_list:
        print("Adding product to cart: " + product_title.text)
        driver.find_element(By.XPATH, "(//div[@class='card-footer'])["+str(i)+"]/button").click()
    i = i + 1

driver.find_element(By.XPATH, "//a[contains(text(), 'Checkout')]").click()

products_in_cart = driver.find_elements(By.CSS_SELECTOR, ".media-body h4 a")
for product in products_in_cart:
    print(product.text, " is in the cart")
    assert product.text in product_list

driver.find_element(By.CSS_SELECTOR,".btn-success").click()
driver.find_element(By.ID,"country").send_keys("ind")
wait.until(expected_conditions.presence_of_element_located((By.XPATH,"//a[text()='India']")))
driver.find_element(By.XPATH,"//a[text()='India']").click()
driver.find_element(By.CSS_SELECTOR,".checkbox label").click()
driver.find_element(By.CSS_SELECTOR,".btn-success").click()

success_message = driver.find_element(By.CSS_SELECTOR,".alert-success").text
assert "Success" in success_message

