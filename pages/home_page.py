import allure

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
