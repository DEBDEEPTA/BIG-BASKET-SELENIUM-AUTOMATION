import pickle
import time
from config.logger_config import app_logger

class CookieConfig:
    def __init__(self,driver_provider):
        self.driver_provider =driver_provider

    def save_cookie(self):
        driver = self.driver_provider

        # Open BigBasket
        driver.get("https://www.bigbasket.com")

        # Wait for manual login (OTP login)
        print("Login manually within 60 seconds...")
        time.sleep(60)

        # Save cookies
        cookies = driver.get_cookies()

        with open("cookies.pkl", "wb") as file:
            pickle.dump(cookies, file)

        app_logger.success("Cookie saved successfully")

    def load_cookie(self):
        driver = self.driver_provider

        driver.get("https://www.bigbasket.com")

        driver.implicitly_wait(10)

        # Load cookies
        cookies = pickle.load(open("cookies.pkl", "rb"))

        for cookie in cookies:
            driver.add_cookie(cookie)

        # Refresh page so cookies apply
        driver.refresh()

        app_logger.success("Cookie loaded successfully")

        driver.implicitly_wait(10)