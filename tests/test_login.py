import time
import pytest
from selenium import webdriver
from drivers.driver_factory import DriverFactory
from config.cookies.cookies_config import CookieConfig
from pages.login_page import LoginPage


@pytest.mark.login
class TestLogin:

    @pytest.mark.save_cookie
    def test_login_save_cookie(self):
        driver = webdriver.Chrome()
        cookie_config = CookieConfig(driver_provider=driver)
        cookie_config.save_cookie()

        driver.quit()


    @pytest.mark.load_cookie
    def test_login_with_load_cookies(self):
        driver = DriverFactory.get_driver()
        login_page = LoginPage(driver=driver)
        login_page.login_using_cookie()

        time.sleep(5)
        driver.quit()

