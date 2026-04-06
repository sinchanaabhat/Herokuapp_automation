from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait

class BasePage():
    def __init__(self,driver):
        self.driver=driver
        self.wait = WebDriverWait(driver, 10)

    def click(self,locator):
         self.driver.find_element(*locator).click()

    def type(self,locator,value):
        self.driver.find_element(*locator).send_keys(value)

    def get_text(self,locator):
        return self.driver.find_element(*locator).text

    def select_by_visible_text(self, locator, text):
        dropdown = Select(self.driver.find_element(*locator))
        dropdown.select_by_visible_text(text)

    def get_selected_option(self, locator):
        dropdown = Select(self.driver.find_element(*locator))
        return dropdown.first_selected_option.text

    def get_elements(self, locator):
        return self.wait.until(lambda d: d.find_elements(*locator))

    def select_checkbox(self, locator, index):
        elements = self.get_elements(locator)
        if not elements[index].is_selected():
            elements[index].click()

    def is_checkbox_selected(self, locator, index):
        elements = self.get_elements(locator)
        return elements[index].is_selected()

    def unselect_checkbox(self, locator, index):
        elements = self.driver.find_elements(*locator)
        if elements[index].is_selected():
            elements[index].click()

