from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class ConfirmPage:
    def __init__(self, driver):
        self.driver = driver
        self.country_input = (By.ID, "country")
        self.india_option = (By.XPATH, "//a[text()='India']")
        self.checkbox = (By.CSS_SELECTOR, ".checkbox label")
        self.purchase_button = (By.CSS_SELECTOR, ".btn-success")
        self.confirm_message = (By.CSS_SELECTOR, ".alert-success")


    def confirm_order(self, country_name):
        self.driver.find_element(*self.country_input).send_keys(country_name)
        wait = WebDriverWait(self.driver, 10)
        wait.until(expected_conditions.presence_of_element_located(self.india_option))
        self.driver.find_element(*self.india_option).click()
        self.driver.find_element(*self.checkbox).click()
        self.driver.find_element(*self.purchase_button).click()

    def verify_success_message(self):
        success_message = self.driver.find_element(*self.confirm_message).text
        assert "Success" in success_message