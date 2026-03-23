import time
import pytest
from drivers.driver_factory import DriverFactory
from pages.search_page import SearchPage

@pytest.mark.search
class TestSearch:

    @pytest.mark.parametrize("product_name",["potato","tomato","carrot"])
    def test_search_product(self,product_name):

        driver = DriverFactory.get_driver()
        search_page = SearchPage(driver=driver)
        # ENTER SEARCH INPUT
        search_page.enter_search_field(product_name=product_name)
        # CLICK SEARCH BUTTON
        search_page.click_search()
        # WAIT THE CONSOLE
        time.sleep(5)
        driver.quit()

