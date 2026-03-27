# BIG-BASKET-SELENIUM-AUTOMATION

* A Python Selenium automation project for testing core BigBasket user flows such as login with persisted cookies, product search, cart actions, account actions, and order-related navigation.

* The framework is organized using a Page Object Model style structure, with separate folders for page classes, driver setup, cookie handling, configuration, and pytest-based test cases.

---

## Project Structure

```plaintext
BIG-BASKET-SELENIUM-AUTOMATION/
├── config/                                 # Project-level configuration utilities
│   ├── __init__.py
│   ├── logger_config.py                    # Central Loguru logger setup for console + file logs
│   └── cookies/                            # Cookie persistence utilities for login reuse
│       ├── __init__.py
│       ├── cookies.pkl                     # Saved browser cookies for authenticated sessions
│       └── cookies_config.py               # Save/load cookies to bypass repeated manual login
│
├── drivers/                                # WebDriver setup layer
│   ├── __init__.py
│   └── driver_factory.py                   # Creates and returns a configured Chrome WebDriver
│
├── pages/                                  # Page Object Model classes
│   ├── __init__.py
│   ├── account_page.py                     # Account/profile related page actions
│   ├── cart_page.py                        # Cart interactions such as add/remove operations
│   ├── login_page.py                       # Login flow using saved cookies
│   ├── orders_page.py                      # Orders and invoice related page actions
│   └── search_page.py                      # Product search input and submit actions
│
├── tests/                                  # Pytest test suite
│   ├── __init__.py
│   ├── conftest.py                         # Pytest hook for timestamped HTML report generation
│   ├── test_account.py                     # Tests for account/profile actions
│   ├── test_cart.py                        # Tests for add-to-cart and remove-from-cart flows
│   ├── test_login.py                       # Tests for cookie save/load login workflows
│   ├── test_orders.py                      # Tests for orders page and invoice download flow
│   └── test_search.py                      # Tests for product search functionality
│
├── utils/                                  # Utility package placeholder / shared helpers
│   ├── __init__.py
│
├── .gitignore                              # Ignored files and folders
├── cookies.pkl                             # Root-level cookie file used by automation
├── pytest.ini                              # Pytest options and custom markers
└── requirementst.txt                       # Python dependencies
```
## Features
* Selenium WebDriver-based browser automation
* Cookie persistence to avoid repeated OTP login
* Page Object Model based structure
* Pytest-based test execution
* Parameterized cart test scenarios
* Loguru-based logging
* HTML test report generation

## Installation
1. Clone the repository
```commandline
    git clone https://github.com/DEBDEEPTA/BIG-BASKET-SELENIUM-AUTOMATION.git
    cd BIG-BASKET-SELENIUM-AUTOMATION
```
2. Create a Virtual Environment
```commandline
    python -m venv .venv
```
3. Activate Virtual Environment
   * <u>Windows</u>
    ```commandline
        .venv\Scripts\activate
    ```
   * <u>Mac/Linux</u>
   ```commandline
      source .venv/bin/activate 
   ```
## Install dependencies
```commandline
    pip install -r requirements.txt
```
## Running Tests
1. Run All tests
    ```commandline
        pytest
    ```
2. Run Only login tests
    ```commandline
        pytest -m login
    ```
3. Run Only cart tests
    ```commandline
        pytest -m cart
    ```
4. Run Only search tests
    ```commandline
        pytest -m search
    ```
___
*   ```text
      note : Check pytest.ini to know all valid markers for the test cases
    ```
