from selenium.webdriver.common.by import By

from pageobjects.shop import ShopPage


class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.username_input = (By.ID, "username")
        self.password_input = (By.ID, "password")
        self.terms_checkbox = (By.ID, "terms")
        self.signin_button = (By.ID, "signInBtn")

    def login(self):
        self.driver.find_element(*self.username_input).send_keys("rahulshettyacademy")
        self.driver.find_element(*self.password_input).send_keys("Learning@830$3mK2")
        self.driver.find_element(*self.terms_checkbox).click()
        self.driver.find_element(*self.signin_button).click()
        shop_page = ShopPage(self.driver)
        return shop_page
