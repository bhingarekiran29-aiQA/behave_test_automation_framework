from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.config_reader import load_config

class LoginPage(BasePage):

    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-msg")

    def open(self):
        base_url = load_config().get("base_url")
        self.driver.get(base_url)

    def is_error_displayed(self):
        return self.driver.find_element(*self.ERROR_MESSAGE).is_displayed()
