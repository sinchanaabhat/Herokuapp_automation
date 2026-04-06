from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from herokuapp_automation.utils.base_page import BasePage

class DynamicloadingPage(BasePage):
    start_button=(By.CSS_SELECTOR,"#start button")
    finish_text=(By.CSS_SELECTOR,"#finish h4")

    def start_loading(self):
        self.click(self.start_button)

    def getting_text(self):
        wait = WebDriverWait(self.driver, 10)
        element = wait.until(
            EC.visibility_of_element_located(self.finish_text)
        )
        return element.text


