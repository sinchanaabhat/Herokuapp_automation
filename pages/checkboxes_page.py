from selenium.webdriver.common.by import By
from herokuapp_automation.utils.base_page import BasePage

class CheckboxPage(BasePage):

    checkboxes = (By.CSS_SELECTOR, "input[type='checkbox']")