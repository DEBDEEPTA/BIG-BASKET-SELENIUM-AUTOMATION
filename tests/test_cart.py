import time
from itertools import product

import pytest
from drivers.driver_factory import DriverFactory
from pages.cart_page import Cart
from pages.search_page import SearchPage

@pytest.mark.cart
class TestAddToCart:

  @pytest.mark.parametrize("item_name", ["potato", "tomato", "carrot"])
  @pytest.mark.add_to_cart
  def test_add_to_cart(self,item_name):
      driver = DriverFactory.get_driver()
      cart = Cart(driver=driver)

      search_page = SearchPage(driver=driver)
      # SEARCH FOR THE PRODUCT
      search_page.enter_search_field(item_name)
      search_page.click_search()

      # ADD THE PRODUCT TO CART
      cart.click_add_to_cart()
      time.sleep(5)

  @pytest.mark.parametrize("item_no",[2,1,0])
  @pytest.mark.remove_item
  def test_delete_item_form_cart(self,item_no):
      driver = DriverFactory.get_driver()
      cart = Cart(driver=driver)
      # CLICK CART BUTTON
      cart.click_cart()
      # CLICK DELETE FOR A SPECIFIC PRODUCT
      cart.remove_product_from_cart(item_no)
      time.sleep(5)
      driver.quit()
