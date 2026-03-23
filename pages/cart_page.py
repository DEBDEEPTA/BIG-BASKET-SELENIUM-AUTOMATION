from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException,ElementClickInterceptedException,TimeoutException
from config.logger_config import app_logger
class Cart:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver,15)

    ADD_TO_CART_LOCATOR = (By.XPATH ,"(//button[normalize-space()='Add'])[1]")
    CLICK_CART = (By.XPATH, "//a[contains(@href,'/basket/?nc=nb')]")
    DELETE_BUTTON = (By.XPATH, "//button[normalize-space()='Delete']")

    def click_add_to_cart(self):

        for attempt in range(3):
            try:
                element = self.wait.until(EC.presence_of_element_located(self.ADD_TO_CART_LOCATOR))
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

                element = self.wait.until(EC.element_to_be_clickable(self.ADD_TO_CART_LOCATOR))
                element.click()

                app_logger.info("Product added to the Cart")
                return

            except (ElementClickInterceptedException, StaleElementReferenceException):
                if attempt == 2:
                    element = self.wait.until(EC.presence_of_element_located(self.ADD_TO_CART_LOCATOR))
                    self.driver.execute_script("arguments[0].click();", element)

                    app_logger.info("Add button clicked using javaScript")
                    return

        raise TimeoutException("Could not find Product")

    def click_cart(self):
        element = self.wait.until(
            EC.element_to_be_clickable(self.CLICK_CART)
        )
        element.click()

    def remove_product_from_cart(self, product_no):
        try:
            self.wait.until(EC.presence_of_all_elements_located(self.DELETE_BUTTON))
            elements = self.driver.find_elements(*self.DELETE_BUTTON)

            if not elements:
                app_logger.info("Cart is empty")
                return

            if product_no >= len(elements):

                app_logger.info(f"Invalid product index. Only {len(elements)} product(s) present.")
                return

            element = elements[product_no]

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});", element
            )

            self.wait.until(lambda d: element.is_displayed() and element.is_enabled())

            try:
                element.click()
            except ElementClickInterceptedException:
                self.driver.execute_script("arguments[0].click();", element)

            app_logger.info("Product removed successfully")

        except TimeoutException:
            app_logger.info("Cart is Empty or Delete button not loaded")

        except StaleElementReferenceException:
            app_logger.info("Page updated while trying to remove product. Retry once.")


