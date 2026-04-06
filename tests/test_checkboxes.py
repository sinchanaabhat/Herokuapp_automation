from herokuapp_automation.pages.checkboxes_page import CheckboxPage

def test_checkboxes(driver):
    driver.get("https://the-internet.herokuapp.com/checkboxes")

    cb = CheckboxPage(driver)

    cb.select_checkbox(cb.checkboxes, 0)
    assert cb.is_checkbox_selected(cb.checkboxes, 0)

    cb.unselect_checkbox(cb.checkboxes, 1)
    assert not cb.is_checkbox_selected(cb.checkboxes, 1)