import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage
from data.test_data_existing_users import ExistingUsers
from urls import Urls
from helpers.generators import generate_valid_user
from data.test_data_recipes import TestRecipeData
from locators.login_locators import Login


@pytest.fixture(scope="function")
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=chrome_options)
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def login_page(driver):
    return LoginPage(driver)

@pytest.fixture(scope="function")
def registration_page(driver):
    return RegistrationPage(driver)

@pytest.fixture(scope="function")
def existing_user():
    return ExistingUsers.get_default_user()

@pytest.fixture(scope="function")
def image_path():
    return TestRecipeData.get_test_image_path()