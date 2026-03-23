from selenium import webdriver
from config.cookies.cookies_config import CookieConfig
from config.logger_config import app_logger
class DriverFactory:
    @staticmethod
    def get_driver():
        driver = webdriver.Chrome()
        cookie_cnfg = CookieConfig(driver_provider=driver)
        cookie_cnfg.load_cookie()
        driver.implicitly_wait(10)
        app_logger.info("chrome driver initialized")
        return driver
