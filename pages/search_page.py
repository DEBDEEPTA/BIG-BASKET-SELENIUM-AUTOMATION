from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class SearchPage:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver=self.driver,timeout=10)
    SEARCH_BOX_FIELD= (By.XPATH, "//div[@class='sc-jlZhew dpSaJW']//input[@placeholder='Search for Products...']")


    def enter_search_field(self,product_name):
        element = self.wait.until(
            EC.presence_of_element_located(self.SEARCH_BOX_FIELD)
        )
        self.wait.until(EC.visibility_of(element))

        element.clear()
        element.send_keys(product_name)
    
    def click_search(self):

        element = self.wait.until(
            EC.element_to_be_clickable(self.SEARCH_BOX_FIELD)
        )
        element.send_keys(Keys.ENTER)
        
        