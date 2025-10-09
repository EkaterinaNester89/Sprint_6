import allure
import pytest

from data.parametrize import OrderPageData


class TestOrderPage:

    def fill_form(self, order_page, form_data):
        order_page.check_form_exits()
        order_page.set_name(form_data["name"])
        order_page.set_surname(form_data["surname"])
        order_page.set_address(form_data["address"])
        order_page.set_metropolitan_station(form_data["metropolitan_station"])
        order_page.set_phone_number(form_data["phone_number"])
        order_page.click_next_button()

        order_page.set_delivery_date(form_data["delivery_date"])
        order_page.set_order_period(form_data["order_period"])
        order_page.set_color(form_data["color"])
        order_page.set_comment_courier(form_data["comment_courier"])
        order_page.click_do_order_button()
        order_page.click_confirm_order()

    @pytest.mark.parametrize("form_data", OrderPageData.form_order)
    @allure.title("Проверка заказа - через верхнюю кнопку 'Заказать'")
    def test_order_button_up(self, order_page, form_data):
        order_page.click_order_btn_up()
        self.fill_form(order_page, form_data)
        assert order_page.get_element_order_done()

    @pytest.mark.parametrize("form_data", OrderPageData.form_order)
    @allure.title("Проверка заказа - через нижнюю кнопку 'Заказать'")
    def test_order_button_down(self, order_page, form_data):
        order_page.click_order_btn_up()
        self.fill_form(order_page, form_data)
        assert order_page.get_element_order_done()
