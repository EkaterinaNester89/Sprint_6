import allure
import pytest

from data.common import URLS
from data.parametrize import HomePageData
from pages.home_page import HomePage
from utlis import url_without_params


class TestHomePage:
    @allure.title("Проверка выпадающего списка «Вопросы о важном»")
    @pytest.mark.parametrize("number, expected_answer", HomePageData.faq_answers)
    def test_faq_question(self, driver, number, expected_answer):
        home_page = HomePage(driver)
        home_page.open_home_page()
        home_page.click_cookies_button()
        home_page.scroll_to_faq_section()
        home_page.click_question(number)
        answer = home_page.get_answer(number)
        assert answer == expected_answer

    @allure.title(
        f"Проверка по клику на лого 'Самокат' открытия страницы {URLS.HOME_PAGE}"
    )
    def test_logo_homepage_url(self, driver):
        home_page = HomePage(driver)
        home_page.open_home_page()
        home_page.click_scooter_logo()
        home_page.check_redirect_scooter_main_page()
        assert URLS.HOME_PAGE == home_page.get_current_url()

    @allure.title(
        f"Проверка по клику на лого 'Яндекс' открытия страницы {URLS.ZEN_HOME_PAGE}"
    )
    def test_logo_yandex_dzen_url(self, driver):
        home_page = HomePage(driver)
        home_page.open_home_page()
        home_page.click_yandex_logo()
        home_page.tab_switch()
        home_page.check_redirect_yandex_main_page()
        assert URLS.ZEN_HOME_PAGE == url_without_params(home_page.get_current_url())
