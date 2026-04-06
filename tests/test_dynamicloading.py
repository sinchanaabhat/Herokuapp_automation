from herokuapp_automation.pages.dynamicloading_page import DynamicloadingPage

def test_dynamicloading(driver):
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")
    dynamic=DynamicloadingPage(driver)
    dynamic.start_loading()


    assert dynamic.getting_text()=="Hello World!"