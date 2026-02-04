import sys
import os



sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pageobjects.login import LoginPage
from pageobjects.shop import ShopPage

def test_purchase(browserInstance):
    driver = browserInstance
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    loginPage = LoginPage(driver)
    shop_page = loginPage.login()
    shop_page.add_products_to_cart("iphone X")
    checkout_page = shop_page.navigate_to_checkout()
    confirm_page = checkout_page.click_checkout()
    confirm_page.confirm_order("india")
    confirm_page.verify_success_message()





