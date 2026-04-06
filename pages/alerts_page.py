from selenium.webdriver.common.by import By
from herokuapp_automation.utils.base_page import BasePage

class AlertsPage(BasePage):
    click_button=(By.CSS_SELECTOR,"#content > div > ul > li:nth-child(1) > button")

    def trigger_alert(self):
        self.click(self.click_button)

    def accept_alert(self):
        self.driver.switch_to.alert.accept()