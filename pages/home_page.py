import allure

from data.common import URLS
from locators.home_page import HomePageLocators
from pages.base_page import BasePage


class HomePage(BasePage):

    @allure.step("Перемещаемся на секцию «Вопросы о важном»")
    def scroll_to_faq_section(self):
        self.scroll(HomePageLocators.FAQ_LAST_QUESTION)

    @allure.step("Нажимаем на вопрос")
    def click_question(self, number):
        method, locator = HomePageLocators.QUESTION
        locator = locator.format(number)
        self.click_to_element((method, locator))

    @allure.step("Получаем ответ на вопрос")
    def get_answer(self, number):
        method, locator = HomePageLocators.ANSWER
        locator = locator.format(number)
        return self.get_text((method, locator))

    @allure.step("Нажимаем по логотипу Самоката")
    def click_scooter_logo(self):
        self.click_to_element(HomePageLocators.LOGO_SCOOTER)

    @allure.step("Нажимаем по логотипу Яндекса")
    def click_yandex_logo(self):
        self.click_to_element(HomePageLocators.LOGO_YANDEX)

    @allure.step("Проверяем, что пользователь на главной странице Самоката")
    def check_redirect_scooter_main_page(self):
        self.check_url(URLS.HOME_PAGE)

    @allure.step("Проверяем, что пользователь на главной странице Яндекс Дзен")
    def check_redirect_yandex_main_page(self):
        self.check_url(URLS.ZEN_HOME_PAGE)
