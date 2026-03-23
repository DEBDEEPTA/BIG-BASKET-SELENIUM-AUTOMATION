from config.logger_config import app_logger
from config.cookies.cookies_config import CookieConfig
class LoginPage:
    def __init__(self,driver):
        self.driver =driver
        app_logger.info(f"{self.__class__.__name__} Driver Initialized")

    def login_using_cookie(self):
        try:
            cookie_cnfg = CookieConfig(driver_provider=self.driver)
            cookie_cnfg.load_cookie()
            app_logger.success("Successfully Logged in Using Cookies")
        except Exception:
            app_logger.error("Failed To Login Using Cookies")
