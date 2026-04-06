from herokuapp_automation.pages.dropdown_page import DropdownPage

def test_dropdown(driver):
    driver.get("https://the-internet.herokuapp.com/dropdown")

    drop = DropdownPage(driver)

    drop.select_option("Option 2")

    assert drop.get_selected() == "Option 2"