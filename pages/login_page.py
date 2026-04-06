from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from herokuapp_automation.utils.base_page import BasePage


class LoginPage(BasePage):

    username = (By.ID, "username")
    password = (By.ID, "password")
    login_btn = (By.CSS_SELECTOR, "button[type='submit']")
    message = (By.ID, "flash")

    def login(self, user, pwd):
        self.type(self.username, user)
        self.type(self.password, pwd)
        self.click(self.login_btn)



    def get_message(self):
        element = self.wait.until(
            EC.visibility_of_element_located(self.message)
        )
        return element.text