import random

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import URL, EMAIL, PASSWORD
from helpers import click_profile

from locators import (
    LOGIN_REGISTER_BUTTON,
    LOGIN_EMAIL_FIELD,
    LOGIN_PASSWORD_FIELD,
    LOGIN_BUTTON,
    CREATE_AD_BUTTON,
    USERNAME,
    AD_NAME_FIELD,
    CATEGORY_DROPDOWN,
    CATEGORY_OPTION_BOOKS,
    CONDITION_NEW,
    CITY_DROPDOWN,
    CITY_OPTION_KAZAN,
    DESCRIPTION_FIELD,
    PRICE_FIELD,
    PUBLISH_BUTTON,
    PROFILE_BUTTON,
    MY_ADS_TITLE,
    CREATED_AD,
)

class TestCreateAd:

    def test_create_ad_unauthorized(self, driver):
        driver.get(URL)

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(CREATE_AD_BUTTON)
        ).click()

        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LOGIN_REGISTER_BUTTON)
        ).is_displayed()

    def test_create_ad_authorized(self, driver):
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

        driver.find_element(*CREATE_AD_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(AD_NAME_FIELD)
        )

        ad_name = f"Тестовое объявление {random.randint(10000, 99999)}"

        driver.find_element(*AD_NAME_FIELD).send_keys(ad_name)

        driver.find_element(*CATEGORY_DROPDOWN).click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(CATEGORY_OPTION_BOOKS)
        ).click()

        driver.find_element(*CONDITION_NEW).click()

        driver.find_element(*CITY_DROPDOWN).click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(CITY_OPTION_KAZAN)
        ).click()

        driver.find_element(*DESCRIPTION_FIELD).send_keys(
            "Описание тестового объявления"
        )

        driver.find_element(*PRICE_FIELD).send_keys("1000")

        driver.find_element(*PUBLISH_BUTTON).click()

        WebDriverWait(driver, 10).until(click_profile)

        WebDriverWait(driver, 10).until(
            EC.url_contains("/profile")
        )

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MY_ADS_TITLE)
        )

        created_ad_locator = (
            CREATED_AD[0],
            CREATED_AD[1].format(ad_name=ad_name)
        )

        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(created_ad_locator)
        ).is_displayed()