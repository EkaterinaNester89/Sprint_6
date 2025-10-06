import allure
from selenium.webdriver import Keys

from data.common import URLS
from locators.home_page import HomePageLocators
from locators.order_page import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):
    @allure.step('Нажимаем кнопку "Заказать" вверху')
    def click_order_btn_up(self):
        self.click_to_element(HomePageLocators.ORDER_BTN_UP)

    @allure.step('Нажимаем кнопку "Заказать" внизу страницы')
    def click_order_btn_down(self):
        self.click_to_element(HomePageLocators.ORDER_BTN_DOWN)

    @allure.step("Определяем наличие формы")
    def check_form_exits(self):
        self.find_element(OrderPageLocators.FORM)

    @allure.step('Заполняем "Имя"')
    def set_name(self, name):
        self.set_text(OrderPageLocators.NAME_FIELD, name)

    @allure.step('Заполняем "Фамилия"')
    def set_surname(self, surname):
        self.set_text(OrderPageLocators.SURNAME_FIELD, surname)

    @allure.step('Заполняем "Адрес"')
    def set_address(self, address):
        self.set_text(OrderPageLocators.ADDRESS_FIELD, address)

    @allure.step('Заполняем "Телефон"')
    def set_phone_number(self, phone_number):
        self.set_text(OrderPageLocators.PHONE_NUMBER_FIELD, phone_number)

    @allure.step('Заполняем "Станцию метро"')
    def set_metropolitan_station(self, metropolitan_station):
        self.set_text(
            OrderPageLocators.METROPOLITAN_STATION_FIELD, metropolitan_station
        )
        method, locator = OrderPageLocators.METROPOLITAN_STATION_SELECTION_FIELD
        locator = locator.format(metropolitan_station)
        self.click_to_element((method, locator))

    @allure.step('Нажимаем кнопку "Далее" ')
    def click_next_button(self):
        self.click_to_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step('Заполняем "Когда привести самокат"')
    def set_delivery_date(self, delivery_date):
        self.set_text(OrderPageLocators.DELIVERY_DATE_FIELD, delivery_date)
        self.set_text(OrderPageLocators.DELIVERY_DATE_FIELD, Keys.RETURN)

    @allure.step('Заполняем "Срок аренды"')
    def set_order_period(self, order_period):
        self.click_to_element(OrderPageLocators.ORDER_PERIOD_FIELD)
        method, locator = OrderPageLocators.ORDER_PERIOD_SELECTION_FIELD
        locator = locator.format(order_period)
        self.click_to_element((method, locator))

    @allure.step('Заполняем "Цвет"')
    def set_color(self, color):
        method, locator = OrderPageLocators.COLOR_FIELD
        locator = locator.format(color)
        self.click_to_element((method, locator))

    @allure.step('Заполняем "Комментарий для курьера"')
    def set_comment_courier(self, comment_courier):
        self.set_text(OrderPageLocators.COMMENT_COURIER_FIELD, comment_courier)

    @allure.step('Нажимаем кнопку "Заказать"')
    def click_do_order_button(self):
        self.click_to_element(OrderPageLocators.DO_ORDER_BUTTON)

    @allure.step('Нажимаем кнопку "Подтвердить заказ"')
    def click_confirm_order(self):
        self.click_to_element(OrderPageLocators.CONFIRM_ORDER_BUTTON)

    @allure.step('Проверяем наличие надписи "Заказ оформлен"')
    def get_phrase_order_done(self):
        return self.get_text(OrderPageLocators.ORDER_DONE_PHRASE)

    @allure.step("Нажимаем по логотипу Самоката")
    def click_scooter_logo(self):
        self.click_to_element(OrderPageLocators.LOGO_SCOOTER)

    @allure.step("Нажимаем по логотипу Яндекса")
    def click_yandex_logo(self):
        self.click_to_element(OrderPageLocators.LOGO_YANDEX)

    @allure.step("Проверяем, что пользователь на главной странице Самоката")
    def check_redirect_scooter_main_page(self):
        self.check_url(URLS.HOME_PAGE)

    @allure.step("Проверяем, что пользователь на главной странице Яндекс Дзен")
    def check_redirect_yandex_main_page(self):
        self.check_url(URLS.ZEN_HOME_PAGE)
