import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from data.common import URLS
from locators.home_page import HomePageLocators


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открываем ссылку")
    def open_url(self, url):
        self.driver.get(url)

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Ожидаем отображение элемента")
    def wait_element_visibility_of_element_located(self, locator, seconds=3):
        return WebDriverWait(self.driver, seconds).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Ищем элемент по локатору")
    def find_element(self, locator, seconds=3):
        return self.wait_element_visibility_of_element_located(locator, seconds=seconds)

    @allure.step("Нажимаем на элемент")
    def click_to_element(self, locator, seconds=3):
        element = WebDriverWait(self.driver, seconds).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    @allure.step("Перемещаемся к элементу")
    def scroll(self, locator, seconds=3):
        element = self.find_element(locator, seconds)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Получаем текст элемента")
    def get_text(self, locator, seconds=3):
        element = self.find_element(locator, seconds)
        return element.text

    @allure.step(f"Открываем Главную страницу «Яндекс.Самокат»  {URLS.HOME_PAGE}")
    def open_home_page(self):
        self.open_url(URLS.HOME_PAGE)

    @allure.step("Закрываем баннер cookies")
    def click_cookies_button(self):
        self.click_to_element(HomePageLocators.COOKIES_BUTTON)

    @allure.step("Вводим текст")
    def set_text(self, locator, text, seconds=3):
        element = self.find_element(locator, seconds)
        return element.send_keys(text)

    @allure.step("Проверяем соответствие URL")
    def check_url(self, url, seconds=20):
        WebDriverWait(self.driver, seconds).until(EC.url_contains(url))

    @allure.step("Переклюяем вкладку")
    def tab_switch(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])
