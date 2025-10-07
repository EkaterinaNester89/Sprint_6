import allure
import pytest

from data.parametrize import OrderPageData
from pages.order_page import OrderPage


class TestOrderPage:
    @pytest.fixture(autouse=True)
    def do_preactions(self, driver):
        self.order_page = OrderPage(driver)
        self.order_page.open_home_page()
        self.order_page.click_cookies_button()

    @pytest.mark.parametrize("form_data", OrderPageData.form_order)
    @allure.title("Проверка заказа - через верхнюю кнопку 'Заказать'")
    def test_order_button_up(self, driver, form_data):
        self.order_page.click_order_btn_up()
        self.order_page.check_form_exits()
        self.order_page.set_name(form_data["name"])
        self.order_page.set_surname(form_data["surname"])
        self.order_page.set_address(form_data["address"])
        self.order_page.set_metropolitan_station(form_data["metropolitan_station"])
        self.order_page.set_phone_number(form_data["phone_number"])
        self.order_page.click_next_button()

        self.order_page.set_delivery_date(form_data["delivery_date"])
        self.order_page.set_order_period(form_data["order_period"])
        self.order_page.set_color(form_data["color"])
        self.order_page.set_comment_courier(form_data["comment_courier"])
        self.order_page.click_do_order_button()
        self.order_page.click_confirm_order()
        assert self.order_page.get_element_order_done()

    @allure.title("Проверка открытия формы - нижняя кнопка 'Заказать'")
    def test_order_button_down(self, driver):
        self.order_page.click_order_btn_down()
        assert self.order_page.check_form_exits()
