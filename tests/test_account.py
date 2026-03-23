import time

import pytest
from drivers.driver_factory import DriverFactory
from pages.account_page import AccountPage

@pytest.mark.account
class TestAccount:

    def test_open_account_settings(self):
        driver = DriverFactory.get_driver()
        account_page = AccountPage(driver=driver)

        account_page.click_got_it()
        account_page.click_profile_icon()
        account_page.click_account()

        account_page.click_edit_account()
        account_page.edit_name(f_name="Debdeepta",l_name="Samui")

        time.sleep(5)
        driver.quit()