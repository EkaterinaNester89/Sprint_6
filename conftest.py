import pytest
from selenium import webdriver

from pages.order_page import OrderPage


@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture(name="order_page")
def order_page_preactions(driver):
    page = OrderPage(driver)
    page.open_home_page()
    page.click_cookies_button()
    return page
