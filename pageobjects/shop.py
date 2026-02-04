from selenium.webdriver.common.by import By

from pageobjects.checkout import CheckoutPage


class ShopPage:
    def __init__(self, driver):
        self.driver = driver
        self.products_displayed = (By.CSS_SELECTOR, ".card-body h4 a")
        self.checkout_button = (By.XPATH, "//a[contains(text(), 'Checkout')]")

    def add_products_to_cart(self, product_name):
        products = self.driver.find_elements(*self.products_displayed)
        for product in products:
            if product.text == product_name:
                self.driver.find_element(By.CSS_SELECTOR, ".card-footer button")


    def navigate_to_checkout(self):
        self.driver.find_element(*self.checkout_button).click()
        return CheckoutPage(self.driver)