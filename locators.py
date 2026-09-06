from selenium.webdriver.common.by import By


# Главная страница
LOGIN_REGISTER_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
CREATE_AD_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")

# Авторизация
LOGIN_EMAIL_FIELD = (By.NAME, "email")
LOGIN_PASSWORD_FIELD = (By.NAME, "password")
LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']")

# Регистрация
REGISTRATION_EMAIL_FIELD = (By.NAME, "email")
REGISTRATION_PASSWORD_FIELD = (By.NAME, "password")
REGISTRATION_PASSWORD_CONFIRM_FIELD = (By.NAME, "submitPassword")
CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']")
REGISTRATION_ERROR_FIELDS = (
    By.CSS_SELECTOR,
    "div.input_inputError__fLUP9",
)
REGISTRATION_ERROR_MESSAGE = (
    By.XPATH,
    "//span[normalize-space()='Ошибка']",
)

# Ошибки авторизации
LOGIN_ERROR_FIELDS = (
    By.CSS_SELECTOR,
    "div.input_inputError__fLUP9",
)
LOGIN_ERROR_MESSAGE = (
    By.XPATH,
    "//span[contains(@class, 'input_span') and normalize-space()='Логин или пароль неверны']",
)

# Профиль / выход
USERNAME = (By.CSS_SELECTOR, "h3.profileText.name")
LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выйти']")
MY_ADS_TITLE = (
    By.XPATH,
    "//h1[normalize-space()='Мои объявления']"
)

# Создание объявления
AD_NAME_FIELD = (By.XPATH, "//input[@placeholder='Название']")
CATEGORY_DROPDOWN = (
    By.XPATH,
    "//input[@name='category']/following-sibling::button"
)
CATEGORY_OPTION_BOOKS = (
    By.XPATH,
    "//button[normalize-space()='Книги']",
)
CONDITION_NEW = (
    By.XPATH,
    "//label[normalize-space()='Новый']"
)
CITY_DROPDOWN = (
    By.XPATH,
    "//input[@name='city']/following-sibling::button"
)
CITY_OPTION_KAZAN = (
    By.XPATH,
    "//button[normalize-space()='Казань']",
)
DESCRIPTION_FIELD = (
    By.XPATH,
    "//textarea[@name='description']"
)
PRICE_FIELD = (By.NAME, "price")

PROFILE_BUTTON = (
    By.CSS_SELECTOR,
    "button.circleSmall"
)

PUBLISH_BUTTON = (By.XPATH, "//button[text()='Опубликовать']")

CREATED_AD = (
    By.XPATH,
    "//h2[normalize-space()='{ad_name}']"
)
