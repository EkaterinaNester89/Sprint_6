from selenium.webdriver.common.by import By


class HomePageLocators:
    COOKIES_BUTTON = By.ID, "rcc-confirm-button"
    FAQ_LAST_QUESTION = By.XPATH, "(//div[contains(@id,'accordion__heading-')])[last()]"
    QUESTION = By.XPATH, "//div[@id = 'accordion__heading-{}']"
    ANSWER = By.XPATH, '//div[@id="accordion__panel-{}"]/p'
    ORDER_BTN_UP = (
        By.XPATH,
        "//div[contains(@class, 'Header_Nav')]/button[text()='Заказать']",
    )
    ORDER_BTN_DOWN = (
        By.XPATH,
        "//div[contains(@class, 'Home_FinishButton')]/button[text()='Заказать']",
    )
    LOGO_SCOOTER = (By.XPATH, "//a[contains(@class,'Header_LogoScooter')]")
    LOGO_YANDEX = (By.XPATH, "//a[contains(@class,'Header_LogoYandex')]")
