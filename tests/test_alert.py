from herokuapp_automation.pages.alerts_page import AlertsPage

def test_alert(driver):
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    alerts=AlertsPage(driver)

    alerts.trigger_alert()
    alerts.accept_alert()

    assert True