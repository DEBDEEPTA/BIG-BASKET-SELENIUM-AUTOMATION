from selenium.common import TimeoutException, ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
class AccountPage:
    def __init__(self,driver):
        self.driver =driver
        self.wait = WebDriverWait(self.driver,10)

    CLICK_PROFILE_ICON = (By.XPATH, "//header//button[@aria-haspopup='menu' and starts-with(@id,'headlessui-menu-button')]")
    CLOSE_PRICE_AS_PER_ADDRESS_POP_UP = (By.XPATH, "//button[contains(text(), 'Got it')]")
    ACCOUNT = (By.XPATH, "//a[contains(@href, '/member/myAccount')]")
    EDIT_ACCOUNT_DETAILS = (By.XPATH, "//a[contains(@href, '/member/myAccount/profile/edit/')]")
    EDIT_ACCOUNT_DETAILS_FIELDS = (By.XPATH, "//*[name()='rect' and @fill='#606060']")

    FIRST_NAME = (By.XPATH, "//input[@name='first_name']")
    LAST_NAME = (By.XPATH, "//input[@name='last_name']")
    UPDATE_BUTTON = (By.XPATH, "//button[text()='Update']")


    def click_got_it(self):
        self.wait.until(
            EC.presence_of_element_located(self.CLOSE_PRICE_AS_PER_ADDRESS_POP_UP)
        )
        element = self.wait.until(
            EC.element_to_be_clickable(self.CLOSE_PRICE_AS_PER_ADDRESS_POP_UP)
        )
        element.click()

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


    def click_account(self):
        element = self.wait.until(EC.element_to_be_clickable(self.ACCOUNT))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", element
        )
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)

    def click_edit_account(self):
        element = self.wait.until(
            EC.element_to_be_clickable(self.EDIT_ACCOUNT_DETAILS)
        )
        element.click()


    def edit_name(self,f_name:str,l_name:str):
        elements = self.wait.until(
            EC.visibility_of_all_elements_located(self.EDIT_ACCOUNT_DETAILS_FIELDS)
        )
        name_element = elements[0]
        name_element.click()

        first_name_element = self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME)
        )
        last_name_element = self.wait.until(
            EC.visibility_of_element_located(self.LAST_NAME)
        )

        first_name_element.clear()
        first_name_element.send_keys(f_name)
        last_name_element.clear()
        last_name_element.send_keys(l_name)

        update_element = self.wait.until(
            EC.element_to_be_clickable(self.UPDATE_BUTTON)
        )
        update_element.click()












