from selenium.common import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from config.logger_config import app_logger

class OrdersPage:

    CLICK_PROFILE_ICON = (By.XPATH,"//header//button[@aria-haspopup='menu' and starts-with(@id,'headlessui-menu-button')]")
    CLOSE_PRICE_AS_PER_ADDRESS_POP_UP = (By.XPATH, "//button[contains(text(), 'Got it')]")
    ORDER = (By.XPATH, "//a[contains(@href, 'active-orders')]")
    DOWNLOAD_INVOICE_BUTTON = (By.XPATH, "//button[text()='Download invoices']")


    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver=self.driver,timeout=10)


    def click_got_it(self):
        self.wait.until(
            EC.presence_of_element_located(self.CLOSE_PRICE_AS_PER_ADDRESS_POP_UP)
        )
        element = self.wait.until(
            EC.element_to_be_clickable(self.CLOSE_PRICE_AS_PER_ADDRESS_POP_UP)
        )
        element.click()
        app_logger.info(f"Address pop up closed")

    def click_profile_icon(self):
        elements = self.wait.until(
            EC.presence_of_all_elements_located(self.CLICK_PROFILE_ICON)
        )

        target = None
        for index, element in enumerate(elements):
            if element.is_displayed() and element.is_enabled():
                target = elements[index+1]
                break

        if target is None:
            raise TimeoutException("No visible clickable profile icon found.")

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", target
        )

        try:
            target.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", target)

    def click_orders(self):
       element =  self.wait.until(EC.element_to_be_clickable(self.ORDER))
       self.driver.execute_script(
           "arguments[0].scrollIntoView({block:'center'});", element
       )
       try:
        element.click()
       except ElementClickInterceptedException:
           self.driver.execute_script("arguments[0].click();", element)


    def get_order_details(self,ord_date:str):

        order_detail_date_section = (By.XPATH, f"//span[contains(normalize-space(.), '{ord_date}')]/parent::div")
        element = self.wait.until(EC.visibility_of_element_located(order_detail_date_section))

        try:
            element.click()
            app_logger.success(f"Order details fetched|{ord_date}")
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)
            app_logger.success(f"Order details fetched|{ord_date}")

        except TimeoutException:
            app_logger.error(f"Invalid order date|{ord_date}")


    def click_view_order_details(self,order_id):
        order_details_page = (By.XPATH, f"//a[text()='{order_id}']")
        try:
            element = self.wait.until(
                EC.element_to_be_clickable(order_details_page)
            )
            element.click()
            app_logger.info(f"Detail view of order fetched|{order_id}")

        except TimeoutException:
            app_logger.error(f"{order_id} is not available on the specified date")

    def click_download_invoice(self):
        element = self.wait.until(
            EC.element_to_be_clickable(self.DOWNLOAD_INVOICE_BUTTON)
        )
        element.click()
        app_logger.info("Invoice Fetched")


