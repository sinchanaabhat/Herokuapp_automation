
---
# Herokuapp Automation Framework

## Overview

This project is a Selenium-based test automation framework developed using Python and Pytest, following the Page Object Model (POM) design pattern.

It automates multiple user scenarios from the publicly available test application:
[https://the-internet.herokuapp.com/](https://the-internet.herokuapp.com/)

The framework is designed to be scalable, maintainable, and reusable, aligning with industry-standard automation practices.

---

## Tech Stack

* Language: Python
* Automation Tool: Selenium WebDriver
* Test Framework: Pytest
* Design Pattern: Page Object Model (POM)

---

## Project Structure

```
herokuapp_automation/
│
├── pages/        # Page Object classes (UI interactions)
├── tests/        # Test cases
├── utils/        # Base classes and reusable utilities
├── reports/      # Generated HTML reports
├── pytest.ini    # Pytest configuration
```

---

## Execution

## Setup Instructions

1. Install dependencies:
   pip install -r requirements.txt

2. Run tests:
   python -m pytest

## Notes

* Chrome browser should be installed on your system
* ChromeDriver is managed automatically using webdriver-manager (no manual setup needed)


---

## Reporting

HTML reports are generated after test execution and can be found in the following directory:

```
reports/
```

---

## Test Coverage

The framework currently covers the following scenarios:

* Login functionality (valid and invalid cases)
* Dropdown interactions
* Checkbox selection and validation
* Dynamic loading handling
* JavaScript alerts

---

## Key Features

* Implementation of Page Object Model for better maintainability
* Reusable BasePage class for common actions
* Use of explicit waits for handling dynamic elements
* Clean and modular architecture
* Readable and maintainable test code
* Reliable locator strategies

---

## Design Principles

* Separation of concerns between test logic and UI interactions
* Reusability through abstraction
* Maintainability through modular design
* Adherence to DRY (Don’t Repeat Yourself) principles

---

## Future Enhancements

* Integration with CI/CD tools such as GitHub Actions or Jenkins
* Logging implementation
* Screenshot capture on test failure
* Parallel test execution
* Cross-browser testing

---

## Author

Sinchana

---
