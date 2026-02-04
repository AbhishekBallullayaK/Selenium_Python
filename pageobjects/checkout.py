from selenium.webdriver.common.by import By

from pageobjects.confirm import ConfirmPage


class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.checkout_button = (By.CSS_SELECTOR, ".btn-success")

    def click_checkout(self):
        self.driver.find_element(*self.checkout_button).click()
        return ConfirmPage(self.driver)