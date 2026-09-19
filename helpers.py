from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import PROFILE_BUTTON


def click_profile(driver):
    try:
        profile_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(PROFILE_BUTTON)
        )

        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            profile_button
        )

        profile_button.click()
        return True

    except StaleElementReferenceException:
        return False