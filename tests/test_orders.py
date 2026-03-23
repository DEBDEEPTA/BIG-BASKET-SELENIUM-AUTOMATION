import time
import pytest
from drivers.driver_factory import DriverFactory
from pages.orders_page import OrdersPage
@pytest.mark.orders
class TestOrders:

    def test_click_profile(self):
        driver = DriverFactory.get_driver()
        order_page = OrdersPage(driver=driver)
        order_page.click_got_it()
        order_page.click_profile_icon()
        order_page.click_orders()
        order_page.get_order_details("11 Mar")

        order_page.click_view_order_details(order_id="1930356460")
        order_page.click_download_invoice()
        time.sleep(5)
        input()
        driver.quit()
