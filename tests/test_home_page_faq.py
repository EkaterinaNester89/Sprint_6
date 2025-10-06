import allure
import pytest

from data.parametrize import HomePageData
from pages.home_page import HomePage


class TestHomePageFAQ:
    @allure.title("Проверка выпадающего списка «Вопросы о важном»")
    @pytest.mark.parametrize("number, expected_answer", HomePageData.faq_answers)
    def test_question(self, driver, number, expected_answer):
        home_page = HomePage(driver)
        home_page.open_home_page()
        home_page.click_cookies_button()
        home_page.scroll_to_faq_section()
        home_page.click_question(number)
        answer = home_page.get_answer(number)
        assert answer == expected_answer
