from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    LOGIN_REGISTER_BUTTON,
    LOGIN_EMAIL_FIELD,
    LOGIN_PASSWORD_FIELD,
    LOGIN_BUTTON,
    USERNAME,
    LOGOUT_BUTTON,
)


URL = "https://qa-desk.education-services.ru/"
EMAIL = "mew_mew@yardex.rr"
PASSWORD = "12345"


class TestLogout:

    def test_logout_user(self, driver):
        driver.get(URL)

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LOGIN_REGISTER_BUTTON)
        ).click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LOGIN_EMAIL_FIELD)
        ).send_keys(EMAIL)
        driver.find_element(*LOGIN_PASSWORD_FIELD).send_keys(PASSWORD)
        driver.find_element(*LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LOGOUT_BUTTON)
        ).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LOGIN_REGISTER_BUTTON)
        )

        assert driver.find_element(*LOGIN_REGISTER_BUTTON).text == "Вход и регистрация"
