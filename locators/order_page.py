from selenium.webdriver.common.by import By


class OrderPageLocators:
    FORM = (
        By.XPATH,
        "//div[text()='Для кого самокат']/parent::*/descendant::div[contains(@class, 'Order_Form')]",
    )
    NAME_FIELD = By.XPATH, "//input[@placeholder='* Имя']"
    SURNAME_FIELD = By.XPATH, "//input[@placeholder='* Фамилия']"
    ADDRESS_FIELD = By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']"
    METROPOLITAN_STATION_FIELD = By.XPATH, "//input[@placeholder='* Станция метро']"
    METROPOLITAN_STATION_SELECTION_FIELD = (
        By.XPATH,
        "//div[@class='select-search__select']//ul/li/button//div[text()='{}']",
    )
    PHONE_NUMBER_FIELD = (
        By.CSS_SELECTOR,
        "input[placeholder='* Телефон: на него позвонит курьер']",
    )
    NEXT_BUTTON = By.XPATH, "//button[text()='Далее']"
    DELIVERY_DATE_FIELD = (
        By.XPATH,
        "//input[@placeholder='* Когда привезти самокат']",
    )
    ORDER_PERIOD_FIELD = (
        By.XPATH,
        "//div[text()='* Срок аренды']",
    )
    ORDER_PERIOD_SELECTION_FIELD = (
        By.XPATH,
        "//div[text()='* Срок аренды']/ancestor::div[@class='Dropdown-root is-open']"
        "/div[@class='Dropdown-menu']/div[@class='Dropdown-option' and text()='{}']",
    )
    COLOR_FIELD = (
        By.XPATH,
        "//div[text()='Цвет самоката']/parent::div[contains(@class,'Order_Checkboxes')]"
        "//label[text()='{}']/input",
    )
    COMMENT_COURIER_FIELD = (
        By.XPATH,
        "//input[@placeholder='Комментарий для курьера']",
    )
    DO_ORDER_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']",
    )
    CONFIRM_ORDER_BUTTON = (
        By.XPATH,
        "//div[text()='Хотите оформить заказ?']/parent::div[contains(@class, 'Order_Modal')]//button[text()='Да']",
    )
    ORDER_DONE_PHRASE = (
        By.XPATH,
        "//div[contains(@class, 'Order_ModalHeader') and contains(text(), 'Заказ оформлен')]",
    )
    LOGO_SCOOTER = (By.XPATH, "//a[contains(@class,'Header_LogoScooter')]")
    LOGO_YANDEX = (By.XPATH, "//a[contains(@class,'Header_LogoYandex')]")
