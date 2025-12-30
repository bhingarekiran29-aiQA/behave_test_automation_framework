from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class HomePage(BasePage):

    # tuples can be created to store the locators. 
    PRACTISE = (By.XPATH, "//div[contains(@id, 'menu-primary-container')]//li/a[text()='Practice']")

    def naviagate_to_practice_page(self):
        self.driver.find_element(*self.PRACTISE).click()

        # *self.PRACTISE - it will unpack the tuple
