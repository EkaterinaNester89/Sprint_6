import allure
import pytest

from data.common import URLS
from data.parametrize import OrderPageData
from pages.order_page import OrderPage
from utlis import url_without_params


class TestOrderPage:

    @pytest.mark.parametrize("form_data", OrderPageData.form_order)
    @allure.title("Проверка заказа ")
    def test_order(self, driver, form_data):
        order_page = OrderPage(driver)
        order_page.open_home_page()
        order_page.click_cookies_button()
        order_page.click_order_btn_up()

        order_page.open_home_page()
        order_page.click_order_btn_down()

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
        assert "Заказ оформлен" in order_page.get_phrase_order_done()

        order_page.open_home_page()

        order_page.click_scooter_logo()
        order_page.check_redirect_scooter_main_page()
        assert URLS.HOME_PAGE == order_page.get_current_url()

        order_page.click_yandex_logo()
        order_page.tab_switch()
        order_page.check_redirect_yandex_main_page()

        assert URLS.ZEN_HOME_PAGE == url_without_params(order_page.get_current_url())
