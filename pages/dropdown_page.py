from selenium.webdriver.common.by import By
from herokuapp_automation.utils.base_page import BasePage

class DropdownPage(BasePage):

    dropdown = (By.ID, "dropdown")

    def select_option(self, text):
        self.select_by_visible_text(self.dropdown, text)

    def get_selected(self):
        return self.get_selected_option(self.dropdown)