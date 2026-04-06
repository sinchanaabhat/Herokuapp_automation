from herokuapp_automation.pages.login_page import LoginPage

def test_valid_login(driver):
    driver.get("https://the-internet.herokuapp.com/login")

    login = LoginPage(driver)
    login.login("tomsmith", "SuperSecretPassword!")

    assert "You logged into a secure area!" in login.get_message()


def test_invalid_login(driver):
    driver.get("https://the-internet.herokuapp.com/login")

    login = LoginPage(driver)
    login.login("wrong", "wrong")

    assert "Your username is invalid!" in login.get_message()