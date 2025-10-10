import allure
import pytest

from data.parametrize import OrderPageData


class TestOrderPage:

    @pytest.mark.parametrize("form_data", OrderPageData.form_order)
    @allure.title("Проверка заказа - через верхнюю кнопку 'Заказать'")
    def test_order_button_up(self, order_page, form_data):
        order_page.click_order_btn_up()
        order_page.fill_form(order_page, form_data)
        assert order_page.get_element_order_done()

    @pytest.mark.parametrize("form_data", OrderPageData.form_order)
    @allure.title("Проверка заказа - через нижнюю кнопку 'Заказать'")
    def test_order_button_down(self, order_page, form_data):
        order_page.click_order_btn_up()
        order_page.fill_form(order_page, form_data)
        assert order_page.get_element_order_done()
