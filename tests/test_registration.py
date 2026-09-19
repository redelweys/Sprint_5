import random

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import URL, PASSWORD

from locators import (
    LOGIN_REGISTER_BUTTON,
    NO_ACCOUNT_BUTTON,
    REGISTRATION_EMAIL_FIELD,
    REGISTRATION_PASSWORD_FIELD,
    REGISTRATION_PASSWORD_CONFIRM_FIELD,
    CREATE_ACCOUNT_BUTTON,
    USERNAME,
    REGISTRATION_ERROR_FIELDS,
    REGISTRATION_ERROR_MESSAGE,
)

class TestRegistration:

    def test_registration_success(self, driver):
        email = f"test_{random.randint(10000, 99999)}@example.com"

        driver.get(URL)

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LOGIN_REGISTER_BUTTON)
        ).click()
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(NO_ACCOUNT_BUTTON)
        ).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(REGISTRATION_EMAIL_FIELD)
        ).send_keys(email)
        driver.find_element(*REGISTRATION_PASSWORD_FIELD).send_keys(PASSWORD)
        driver.find_element(*REGISTRATION_PASSWORD_CONFIRM_FIELD).send_keys(PASSWORD)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(USERNAME)
        )

        assert driver.find_element(*USERNAME).text == "User."

    def test_registration_invalid_email(self, driver):
        email = "invalid_email"

        driver.get(URL)

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LOGIN_REGISTER_BUTTON)
        ).click()
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(NO_ACCOUNT_BUTTON)
        ).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(REGISTRATION_EMAIL_FIELD)
        ).send_keys(email)
        driver.find_element(*REGISTRATION_PASSWORD_FIELD).send_keys(PASSWORD)
        driver.find_element(*REGISTRATION_PASSWORD_CONFIRM_FIELD).send_keys(PASSWORD)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()

        error_fields = WebDriverWait(driver, 10).until(
            EC.visibility_of_all_elements_located(REGISTRATION_ERROR_FIELDS)
        )

        assert len(error_fields) == 3
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(REGISTRATION_ERROR_MESSAGE)
        ).is_displayed()

    def test_registration_existing_user(self, driver):
        driver.get(URL)

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LOGIN_REGISTER_BUTTON)
        ).click()
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(NO_ACCOUNT_BUTTON)
        ).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(REGISTRATION_EMAIL_FIELD)
        ).send_keys("mew_mew@yardex.rr")
        driver.find_element(*REGISTRATION_PASSWORD_FIELD).send_keys(PASSWORD)
        driver.find_element(*REGISTRATION_PASSWORD_CONFIRM_FIELD).send_keys(PASSWORD)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()

        error_fields = WebDriverWait(driver, 10).until(
            EC.visibility_of_all_elements_located(REGISTRATION_ERROR_FIELDS)
        )

        assert len(error_fields) == 3
        assert driver.find_element(*REGISTRATION_ERROR_MESSAGE).is_displayed()
