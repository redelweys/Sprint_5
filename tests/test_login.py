from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    LOGIN_REGISTER_BUTTON,
    LOGIN_EMAIL_FIELD,
    LOGIN_PASSWORD_FIELD,
    LOGIN_BUTTON,
    USERNAME,
    LOGIN_ERROR_FIELDS,
    LOGIN_ERROR_MESSAGE,
)


URL = "https://qa-desk.education-services.ru/"
EMAIL = "mew_mew@yardex.rr"
PASSWORD = "12345"


class TestLogin:

    def test_login_success(self, driver):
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
            EC.visibility_of_element_located(USERNAME)
        )

        assert driver.find_element(*USERNAME).text == "User."

    def test_login_empty_fields(self, driver):
        driver.get(URL)

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LOGIN_REGISTER_BUTTON)
        ).click()
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LOGIN_BUTTON)
        ).click()

        error_fields = WebDriverWait(driver, 10).until(
            EC.visibility_of_all_elements_located(LOGIN_ERROR_FIELDS)
        )

        assert len(error_fields) == 2
        assert driver.find_element(*LOGIN_ERROR_MESSAGE).text == "Логин или пароль неверны"
